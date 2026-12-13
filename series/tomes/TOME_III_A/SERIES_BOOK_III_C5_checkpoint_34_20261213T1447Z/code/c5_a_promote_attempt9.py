"""Promote the exact two inspected PDFs and reconcile their current page bindings."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, importlib.util, json, shutil, sys

sys.dont_write_bytecode = True
A = Path(__file__).resolve().parents[1]
B = A/'records/C5_A_build'
R = A/'records/C5_root/attempt9_promotion'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
csv.field_size_limit(10**9)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())

assert not R.exists()
freeze_path = B/'SOURCE_FREEZE_attempt9.json'
assert sha(freeze_path) == '77dc363f37995844f0f09375002254dbc9cf377be95d7380b2b483e99df9d78d'
freeze = load(freeze_path)
assert all(sha(A/p) == h for p,h in freeze['source_hashes'].items())
audit_path = B/'REVIEW_attempt9_review1/AUDIT.json'
assert sha(audit_path) == '5353d6e667a4292ad8d976fc5e3e1d66382f141c091e8edab14bc16ffafbb47c'
audit = load(audit_path)
assert audit['automated_geometry_navigation_pass'] and not audit['blocking_findings']
public_path = B/'REVIEW_attempt9_review1/ROOT_PUBLIC_ACTUAL_VISUAL_REVIEW.json'
reader_path = A/'records/C5_workers/a_source_map/reader_visual_attempt9/VISUAL_REVIEW_RECEIPT.json'
assert sha(public_path) == '751313a43a6dc04fa5a88c3683527787052e507396686e31cad9ed8c23f01d92'
assert sha(reader_path) == 'c1734b3fec8929b8ea4d4e1521f9da6325382620a40f1defdc3c73348101f5a3'
public, reader = load(public_path), load(reader_path)
assert public['actual_images_opened_and_inspected'] == reader['actual_successful_image_openings'] == 28
assert public['accepted_for_current_partial_draft'] and not public['blocking_visual_findings']
assert reader['visual_acceptance']['accepted_for_this_render']
assert reader['visual_acceptance']['blocking_visual_defects_observed'] == 0
assert sha(A/'TOME.pdf') == '633c67f8ffc3c8d3cf4f4ea80669b9fe3e78f8086685f1c134ac2b336a30b749'
assert sha(A/'TOME_WITH_HIS_TEXT.pdf') == '4e45629104b7d9fcfa56261cdc98dd3da74a905e3f325d5528d79130cf9d1a98'
driver = A/'code/proposals/tome_a_minimal_v4/c5_a_pdf_review.py'
assert sha(driver) == '3c6f96d523a7595fe4ce436ac5bc551c31689c4f6658f138f01cdac279df99f4'
spec = importlib.util.spec_from_file_location('a_review',driver)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
all_labels = {}
copies = []
warnings = {}
for edition, visual in [('TOME',public),('TOME_WITH_HIS_TEXT',reader)]:
    assert len(visual['pages']) == 28
    assert {p['physical_page'] for p in visual['pages']} == set(range(1,29))
    assert all(p['actually_viewed'] for p in visual['pages'])
    for p in visual['pages']:
        assert sha(p['image']) == p.get('sha256',p.get('image_sha256'))
    build = load(B/f'{edition}_attempt9_BUILD.json')
    assert build['build_clean']
    assert not any(build[k] for k in ['errors','missing_characters','undefined','rerun_requests','overfull','bibliography_warnings','unfrozen_local_inputs'])
    pdf = Path(visual['pdf'])
    assert sha(pdf) == visual['pdf_sha256'] == build['pdf_sha256'] == audit['editions'][edition]['pdf_sha256']
    assert audit['editions'][edition]['physical_page_count'] == 28
    aux = B/f'{edition}_attempt9_support/{edition}.aux'
    labels,duplicates = mod.aux_labels(aux.read_text())
    assert not duplicates
    all_labels[edition] = labels
    warnings[edition] = build['warnings']
    for source,dest in [(pdf,A/f'{edition}.pdf'),(B/f'{edition}_attempt9_support/{edition}.log',A/f'{edition}.log')]:
        assert source.is_file() and dest.is_file()
        copies.append({'source':str(source.relative_to(A)),'destination':dest.name,
                       'previous_sha256':sha(dest),'sha256':sha(source),'bytes':source.stat().st_size})
with (A/'INVENTORY.tsv').open(newline='') as f:
    reader_csv=csv.DictReader(f,delimiter='\t'); cols=reader_csv.fieldnames; rows=list(reader_csv)
assert sha(A/'INVENTORY.tsv') == '8bdf65a797a5e98b420fcde8b070c51d6b2ec3a6bf91593a45d075f7fe17fe6c'
before_inventory_hash = sha(A/'INVENTORY.tsv')
bindings={}
changes=[]
before_rows=[]
for row in rows:
    if row['status'] != 'proved': continue
    before_rows.append(dict(row))
    label=row['printed_label']
    if label=='not printed':
        assert row['row_id']=='A-ec87817c84b0596faf73'
        labels=['thm:aq-arithmetic-affine-quotient','thm:aq-marked-abelian-quotient']
        row['place']='Chapter 1, Section 1.2; introductory occurrence proved by Theorems 1.8 (printed p. 19; proof p. 19) and 1.9 (printed p. 20; proof p. 21) in both attempt9 editions'
    else:
        labels=[label]
        entry=all_labels['TOME'][label]
        proof=all_labels['TOME'][label+':proof']
        kind={'lem':'Lemma','thm':'Theorem','prop':'Proposition'}[label.split(':')[0]]
        section='1.1' if int(entry['number'].split('.')[-1])<=5 else '1.2'
        row['place']=f"Chapter 1, Section {section}; {kind} {entry['number']}, printed p. {entry['printed_page']}; proof p. {proof['printed_page']} in both attempt9 editions"
    for label in labels:
        entry=all_labels['TOME'][label]; proof=all_labels['TOME'][label+':proof']
        for field in ['number','printed_page']:
            assert entry[field]==all_labels['TOME_WITH_HIS_TEXT'][label][field]
        assert proof['printed_page']==all_labels['TOME_WITH_HIS_TEXT'][label+':proof']['printed_page']
        bindings[label]={'number':entry['number'],'statement_page':entry['printed_page'],'proof_page':proof['printed_page']}
    changes.append({'row_id':row['row_id'],'before_place':before_rows[-1]['place'],'after_place':row['place']})
    assert all(row[k]==before_rows[-1][k] for k in cols if k!='place')
assert len(bindings)==9 and len(changes)==10
now=datetime.now(timezone.utc).isoformat()
R.mkdir(parents=True)
with (R/'CHANGED_ROWS_BEFORE.tsv').open('x',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,delimiter='\t',lineterminator='\n'); w.writeheader(); w.writerows(before_rows)
(R/'PAGE_BINDING_CHANGES.json').write_text(json.dumps(changes,indent=2)+'\n')
for x in copies:
    shutil.copy2(A/x['source'],A/x['destination'])
    assert sha(A/x['destination'])==x['sha256']
temp=R/'INVENTORY_AFTER.tsv'
with temp.open('x',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,delimiter='\t',lineterminator='\n'); w.writeheader(); w.writerows(rows)
assert sha(A/'INVENTORY.tsv')==before_inventory_hash
temp.replace(A/'INVENTORY.tsv')
report=f'\n\n## {now}: attempt9 editions promoted after actual complete page inspection\n\n'
report+='Both exact source-frozen editions now have 28 physical pages. Root actually inspected all 28 public pages; the separate a_source_map reviewer actually inspected all 28 reader pages. The earlier truncated public 7–8 batch received zero credit before successful separate views. All nine printed statements and proof anchors were reconciled against both actual auxiliary files. Only current inventory place fields changed; received statements, statuses, identities and historical event locators remain unchanged.\n\n'
report+='No blocking build, geometry, navigation or visual findings remain for this partial draft. The original warning lists are retained: public has two underfull boxes; reader has one underfull box and its no-shell-escape epstopdf notice. Expanded heading spacing, a narrow equation-number gap and lowercased proper names in bibliography titles are recorded as nonblocking observations. The sign-convention transport on printed page 18 is actually visible in both editions. This promotion is no new mathematical movement, whole-chapter admission, complete-tome reading or completion claim. Exact copies, page bindings and visual receipts are bound in `records/C5_root/attempt9_promotion/PROMOTION.json`.\n'
with (A/'REPORT.md').open('a') as f:f.write(report)
with (A/'NEW_FINDINGS.md').open('a') as f:
    f.write('\n\n## Current attempt9 page bindings — '+now+'\n\n')
    for label,x in sorted(bindings.items(),key=lambda z:float(z[1]['number'])):
        f.write(f"- {label}: {x['number']}, statement p. {x['statement_page']}, proof p. {x['proof_page']} in each edition.\n")
    f.write('\nHistorical page references in earlier receipts remain unchanged. No new proof or novelty credit is created by pagination.\n')
receipt={'at_utc':now,'identity':WHO,'attempt':9,'source_freeze_sha256':sha(freeze_path),
         'source_inputs_unchanged':all(sha(A/p)==h for p,h in freeze['source_hashes'].items()),
         'audit_sha256':sha(audit_path),'public_visual_receipt_sha256':sha(public_path),
         'reader_visual_receipt_sha256':sha(reader_path),'actual_public_pages':28,'actual_reader_pages':28,
         'canonical_copies':copies,'compiled_bindings':bindings,'unchanged_warning_lists':warnings,
         'inventory_before_sha256':before_inventory_hash,'inventory_after_sha256':sha(A/'INVENTORY.tsv'),
         'only_inventory_field_changed':'place','changed_rows':10,'all_historical_check_events_unchanged':True,
         'chapter_admission':False,'whole_tome_complete':False,'new_mathematical_movement':False,
         'old_attempt5_PDFs_and_reviews_retained':True}
(R/'PROMOTION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'at_utc':now,'promotion_sha256':sha(R/'PROMOTION.json'),'physical_pages_each':28,'current_bindings':bindings},indent=2))
