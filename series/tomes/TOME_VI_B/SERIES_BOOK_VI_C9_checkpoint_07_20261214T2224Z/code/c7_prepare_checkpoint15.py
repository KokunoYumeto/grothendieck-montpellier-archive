#!/usr/bin/env python3
"""Record the exact checkpoint15 source boundary and new-proof ranges.

This writes no mathematical source and does not assert a completed build.
Run after the final pre-stream source edit, before any stream or build.
"""
import hashlib
import json
import re
from datetime import datetime, timezone

from c7_build_edition import source_hashes
from c7_record_result import B, current_original_decisions, read


def main():
    old = json.loads((B / 'records/checkpoint14_source_boundary.json').read_text())
    hashes = source_hashes()
    _, inventory = read('INVENTORY.tsv')
    _, statements = read('STATEMENT_STATUS.tsv')
    _, links = read('LIBRARY_LINKS.tsv')
    originals = [r for r in inventory if r['source'] == 'index']
    pending = sum(not r['status'] for r in originals)
    opened = sum(r['status'].lower().startswith('open') for r in originals)
    boundary = {
        'checkpoint': 15,
        'source_boundary_utc': datetime.now(timezone.utc).isoformat(),
        'original_decisions': len(current_original_decisions()),
        'new_numbered_statements': len(statements) - 2052,
        'library_locator_count': len(links),
        'original_inventory': {
            'total': len(originals), 'determinate': len(originals)-pending-opened,
            'open_or_partial': opened, 'pending': pending},
        'all_inventory': {
            'total': len(inventory),
            'pending': sum(not r['status'] for r in inventory),
            'open_or_partial': sum(r['status'].lower().startswith('open') for r in inventory)},
        'source_manifest_sha256': hashlib.sha256(
            json.dumps(hashes, sort_keys=True).encode()).hexdigest(),
        'source_hashes': hashes,
        'new_or_changed_included_sources_since_checkpoint14': [
            name for name, value in hashes.items()
            if old['source_hashes'].get(name) != value],
    }
    assert hashes['series.sty'] == '32664a88b59f8bbed2f388375e92d3e15a4b09396887b1142ffc160d5998e726'
    inputs = re.findall(r'\\input\{(chapters/[^}]+)\}', (B / 'TOME.tex').read_text())
    changed = {name.removesuffix('.tex') for name in
               boundary['new_or_changed_included_sources_since_checkpoint14']
               if name.startswith('chapters/')}
    groups = []
    for index, name in enumerate(inputs):
        if name not in changed:
            continue
        if groups and groups[-1][-1] + 1 == index:
            groups[-1].append(index)
        else:
            groups.append([index])

    def label(name):
        text = (B / (name + '.tex')).read_text()
        hit = re.search(r'\\label\{((?:sec|chap):[^}]+)\}', text)
        assert hit, name
        return hit[1]

    ranges = []
    for indices in groups:
        end = indices[-1] + 1
        assert end < len(inputs)
        ranges.append([
            '; '.join(inputs[i] for i in indices),
            label(inputs[indices[0]]), label(inputs[end])])
    assert changed == {inputs[i] for group in groups for i in group}
    (B / 'records/checkpoint15_source_boundary.json').write_text(
        json.dumps(boundary, indent=2) + '\n')
    (B / 'records/checkpoint15_proof_ranges.json').write_text(
        json.dumps(ranges, indent=2) + '\n')
    print(json.dumps({k:v for k,v in boundary.items() if k != 'source_hashes'}, indent=2))
    print(json.dumps({'proof_ranges': ranges}, indent=2))


if __name__ == '__main__':
    main()
