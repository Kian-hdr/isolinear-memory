"""Recoverable format-3 metadata rename for an already bound local folder."""
from hashlib import sha256
import os
import sys
from pathlib import Path

from .metadata_paths import HISTORY, LEGACY_HISTORY, LEGACY_MANIFEST, MANIFEST, manifest_path, present

JOURNAL = 'metadata-upgrade.json'
INITIALIZATION = 'initialization.json'
ARCHIVED_INITIALIZATION = 'metadata-upgrade-initialization.json'


def managed_legacy_capture(root):
    """A recognized older managed writer must be retired by its installer first."""
    if sys.platform != 'darwin':
        return False
    key = sha256(str(root).encode()).hexdigest()[:16]
    home = Path.home()
    return (present(home / 'Library/Application Support/Shared Memory/Capture' / key)
            or present(home / 'Library/LaunchAgents' / ('space.sharedmemory.capture.' + key + '.plist')))


def _initialization(state):
    original = state / INITIALIZATION
    archived = state / ARCHIVED_INITIALIZATION
    if present(original) and present(archived):
        _conflict()
    return archived if present(archived) else original


def _archive_initialization(folder):
    from .folder import fsync_dir
    original = folder.state / INITIALIZATION
    if present(original):
        archived = folder.state / ARCHIVED_INITIALIZATION
        if present(archived):
            _conflict()
        folder._baseline()
        original.rename(archived)
        fsync_dir(folder.state)


def _checkpoint(folder, manifest, history):
    from .folder import canonical, read_bytes, safe

    entries = []
    if present(history):
        safe(history)
        if not history.is_dir():
            _conflict()
        def walk_error(error):
            raise error

        for directory, dirs, files in os.walk(history, onerror=walk_error):
            parent = Path(directory)
            for name in sorted(dirs + files):
                path = parent / name
                safe(path)
                relative = path.relative_to(history).as_posix()
                if not (path.is_dir() or path.is_file()):
                    _conflict()
                content = None if path.is_dir() else sha256(read_bytes(path)).hexdigest()
                entries.append((relative, content))
    initialization = _initialization(folder.state)
    return {
        'format': 1,
        'project_id': folder.project_id,
        'manifest_sha256': sha256(read_bytes(manifest, 65536)).hexdigest(),
        'binding_sha256': sha256(read_bytes(folder.state / 'folder.json', 65536)).hexdigest(),
        'initialization_sha256': sha256(read_bytes(initialization)).hexdigest() if present(initialization) else None,
        'history_present': present(history),
        'history_sha256': sha256(canonical(sorted(entries))).hexdigest(),
    }


def _conflict():
    from .folder import fail
    fail('metadata_upgrade_conflict', 'Metadata upgrade differs from the preserved intent. Keep both layouts and private recovery state for reconciliation.', 4)


def selected_history(folder):
    """A mixed layout is readable only with the original private recovery intent."""
    from .folder import parse, read_bytes, safe
    from .metadata_paths import history_path

    journal = folder.state / JOURNAL
    if not present(journal):
        return safe(history_path(folder.root))
    manifest = manifest_path(folder.root)
    legacy, current = folder.root / LEGACY_HISTORY, folder.root / HISTORY
    if present(legacy) and present(current):
        _conflict()
    history = current if present(current) or manifest.name == MANIFEST else legacy
    intent = parse(read_bytes(journal, 65536))
    if _checkpoint(folder, manifest, history) != intent:
        _conflict()
    return safe(history)


def upgrade_locked(folder, *, coordinated=False):
    """Run before capture while the existing private writer lock is held."""
    from .folder import atomic, canonical, fail, fsync_dir, parse, read_bytes, validate_manifest

    root = folder.root
    journal = folder.state / JOURNAL
    manifest = manifest_path(root)
    folder.shared = selected_history(folder)
    if manifest.name == MANIFEST and not present(journal):
        _archive_initialization(folder)
        return
    # Moving a synchronized provider directory while another device still uses
    # the old names is not a qualified migration. Keep that layout operational.
    if (folder.manifest['provider'] != 'local' or os.name == 'nt' or managed_legacy_capture(root)) and not coordinated and not present(journal):
        return
    folder._writable()
    if not (root.stat().st_mode & 0o222 and os.access(root, os.W_OK)):
        fail('readonly', 'The existing memory folder is not writable; metadata was preserved.', 4)
    if validate_manifest(parse(read_bytes(manifest, 65536))) != folder.manifest:
        _conflict()
    if not present(journal):
        baseline = folder._baseline()
        events, deferred, invalid = folder._load_events(cache=False)
        if deferred or invalid or any(head not in events for item in baseline.values() for head in item['heads']):
            fail('metadata_upgrade_incomplete', 'Wait for complete history before upgrading memory metadata.', 4)
        atomic(journal, canonical(_checkpoint(folder, manifest, folder.shared)), immutable=True)
    intent = parse(read_bytes(journal, 65536))
    if _checkpoint(folder, manifest, folder.shared) != intent:
        _conflict()
    target = root / HISTORY
    if folder.shared != target and present(folder.shared):
        if present(target):
            _conflict()
        folder.shared.rename(target)
        fsync_dir(root)
    folder.shared = target
    # Retire the completed initialization intent before the manifest cutover.
    # Older setup binaries must not mistake this binding for unfinished setup.
    _archive_initialization(folder)
    if manifest.name == LEGACY_MANIFEST:
        target_manifest = root / MANIFEST
        if present(target_manifest):
            _conflict()
        manifest.rename(target_manifest)
        fsync_dir(root)
        manifest = target_manifest
    if _checkpoint(folder, manifest, target) != intent:
        _conflict()
    journal.unlink()
    fsync_dir(folder.state)
