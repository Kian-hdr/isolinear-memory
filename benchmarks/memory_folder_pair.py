#!/usr/bin/env python3
"""Matched synthetic runtime workloads with wall, CPU, memory and block I/O."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import statistics
import subprocess
import sys
import tempfile
import time


def run(package, arguments, env):
    command = [sys.executable, str(package), *map(str, arguments)]
    if sys.platform == 'darwin':
        command = ['/usr/bin/time', '-l', *command]
    started = time.perf_counter()
    response = subprocess.run(command, capture_output=True, text=True, env=env, timeout=60)
    elapsed = (time.perf_counter() - started) * 1000
    if response.returncode:
        raise RuntimeError(response.stdout + response.stderr)
    data = json.loads(response.stdout)['data']
    measured = {'wall_ms': elapsed}
    if sys.platform == 'darwin':
        cpu = re.search(r'([\d.]+) user\s+([\d.]+) sys', response.stderr)
        measured['cpu_ms'] = (float(cpu[1]) + float(cpu[2])) * 1000
        for field, label in [('peak_rss_bytes', 'maximum resident set size'), ('block_inputs', 'block input operations'), ('block_outputs', 'block output operations')]:
            match = re.search(r'^\s*(\d+)\s+' + label, response.stderr, re.M)
            measured[field] = int(match[1]) if match else None
    return data, measured


def fixture(root, notes):
    (root / 'Wiki').mkdir(parents=True)
    for index in range(notes):
        (root / 'Wiki' / f'Note-{index:03}.md').write_text(
            f'# Synthetic note {index}\n' + 'Fictional observations for consistent measurement.\n' * 20 +
            ('Unique cobalt needle 42.\n' if index == notes // 2 else ''), encoding='utf-8')


def trial(package, notes):
    with tempfile.TemporaryDirectory(prefix='memory-folder-pair-') as directory:
        base = Path(directory).resolve()
        root, state, home = base / 'memory', base / 'state', base / 'home'
        home.mkdir(); fixture(root, notes)
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home), XDG_STATE_HOME=str(home / 'state'))
        rows = {}
        def measured(name, command, *arguments):
            data, rows[name] = run(package, [command, root, *arguments, '--state-dir', state], env)
            return data
        _, rows['startup'] = run(package, ['version'], env)
        setup = measured('cold_setup', 'setup', '--actor', 'fixture', '--person', 'Synthetic', '--agent', 'Benchmark')
        assert setup['status']['event_count'] == 1
        measured('warm_setup', 'setup')
        checked = measured('warm_sync', 'sync')
        assert checked['event_count'] == 1
        (state / 'scan-index.json').unlink(missing_ok=True)
        assert measured('full_sync', 'sync')['event_count'] == 1
        note = root / 'Wiki' / f'Note-{notes // 2:03}.md'
        note.write_text(note.read_text().replace('needle 42', 'needle 43'))
        synced = measured('incremental_capture', 'sync')
        assert synced['event_count'] == 2
        for name, flags in [('cold_exact_index', ['--refresh']), ('warm_exact', []), ('full_hybrid_refresh', ['--strategy', 'hybrid', '--refresh']), ('warm_hybrid', ['--strategy', 'hybrid'])]:
            result = measured(name, 'recall', 'cobalt needle', *flags, '--max-bytes', '8192')
            assert any('needle 43' in hit.get('excerpt', '') for hit in result['hits'])
            assert all('needle 42' not in hit.get('excerpt', '') for hit in result['hits'])
        return rows


def global_trial(package, notes):
    """Absolute measurement for the new three-folder global search."""
    with tempfile.TemporaryDirectory(prefix='global-memory-pair-') as directory:
        base = Path(directory).resolve()
        home = base / 'home'
        home.mkdir()
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home), XDG_STATE_HOME=str(home / 'state'))
        bindings = []
        for index in range(3):
            root, state = base / f'memory-{index}', base / f'state-{index}'
            fixture(root, notes)
            setup, _ = run(package, ['setup', root, '--state-dir', state, '--memory-scope', 'global' if index == 0 else 'project',
                                     '--actor', f'fixture-{index}', '--person', 'Synthetic', '--agent', 'Benchmark'], env)
            bindings.append((root, state, setup['project_id']))
        root, state, _ = bindings[0]
        for selected, private, _ in bindings[1:]:
            run(package, ['connect-memory', root, '--state-dir', state, '--folder', selected, '--folder-state', private], env)
        rows = {}
        for name, flags in [('global_cold_exact', ['--refresh']), ('global_warm_exact', []), ('global_hybrid', ['--strategy', 'hybrid'])]:
            result, rows[name] = run(package, ['recall', root, 'cobalt needle', '--state-dir', state, '--max-bytes', '8192', *flags], env)
            assert {hit['source_id'] for hit in result['hits']} == {identifier for _, _, identifier in bindings}
            assert all('needle 42' in hit.get('excerpt', '') for hit in result['hits'])
        return rows


def summary(rows):
    result = {}
    for workload in rows[0]:
        result[workload] = {}
        for metric in rows[0][workload]:
            values = sorted(row[workload][metric] for row in rows if row[workload][metric] is not None)
            if values:
                result[workload][metric] = {'p50': statistics.median(values), 'p95': values[min(len(values) - 1, int(.95 * len(values)))]}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--candidate', type=Path, required=True)
    parser.add_argument('--trials', type=int, default=7)
    parser.add_argument('--notes', type=int, default=100)
    args = parser.parse_args()
    packages = {'baseline': args.baseline.resolve(), 'candidate': args.candidate.resolve()}
    rows = {name: [] for name in packages}
    for index in range(args.trials):
        order = list(packages) if index % 2 == 0 else list(reversed(packages))
        for name in order:
            rows[name].append(trial(packages[name], args.notes))
    global_rows = [global_trial(packages['candidate'], args.notes) for _ in range(args.trials)]
    print(json.dumps({'platform': sys.platform, 'python': sys.version.split()[0], 'trials': args.trials,
                      'notes': args.notes, 'package_sha256': {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in packages.items()},
                      'results': {name: summary(samples) for name, samples in rows.items()},
                      'global_candidate_absolute': summary(global_rows)}, indent=2))


if __name__ == '__main__':
    main()
