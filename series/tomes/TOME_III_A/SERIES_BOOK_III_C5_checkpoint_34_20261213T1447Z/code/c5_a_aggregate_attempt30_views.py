"""Bind four actual build30 image reviews; no programmatic visual credit."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

A = Path(__file__).resolve().parents[1]
B = A / 'records/C5_A_build'
R = A / 'records/C5_root/attempt30_visual_aggregate'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())
def stamp(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00'))
def pinned(rel, digest):
    p = A / rel
    assert sha(p) == digest, rel
    return p
def save(p, value):
    with p.open('x') as f:
        json.dump(value, f, indent=2, ensure_ascii=False); f.write('\n')

def main():
    assert not R.exists()
    freeze = pinned('records/C5_A_build/SOURCE_FREEZE_attempt30.json', 'd5acf8b8c869bd3e11a250269782fd2534ed6c9a16f508453650da13618dd1b4')
    audit = pinned('records/C5_A_build/REVIEW_attempt30_review1/AUDIT.json', 'd387d678d95da2caab9a263eeb15e261e5109cd251fcedeea7542f443835ca2c')
    assert load(audit)['automated_geometry_navigation_pass'] and not load(audit)['blocking_findings']
    for rel, digest in load(freeze)['source_hashes'].items(): assert sha(A / rel) == digest, rel
    specs = [
        ('TOME', 1, 110, '/root/native_c_finalize', 'records/C5_workers/attempt30_visual_native_c_01/VISUAL_REVIEW_RECEIPT.json', '91de2d4cac489d28ff27a2c355955dbcc24f910f095a5afde4d82f46f52a432d', 'records/C5_workers/attempt30_visual_native_c_01/PAGE_REVIEWS.jsonl', '25366787b8827ed65c595ec31167329efadb5e70e8d01729029039b2810b70fb'),
        ('TOME', 111, 219, '/root/native_ab_independent', 'records/C5_workers/attempt30_visual_native_ab_01/FINAL_REVIEW.json', '09e9ee7f38e52bcfdf4cac6a9663bcf3f4766bcff9bcb16e49d47f2d32338855', 'records/C5_workers/attempt30_visual_native_ab_01/PAGE_VIEW_JOURNAL.jsonl', '0f1773155749663c78476e9505f4b8fd2b39ce5ba225701b60f572be4ee4713c'),
        ('TOME_WITH_HIS_TEXT', 1, 110, '/root/checkpoint22_operator', 'records/C5_workers/attempt30_visual_operator_01/FINAL_REVIEW.json', '5005cdfe14be221afb871a16bc318b67a449c89a30a0a07996866a48b48c3bff', 'records/C5_workers/attempt30_visual_operator_01/VIEW_LOG.tsv', '0fa16d6b5517a85edd3072f9175ef8c6be71fc8d7d7197d42666a3cc126e394d'),
        ('TOME_WITH_HIS_TEXT', 111, 219, '/root', 'records/C5_root/attempt30_visual_root/FINAL_REVIEW.json', '62e3ea81264303d0fe88f8ecb23ac8fdb509497003836ef6fd76404b02fc6567', 'records/C5_root/attempt30_visual_root/VIEW_LOG.json', '9bfa3969609e84547d68012a313c696502eb62393fc4faf10b9c32339b119cda'),
    ]
    editions = {}
    now = datetime.now(timezone.utc)
    for edition in ['TOME', 'TOME_WITH_HIS_TEXT']:
        mp = B / 'REVIEW_attempt30_review1' / edition / 'RENDER_MANIFEST.json'
        m = load(mp); images = {x['physical_page']: x for x in m['images']}
        pdf = B / f'{edition}_attempt30_final.pdf'
        assert sha(pdf) == m['pdf_sha256'] == load(audit)['editions'][edition]['pdf_sha256']
        assert len(images) == 219
        records, receipts = [], []
        for ed, start, end, actor, rel, digest, journal_rel, journal_digest in specs:
            if ed != edition: continue
            receipt = load(pinned(rel, digest)); jp = pinned(journal_rel, journal_digest)
            assert receipt['attempt'] == 30 and receipt['edition'] == edition
            bind = receipt.get('bindings', receipt)
            assert bind['pdf_sha256'] == sha(pdf) and bind['render_manifest_sha256'] == sha(mp)
            assert bind['audit_sha256'] == sha(audit)
            if 'source_freeze_sha256' in bind: assert bind['source_freeze_sha256'] == sha(freeze)
            if actor == '/root':
                rows = receipt['page_records']; assert rows == load(jp)['views']
                assert receipt['exact_coverage'] and receipt['actual_view_count'] == 109 and not receipt['findings']
                assert receipt['prior_view_transfer_count'] == 0 and receipt['mathematical_credit'] == 0
            elif actor.endswith('checkpoint22_operator'):
                rows = list(csv.DictReader(jp.open(newline=''), delimiter='\t'))
                assert receipt['actually_viewed'] and receipt['assigned_range_complete'] and not receipt['defects_observed']
                assert receipt['prior_view_transfer_count'] == 0 and receipt['mathematical_credit'] == 0
                for batch in receipt['batch_journals']: assert sha(batch['path']) == batch['sha256']
            else:
                rows = [json.loads(x) for x in jp.read_text().splitlines()]
                assert receipt['verdict'] == 'PASS'
                if actor.endswith('native_c_finalize'):
                    assert rows == receipt['page_records'] and receipt['actual_visual_acceptance']
                    assert not receipt['transferred_from_prior_build'] and not receipt['blocking_findings']
                else:
                    assert not receipt['prior_build_view_credit_transferred'] and receipt['all_images_complete_individual']
            assert sorted(int(x['physical_page']) for x in rows) == list(range(start, end + 1))
            receipts.append(dict(path=rel, sha256=digest, actual_actor=actor, physical_range=[start, end], journal_path=journal_rel, journal_sha256=journal_digest))
            for x in rows:
                page = int(x['physical_page']); im = images[page]
                assert x.get('actual_actor', actor) == actor
                assert x.get('actually_viewed', True) is True and x['verdict'].startswith('PASS')
                assert not x.get('display_truncated', False) and not x.get('thumbnail_grid', False)
                digest_image = x.get('image_sha256', x.get('sha256'))
                assert digest_image == im['sha256'] == sha(im['image'])
                assert x.get('printed_label', im['printed_label']) == im['printed_label']
                t = x.get('actual_full_image_view_completed_before_utc', x.get('view_completed_at_utc', x.get('recorded_after_actual_inspection_at_utc', x.get('observation_recorded_at'))))
                assert t and stamp(t) <= now and stamp(t) >= stamp(m['created_at_utc'])
                records.append(dict(physical_page=page, printed_label=im['printed_label'], image_sha256=digest_image, actually_viewed=True, actual_actor=actor, source_receipt_sha256=digest, source_journal_sha256=journal_digest, actual_inspection_recorded_at_utc=t, verdict=x['verdict'], observation=x.get('observation', x.get('notes')), mathematical_credit=0))
        records.sort(key=lambda x: x['physical_page'])
        assert [x['physical_page'] for x in records] == list(range(1, 220))
        editions[edition] = dict(attempt=30, edition=edition, aggregated_at_utc=now.isoformat(), actual_visual_acceptance=True, actual_images_opened_and_viewed=219, pdf_sha256=sha(pdf), render_manifest_sha256=sha(mp), audit_sha256=sha(audit), source_freeze_sha256=sha(freeze), actor_receipts=receipts, page_records=records, blocking_findings=[], mathematical_credit=0, prior_view_transfer_count=0, visual_credit_policy='Actual views remain attributed to their recorded actor; mechanical hash and coverage validation adds no personal view or mathematical credit.')
    R.mkdir(parents=True)
    for edition, data in editions.items(): save(R / f'{edition}_ACTUAL_PAGE_VIEWS.json', data)
    summary = dict(attempt=30, aggregated_at_utc=now.isoformat(), complete_individual_images=438, root_personally_inspected_images=109, other_actors_personally_inspected_images=329, all_source_hashes_unchanged=True, aggregate_sha256={ed:sha(R/f'{ed}_ACTUAL_PAGE_VIEWS.json') for ed in editions}, mathematical_credit=0, prior_view_transfer_count=0, promotion_authorized=False)
    save(R/'AGGREGATE.json', summary)
    print(json.dumps(summary, indent=2)); print('AGGREGATE_SHA256', sha(R/'AGGREGATE.json'))

if __name__ == '__main__': main()
