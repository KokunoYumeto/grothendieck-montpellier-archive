#!/usr/bin/env python3
"""Retain reviewed sources and aggregate actual pointed-fibration public gates."""
import ast
import datetime as dt
import difflib
import hashlib
import json
import os
from pathlib import Path
import shutil
import fitz

BASE = Path('/workspace/scratch/5bf771930fc0')
ROOT = BASE / 'TOME_II_B'
PACKET = BASE / 'offline_exact_20261206/s2/post_return_20261206T2319Z/pointed_master_transaction_v1_20261207T0140Z'
DEST = ROOT / 'records/CH04_POINTED_FIBRATION_MASTER_TRANSACTION_V1_20261207'
READER = BASE / 'offline_exact_20261206/s2/post_return_20261206T2319Z/pointed_reader_visual_audit_v1_20261207T0150Z'
RDST = ROOT / 'records/CH04_POINTED_FIBRATION_READER_VISUAL_AUDIT_V1_20261207'
GATES = ROOT / 'records/CH04_POINTED_FIBRATION_ROOT_PUBLIC_GATES_V3_20261207'

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def fp(p, base=None):
    raw = p.read_bytes()
    row = {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
    if base is not None:
        row = {'path': p.relative_to(base).as_posix(), **row}
    return row

def verify(base, item):
    assert fp(base / item['path']) == {k:item[k] for k in ('bytes','sha256')}, item['path']

def put(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    raw = (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode() if not isinstance(value, bytes) else value
    with p.open('xb') as f:
        f.write(raw); f.flush(); os.fsync(f.fileno())
    assert p.read_bytes() == raw

def main():
    start = now()
    assert not DEST.exists() and not RDST.exists() and not GATES.exists()
    census_path = PACKET / 'FINAL_TRANSACTION_REVIEW_CENSUS_V1.json'
    assert fp(census_path)['sha256'] == 'a6d3fe1b441de795a14a599e9a76b745ab5fb23f6683842fd02caf8c31e3d2af'
    census = json.loads(census_path.read_bytes())
    entries = census['files_excluding_this_census'] + [fp(census_path, PACKET)]
    assert {p.relative_to(PACKET).as_posix() for p in PACKET.rglob('*') if p.is_file()} == {r['path'] for r in entries}
    assert not any(p.is_symlink() for p in PACKET.rglob('*'))
    for row in entries:
        verify(PACKET, row)
    shutil.copytree(PACKET, DEST)
    for row in entries:
        verify(DEST, row)
    reader_entries = [fp(p, READER) for p in sorted(READER.rglob('*')) if p.is_file()]
    assert not any(p.is_symlink() for p in READER.rglob('*'))
    shutil.copytree(READER, RDST)
    for row in reader_entries:
        verify(RDST, row)
    reader_path = RDST / 'READER_VISUAL_INSPECTION_V1.json'
    assert fp(reader_path)['sha256'] == '3121e23d98746f623a73e75f179e36eccfab59e2bb86973c1fb7d9a6a49e8b5b'

    # Preserve the frozen V2 and original seven worker records. The new current
    # events explicitly identify this tome, as required by the original prompt.
    old_driver = (DEST / 'code/prepare_pointed_master_application_v2.py').read_text()
    old = "    events=[dict(r)for r,z in rs]\n"
    new = old + "    for e in events:\n        if 'TOME_II_B' not in e['who']:e['who']+='; TOME_II_B'\n"
    assert old_driver.count(old) == 1
    new_driver = old_driver.replace(old, new, 1)
    old_who = "ROOT_WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; root; same-model work; no human verification'"
    assert new_driver.count(old_who) == 1
    new_driver = new_driver.replace(old_who, old_who[:-1] + "; TOME_II_B'", 1)
    old_guard = "    for e in events:\n        require(e['statement_id']in LABELS"
    new_guard = "    for e in events:\n        require('TOME_II_B' in e['who'],'current event explicitly identifies TOME_II_B')\n        require(e['statement_id']in LABELS"
    assert new_driver.count(old_guard) == 1
    new_driver = new_driver.replace(old_guard, new_guard, 1)
    old_visual = 'Actual root visual review accepted the printed pointed-fibration proof and its transfer lemma in both complete editions.'
    new_visual = 'Root accepted the combined actual visual review: root displayed the main contacts and a separate same-model worker displayed the reader contacts; both exact receipts are retained.'
    assert new_driver.count(old_visual) == 1
    new_driver = new_driver.replace(old_visual, new_visual, 1)
    ast.parse(new_driver)
    driver = DEST / 'code/prepare_pointed_master_application_v3.py'
    put(driver, new_driver.encode())
    put(DEST / 'ROOT_V2_TO_V3_WHO_AND_VISUAL_SCOPE.diff', ''.join(difflib.unified_diff(old_driver.splitlines(True), new_driver.splitlines(True), fromfile='V2_preserved', tofile='V3_root_scoped')).encode())
    old_verify = (DEST / 'code/verify_pointed_publication_v1.py').read_text()
    old_guard = "    for e,z in pe:\n        check(e['statement_id']"
    new_guard = "    for e,z in pe:\n        check('TOME_II_B' in e['who'],'current event identifies TOME_II_B '+e['event_id'])\n        check(e['statement_id']"
    assert old_verify.count(old_guard) == 1
    new_verify = old_verify.replace(old_guard, new_guard, 1)
    ast.parse(new_verify)
    verifier = DEST / 'code/verify_pointed_publication_v2.py'
    put(verifier, new_verify.encode())
    put(DEST / 'ROOT_VERIFIER_V1_TO_V2.diff', ''.join(difflib.unified_diff(old_verify.splitlines(True), new_verify.splitlines(True), fromfile='V1_preserved', tofile='V2_root_who_check')).encode())

    GATES.mkdir()
    sb = json.loads((DEST / 'SOURCE_BINDINGS_V1.json').read_bytes())
    for item in [sb['installation'], *sb['successors'], sb['original_candidate'], *sb['current_source_files']]:
        verify(ROOT, item)
    install = json.loads((ROOT / sb['installation']['path']).read_bytes())
    build_path = ROOT / 'records/CH04_POINTED_FIBRATION_DUAL_BUILD_FIFTH_GC_20261207/ACTUAL_RUNTIME_RECEIPT.json'
    assert fp(build_path)['sha256'] == '12865fb64079a3de178b1064cc384f9ad670a01f4a306d7e200fef6b157ffb33'
    build = json.loads(build_path.read_bytes())
    assert build['status'] == 'BUILD_COMPLETED_VISUAL_REVIEW_PENDING'
    assert all(c['exit_code'] == 0 for c in build['commands'])
    for item in build['source_guards'] + build['current_outputs']:
        verify(ROOT, item)
    editions = {}
    for name, stem in [('main','TOME'),('reader','TOME_WITH_HIS_TEXT')]:
        e = build['editions'][stem]
        assert e['full_build_passes'] == 2 and e['auxiliary_bytes_stable'] is True
        assert not any(e[k] for k in ('horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references'))
        for suffix, expected in e['final_files'].items():
            assert fp(ROOT / (stem + '.' + suffix)) == expected
        with fitz.open(ROOT / (stem + '.pdf')) as pdf:
            pages = len(pdf)
        editions[name] = {'build_exit_code':0,'aux_stable':True,'page_count':pages,
                          'pdf':fp(ROOT / (stem+'.pdf'), ROOT),'aux':fp(ROOT / (stem+'.aux'), ROOT)}
    main_path = ROOT / 'records/CH04_POINTED_FIBRATION_ROOT_VISUAL_INSPECTION_V1_20261207.json'
    assert fp(main_path)['sha256'] == '72eaafd874e0b751ee4a532e95613fc12a41a71c06a974637729e414ba4b7dbf'
    main = json.loads(main_path.read_bytes()); reader = json.loads(reader_path.read_bytes())
    assert main['status'] == 'MAIN_VISUAL_PASS_READER_SEPARATE_PENDING'
    assert reader['status'] == 'PASS_AT_CONTACT_SHEET_SCALE' and not reader['issues']
    assert len(main['viewed_contacts']) == 10 and len(reader['contacts']) == 11
    assert len(main['physical_pages_viewed']) == 39 and len(reader['selected_physical_pages']) == 41
    for row in main['viewed_contacts'] + reader['contacts']:
        verify(ROOT, row)
    for role, doc in [('main',main),('reader',reader)]:
        for suffix in ('pdf','aux'):
            assert {k:doc[suffix][k] for k in ('bytes','sha256')} == {k:editions[role][suffix][k] for k in ('bytes','sha256')}
    visual_path = GATES / 'ACTUAL_COMBINED_VISUAL_ACCEPTANCE_V1.json'
    visual = {'status':'PASS','actual_root_accepted_utc':now(),'main_receipt':fp(main_path,ROOT),'reader_receipt':fp(reader_path,ROOT),
              'editions':editions,'scope':'Root actually displayed all ten main contacts covering 39 physical pages. The separate same-model worker actually displayed all eleven reader contacts covering 41 physical pages. Root fully read and accepts the exact reader audit; root does not claim personally to have displayed those reader images. All new-source ranges, overflow-adjacent pages and selected whole-book samples are covered at contact-sheet resolution.',
              'findings':'No reported clipping, collisions or missing glyphs. Sparse final bibliography pages are nondefects. This is a presentation gate, not a mathematical reproof or whole-book page-by-page visual claim.',
              'authorship':'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B; no human verification.'}
    put(visual_path, visual)
    approval_path = GATES / 'ROOT_SOURCE_REVIEW_APPROVAL_V1.json'
    approval = json.loads((DEST / 'ROOT_SOURCE_REVIEW_PENDING_TEMPLATE_V1.json').read_bytes())
    approval.update(status='APPROVED_FOR_EXTERNAL_STAGING',actual_utc=now(),reviewed_driver=fp(driver,DEST))
    approval['note'] = 'Root fully read the V2 staging driver, accepted raw-record helper, full separate V1 verifier, bounded control source, execution guide, source bindings and prior complete V2 specification/preview. Root V3 changes only explicit TOME_II_B attribution on all newly appended events and precise visual-inspector wording; verifier V2 adds the corresponding attribution assertion. Original source versions, input objects, events, census and all prior history remain byte-identical. No canonical master publication is claimed by this approval.'
    approval['original_driver'] = fp(DEST/'code/prepare_pointed_master_application_v2.py',DEST)
    approval['reviewed_verifier'] = fp(verifier,DEST)
    put(approval_path, approval)
    gate = json.loads((DEST / 'PUBLIC_GATES_PENDING_TEMPLATE_V3.json').read_bytes())
    gate.update(status='ACCEPTED',root_approved_staging=True,editions=editions,reviewed_driver=fp(driver,DEST),source_review_record=fp(approval_path,ROOT))
    gate['installation'].update(status='PASS',actual_utc=install['actual_completed_utc'])
    proof_path = ROOT/'records/CH04_SURFACE_POSTPUBLICATION_STATE_V1_20261207/ROOT_POINTED_PROOF_AND_REPAIR_ACCEPTANCE.json'
    proof = json.loads(proof_path.read_bytes())
    assert fp(proof_path)['sha256'] == '1900c8847532e01cc87ebcfd6aeeccd52bafce7413f9be8de8233fc122f02cf1'
    gate['mathematical'].update(status='PASS',actual_utc=proof['actual_root_acceptance_recorded_utc'],record=fp(proof_path,ROOT))
    gate['build'].update(status='PASS',actual_utc=build['actual_completed_utc'],record=fp(build_path,ROOT))
    gate['visual'].update(status='PASS',actual_utc=visual['actual_root_accepted_utc'],record=fp(visual_path,ROOT))
    gate['note']='Actual root aggregation after both successful stable editions and separately scoped actual visual inspections. Original pending templates and failed builds are preserved unchanged. Canonical master application remains a separate next action.'
    gate['actual_accepted_utc']=now()
    gate_path=GATES/'ACTUAL_PUBLICATION_GATES_V3.json'
    put(gate_path,gate)
    put(GATES/'ROOT_RETENTION_AND_SOURCE_SUCCESSOR_RECEIPT_V1.json',{'actual_started_utc':start,'actual_completed_utc':now(),'original_packet_census':fp(census_path),'original_packet_files_verified':len(entries),'reader_packet_files_verified':len(reader_entries),'source_review':fp(approval_path,ROOT),'actual_gates':fp(gate_path,ROOT),'no_master_mutation':True})
    print(json.dumps({'actual_gates':fp(gate_path,ROOT),'driver':fp(driver,ROOT),'verifier':fp(verifier,ROOT)},indent=2))

if __name__ == '__main__':
    main()
