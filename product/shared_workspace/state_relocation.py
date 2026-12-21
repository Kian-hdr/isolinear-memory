"""Recoverably relocate the standard private format-3 binding on upgrade."""
from pathlib import Path
import hashlib
import os
import sys

from .errors import ProductError
from .metadata_paths import present

INTENT = 'state-relocation.json'


def conflict():
    raise ProductError(4, 'state_relocation_conflict', 'Private state relocation differs from its saved binding; preserve both state locations for reconciliation.')


def _locations(root):
    from .onboarding import state_locations
    current, legacy = state_locations(root)
    return current, legacy


def _binding(state, root, intent):
    from .folder import digest, parse, read_bytes
    config = parse(read_bytes(state / 'folder.json', 65536))
    if (config.get('root') != str(root) or config.get('project_id') != intent['project_id']
            or digest(config) != intent['binding_sha256']):
        conflict()
    return config


def resolve(root, selected):
    """Only the exact deterministic historical state can have a redirect."""
    from .folder import parse, read_bytes
    selected = Path(selected)
    if selected.name == 'folder':
        stub = selected
    else:
        stub = selected / 'folder'
    marker = stub / INTENT
    if not present(marker):
        return selected
    current, legacy = _locations(root)
    if selected not in {legacy, legacy / 'folder'}:
        return selected
    if not present(current):
        if set(path.name for path in stub.iterdir()) == {'folder.json', INTENT}:
            conflict()  # A completed redirect has lost its original state.
        return selected
    if set(path.name for path in legacy.iterdir()) != {'folder'} or set(path.name for path in stub.iterdir()) != {'folder.json', INTENT}:
        conflict()
    intent = parse(read_bytes(marker, 65536))
    if intent.get('root') != str(root) or intent.get('format') != 1:
        conflict()
    _binding(stub, root, intent)
    _binding(current / 'folder', root, intent)
    if read_bytes(current / 'folder' / INTENT, 65536) != read_bytes(marker, 65536):
        conflict()
    return current / 'folder' if selected.name == 'folder' else current


def recoverable(root, current, legacy):
    """Recognize an interrupted stub creation only from the original moved binding."""
    from .folder import parse, read_bytes
    marker = current / 'folder' / INTENT
    if not present(marker):
        return False
    intent = parse(read_bytes(marker, 65536))
    if intent.get('root') != str(root) or intent.get('format') != 1:
        conflict()
    _binding(current / 'folder', root, intent)
    if present(legacy):
        if not legacy.is_dir() or set(p.name for p in legacy.iterdir()) - {'folder'}:
            conflict()
        stub = legacy / 'folder'
        if present(stub):
            if not stub.is_dir() or set(p.name for p in stub.iterdir()) - {'folder.json', INTENT}:
                conflict()
            if present(stub / 'folder.json'):
                _binding(stub, root, intent)
            if present(stub / INTENT) and read_bytes(stub / INTENT, 65536) != read_bytes(marker, 65536):
                conflict()
    return True


def _finish(root, current, legacy, intent):
    from .folder import atomic, canonical, read_bytes, fsync_dir
    state = current / 'folder'
    _binding(state, root, intent)
    stub = legacy / 'folder'
    if present(legacy) and (not legacy.is_dir() or set(p.name for p in legacy.iterdir()) - {'folder'}):
        conflict()
    if present(stub) and (not stub.is_dir() or set(p.name for p in stub.iterdir()) - {'folder.json', INTENT}):
        conflict()
    atomic(stub / 'folder.json', read_bytes(state / 'folder.json', 65536), immutable=True)
    atomic(stub / INTENT, canonical(intent), immutable=True)
    fsync_dir(legacy)
    fsync_dir(legacy.parent)
    if resolve(root, stub) != state:
        conflict()


def pending(folder):
    if not present(folder.state / INTENT):
        return False
    current, legacy = _locations(folder.root)
    return folder.state == legacy / 'folder'


def automatic_relocation_safe(folder):
    current, legacy = _locations(folder.root)
    if folder.state == current / 'folder':
        return present(folder.state / INTENT)
    if folder.state != legacy / 'folder' or folder.config['readonly'] or os.name == 'nt':
        return False
    if folder.manifest['provider'] != 'local':
        return False
    # The installer owns stopping/rebinding managed capture workers. A known
    # configuration must be retired by that route before relocating its state.
    if sys.platform == 'darwin':
        key = hashlib.sha256(str(folder.root).encode()).hexdigest()[:16]
        home = Path.home()
        for brand, label in (('Shared Memory', 'space.sharedmemory.capture.'),
                             ('Isolinear Memory', 'space.isolinearmemory.capture.')):
            if (present(home / 'Library/Application Support' / brand / 'Capture' / key)
                    or present(home / 'Library/LaunchAgents' / (label + key + '.plist'))):
                return False
    return True


def relocate(folder):
    """Requires an authorized binding and coordinated writers. Nonstandard paths stay put."""
    from .folder import Folder, atomic, canonical, digest, fsync_dir, parse, read_bytes
    current, legacy = _locations(folder.root)
    if folder.state == current / 'folder':
        if present(folder.state / INTENT) and not present(legacy / 'folder' / INTENT):
            with folder._lock(allow_pending_relocation=True):
                intent = parse(read_bytes(folder.state / INTENT, 65536))
                _finish(folder.root, current, legacy, intent)
        return folder
    if folder.state != legacy / 'folder':
        return folder
    if set(path.name for path in legacy.iterdir()) != {'folder'}:
        return folder  # Historical coordinator authority or another owner remains.
    folder._writable()
    def move(intent):
        if present(current):
            conflict()
        _binding(folder.state, folder.root, intent)
        current.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
        legacy.rename(current)
        fsync_dir(current.parent)
        fsync_dir(legacy.parent)
        _finish(folder.root, current, legacy, intent)

    with folder._lock(allow_pending_relocation=True):
        folder._baseline()
        marker = folder.state / INTENT
        intent = {'format': 1, 'root': str(folder.root), 'project_id': folder.project_id,
                  'binding_sha256': digest(folder.config)}
        atomic(marker, canonical(intent), immutable=True)
        if os.name != 'nt':
            move(intent)
    # Windows cannot rename a directory while the existing lock handle is
    # open. Current writers reject the durable pending intent; the explicit
    # coordinated upgrade requires older writers to have stopped already.
    if os.name == 'nt':
        move(intent)
    return Folder(folder.root, current / 'folder')
