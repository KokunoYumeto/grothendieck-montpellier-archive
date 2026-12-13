"""Apply exact authorized source exclusions without mathematical adjudication."""
import json


def apply_source_exclusions(root, inventory, printed, adjudications):
    policy = root / 'records/C2_INTEGRATION/PERMANENT_SOURCE_EXCLUSIONS.json'
    if not policy.exists():
        return
    data = json.loads(policy.read_text())
    bindings = {x['row_id']: x for x in data['bindings']}
    assert len(bindings) == data['selection_count'] == 21
    assert not (set(bindings) & set(printed))
    assert not (set(bindings) & {x['row_id'] for x in adjudications})
    found = set()
    for row in inventory:
        if row['row_id'] not in bindings:
            continue
        b = bindings[row['row_id']]
        assert '/papers/17_mellin_quotients/' in b['statement_at']
        assert row['kind'] == b['kind']
        # INVENTORY source is the carrier kind, whereas the index source names
        # the originating corpus.  Keep both meanings distinct.
        assert row['source'] == 'index'
        assert row['source_id'] == b['row_id']
        assert row['printed_label'] in ('', 'not printed')
        assert row['status'] in ('', 'not printed — permanent source exclusion')
        row['status'] = 'not printed — permanent source exclusion'
        row['printed_label'] = 'not printed'
        row['reason'] = b['reason']
        found.add(row['row_id'])
    assert found == set(bindings)
