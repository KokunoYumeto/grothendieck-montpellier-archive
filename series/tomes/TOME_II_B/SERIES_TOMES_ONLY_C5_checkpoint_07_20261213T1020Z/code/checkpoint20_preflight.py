"""Record actual visual review, review 17, and refresh already printed links."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, re

R = Path(__file__).resolve().parents[1]
csv.field_size_limit(10**8)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def save(p, data):
    p=R/p
    assert not p.exists(),p
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
now=datetime.now(timezone.utc).isoformat()
render_path=R/'records/layout/ch04_noether_locator_20261206/RENDER_RECEIPT.json'
render=json.loads(render_path.read_text())
build_path=R/'records/BUILD_REPORT.json'
build=json.loads(build_path.read_text())
visual={'actual_inspection_recorded_utc':now,
        'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B root',
        'render_receipt_sha256':sha(render_path),
        'prior_actual_visual_review':'records/layout/ch04_surface_integral_20261206/ACTUAL_VISUAL_REVIEW.json',
        'method':'All pages were compared at identical 1.5x grayscale rendering settings. Root actually viewed both changed-page contact images in full. All remaining pages are pixel-identical to the accepted baseline; the baseline review covered every newly added surface/integral page and a spread sample of the whole tome.',
        'editions':{}}
save('records/layout/ch04_noether_locator_20261206/BUILD_REPORT_BEFORE_VISUAL_ACCEPTANCE.json',build)
for name,d in render['editions'].items():
    assert sha(R/(name+'.pdf'))==d['pdf_sha256']
    assert sha(R/(name+'.log'))==d['log_sha256']
    assert len(d['changed_pages'])==1
    for c in d['contacts']: assert sha(R/c['path'])==c['sha256']
    for key in ['horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references']:
        assert not build[name][key],(name,key)
    visual['editions'][name]={
        'pdf_sha256':d['pdf_sha256'],'log_sha256':d['log_sha256'],'pages':d['pages'],
        'actually_viewed_physical_pages':d['changed_pages'],
        'pixel_identical_pages':len(d['identical_pages']),
        'observations':'No clipped text, overlapping lines, missing glyphs, or displaced equation numbers. The Borel--Serre locator is readable and the surrounding four numerical displays remain within the text block.',
        'result':'PASS'}
    build[name]['visual_review']='PASS: actual changed-page inspection and whole-document pixel comparison against the previously accepted baseline; see records/layout/ch04_noether_locator_20261206/ACTUAL_VISUAL_REVIEW.json'
save('records/layout/ch04_noether_locator_20261206/ACTUAL_VISUAL_REVIEW.json',visual)
build_path.write_text(json.dumps(build,indent=2)+'\n')

# The scheduled review was not performed at its due time. Record its actual time.
fields=['row_id','source','source_id','kind','status','place','printed_label','reason']
with (R/'records/PROGRESS_REVIEW_16_ALL_ROWS.tsv').open() as f:
    prior={r['row_id']:r for r in csv.DictReader(f,delimiter='\t')}
snapshot=R/'records/PROGRESS_REVIEW_17_ALL_ROWS.tsv'
changed=[];math_changed=[];new=[];count=0
with (R/'INVENTORY.tsv').open() as f, snapshot.open('x',newline='') as g:
    w=csv.DictWriter(g,fieldnames=fields,delimiter='\t');w.writeheader()
    for row in csv.DictReader(f,delimiter='\t'):
        count+=1;r={k:row[k] for k in fields};w.writerow(r);old=prior.get(r['row_id'])
        if old is None:new.append(r['row_id'])
        else:
            if any(r[k]!=old[k] for k in fields):changed.append(r['row_id'])
            if any(r[k]!=old[k] for k in ['status','place','printed_label']):math_changed.append(r['row_id'])
review={
 'review':17,'scheduled_for_utc':'2026-12-06T06:15:00Z',
 'at_utc':datetime.now(timezone.utc).isoformat(),'all_rows':count,
 'existing_row_changes':len(changed),'mathematical_status_or_placement_changes':len(math_changed),
 'new_individually_scoped_rows':len(new),'changed_row_ids':changed,'new_row_ids':new,
 'movement':True,'consecutive_reviews_without_movement':0,
 'movement_evidence':[
  {'required_item':'C.4b mixed Picard--Albanese inverse correspondence, denominator, integral index and mixed ample realization',
   'prior_gate':'Complete statement-only independent proof and primary-source/sign audit still pending at review 16.',
   'new_gate':'Complete independent proof passed root full analytical review at 05:22:54 UTC; its complete public proof passed root review at 05:43:15 UTC. Actual physical preservation and hashes were verified after 06:00. Public integration, exact placement, and final controls remain.',
   'evidence':['records/reproofs/ch04_root_picalb_full_independent_review_2026-12-06.md','records/memory_observations/root_c4b_production_review_memory_20261206.json','records/derivations/ch04_surface_primaryonly_picalb_packet_manifest_v1.json']},
  {'required_item':'SL-09 ordinary-power order in the fixed integral irreducible lattices',
   'prior_gate':'The complete structural reproof had passed; its exact small-rank fiber-product presentations still required verification.',
   'new_gate':'The full constructive fiber-product proof, including both ring maps, integral kernel generators and both inclusions, passed root review at 05:40:16 UTC; public integration and exact occurrence placement remain.',
   'evidence':['records/reproofs/ch04_root_sl09_fiber_product_review_2026-12-06.md','records/derivations/ch04_classical_order_fiber_product_addendum_second_v2_20261206.tex']}
 ],
 'not_counted_as_movement':['Runtime restoration, checkpoint packaging, link refresh and repeated formatting checks.','Quaternionic bounded extensions beyond the inherited required statements, without closing the unrestricted independent-reproof gate.','Newly written strictness derivations have not yet passed exact primary-source and inherited-proof comparison.'],
 'remaining_gates':[
  'Chapter 4 remains the sole active chapter; the unrestricted quaternionic theorem lacks a complete accepted separate reproof.',
  'S1 full-source census exposes a cyclic strictness proposition. Two statement-only derivations are now frozen, but source-scope verification and inherited comparison remain.',
  'S1 and S3/S4/S5 exact occurrence placement remains; broad keyword coverage is not admission.',
  'The reviewed codimension-two original-field trace proof, C.4b and SL-09 require public integration, full controls where required, dual compilation and exact inventory binding.',
  'The remaining Chapter 4 statement branches, all later chapters, and whole-book reviews remain open.'
 ],
 'all_rows_snapshot':str(snapshot.relative_to(R)),'snapshot_sha256':sha(snapshot),
 'inventory_sha256':sha(R/'INVENTORY.tsv'),'check_events_sha256':sha(R/'CHECK_EVENTS.tsv'),
 'accepted_telegram':'003','next_review_utc':'2026-12-06T07:15:00Z',
 'decision':'Continue. Required proof obligations have moved to strictly smaller integration/placement gates; the two-review stopping condition has not occurred.'}
save('records/PROGRESS_REVIEW_17.json',review)
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f"\n## Review 17 — scheduled 06:15 UTC; performed {review['at_utc']}\n\nMovement: yes. All {count} inventory rows were read into the attached status snapshot; {len(math_changed)} existing status/placement rows changed and {len(new)} rows were added since review 16. Required C.4b proof verification advanced from an open independent proof gate to a fully reviewed proof awaiting integration and placement; the required SL-09 small-rank presentations now have a fully reviewed constructive proof. These exact changes, with their earlier actual review times, are recorded in records/PROGRESS_REVIEW_17.json. Neither optional quaternionic extensions nor packaging counts as movement. Consecutive reviews without movement: 0. Next review: 07:15 UTC.\n")

# Refresh only the already printed 107 bindings; add no mathematical admissions.
p=R/'LIBRARY_LINKS.tsv';before=p.read_bytes()
reader=csv.DictReader(io.StringIO(before.decode()),delimiter='\t');columns=reader.fieldnames;rows=list(reader)
assert len(rows)==107
aux=(R/'TOME.aux').read_text();changes=[]
for r in rows:
    hits=re.findall(r'\\newlabel\{'+re.escape(r['label'])+r'\}\{\{([^{}]*)\}\{([^{}]*)\}',aux)
    assert len(hits)==1,r['label']
    old=[r['theorem_number'],r['page']];r['theorem_number'],r['page']=hits[0]
    if old!=list(hits[0]):changes.append({'eid':r['eid'],'label':r['label'],'before':old,'after':list(hits[0])})
backup=R/'records/history/ch04_library_links_before_checkpoint20.tsv'
assert not backup.exists();backup.write_bytes(before)
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=columns,delimiter='\t');w.writeheader();w.writerows(rows)
save('records/CHECKPOINT20_LIBRARY_LINK_REFRESH.json',{
 'at_utc':datetime.now(timezone.utc).isoformat(),'rows':len(rows),'added':0,'changed':len(changes),
 'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':sha(p),
 'aux_sha256':sha(R/'TOME.aux'),'pdf_sha256':sha(R/'TOME.pdf'),'changes':changes,
 'scope':'Only compiled theorem/page locators refreshed. No new occurrence or result is admitted by this operation.'})
with (R/'REPORT.md').open('a') as f:
    f.write(f"\n## Checkpoint 20 current production state — {now}\n\nThe current main and reader PDFs have 434 and 439 pages. Both have two stable full LuaLaTeX passes. Horizontal boxes above 2pt: 0 in each edition; vertical overflows: 0; missing characters: 0; unresolved references: 0. Seven main and eight reader horizontal warnings remain below 2pt. After correction of Noether's formula to Borel--Serre (1958), §1 p.97 and §7 p.113, only physical page 329 in the main edition and 334 in the reader edition changed. Root actually inspected both changed-page images; all other pages are pixel-identical to the previously accepted 434/439-page baseline. Every newly added surface/integral page in that baseline was actually viewed, with a spread sample of the whole tome. The exact visual receipts and file hashes are retained. The 107 existing result links are refreshed from the current main auxiliary file.\n\nThe C.4b independent proof and public candidate passed full mathematical review, as did the constructive SL-09 fiber-product presentations. Their physical records have actual save times distinct from the earlier in-memory review times. The source-wide S1 audit found a required cyclic strictness statement omitted by the earlier twelve-statement census; the revised census has seventeen formal occurrences. Root and a separate worker have each frozen a derivation before reading that source proof. Its classical-source audit and comparison remain open. No chapter admission follows from this checkpoint. The full tome remains INCOMPLETE.\n")
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
print(json.dumps({'at_utc':now,'visual':'PASS','review':17,'all_rows':count,'link_rows':len(rows),'changed_links':len(changes)},indent=2))
