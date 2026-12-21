"""Legacy-name migration on fictional disposable roots, with interrupted moves."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from product.shared_workspace.errors import ProductError
from product.shared_workspace.folder import Folder
from product.shared_workspace.metadata_paths import HISTORY, LEGACY_HISTORY, LEGACY_MANIFEST, MANIFEST
from product.shared_workspace.metadata_upgrade import ARCHIVED_INITIALIZATION, INITIALIZATION, JOURNAL


class MetadataUpgradeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        base = Path(directory.name).resolve()
        self.root = base / 'fictional-memory'
        self.root.mkdir()
        self.state = base / 'private-state'
        self.note = self.root / 'Note.md'
        self.note.write_bytes(b'First revision\r\n')
        folder = Folder.initialize(self.root, self.state, 'fictional-a', 'Fictional person', 'Fictional agent')
        self.note.write_bytes(b'Second revision\r\n')
        folder.sync()
        self.history = folder.history()
        self.manifest = (self.root / MANIFEST).read_bytes()
        self.binding = (self.state / 'folder.json').read_bytes()
        self.initialization = (self.state / INITIALIZATION).read_bytes()
        (self.root / MANIFEST).rename(self.root / LEGACY_MANIFEST)
        (self.root / HISTORY).rename(self.root / LEGACY_HISTORY)

    def assert_preserved(self):
        reopened = Folder(self.root, self.state)
        self.assertEqual(reopened.history(), self.history)
        self.assertEqual(self.note.read_bytes(), b'Second revision\r\n')
        self.assertEqual((self.root / MANIFEST).read_bytes(), self.manifest)
        self.assertEqual((self.state / 'folder.json').read_bytes(), self.binding)
        self.assertFalse((self.root / LEGACY_HISTORY).exists())
        self.assertFalse((self.root / LEGACY_MANIFEST).exists())
        self.assertFalse((self.state / JOURNAL).exists())
        self.assertFalse((self.state / INITIALIZATION).exists())
        self.assertEqual((self.state / ARCHIVED_INITIALIZATION).read_bytes(), self.initialization)

    def test_sync_upgrades_and_retry_is_idempotent(self):
        Folder(self.root, self.state).sync()
        self.assert_preserved()
        Folder(self.root, self.state).sync()
        self.assert_preserved()

    def test_interrupted_history_move_resumes(self):
        original = Path.rename

        def interrupt(path, target):
            if path.name == LEGACY_MANIFEST:
                raise OSError('fictional interruption')
            return original(path, target)

        with patch.object(Path, 'rename', interrupt), self.assertRaises(ProductError):
            Folder(self.root, self.state).sync()
        self.assertTrue((self.root / HISTORY).is_dir())
        self.assertTrue((self.root / LEGACY_MANIFEST).is_file())
        self.assertTrue((self.state / JOURNAL).is_file())
        Folder(self.root, self.state).sync()
        self.assert_preserved()

    def test_conflicting_history_remains_untouched(self):
        (self.root / HISTORY).mkdir()
        with self.assertRaises(ProductError):
            Folder(self.root, self.state).sync()
        self.assertTrue((self.root / HISTORY).is_dir())
        self.assertTrue((self.root / LEGACY_HISTORY).is_dir())
        self.assertEqual((self.root / LEGACY_MANIFEST).read_bytes(), self.manifest)

    def test_read_only_binding_leaves_legacy_names(self):
        reader = Folder.attach(self.root, self.state.parent / 'reader', 'reader', 'Fictional reader', 'Reader agent', self.history['project_id'], readonly=True)
        self.assertEqual(reader.history(), self.history)
        with self.assertRaises(ProductError):
            reader.sync()
        self.assertTrue((self.root / LEGACY_MANIFEST).is_file())
        self.assertTrue((self.root / LEGACY_HISTORY).is_dir())
