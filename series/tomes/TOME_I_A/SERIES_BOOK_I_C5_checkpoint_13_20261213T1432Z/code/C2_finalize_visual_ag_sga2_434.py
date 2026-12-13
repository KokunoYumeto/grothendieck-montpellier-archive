from pathlib import Path
import json, hashlib, datetime
R=Path(__file__).resolve().parents[1]
V=R/'records/C2_INTEGRATION/visual_ag_sga2_434_20261211T1116Z'
def read(p): return json.loads(p.read_text())
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
build=read(R/'records/C2_INTEGRATION/build/LATEST_BUILD.json')
geo=read(V/'GEOMETRY_AND_RENDER_RECEIPT.json')
notes=read(V/'A_OBSERVER_COMPLETED_NOTES.json')
root=read(V/'ROOT_OBSERVER_HIS001_144.json')
assert root['status'].startswith('PASS')
assert root['actually_observed_pages']==list(range(1,145))
assert root['pdf_sha256']==geo['results']['TOME_WITH_HIS_TEXT']['pdf_sha256']
assert sha(V/'ROOT_OBSERVER_HIS001_144.json')=='c301841faf7488cb0400d7c627a950d778fdf154a7239266e87aaa695c26a304'
assert notes['mainSheets']==list(range(1,25)) and notes['hisSheets']==list(range(13,25))
for p,h in build['source_sha256'].items(): assert sha(R/p)==h,p
for row in root['actual_images']:
 assert row['actually_displayed_and_observed']
 assert sha(R.parent/row['path'])==row['sha256']
results={}
for edition,g in geo['results'].items():
 assert sha(R/(edition+'.pdf'))==g['pdf_sha256']==build['results'][edition]['pdf_sha256']
 pages=[]
 for i,s in enumerate(g['contact_sheets'],1):
  assert sha(R/s['path'])==s['sha256']
  pages.extend(s['pages'])
 assert pages==list(range(1,g['page_count']+1))
 excess=[x['excess_pt'] for x in g['body_edge_excesses']]
 assert not g['outside_page_words'] and not g['placeholder_pages']
 assert max(excess,default=0)<=4
 results[edition]={
  'pdf_sha256':g['pdf_sha256'],'page_count':g['page_count'],
  'all_pdf_pages_observed':True,'contact_sheets_observed':g['contact_sheets'],
  'observer_partition':({'/root/integrate_tome_a':list(range(1,281))} if edition=='TOME' else {'/root':list(range(1,145)),'/root/integrate_tome_a':list(range(145,285))}),
  'outside_page_words':len(g['outside_page_words']), 'placeholder_pages':len(g['placeholder_pages']),
  'body_line_excesses_above_2_5_pt':len(excess),'maximum_body_line_excess_pt':max(excess,default=0),
  'strictly_above_4_pt':sum(x>4 for x in excess),
  'layout_findings':['Every page was actually displayed and observed in the explicit observer partition; no clipping, collision, broken glyph, unresolved citation marker or unintended blank page was found.','The exact 28 mm text-block edge was used. The strict threshold remains greater than 4 pt without a punctuation exception or increased tolerance.','Targeted enlarged new statements, historical excerpts and final bibliography pages were inspected separately; the intentional source strike-through in the historical edition remains legible.']}
enlarged=[]
manifests=[V/'ENLARGEMENT_RENDER_MANIFEST.json',V/'EXTRA_ENLARGEMENT_RENDER_MANIFEST.json']
images=[x for p in manifests for x in read(p)['images']]
for key in notes['enlargements']:
 edition,n=key.split(':'); n=int(n)
 matches=[x for x in images if x['edition']==edition and x['pdf_page']==n]
 assert len(matches)==1,key
 row=dict(matches[0]);assert sha(R/row['path'])==row['sha256']
 row.update(observer='/root/integrate_tome_a',actually_displayed_and_observed=True);enlarged.append(row)
for row in root['actual_images']:
 if 'pdf_page' in row:
  enlarged.append({'edition':'TOME_WITH_HIS_TEXT','pdf_page':row['pdf_page'],'path':str(Path(row['path']).relative_to('TOME_I_A')),'sha256':row['sha256'],'observer':'/root','actually_displayed_and_observed':True})
assert len(enlarged)==18
checker=R.parent/'records/C2/COMPLETION_GATE_CP09.receipt.json'
out={
 'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'who':'TOME_I_A — GPT-6 Astra (OpenAI), ChatGPT Pro mode',
 'review_window_utc':'2026-12-11, after the 11:16:18 rendering through root receipt at 11:25:31; some final observations occurred during/after CP09 capture without central writes.',
 'actual_review_method':'All 48 contact sheets were displayed and read. The A editor personally observed all 280 main pages and HIS145–284; root personally observed HIS1–144. Eighteen specific complete-page enlargements were observed. Truncated initial display attempts were excluded and the affected sheets were successfully reopened before being counted.',
 'status':'PASS — exact current pair, all 564 pages observed with strict geometry checks',
 'scope_limit':'Layout/geometry for these hashes only; this is not a mathematical proof event or a whole-volume completion verdict.',
 'census':{'printed_occurrences':434,'printed_units':273},'results':results,'enlargements_observed':enlarged,
 'root_observer_receipt':str((V/'ROOT_OBSERVER_HIS001_144.json').relative_to(R)),
 'root_observer_receipt_sha256':sha(V/'ROOT_OBSERVER_HIS001_144.json'),
 'observer_notes_sha256':sha(V/'A_OBSERVER_COMPLETED_NOTES.json'),
 'build_receipt_sha256':sha(R/'records/C2_INTEGRATION/build/LATEST_BUILD.json'),
 'geometry_receipt_sha256':sha(V/'GEOMETRY_AND_RENDER_RECEIPT.json'),
 'source_hashes_reverified':True,'build_diagnostics':build['results'],
 'original_checker_receipt':{'path':str(checker.relative_to(R.parent)),'sha256':sha(checker),'scope':'Original checker actually executed before CP09; not complete with five incomplete-field categories. No redundant rerun is represented.'},
 'checkpoint_relation':'CP09 captured the truthful partial receipt. This final combined receipt is post-capture and must not be retroactively ascribed to that checkpoint.',
 'render_only_limit':'Additional rendered enlargement images not listed above are not claimed to have been observed.'}
dest=V/'ALL_PAGE_FINAL_OBSERVER_REVIEW.json'
assert not dest.exists()
dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');dest.chmod(0o444)
print(json.dumps({'path':str(dest),'sha256':sha(dest),'pages':564,'status':out['status']}))
