"""Owner-local registry of explicitly connected memory folders."""
from __future__ import annotations

import json
from pathlib import Path
import time

from .errors import ProductError
from .folder import Folder, atomic, canonical, digest, parse, read_bytes
from .metadata_paths import present

REGISTRY = 'global-memory.json'
MAX_CONNECTED = 32


def registry(root, state):
    from .state_relocation import resolve
    state = resolve(root, state)
    path = state / REGISTRY
    if not present(path):
        return None
    folder = Folder(root, state)
    saved = parse(read_bytes(path, 65536))
    if (not isinstance(saved, dict) or set(saved) != {'format', 'project_id', 'binding_sha256', 'connected'}
            or saved['format'] != 1 or saved['project_id'] != folder.project_id
            or saved['binding_sha256'] != digest(folder.config)
            or not isinstance(saved['connected'], dict) or len(saved['connected']) > MAX_CONNECTED):
        raise ProductError(4, 'global_binding', 'Invalid global memory folder registry; preserve its original binding.')
    for identifier, item in saved['connected'].items():
        if (not isinstance(item, dict) or set(item) != {'root', 'state', 'binding_sha256'}
                or not all(isinstance(item[key], str) and Path(item[key]).is_absolute() for key in ('root', 'state'))
                or not isinstance(item['binding_sha256'], str)
                or identifier == folder.project_id):
            raise ProductError(4, 'global_binding', 'Invalid connected memory folder registry entry.')
    return saved


def configure(folder):
    folder._writable()
    with folder._lock():
        saved = registry(folder.root, folder.state)
        if saved is None:
            atomic(folder.state / REGISTRY, canonical({'format': 1, 'project_id': folder.project_id, 'binding_sha256': digest(folder.config), 'connected': {}}), immutable=True)


def manage(folder, operation, *, project=None, state=None, identifier=None):
    folder._writable()
    with folder._lock():
        saved = registry(folder.root, folder.state)
        if saved is None:
            raise ProductError(4, 'global_required', 'Configure this binding as a global memory folder before connecting projects.')
        entries = saved['connected']
        if operation == 'connect':
            selected = Folder(project, state)
            identifier = selected.project_id
            item = {'root': str(selected.root), 'state': str(selected.state), 'binding_sha256': digest(selected.config)}
            if identifier == folder.project_id or present(selected.state / REGISTRY):
                raise ProductError(4, 'global_cycle', 'Connect an independent project memory folder, not a global memory folder.')
            if identifier in entries and entries[identifier] != item:
                raise ProductError(4, 'global_identity_conflict', 'This project identity already has a different connected binding; disconnect it explicitly first.')
            if identifier not in entries and len(entries) >= MAX_CONNECTED:
                raise ProductError(4, 'global_limit', 'At most 32 explicitly connected project memory folders are supported.')
            entries[identifier] = item
        elif operation == 'disconnect':
            entries.pop(identifier, None)
        else:
            raise ValueError('Unknown registry operation.')
        atomic(folder.state / REGISTRY, canonical(saved))
        return {'project_id': folder.project_id, 'connected': sorted(entries)}


def source(root, state, identifier):
    if identifier is None:
        return root, state
    saved = registry(root, state)
    if saved is None:
        raise ProductError(4, 'global_source', 'This binding has no connected memory folders.')
    if identifier == saved['project_id']:
        return root, state
    item = saved['connected'].get(identifier)
    if item is None:
        raise ProductError(4, 'global_source', 'That memory folder is no longer connected.')
    selected = Folder(item['root'], item['state'])
    if (selected.project_id != identifier or item['binding_sha256'] != digest(selected.config)
            or present(selected.state / REGISTRY)):
        raise ProductError(4, 'global_source', 'Connected project identity or scope changed; reconnect the authorized binding.')
    return selected.root, selected.state


def read_source(root, state, identifier, operation):
    selected = source(root, state, identifier)
    result = operation(selected[0])
    if source(root, state, identifier) != selected:
        raise ProductError(4, 'global_source', 'Memory folder binding changed during source read.')
    return result


def search(root, state, query, *, max_hits=5, max_bytes=2048, deadline=5.0, **options):
    """Search each current binding, returning only source-checked excerpts."""
    from . import recall
    from .state_relocation import resolve
    state = resolve(root, state)
    saved = registry(root, state)
    if saved is None:
        return recall.recall(root, state, query, max_hits=max_hits, max_bytes=max_bytes, deadline=deadline, **options)
    if not 1 <= max_hits <= 5 or not 512 <= max_bytes <= 65536:
        raise ProductError(3, 'global_bounds', 'Use 1–5 hits and a 512–65536 byte output budget.')
    if not query or len(query) > 1024 or not recall.TOKEN.findall(query):
        raise ProductError(3, 'recall_query', 'Provide bounded search words.')
    expires = time.monotonic() + deadline
    groups, unavailable, unsearched = [], [], []
    truncated = False
    for identifier in (saved['project_id'], *sorted(saved['connected'])):
        remaining = expires - time.monotonic()
        if remaining < .1:
            unavailable.append(identifier)
            continue
        try:
            selected, private = source(root, state, identifier)
            response = recall.recall(selected, private, query, max_hits=max_hits,
                                     max_bytes=65536, deadline=min(remaining, 5.0), **options)
            # Revalidate current enrollment and identity before admitting results.
            if source(root, state, identifier) != (selected, private):
                raise ProductError(4, 'global_source', 'Memory folder binding changed during search.')
        except ProductError as error:
            if error.code in {'recall_bounds', 'recall_query', 'recall_strategy', 'recall_date', 'recall_budget'}:
                raise
            unavailable.append(identifier)
            continue
        except OSError:
            unavailable.append(identifier)
            continue
        if response['unavailable']:
            unavailable.append(identifier)
        if response['unsearched']:
            unsearched.append(identifier)
        if response['unavailable'] or response['unsearched']:
            truncated = True
        hits = [dict(hit, source_id=identifier, source_name=selected.name) for hit in response['hits']]
        groups.append(hits)
        truncated = truncated or response['truncated']
    if registry(root, state) != saved:
        raise ProductError(4, 'global_changed', 'Connected memory folders changed during search; retry against the current registry.')
    hits = [group[index] for index in range(max_hits) for group in groups if index < len(group)]
    result = {'hits': hits[:max_hits], 'method': 'global', 'unavailable': len(unavailable),
              'unavailable_sources': unavailable, 'unsearched': unsearched, 'truncated': truncated or len(hits) > max_hits}
    while result['hits'] and len(json.dumps(result, ensure_ascii=True).encode()) > max_bytes - 300:
        result['hits'].pop()
        result['truncated'] = True
    if len(json.dumps(result, ensure_ascii=True).encode()) > max_bytes - 300:
        raise ProductError(3, 'global_budget', 'Global coverage metadata exceeds the requested byte budget.')
    return result
