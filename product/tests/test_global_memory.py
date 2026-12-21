"""Packaged global memory search over explicit fictional bindings."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest


class GlobalMemoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temporary = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temporary.cleanup)
        cls.package = Path(temporary.name).resolve() / 'candidate.pyz'
        script = Path(__file__).resolve().parents[2] / 'scripts/build_product.py'
        subprocess.run([sys.executable, str(script), '--output', str(cls.package)], check=True, capture_output=True)

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name).resolve()

    def cli(self, command, root, state, *args, success=True):
        arguments = [str(root), '--state-dir', str(state), *args]
        if command == 'recall':
            arguments = [str(root), args[0], '--state-dir', str(state), *args[1:]]
        result = subprocess.run([sys.executable, str(self.package), command, *arguments], capture_output=True, text=True, timeout=15)
        data = json.loads(result.stdout)
        self.assertEqual(data['ok'], success, result.stdout + result.stderr)
        return data['data']

    def create(self, name, text, scope='project'):
        root = self.base / name
        state = self.base / ('state-' + name.replace('/', '-'))
        (root / 'Wiki').mkdir(parents=True)
        (root / 'Wiki' / 'Memory.md').write_text(text)
        setup = self.cli('setup', root, state, '--memory-scope', scope, '--actor', name.replace('/', '-'), '--person', 'Fictional person', '--agent', 'Fictional agent')
        return root, state, setup['project_id']

    def test_explicit_connection_nested_duplicate_names_and_revocation(self):
        global_root, global_state, global_id = self.create('Global', 'querytoken general', 'global')
        a, a_state, a_id = self.create('Separate/Project', 'querytoken alpha')
        b, b_state, b_id = self.create('Global/Wiki/Project', 'querytoken beta')
        _, _, excluded = self.create('Unconnected/Project', 'querytoken private')
        for root, state in ((a, a_state), (b, b_state)):
            self.cli('connect-memory', global_root, global_state, '--folder', str(root), '--folder-state', str(state))
        self.assertEqual(self.cli('connected-memory', global_root, global_state)['connected'], sorted([a_id, b_id]))
        result = self.cli('recall', global_root, global_state, 'querytoken', '--max-bytes', '8192')
        self.assertEqual({hit['source_id'] for hit in result['hits']}, {global_id, a_id, b_id})
        self.assertNotIn(excluded, json.dumps(result))
        self.assertEqual({hit['source_name'] for hit in result['hits']}, {'Global', 'Project'})
        hit = next(hit for hit in result['hits'] if hit['source_id'] == a_id)
        fetched = self.cli('show', global_root, global_state, '--source-id', a_id, '--path', hit['path'], '--sha256', hit['sha256'], '--start', str(hit['start']), '--end', str(hit['end']))
        self.assertIn('alpha', fetched['excerpt'])
        local = self.cli('recall', a, a_state, 'querytoken')
        self.assertEqual(len(local['hits']), 1)
        self.assertIn('alpha', local['hits'][0]['excerpt'])
        self.cli('disconnect-memory', global_root, global_state, '--project-id', a_id)
        after = self.cli('recall', global_root, global_state, 'querytoken', '--max-bytes', '8192')
        self.assertNotIn(a_id, json.dumps(after))
        self.cli('show', global_root, global_state, '--source-id', a_id, '--path', hit['path'], '--sha256', hit['sha256'], '--start', str(hit['start']), '--end', str(hit['end']), success=False)
        binding_path = b_state / 'folder.json'
        binding = binding_path.read_bytes()
        altered = json.loads(binding)
        altered['author']['actor'] = 'different-actor'
        binding_path.write_text(json.dumps(altered))
        revoked = self.cli('recall', global_root, global_state, 'querytoken', '--max-bytes', '8192')
        self.assertEqual({item['source_id'] for item in revoked['hits']}, {global_id})
        self.assertIn(b_id, revoked['unavailable_sources'])
        binding_path.write_bytes(binding)
        manifest = b / '.isolinear-memory.json'
        manifest.rename(b / 'unavailable-manifest.json')
        after = self.cli('recall', global_root, global_state, 'querytoken', '--max-bytes', '8192')
        self.assertEqual({item['source_id'] for item in after['hits']}, {global_id})
        self.assertIn(b_id, after['unavailable_sources'])
