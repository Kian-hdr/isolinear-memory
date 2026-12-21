"""Canonical memory-folder metadata and bounded legacy discovery."""
from pathlib import Path

from .errors import ProductError

MANIFEST = '.isolinear-memory.json'
HISTORY = '.isolinear-memory'
LEGACY_MANIFEST = '.shared-memory.json'
LEGACY_HISTORY = '.shared-memory'
MANIFEST_NAMES = frozenset((MANIFEST, LEGACY_MANIFEST))
HISTORY_NAMES = frozenset((HISTORY, LEGACY_HISTORY))


def present(path):
    return path.exists() or path.is_symlink()


def has_manifest(root):
    """Recognize either layout as a memory boundary, even if metadata is invalid."""
    root = Path(root)
    return any(present(root / name) for name in MANIFEST_NAMES)


def manifest_path(root):
    """Resolve the selected metadata without creating or modifying anything."""
    root = Path(root)
    canonical = root / MANIFEST
    legacy = root / LEGACY_MANIFEST
    if present(canonical):
        if present(legacy):
            raise ProductError(4, 'metadata_conflict',
                               'Both memory metadata layouts exist; preserve both and resolve the migration before continuing.')
        return canonical
    return legacy if present(legacy) else canonical


def history_path(root):
    """Follow the manifest layout until its recoverable migration completes."""
    root = Path(root)
    manifest = manifest_path(root)
    chosen = root / (LEGACY_HISTORY if manifest.name == LEGACY_MANIFEST else HISTORY)
    other = root / (HISTORY if chosen.name == LEGACY_HISTORY else LEGACY_HISTORY)
    if present(other):
        raise ProductError(4, 'metadata_conflict',
                           'History layout differs from memory metadata; preserve both and resume migration.')
    return chosen
