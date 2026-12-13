"""Persist actual supporting observations without promoting theorem/inventory scope."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,shutil
R=Path(__file__).resolve().parents[1];now=datetime.now(timezone.utc).isoformat()
def ident(p):
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return {'path':str(p.relative_to(R)) if p.is_relative_to(R) else str(p),'bytes':p.stat().st_size,'sha256':h}
receipt=R/'records/TELEGRAM004_ACTUAL_READ_AND_FOLDER_LIST_20261206.json'
original=receipt.read_bytes();x=json.loads(original)
history=R/'records/history/TELEGRAM004_TIMESTAMP_DOCUMENTATION_CORRECTION_20261206.json'
assert not history.exists();history.write_bytes(original)
assert x['actual_read_completed_utc']=='2026-12-06T21:16:52+00:00'
x['superseded_unclocked_read_time_string']=x.pop('actual_read_completed_utc')
x['recording_utc']=now
x['time_note']='The earlier exact read-time string was not supported by a separate clock reading and is withdrawn. The retained successful tool responses establish actual reading before this record; their source timestamps are not claimed as our retrieval time. Original record preserved exactly.'
receipt.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
telegram=x['received']['structuredContent']['content'].encode('utf-8')
tp=R/'TOME_II_B_in_004.md';assert not tp.exists();tp.write_bytes(telegram)
with (R/'records/TELEGRAMS.tsv').open('a',newline='') as f:
    csv.writer(f,delimiter='\t',lineterminator='\n').writerow([now,'26-post-snapshot','PRO_SOURCES/TELEGRAMS/TOME_II_B','SOURCE004 read; two original integration attachments received outside deliverable; 423 source records require scoped comparison, without automatic status or credit changes. Arrival follows sealed CP26; retained for CP27.','004'])
runtime=Path('/tmp/tome_checkpoint26_v29_20261206T2050Z/runtime')
dest=R/'records/CH04_ROOT_GEOMETRIC_CONTROLS_V1_ACTUAL_RUNTIME_20261206';dest.mkdir()
copied=[]
for ext in ['start.json','stdout','stderr','execution.json']:
    p=runtime/('root_geometric_controls_v1.'+ext);q=dest/p.name;shutil.copy2(p,q)
    assert ident(p)['sha256']==ident(q)['sha256'];copied.append(ident(q))
out=R/'records/CH04_ROOT_GEOMETRIC_EXACT_CONTROLS_V1_20261206.json'
result=json.loads(out.read_text());assert result['status']=='PASS' and result['exact_assertions']==1839
assert result['program_sha256']==ident(R/'code/ch04_root_geometric_exact_controls_v1_20261206.py')['sha256']
record={'recorded_utc':now,'root_control_result':ident(out),'actual_runtime_retained':copied,
 'primary_openings':[
  {'key':'MilneAV2022','url':'https://www.jmilne.org/math/xnotes/AVs.pdf','version':'January2,2022,49pages','locators':'Theorem15.1 p27; Section17 adjoint identity and Proposition17.2 p35; Theorem17.3 pp35–36; Lemma17.4 p36','root_actual_web_refs':['turn162660248view0','turn162660248view1','turn162660248view2','turn162660248view3'],'historical_raw_identity':{'bytes':575091,'sha256':'bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c','receipt':'records/derivations/ch04_surface_primaryonly_picalb_primary_download_receipt_v1.json'},'fresh_raw_pdf_hash_claimed':False},
  {'key':'ax-bcr1998','url':'https://page-one.springer.com/pdf/preview/10.1007/978-3-662-03718-8_6','locators':'Section5.1, Propositions5.1.1 and5.1.4, pp97–98','root_actual_web_refs':['turn415568776view0','turn415568776view1'],'raw_identity_from_actual_separate_worker_download':{'bytes':395208,'sha256':'8424ecfda9444a4c77b32bd1be2d9ee146472a7e01effe7b940e1d9bb632ae12'},'scope':'Nonempty real-algebraic semialgebraic set transfer. No copied source body or image retained.'},
  {'key':'Liu2026SpectralTransfer','url':'https://hexagonmath.org/pdf/2612.00362v1','locators':'Theorem8.4 pp40–41, Lemma8.2 pp39–40, Proposition16.1 p59','root_actual_web_refs':['turn775935068view0','turn775935068view1','turn775935068view2'],'scope':'Known positive-spectrum comparison mechanism; not a source for the exact selected-axis all-marking theorem. Its geometric transfer hypothesis includes liftable data in mixed characteristic. No claim to have audited all177pages or its upstream applications.'}],
 'source_comparison_corrections':[
  'The preliminary Cattani range concern is not a confirmed source fault: m=N-2i satisfies m+2<=N for i>=1, and degree0 follows directly from positive mixed intersections.',
  'The source involution negates the two new degree-one generators, fixing eta and z=3eta-h. A connected-sum z-negation is a different automorphism.',
  'i^*R is the ambient projector. R i^* is identity only at surviving ambient string positions; the killed upper positions are excluded. All H0/H1/H2 positions needed for divisor lifting survive when dimB>=2.',
  'The ordinary rational full-cohomological inverse uses the all-degree epsilon_k Weyl star; the prior i^k convention agrees only in even degrees. No new mixed full-cohomological inverse is required by IDX07292.'
 ],'source_credit':'The exact selected-axis applications are required project results; comparison of positive forms is ordinary linear algebra and also appears in Liu Proposition16.1. No priority claim. Primary Rosati/exterior/Tarski inputs are credited separately.',
 'acceptance_scope':'Actual support and exposed comparison only. No inventory or chapter admission occurs in this program.',
 'telegram_original':ident(tp),'withdrawn_timestamp_original_record':ident(history)}
p=R/'records/CH04_ROOT_GEOMETRIC_SUPPORT_AND_SOURCE_COMPARISON_V1_20261206.json'
with p.open('x') as f:json.dump(record,f,indent=2,ensure_ascii=False);f.write('\n')
with (R/'DECISIVE_STEPS.md').open('a') as f:
    f.write('\n\n## Geometric all-ample applications: exact decisive controls\n\nThe full simultaneous exterior model, its actual annihilator ideal and its positive trace identify the correct connected cone. The positive star ratio transfers that model spectrum to actual real algebraic classes using the previously positive reference form; j-fixedness is not assumed. The ordinary rational inverse requires the all-degree rational epsilon_k star. Root independently implemented1839 exact SymPy controls (actual21:24:30–31 UTC), including complete old annihilator kernels, two orthogonal negative lines, the cubic invariant model, all-degree coordinate Weyl/primitive stars, a positive invariant real subspace not preserved by j, and an odd-degree Cayley–Hamilton inverse. The source-independent negative tests reject a positive-volume point in the wrong component, omission of reference positivity, the odd i^k convention, the wrong auxiliary square sign and the wrong source involution. Worker897-control output is separately retained, with its own inputs and failed static v1 proposal. These finite controls support the written proofs; they do not themselves admit either source theorem.\n')
with (R/'records/HOW_THE_RUN_WORKED.md').open('a') as f:
    f.write('\n\n### All ample markings: model, ratio, and retained alternatives\n\nRoot first wrote a conditional realization reduction and then a full positive-ratio reconstruction before reading the worker and inherited target proof bodies; exact prior route announcements and incidental source exposure remain disclosed. The separate worker wrote the main geometric argument before those inherited target bodies and later discharged its abelian ambient premise from Milne. The eventual original comparison retained the cubic invariant presentation, rational determinant/signature and real-closed transfer, and full-Tate rational descent, beside the whole-kernel extension and adjoint/characteristic-polynomial method. A later source search found the positive-spectrum transfer mechanism explicitly in Liu2026, Proposition16.1; this is credited as known linear algebra, without treating its mixed-characteristic hypotheses as our selected-axis theorem. The exact support receipt records every convention refinement and the limited source openings.\n')
print(json.dumps({'record':ident(p),'telegram':ident(tp),'copied_runtime_files':len(copied),'timestamp_correction_recorded_utc':now},indent=2))
