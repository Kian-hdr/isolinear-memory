"""Legacy-name migration on fictional disposable roots, with interrupted moves."""
from pathlib import Path
import tempfile
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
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
        # Reproduce the completed initialization intent retained by 0.7.2.
        (self.state / ARCHIVED_INITIALIZATION).rename(self.state / INITIALIZATION)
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
        Folder(self.root, self.state).sync(coordinated_upgrade=os.name == 'nt')
        self.assert_preserved()
        Folder(self.root, self.state).sync(coordinated_upgrade=os.name == 'nt')
        self.assert_preserved()

    def test_interrupted_history_move_resumes(self):
        original = Path.rename

        def interrupt(path, target):
            if path.name == LEGACY_MANIFEST:
                raise OSError('fictional interruption')
            return original(path, target)

        with patch.object(Path, 'rename', interrupt), self.assertRaises(ProductError):
            Folder(self.root, self.state).sync(coordinated_upgrade=os.name == 'nt')
        self.assertTrue((self.root / HISTORY).is_dir())
        self.assertTrue((self.root / LEGACY_MANIFEST).is_file())
        self.assertTrue((self.state / JOURNAL).is_file())
        Folder(self.root, self.state).sync(coordinated_upgrade=os.name == 'nt')
        self.assert_preserved()

    def test_real_process_exit_after_history_rename_recovers(self):
        worker = """
import os, sys
from pathlib import Path
from product.shared_workspace.folder import Folder
from product.shared_workspace.metadata_paths import LEGACY_HISTORY
original = Path.rename
def interrupt(path, target):
    result = original(path, target)
    if path.name == LEGACY_HISTORY:
        os._exit(87)
    return result
Path.rename = interrupt
Folder(sys.argv[1], sys.argv[2]).sync(coordinated_upgrade=os.name == 'nt')
"""
        process = subprocess.run([sys.executable, '-c', worker, str(self.root), str(self.state)], capture_output=True, timeout=30)
        self.assertEqual(process.returncode, 87, process.stderr)
        Folder(self.root, self.state).sync(coordinated_upgrade=os.name == 'nt')
        self.assert_preserved()

    @unittest.skipIf(os.name == 'nt', 'POSIX directory writer lock')
    def test_two_current_writers_share_local_upgrade_exclusion(self):
        second_state = self.state.parent / 'second-state'
        # Independently captured private state for the same fictional root.
        import shutil
        shutil.copytree(self.state, second_state)
        first = Folder(self.root, self.state)
        second = Folder(self.root, second_state)
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = [pool.submit(folder.sync) for folder in (first, second)]
            for result in results:
                self.assertEqual(result.result()['event_count'], 2)
        self.assert_preserved()
        self.assertEqual(Folder(self.root, second_state).history(), self.history)
        self.assertFalse((second_state / INITIALIZATION).exists())
        self.assertEqual((second_state / ARCHIVED_INITIALIZATION).read_bytes(), self.initialization)

    def test_coordinated_provider_upgrade_and_uncoordinated_retention(self):
        value = json.loads(self.manifest)
        value['provider'] = 'nextcloud'
        self.manifest = json.dumps(value).encode()
        (self.root / LEGACY_MANIFEST).write_bytes(self.manifest)
        folder = Folder(self.root, self.state)
        result = folder.sync()
        self.assertEqual(result['metadata_upgrade'], 'legacy_retained')
        self.assertTrue((self.root / LEGACY_HISTORY).exists())
        folder.sync(coordinated_upgrade=True)
        self.assert_preserved()

    @unittest.skipUnless(sys.platform == 'darwin', 'macOS legacy capture binding')
    def test_known_legacy_capture_prevents_uncoordinated_upgrade(self):
        from hashlib import sha256
        home = self.root.parent / 'fixture-home'
        key = sha256(str(self.root).encode()).hexdigest()[:16]
        capture = home / 'Library/Application Support/Shared Memory/Capture' / key
        capture.mkdir(parents=True)
        with patch.object(Path, 'home', return_value=home):
            self.assertEqual(Folder(self.root, self.state).sync()['metadata_upgrade'], 'legacy_retained')
            self.assertTrue((self.root / LEGACY_MANIFEST).exists())
            capture.rmdir()
            Folder(self.root, self.state).sync()
        self.assert_preserved()

    def test_incomplete_history_is_preserved(self):
        invalid = self.root / LEGACY_HISTORY / 'events' / 'incomplete.json'
        invalid.write_text('partial data')
        with self.assertRaises(ProductError):
            Folder(self.root, self.state).sync(coordinated_upgrade=os.name == 'nt')
        self.assertEqual(invalid.read_text(), 'partial data')
        self.assertTrue((self.root / LEGACY_MANIFEST).exists())
        self.assertFalse((self.state / JOURNAL).exists())

    def test_conflicting_history_remains_untouched(self):
        (self.root / HISTORY).mkdir()
        with self.assertRaises(ProductError):
            Folder(self.root, self.state).sync(coordinated_upgrade=os.name == 'nt')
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
