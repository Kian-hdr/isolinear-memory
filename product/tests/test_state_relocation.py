"""Standard private binding relocation without production state or provider access."""
from pathlib import Path
import os
import sys
import subprocess
import hashlib
import tempfile
import unittest
from unittest.mock import patch

from product.shared_workspace.folder import Folder
from product.shared_workspace.onboarding import default_state, state_locations
from product.shared_workspace.state_relocation import INTENT, relocate, resolve
from product.shared_workspace.errors import ProductError


class StateRelocationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        base = Path(directory.name).resolve()
        home = base / 'home'
        home.mkdir()
        self.root = base / 'fictional-memory'
        self.root.mkdir()
        self.home = patch.object(Path, 'home', return_value=home)
        self.addCleanup(self.home.stop)
        self.home.start()
        env = patch.dict(os.environ, {'HOME': str(home), 'LOCALAPPDATA': str(home / 'AppData/Local'), 'XDG_STATE_HOME': str(home / 'state')})
        self.addCleanup(env.stop)
        env.start()
        self.current, self.legacy = state_locations(self.root)
        (self.root / 'Note.md').write_bytes(b'fictional first\r\n')
        folder = Folder.initialize(self.root, self.legacy / 'folder', 'fixture', 'Fictional person', 'Synthetic agent')
        (self.root / 'Note.md').write_bytes(b'fictional second\r\n')
        folder.sync()
        self.history = folder.history()
        self.binding = (self.legacy / 'folder' / 'folder.json').read_bytes()

    def assert_preserved(self):
        self.assertEqual(default_state(self.root), self.current)
        self.assertEqual(resolve(self.root, self.legacy / 'folder'), self.current / 'folder')
        self.assertEqual((self.current / 'folder' / 'folder.json').read_bytes(), self.binding)
        self.assertEqual(Folder(self.root, self.legacy / 'folder').history(), self.history)
        self.assertEqual(Folder(self.root, self.current / 'folder').history(), self.history)
        self.assertEqual((self.root / 'Note.md').read_bytes(), b'fictional second\r\n')
        self.assertEqual(set(p.name for p in (self.legacy / 'folder').iterdir()), {'folder.json', INTENT})

    def test_move_and_repeat_preserve_identity_and_legacy_locator(self):
        stale = Folder(self.root, self.legacy / 'folder')
        folder = relocate(stale)
        with self.assertRaises(ProductError):
            stale.sync()
        self.assertEqual(folder.state, self.current / 'folder')
        self.assert_preserved()
        relocate(Folder(self.root, self.legacy / 'folder'))
        self.assert_preserved()

    def test_interruption_after_move_recovers_missing_stub(self):
        with patch('product.shared_workspace.state_relocation._finish', side_effect=OSError('synthetic interruption')):
            with self.assertRaises(OSError):
                relocate(Folder(self.root, self.legacy / 'folder'))
        self.assertFalse(self.legacy.exists())
        self.assertEqual(default_state(self.root), self.current)
        relocate(Folder(self.root, self.current / 'folder'))
        self.assert_preserved()

    @unittest.skipUnless(sys.platform == 'darwin', 'macOS managed capture route')
    def test_managed_capture_rebinds_to_relocated_default_state(self):
        import importlib.util
        script = Path(__file__).resolve().parents[2] / 'scripts/install_capture.py'
        spec = importlib.util.spec_from_file_location('capture_relocation', script)
        capture = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(capture)
        package = self.root.parent / 'candidate.pyz'
        subprocess.run([sys.executable, str(script.with_name('build_product.py')), '--output', str(package)], check=True, capture_output=True)
        config = {'project': str(self.root), 'state': str(self.legacy / 'folder'),
                  'project_id': self.history['project_id'], 'capture': str(self.root.parent / 'private-capture'),
                  'python': str(Path(sys.executable).resolve()), 'runtime': str(package),
                  'sha256': hashlib.sha256(package.read_bytes()).hexdigest()}
        updated = capture.relocate_managed_state(config)
        self.assertEqual(updated['state'], str(self.current / 'folder'))
        self.assert_preserved()
        self.assertEqual(capture.relocate_managed_state(config), updated)

    def test_unexplained_dual_state_is_preserved(self):
        self.current.mkdir(parents=True)
        with self.assertRaises(ProductError):
            default_state(self.root)
        self.assertTrue(self.current.is_dir())
        self.assertTrue((self.legacy / 'folder' / 'baseline.json').is_file())
