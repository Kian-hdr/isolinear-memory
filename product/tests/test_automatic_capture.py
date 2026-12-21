"""Automatic capture configuration and real subprocess failure reporting."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[2] / 'scripts/install_capture.py'
spec = importlib.util.spec_from_file_location('capture', SCRIPT)
capture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(capture)


class CaptureTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name).resolve()
        self.project = self.base / 'Selected project with spaces'
        self.state = self.base / 'Private state'
        self.logs = self.base / 'Private capture'
        for path in (self.project, self.state, self.logs):
            path.mkdir()
        (self.project / '.shared-memory.json').write_text(json.dumps({'format_version': 3, 'workflow': 'folder', 'project_id': 'fixture'}))
        self.binding = dict(readonly=False, root=str(self.project), project_id='fixture')
        self.write_binding()
        self.runtime = self.base / 'Runtime with spaces.py'
        self.runtime.write_text('import json; print(json.dumps({"ok": True, "data": {"readiness": "ready"}}))')
        self.config = dict(project=str(self.project), state=str(self.state), capture=str(self.logs), python=str(Path(sys.executable).resolve()), runtime=str(self.runtime), sha256=hashlib.sha256(self.runtime.read_bytes()).hexdigest())

    def write_binding(self):
        (self.state / 'folder.json').write_text(json.dumps(self.binding))

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_spaces_are_separate_argv_and_success_has_private_bounded_status(self):
        self.assertEqual(capture.command(self.config)[3], str(self.project))
        self.assertEqual(capture.command(self.config)[-1], '--brief')
        self.assertEqual(capture.run_once(self.config), 0)
        result = self.logs / 'last-result.json'
        self.assertTrue(json.loads(result.read_text())['ok'])
        self.assertEqual(result.stat().st_mode & 0o777, 0o600)

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_readonly_refused_before_runtime(self):
        self.binding['readonly'] = True
        self.write_binding()
        with self.assertRaisesRegex(ValueError, 'read-only'):
            capture.validate(self.config)
        self.assertNotEqual(capture.run_once(self.config), 0)
        self.assertFalse(json.loads((self.logs / 'last-result.json').read_text())['ok'])

    def test_canonical_manifest_and_conflicting_legacy_manifest(self):
        legacy = self.project / '.shared-memory.json'
        current = self.project / '.isolinear-memory.json'
        legacy.rename(current)
        self.assertEqual(capture.validate(self.config), 'fixture')
        legacy.write_bytes(current.read_bytes())
        with self.assertRaisesRegex(ValueError, 'exactly one'):
            capture.validate(self.config)
        self.assertTrue(legacy.exists())
        self.assertTrue(current.exists())

    def test_existing_legacy_service_is_reused_without_new_writer(self):
        from argparse import Namespace
        args = Namespace(project=str(self.project), state_dir=str(self.state), python=self.config['python'], runtime=str(self.runtime), interval=60, sha256=self.config['sha256'])
        with patch.object(Path, 'home', return_value=self.base):
            current, current_plist, _ = capture.plan(args)
            self.assertTrue(current_plist['Label'].startswith('space.isolinearmemory.capture.'))
            legacy = Path(current['capture'].replace('Isolinear Memory', 'Shared Memory'))
            legacy.mkdir(parents=True)
            previous, previous_plist, _ = capture.plan(args)
            self.assertEqual(previous['capture'], str(legacy))
            self.assertTrue(previous_plist['Label'].startswith('space.sharedmemory.capture.'))
            Path(current['capture']).mkdir(parents=True)
            with self.assertRaisesRegex(ValueError, 'Both automatic capture installations'):
                capture.plan(args)

    def test_private_paths_and_symlinks_refused(self):
        with self.assertRaises(ValueError):
            capture.private(self.project / 'state', self.project)
        alias = self.base / 'alias'
        try:
            alias.symlink_to(self.state)
        except OSError:
            self.skipTest('This platform does not permit creating test symlinks')
        with self.assertRaises(ValueError):
            capture.physical(alias)

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_zero_exit_without_json_success_is_failure(self):
        for source in ('print("not json")', 'print(\'{"ok": false}\')', 'raise SystemExit(3)', 'print(\'{"ok": true, "data": null}\')'):
            self.runtime.write_text(source)
            self.config['sha256'] = hashlib.sha256(self.runtime.read_bytes()).hexdigest()
            self.assertNotEqual(capture.run_once(self.config), 0)
            self.assertFalse(json.loads((self.logs / 'last-result.json').read_text())['ok'])

    def test_plist_configuration_is_stable_and_contains_no_shell(self):
        from argparse import Namespace
        args = Namespace(project=str(self.project), state_dir=str(self.state), python=self.config['python'], runtime=str(self.runtime), interval=60, sha256=self.config['sha256'])
        with patch.object(Path, 'home', return_value=self.base):
            first = capture.plan(args)
            second = capture.plan(args)
        self.assertEqual(first, second)
        plist = first[1]
        self.assertEqual(plist['StartInterval'], 60)
        self.assertNotIn('KeepAlive', plist)
        self.assertEqual(plist['ProgramArguments'][0], self.config['python'])
        self.assertNotIn('-c', plist['ProgramArguments'])

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_runtime_failure_detail_is_bounded(self):
        self.runtime.write_text('import sys; sys.stderr.write("x" * 100000); raise SystemExit(1)')
        self.config['sha256'] = hashlib.sha256(self.runtime.read_bytes()).hexdigest()
        self.assertEqual(capture.run_once(self.config), 1)
        self.assertLess((self.logs / 'last-result.json').stat().st_size, 5000)

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_runtime_change_refused_before_execution(self):
        self.runtime.write_text('raise RuntimeError("must not execute")')
        self.assertNotEqual(capture.run_once(self.config), 0)
        result = json.loads((self.logs / 'last-result.json').read_text())
        self.assertIn('SHA-256', result['error'])

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX service retirement lock')
    def test_legacy_service_retirement_resumes_after_plist_archive(self):
        import plistlib
        from argparse import Namespace
        from subprocess import CompletedProcess
        args = Namespace(project=str(self.project), state_dir=str(self.state), python=self.config['python'], runtime=str(self.runtime), interval=60, sha256=self.config['sha256'], install=False)
        with patch.object(Path, 'home', return_value=self.base):
            current, _, destination = capture.plan(args)
            legacy = Path(current['capture'].replace('Isolinear Memory', 'Shared Memory'))
            legacy.mkdir(parents=True)
            old_config, old_plist, old_destination = capture.plan(args)
            (legacy / 'config.json').write_text(json.dumps(old_config))
            (legacy / 'capture.py').write_bytes(b'old runner fixture')
            old_destination.parent.mkdir(parents=True)
            old_destination.write_bytes(plistlib.dumps(old_plist))
            args.install = True
            config, _, destination = capture.plan(args)
            self.assertEqual(config['capture'], current['capture'])
            loaded = True
            def launch(*arguments, **kwargs):
                nonlocal loaded
                if arguments[0] == 'bootout':
                    loaded = False
                    return CompletedProcess(arguments, 0)
                return CompletedProcess(arguments, 0 if loaded else 3)
            original = Path.rename
            def interrupt(path, target):
                if path == legacy:
                    raise OSError('synthetic interruption before private directory move')
                return original(path, target)
            with patch.object(capture, 'launchctl', side_effect=launch):
                with patch.object(Path, 'rename', interrupt), self.assertRaises(OSError):
                    capture.retire_legacy_capture(config, destination, 'gui/42')
                self.assertFalse(loaded)
                self.assertFalse(old_destination.exists())
                self.assertTrue((legacy / 'retired-legacy.plist').is_file())
                capture.retire_legacy_capture(config, destination, 'gui/42')
            migrated = Path(config['capture'])
            self.assertFalse(legacy.exists())
            self.assertEqual(json.loads((migrated / 'config.json').read_text()), old_config)
            self.assertEqual((migrated / 'capture.py').read_bytes(), b'old runner fixture')
            self.assertEqual(plistlib.loads((migrated / 'retired-legacy.plist').read_bytes()), old_plist)

    def test_status_and_uninstall_plan_survive_missing_runtime_and_state(self):
        from argparse import Namespace
        args = Namespace(project=str(self.project), state_dir=str(self.state), python=self.config['python'], runtime=str(self.runtime), interval=60, sha256=self.config['sha256'])
        with patch.object(Path, 'home', return_value=self.base):
            config, _, _ = capture.plan(args)
            directory = Path(config['capture'])
            directory.mkdir(parents=True)
            (directory / 'config.json').write_text(json.dumps(config))
            self.runtime.unlink()
            (self.state / 'folder.json').unlink()
            for operation in ('status', 'uninstall'):
                setattr(args, operation, True)
                recovered, _, _ = capture.plan(args)
                self.assertEqual(recovered, config)

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_runtime_error_code_is_preserved_without_untrusted_message(self):
        self.runtime.write_text('print(\'{"ok": false, "code": "fixture_failure", "message": "Useful diagnosis", "data": {"readiness": "partial", "attention": ["review conflict"]}}\')')
        self.config['sha256'] = hashlib.sha256(self.runtime.read_bytes()).hexdigest()
        self.assertNotEqual(capture.run_once(self.config), 0)
        result = json.loads((self.logs / 'last-result.json').read_text())
        self.assertEqual(result['error_code'], 'fixture_failure')
        self.assertNotIn('Useful diagnosis', json.dumps(result))
        self.assertEqual(result['phase'], 'runtime_sync')
        self.assertEqual(result['summary']['attention'], ['review conflict'])

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_stderr_and_forged_io_message_never_leak_note_text(self):
        secret = 'Private note body must stay out of capture diagnostics'
        self.runtime.write_text('import json, sys\n'
                                f'sys.stderr.write({secret!r})\n'
                                f'print(json.dumps({{"ok": False, "code": "folder_io", "message": {secret!r}}}))\n')
        self.config['sha256'] = hashlib.sha256(self.runtime.read_bytes()).hexdigest()
        self.assertNotEqual(capture.run_once(self.config), 0)
        result = json.loads((self.logs / 'last-result.json').read_text())
        self.assertNotIn(secret, json.dumps(result))
        self.assertEqual(result['error_code'], 'folder_io')
        self.assertEqual(result['stderr_bytes'], len(secret.encode()))

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_safe_folder_phase_and_errno_reach_capture_status(self):
        message = 'Folder operation failed during sync_capture_local (OSError, ENOSPC); preserve history and private recovery state.'
        self.runtime.write_text('import json\nprint(json.dumps({"ok": False, "code": "folder_io", "message": ' + repr(message) + '}))')
        self.config['sha256'] = hashlib.sha256(self.runtime.read_bytes()).hexdigest()
        self.assertNotEqual(capture.run_once(self.config), 0)
        result = json.loads((self.logs / 'last-result.json').read_text())
        self.assertEqual(result['error'], message)

    def test_private_progress_reader_returns_only_fresh_safe_fields(self):
        import time
        marker = self.state / 'capture-progress.json'
        marker.write_text(json.dumps({'format': 1, 'phase': 'sync_load_history_provider',
                                      'updated_at': time.time(), 'pid': 42, 'count': 400,
                                      'note_text': 'private body'}))
        self.assertEqual(capture.read_progress(self.config, time.time() - 1),
                         {'phase': 'sync_load_history_provider', 'count': 400})
        self.assertIsNone(capture.read_progress(self.config, time.time() + 30))
        marker.write_text(json.dumps({'format': 1, 'phase': '../private', 'updated_at': time.time()}))
        self.assertIsNone(capture.read_progress(self.config, time.time() - 1))

    def test_progress_reader_resolves_migrated_folder_state(self):
        import time
        (self.state / 'connection.json').write_text('{}')
        folder = self.state / 'folder'; folder.mkdir()
        (self.state / 'folder.json').rename(folder / 'folder.json')
        (folder / 'capture-progress.json').write_text(json.dumps({
            'format': 1, 'phase': 'sync_capture_local_read', 'updated_at': time.time(), 'count': 50}))
        self.assertEqual(capture.read_progress(self.config, time.time() - 1),
                         {'phase': 'sync_capture_local_read', 'count': 50})

    def test_status_rechecks_runtime_digest_and_labels_local_health(self):
        import contextlib
        import io
        import time
        from argparse import Namespace
        from subprocess import CompletedProcess
        args = Namespace(project=str(self.project), state_dir=str(self.state), python=self.config['python'],
                         runtime=str(self.runtime), interval=60, sha256=self.config['sha256'])
        with patch.object(Path, 'home', return_value=self.base):
            config, _, _ = capture.plan(args)
            directory = Path(config['capture']); directory.mkdir(parents=True)
            (directory / 'config.json').write_text(json.dumps(config))
            result = dict(ok=True, readiness='ready', checked_at=time.time(),
                          capture_signature=capture.capture_signature(config), provider_delivery='unverified')
            (directory / 'last-result.json').write_text(json.dumps(result))
            def status():
                output = io.StringIO()
                with patch.object(sys, 'argv', [str(SCRIPT), str(self.project), '--status']), \
                     patch.object(sys, 'platform', 'darwin'), patch.object(capture.os, 'getuid', return_value=42, create=True), \
                     patch.object(capture, 'launchctl', return_value=CompletedProcess([], 0)), \
                     contextlib.redirect_stdout(output):
                    code = capture.main()
                return code, json.loads(output.getvalue())
            code, report = status()
            self.assertEqual(code, 0)
            self.assertEqual(report['health_scope'], 'local_capture_only')
            self.assertEqual(report['provider_integrity'], 'unverified')
            self.runtime.write_text('changed runtime content')
            code, report = status()
            self.assertEqual(code, 2)
            self.assertFalse(report['healthy'])

    def test_brief_status_is_bounded_and_preserves_failure_truth(self):
        import contextlib
        import io
        import time
        from argparse import Namespace
        from subprocess import CompletedProcess
        args = Namespace(project=str(self.project), state_dir=str(self.state), python=self.config['python'],
                         runtime=str(self.runtime), interval=60, sha256=self.config['sha256'])
        with patch.object(Path, 'home', return_value=self.base):
            config, _, _ = capture.plan(args)
            directory = Path(config['capture']); directory.mkdir(parents=True)
            (directory / 'config.json').write_text(json.dumps(config))
            result_file = directory / 'last-result.json'
            secret = 'private note text must not appear'
            def status(loaded=True):
                output = io.StringIO()
                with patch.object(sys, 'argv', [str(SCRIPT), str(self.project), '--status', '--brief']), \
                     patch.object(sys, 'platform', 'darwin'), patch.object(capture.os, 'getuid', return_value=42, create=True), \
                     patch.object(capture, 'launchctl', return_value=CompletedProcess([], 0 if loaded else 3)), \
                     contextlib.redirect_stdout(output):
                    code = capture.main()
                self.assertNotIn(secret, output.getvalue())
                self.assertLess(len(output.getvalue()), 160)
                return code, json.loads(output.getvalue())
            result_file.write_text(json.dumps({'ok': True, 'readiness': 'ready', 'checked_at': time.time(),
                                               'capture_signature': capture.capture_signature(config),
                                               'secret': secret}))
            self.assertEqual(status(), (0, {'local_capture': 'ready', 'attention_required': False}))
            self.assertEqual(status(loaded=False)[1]['local_capture'], 'unloaded')
            result_file.write_text(json.dumps({'ok': True, 'readiness': 'partial', 'checked_at': time.time(),
                                               'secret': secret}))
            self.assertEqual(status()[1]['local_capture'], 'partial')
            result_file.write_text(json.dumps({'ok': False, 'readiness': 'partial', 'checked_at': time.time(),
                                               'error': secret}))
            self.assertEqual(status()[1]['local_capture'], 'failed')
            result_file.write_text(json.dumps({'ok': True, 'readiness': 'ready', 'checked_at': 'malformed',
                                               'secret': secret}))
            self.assertEqual(status()[1]['local_capture'], 'stale')
            result_file.write_text('{broken json')
            self.assertEqual(status()[1]['local_capture'], 'no_result')

    def test_background_configuration_errors_do_not_enter_launchd_logs(self):
        import contextlib
        import io
        secret = 'private-path-and-note-text'
        path = self.base / secret / 'config.json'
        output = io.StringIO()
        with patch.object(sys, 'argv', [str(SCRIPT), '--run-config', str(path)]), \
             contextlib.redirect_stderr(output):
            self.assertEqual(capture.main(), 1)
        self.assertNotIn(secret, output.getvalue())
        self.assertEqual(json.loads(output.getvalue())['error_code'], 'os_ENOENT')

    def test_brief_status_missing_or_invalid_config_is_path_free(self):
        import contextlib
        import io
        from argparse import Namespace
        args = Namespace(project=str(self.project), state_dir=str(self.state), python=self.config['python'],
                         runtime=str(self.runtime), interval=60, sha256=self.config['sha256'])
        with patch.object(Path, 'home', return_value=self.base):
            config, _, _ = capture.plan(args)
            config_path = Path(config['capture']) / 'config.json'
            def check(expected):
                stdout, stderr = io.StringIO(), io.StringIO()
                with patch.object(sys, 'argv', [str(SCRIPT), str(self.project), '--status', '--brief']), \
                     contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                    code = capture.main()
                self.assertEqual(code, 2)
                self.assertEqual(stderr.getvalue(), '')
                self.assertNotIn(str(self.base), stdout.getvalue())
                self.assertLess(len(stdout.getvalue()), 160)
                self.assertEqual(json.loads(stdout.getvalue()),
                                 {'local_capture': expected, 'attention_required': True})
            check('unconfigured')
            config_path.parent.mkdir(parents=True)
            config_path.write_text('{broken json')
            check('configuration_invalid')
            config_path.write_text('[]')
            check('configuration_invalid')
            config_path.write_text(json.dumps(config))
            stdout, stderr = io.StringIO(), io.StringIO()
            with patch.object(sys, 'argv', [str(SCRIPT), str(self.project), '--status', '--brief']), \
                 patch.object(sys, 'platform', 'darwin'), \
                 patch.object(capture.os, 'getuid', return_value=42, create=True), \
                 patch.object(capture, 'launchctl', side_effect=FileNotFoundError('private path in OS failure')), \
                 contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                self.assertEqual(capture.main(), 2)
            self.assertEqual(stderr.getvalue(), '')
            self.assertEqual(json.loads(stdout.getvalue()),
                             {'local_capture': 'unavailable', 'attention_required': True})
            self.assertNotIn('private path', stdout.getvalue())

    def test_known_provider_roots_are_refused_outside_selected_workspace(self):
        for folder in ('OneDrive - Example', 'Google Drive', 'GoogleDrive-user', 'Dropbox', 'CloudStorage', 'Mobile Documents', 'Nextcloud', 'Box'):
            with self.subTest(folder=folder), self.assertRaises(ValueError):
                capture.private(self.base / folder / 'state', self.project)

    def test_runner_reports_unsupported_platform_without_mutation(self):
        with patch.object(capture, 'fcntl', None), self.assertRaisesRegex(ValueError, 'POSIX'):
            capture.run_once(self.config)
        self.assertEqual(list(self.logs.iterdir()), [])

    def test_module_can_import_without_fcntl(self):
        other = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {'fcntl': None}):
            spec.loader.exec_module(other)
        self.assertIsNone(other.fcntl)

    def test_prepare_does_not_require_os_getuid_or_launchctl(self):
        import contextlib
        import io
        argv = [str(SCRIPT), str(self.project), '--state-dir', str(self.state), '--runtime', str(self.runtime), '--sha256', self.config['sha256']]
        with patch.object(sys, 'argv', argv), patch.object(sys, 'platform', 'win32'), patch.object(Path, 'home', return_value=self.base), patch.object(capture.os, 'getuid', side_effect=AssertionError('must not call'), create=True), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(capture.main(), 0)

    def test_install_validates_binding_without_full_folder_scan(self):
        import contextlib
        import io
        from subprocess import CompletedProcess
        argv = [str(SCRIPT), str(self.project), '--state-dir', str(self.state), '--runtime', str(self.runtime),
                '--sha256', self.config['sha256'], '--install']
        output = io.StringIO()
        def launch_result(*arguments, **kwargs):
            return CompletedProcess([], 1 if arguments[0] == 'print' and len(arguments) == 2 else 0)
        with patch.object(sys, 'argv', argv), patch.object(sys, 'platform', 'darwin'), patch.object(Path, 'home', return_value=self.base), \
             patch.object(capture.os, 'getuid', return_value=42, create=True), \
             patch.object(capture, 'launchctl', side_effect=launch_result), \
             patch.object(capture.subprocess, 'run', side_effect=AssertionError('full scan is not an install preflight')), \
             contextlib.redirect_stdout(output):
            self.assertEqual(capture.main(), 0)
        result = json.loads(output.getvalue())
        self.assertTrue(result['installed'])
        self.assertFalse(result['capture_verified'])

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_partial_readiness_has_attention_and_nonzero_status(self):
        self.runtime.write_text('print(\'{"ok": true, "data": {"readiness": "partial", "counts": {"conflicts": 1}}}\')')
        self.config['sha256'] = hashlib.sha256(self.runtime.read_bytes()).hexdigest()
        self.assertEqual(capture.run_once(self.config), 2)
        result = json.loads((self.logs / 'last-result.json').read_text())
        self.assertTrue(result['ok'])  # runtime command succeeded, readiness still needs attention
        self.assertTrue(result['attention_required'])
        self.assertEqual(result['readiness'], 'partial')

    def test_status_distinguishes_loaded_from_healthy_capture(self):
        import contextlib
        import io
        import time
        from argparse import Namespace
        from subprocess import CompletedProcess
        args = Namespace(project=str(self.project), state_dir=str(self.state), python=self.config['python'], runtime=str(self.runtime), interval=60, sha256=self.config['sha256'])
        with patch.object(Path, 'home', return_value=self.base):
            config, _, _ = capture.plan(args)
            directory = Path(config['capture'])
            directory.mkdir(parents=True)
            (directory / 'config.json').write_text(json.dumps(config))
            cases = [(True, 'ready', time.time(), 0), (True, 'partial', time.time(), 2), (False, 'ready', time.time(), 2), (True, 'ready', 0, 2)]
            for ok, readiness, checked_at, expected in cases:
                (directory / 'last-result.json').write_text(json.dumps(dict(ok=ok, readiness=readiness, checked_at=checked_at,
                                                                            capture_signature=capture.capture_signature(config))))
                with patch.object(sys, 'argv', [str(SCRIPT), str(self.project), '--status']), patch.object(sys, 'platform', 'darwin'), patch.object(capture.os, 'getuid', return_value=42, create=True), patch.object(capture, 'launchctl', return_value=CompletedProcess([], 0)), contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(capture.main(), expected)

    def test_status_rejects_prior_runner_result_after_update(self):
        import contextlib
        import io
        import time
        from argparse import Namespace
        from subprocess import CompletedProcess
        args = Namespace(project=str(self.project), state_dir=str(self.state), python=self.config['python'], runtime=str(self.runtime), interval=60, sha256=self.config['sha256'])
        with patch.object(Path, 'home', return_value=self.base):
            config, _, _ = capture.plan(args)
            directory = Path(config['capture'])
            directory.mkdir(parents=True)
            (directory / 'config.json').write_text(json.dumps(config))
            (directory / 'last-result.json').write_text(json.dumps(dict(ok=True, readiness='ready', checked_at=time.time(),
                                                                        capture_signature='old-runner')))
            output = io.StringIO()
            with patch.object(sys, 'argv', [str(SCRIPT), str(self.project), '--status']), patch.object(sys, 'platform', 'darwin'), patch.object(capture.os, 'getuid', return_value=42, create=True), patch.object(capture, 'launchctl', return_value=CompletedProcess([], 0)), contextlib.redirect_stdout(output):
                self.assertEqual(capture.main(), 2)
            self.assertFalse(json.loads(output.getvalue())['healthy'])

    def successful_runtime(self):
        from subprocess import CompletedProcess
        return CompletedProcess([], 0, b'{"ok":true,"data":{"readiness":"ready"}}', b'')

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_idle_scan_skips_runtime_but_validates_runtime_checksum(self):
        with patch.object(capture.subprocess, 'run', return_value=self.successful_runtime()) as run:
            self.assertEqual(capture.run_once(self.config), 0)
            self.assertEqual(capture.run_once(self.config), 0)
            self.assertEqual(run.call_count, 1)
            result = json.loads((self.logs / 'last-result.json').read_text())
            self.assertTrue(result['unchanged'])
            self.assertIn('synced_at', result)
            self.runtime.write_text('raise RuntimeError("must not run")')
            self.assertNotEqual(capture.run_once(self.config), 0)
            self.assertEqual(run.call_count, 1)

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_provider_history_arrival_triggers_capture(self):
        history = self.project / '.shared-memory/events'
        history.mkdir(parents=True)
        with patch.object(capture.subprocess, 'run', return_value=self.successful_runtime()) as run:
            self.assertEqual(capture.run_once(self.config), 0)
            (history / 'provider-event.json').write_text('fixture')
            self.assertEqual(capture.run_once(self.config), 0)
            self.assertEqual(run.call_count, 2)

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_same_size_edit_even_with_restored_mtime_triggers_capture(self):
        import os
        note = self.project / 'Note.md'
        note.write_text('before')
        before = note.stat()
        with patch.object(capture.subprocess, 'run', return_value=self.successful_runtime()) as run:
            self.assertEqual(capture.run_once(self.config), 0)
            note.write_text('after!')
            os.utime(note, ns=(before.st_atime_ns, before.st_mtime_ns))
            self.assertEqual(capture.run_once(self.config), 0)
            self.assertEqual(run.call_count, 2)

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_concurrent_edit_during_sync_is_not_hidden_by_post_sync_fingerprint(self):
        note = self.project / 'Note.md'
        note.write_text('before')
        def sync_and_edit(*args, **kwargs):
            note.write_text('after')
            return self.successful_runtime()
        with patch.object(capture.subprocess, 'run', side_effect=sync_and_edit) as run:
            self.assertEqual(capture.run_once(self.config), 0)
        with patch.object(capture.subprocess, 'run', return_value=self.successful_runtime()) as run:
            self.assertEqual(capture.run_once(self.config), 0)
            self.assertEqual(run.call_count, 1)
            self.assertEqual(capture.run_once(self.config), 0)
            self.assertEqual(run.call_count, 1)

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_failure_and_partial_and_timeout_do_not_cache_success(self):
        from subprocess import CompletedProcess, TimeoutExpired
        failures = [CompletedProcess([], 1, b'{"ok":false}', b''), CompletedProcess([], 0, b'{"ok":true,"data":{"readiness":"partial"}}', b''), TimeoutExpired([], 300)]
        for failure in failures:
            with self.subTest(failure=failure):
                with patch.object(capture.subprocess, 'run', side_effect=[failure, self.successful_runtime()]) as run:
                    with patch.object(capture, 'cached_result', return_value=None):
                        self.assertNotEqual(capture.run_once(self.config), 0)
                    self.assertEqual(capture.run_once(self.config), 0)
                    self.assertEqual(run.call_count, 2)

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_fingerprint_does_not_follow_directory_links(self):
        outside = self.base / 'Outside'
        outside.mkdir()
        target = outside / 'not-part-of-project.md'
        target.write_text('before')
        (self.project / 'linked-directory').symlink_to(outside, target_is_directory=True)
        before = capture.fingerprint(str(self.project))
        self.assertIsNotNone(before)
        target.write_text('changed external content')
        self.assertEqual(before, capture.fingerprint(str(self.project)))

    def test_bounded_fingerprint_disables_idle_reuse_when_provider_stalls(self):
        import threading
        gate = threading.Event()
        def blocked(project, stop=None):
            gate.wait()
            return {'version': 1, 'sha256': 'stale', 'entries': 1}
        with patch.object(capture, 'fingerprint', side_effect=blocked):
            self.assertIsNone(capture.bounded_fingerprint(str(self.project), timeout=0.01))
        gate.set()

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_incomplete_scan_or_config_change_cannot_skip(self):
        with patch.object(capture.subprocess, 'run', return_value=self.successful_runtime()) as run:
            self.assertEqual(capture.run_once(self.config), 0)
            self.config['interval'] = 30
            self.assertEqual(capture.run_once(self.config), 0)
            with patch.object(capture, 'fingerprint', return_value=None):
                self.assertEqual(capture.run_once(self.config), 0)
                self.assertEqual(capture.run_once(self.config), 0)
            self.assertEqual(run.call_count, 4)

    @unittest.skipUnless(capture.fcntl is not None, 'POSIX capture runner')
    def test_idle_cache_forces_full_capture_after_ten_minutes_or_clock_reset(self):
        import time
        with patch.object(capture.subprocess, 'run', return_value=self.successful_runtime()) as run:
            self.assertEqual(capture.run_once(self.config), 0)
            result_path = self.logs / 'last-result.json'
            for key, stamp in (('synced_at', time.time() - 601), ('full_sync_monotonic', time.monotonic() + 10)):
                result = json.loads(result_path.read_text())
                result[key] = stamp
                result_path.write_text(json.dumps(result))
                self.assertEqual(capture.run_once(self.config), 0)
            self.assertEqual(run.call_count, 3)
            result = json.loads(result_path.read_text())
            self.assertEqual(result['mode'], 'sync')
            self.assertGreaterEqual(result['duration_seconds'], 0)
            self.assertEqual(capture.run_once(self.config), 0)
            result = json.loads(result_path.read_text())
            self.assertEqual(result['mode'], 'unchanged')
            self.assertGreaterEqual(result['duration_seconds'], 0)
            self.assertEqual(run.call_count, 3)
