"""Bind actual actor receipts; this program supplies no visual observation."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

A = Path(__file__).resolve().parents[1]
R = A / 'records/C5_root/attempt28_visual_aggregate'
B = A / 'records/C5_A_build'
W = A / 'records/C5_workers'
P = W / 'attempt28_promotion_helper_native_c_02'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())
now = lambda: datetime.now(timezone.utc).isoformat()

def pinned(p, h):
    assert sha(p) == h, p
    return load(p)

def write_new(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('x') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write('\n')

freeze_path = B / 'SOURCE_FREEZE_attempt28.json'
freeze = pinned(freeze_path, '2446d2ca690c70d881afffbeb08896b07fc4a1ddd8391985a3c6a0ba31c9b09e')
assert freeze['source_count'] == len(freeze['source_hashes']) == 36
for rel, h in freeze['source_hashes'].items(): assert sha(A / rel) == h, rel
audit_path = B / 'REVIEW_attempt28_review1/AUDIT.json'
audit = pinned(audit_path, '3eb5505d56eba1d6771a937876ea663a62c829c4697332388f6b4a528bc22643')
assert audit['automated_geometry_navigation_pass'] and not audit['blocking_findings']

cp = W / 'attempt28_visual_native_c_01/VISUAL_REVIEW_RECEIPT.json'
c = pinned(cp, '849c550beb5198585d4910d56c0ebc54961698f510ee07fc47740be79520dd8d')
cm = pinned(cp.parent / 'MANIFEST.json', '158afa6dc1ddb858162a887fd480b4b37564494c2bfba09b4d67c849561bdc55')
for item in cm['files']: assert sha(item['path']) == item['sha256']
assert c['actual_visual_acceptance'] and not c['blocking_findings']
crows = c['page_records']
assert [x['physical_page'] for x in crows] == list(range(1, 103))
for x in crows:
    assert x['actually_viewed'] and x['verdict'] == 'PASS' and x['new_mathematical_credit'] == 0
    x['actual_actor'] = '/root/native_c_finalize'
    x['source_receipt_sha256'] = sha(cp)

ap = W / 'attempt28_visual_native_ab_01/REVIEW_RECEIPT.json'
ab = pinned(ap, '46056839b44825d60aea4f68a35271e85f871255a10d2841754de5460ae0ba5a')
assert not ab['defects'] and ab['complete_individual_pages_actually_viewed'] == 101
for key in ['page_journal', 'final_validation', 'baseline']:
    assert sha(ab[key]) == ab[key + '_sha256']
arows = [json.loads(x) for x in Path(ab['page_journal']).read_text().splitlines()]
assert [x['physical_page'] for x in arows] == list(range(103, 204))
for x in arows:
    assert x['complete_individual_image_actually_opened'] and x['verdict'] == 'PASS'
    assert x['mathematical_reading_or_proof_credit'] == 0
    x.update(actually_viewed=True, image_sha256=x['png_sha256'], actual_actor=x['actor'], source_receipt_sha256=sha(ap))

op = W / 'attempt28_visual_operator_01/FINAL_REVIEW.json'
o = pinned(op, 'bb3aab1dcccc11673a9aa0c7a33a228628bed95ff0edecdc08578aee40309b18')
assert o['actually_viewed'] and o['assigned_range_complete'] and not o['defects_observed']
assert sha(o['view_log']) == o['view_log_sha256']
orows = []
for item in o['batch_journals']:
    batch = pinned(item['path'], item['sha256'])
    assert batch['mathematical_credit'] == 0 and batch['edition'] == o['edition']
    for x in batch['views']:
        assert x['actually_viewed'] and x['whole_image'] and x['verdict'] == 'PASS'
        x.update(image_sha256=x['sha256'], actual_actor='/root/checkpoint22_operator', source_receipt_sha256=sha(op), mathematical_credit=0)
        orows.append(x)
orows.sort(key=lambda x: x['physical_page'])
assert [x['physical_page'] for x in orows] == list(range(1, 103))
with Path(o['view_log']).open() as f: tab = list(csv.DictReader(f, delimiter='\t'))
assert len(tab) == 102
for x, y in zip(orows, tab):
    assert x['physical_page'] == int(y['physical_page'])
    assert x['image_sha256'] == y['image_sha256'] and x['view_completed_at_utc'] == y['view_completed_at_utc']

rp = A / 'records/C5_root/attempt28_visual_root/FINAL_REVIEW.json'
root = pinned(rp, '3c7114a43f53e59c98584c1dd2698767dd9bdd0114bd7deaa07f50a44ab296ea')
assert root['exact_coverage'] and not root['findings'] and root['actual_view_count'] == 101
assert sha(rp.parent / 'VIEW_LOG.json') == root['view_log_sha256']
rrows = root['page_records']
assert [x['physical_page'] for x in rrows] == list(range(103, 204))
for x in rrows:
    assert x['actually_viewed'] and x['mathematical_credit'] == 0
    x.update(actual_actor='/root', source_receipt_sha256=sha(rp))

result = {}
for edition, rows, receipts in [('TOME', crows + arows, [cp, ap]), ('TOME_WITH_HIS_TEXT', orows + rrows, [op, rp])]:
    mp = B / 'REVIEW_attempt28_review1' / edition / 'RENDER_MANIFEST.json'
    m = load(mp)
    assert sha(m['pdf']) == m['pdf_sha256'] == audit['editions'][edition]['pdf_sha256']
    assert len(m['images']) == len(rows) == 203
    assert [x['physical_page'] for x in rows] == list(range(1, 204))
    for x, y in zip(rows, m['images']):
        assert x['physical_page'] == y['physical_page'] and str(x['printed_label']) == str(y['printed_label'])
        assert x['image_sha256'] == y['sha256'] == sha(y['image'])
        assert x['actually_viewed']
    for p in receipts:
        d = load(p); pins = d.get('bindings', d)
        assert pins['pdf_sha256'] == m['pdf_sha256'] and pins['render_manifest_sha256'] == sha(mp)
        assert pins['audit_sha256'] == sha(audit_path)
        if 'source_freeze_sha256' in pins: assert pins['source_freeze_sha256'] == sha(freeze_path)
    record = dict(aggregated_at_utc=now(), edition=edition, attempt=28,
        actual_visual_acceptance=True, actual_images_opened_and_viewed=203,
        blocking_findings=[], mathematical_credit=0, pdf_sha256=m['pdf_sha256'],
        render_manifest_sha256=sha(mp), audit_sha256=sha(audit_path), source_freeze_sha256=sha(freeze_path),
        actor_receipts=[dict(path=str(p.relative_to(A)), sha256=sha(p)) for p in receipts],
        page_records=rows, prior_view_transfer_count=0,
        scope='Aggregation of the identified actual actors and their complete individual image views. Root personally viewed only reader103–203. No proof, primary reading, or chapter-admission credit.')
    dest = R / (edition + '_ACTUAL_PAGE_VIEWS.json'); write_new(dest, record)
    result[edition] = dict(path=str(dest.relative_to(A)), sha256=sha(dest), actual_pages=203)

requirements = load(P / 'INPUT_PINS_REQUIREMENTS.json')
rels = requirements['required_A_relative_paths'] + ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'PROVENANCE.tsv', 'LITERATURE.tsv', 'HUMAN_ACCESS_TIERS.tsv', 'LIBRARY_LINKS.tsv', 'REPORT.md', 'NEW_FINDINGS.md', 'TOME_PLAN.md', 'TOME.pdf', 'TOME.log', 'TOME_WITH_HIS_TEXT.pdf', 'TOME_WITH_HIS_TEXT.log']
write_new(P / 'INPUT_PINS.json', {rel: sha(A / rel) for rel in rels})
write_new(R / 'ROOT_AGGREGATION.json', dict(at_utc=now(), aggregates=result,
    input_pins_sha256=sha(P / 'INPUT_PINS.json'), source_freeze_count=36,
    historical_requirements_note='The proposal requirement text mentioning freeze27 is superseded by the explicit verified freeze28 pin and 36 actual current sources; no prior freeze or view is used.',
    code_sha256=sha(__file__), mathematical_credit=0, canonical_mutations=0))
print(json.dumps(result, indent=2))
