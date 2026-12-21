"""Synthetic tests of canonical and historical memory boundaries."""
from pathlib import Path
import tempfile
import unittest

from product.shared_workspace.errors import ProductError
from product.shared_workspace.metadata_paths import (
    HISTORY, LEGACY_HISTORY, LEGACY_MANIFEST, MANIFEST,
    has_manifest, history_path, manifest_path,
)


class MetadataPathTests(unittest.TestCase):
    def test_new_and_legacy_layouts(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertFalse(has_manifest(root))
            self.assertEqual(manifest_path(root), root / MANIFEST)
            self.assertEqual(history_path(root), root / HISTORY)
            (root / LEGACY_MANIFEST).write_text('{}')
            (root / LEGACY_HISTORY).mkdir()
            self.assertTrue(has_manifest(root))
            self.assertEqual(manifest_path(root), root / LEGACY_MANIFEST)
            self.assertEqual(history_path(root), root / LEGACY_HISTORY)
            (root / LEGACY_MANIFEST).rename(root / MANIFEST)
            (root / LEGACY_HISTORY).rename(root / HISTORY)
            self.assertEqual(history_path(root), root / HISTORY)

    def test_ambiguous_metadata_fails_without_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in (MANIFEST, LEGACY_MANIFEST):
                (root / name).write_text(name)
            self.assertTrue(has_manifest(root))
            with self.assertRaises(ProductError):
                manifest_path(root)
            for name in (MANIFEST, LEGACY_MANIFEST):
                self.assertEqual((root / name).read_text(), name)

    def test_inconsistent_history_is_not_silently_adopted(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / MANIFEST).write_text('{}')
            (root / LEGACY_HISTORY).mkdir()
            with self.assertRaises(ProductError):
                history_path(root)
