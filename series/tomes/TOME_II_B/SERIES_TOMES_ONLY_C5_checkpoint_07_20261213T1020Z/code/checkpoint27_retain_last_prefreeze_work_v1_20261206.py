#!/usr/bin/env python3
"""Retain the fresh first reproof and actual source comparison before the CP27 snapshot."""
import datetime,hashlib,json,pathlib,shutil
R=pathlib.Path('/workspace/scratch/5bf771930fc0');T=R/'TOME_II_B'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ident(p):return {'bytes':p.stat().st_size,'sha256':sha(p)}
def write(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
src=R/'offline_exact_20261206/prime_to_cover_fresh_20261206T2331Z'
c=json.loads((src/'FREEZE_MANIFEST.json').read_text())
assert c['exposure'].startswith('Statement, task')
assert c['physical_writes_paused_after_manifest'] is True
assert c['files']==[{'path':'FIRST_DERIVATION_FROZEN.md','sha256':'c7494adf3cebde8460de378ca81ce17f660229b3042976525c27a3300e2f33eb'}]
assert {p.name for p in src.iterdir()}=={'FIRST_DERIVATION_FROZEN.md','FREEZE_MANIFEST.json'}
dst=T/'records/CH04_PRIME_TO_COVER_FRESH_FIRST_DERIVATION_V1_20261206'
assert not dst.exists();dst.mkdir()
items=[]
for p in sorted(src.iterdir()):
 if p.name=='FIRST_DERIVATION_FROZEN.md':assert sha(p)==c['files'][0]['sha256']
 q=dst/p.name;shutil.copy2(p,q);assert p.read_bytes()==q.read_bytes()
 items.append({'path':p.name,**ident(q)})
write(dst/'ROOT_INTAKE_READBACK_RECEIPT.json',{
 'actual_readback_utc':now(),'files':items,'root_full_body_read':True,
 'root_assessment':'Independent construction, exact expanded Chern coefficients, natural pi1/H1 map isomorphisms, separability and numerical choices match the written root derivation. The first worker freeze explicitly retains its comparable-degree smooth-flag sieve source gate. No main-theorem admission yet.',
 'post_freeze_memory_notes_from_worker':'The ambient Koszul H0 argument applies to every prefix; hence every smooth prefix is geometrically integral. Weights can be sorted if a cited sieve uses ordered degrees. No source was opened before these notes.',
 'source_proof_exposure_to_worker':'none supplied; root has not transmitted its proof or the inherited proof.'})
p=R/'source/volumes/VOL_III_A_MOTIVES/papers/tate_brauer/VOL_III_A_MOTIVES_papers_tate_brauer.tex'
comparison={
 'recorded_utc':now(),'source_file':str(p.relative_to(R/'source')),**ident(p),
 'target_corollary':{'source_id':'E:VOL_III_A_MOTIVES_papers:cor-brauer-prescribed-zeta','statement_lines':[522,533],'proof_lines':[534,538],'actual_root_comparison_logged_utc':'2026-12-06 23:26:52 UTC','prior_root_written_derivation':'22:41:31; later full post-primary addendum 23:00:54','prior_separate_written_derivation':'22:41:52; complete report22:51:49','finding':'The inherited proof uses a pointed reduction followed by a prime-to-degree cover of Z times projective space; our direct Weil restriction/invariant-sum/norm proof is a distinct valid route. Both point prescriptions use independent first jets and finite avoidance. Preserve the two-stage route separately; the stronger fibration-with-section criterion remains IDX-07309, pending.'},
 'slope_cover':{'source_id':'E:VOL_III_A_MOTIVES_papers:thm-brauer-slope-covers','proof_lines':[473,496],'actual_root_comparison_logged_utc':'2026-12-06 23:33:42 UTC','prior_root_written_derivation':'2026-12-06 23:28:57 UTC, related-method exposure explicitly recorded','finding':'The printed product construction, congruence modulo pM, degree computation, Koszul and Chern formulas agree. Its high-tail citation is replaced in the reconstructed proof by the explicit uniform coarse repair; no unverified printed quantitative constant is needed. A separate fresh statement-only worker first freeze is now retained with its remaining source gate.'},
 'status':'No new canonical theorem row promotion or chapter admission; complete public treatment and exact credit/label/build gates remain.'
}
write(T/'records/CH04_SURFACE_ZETA_CURRENT_RECONSTRUCTION_V1_20261206/ROOT_INHERITED_PROOF_COMPARISON_V1.json',comparison)
brief=f"""
\n## {now()} — Last mathematical intake before the next snapshot

The original prescribed-zeta proof (IDX-07311, lines534–538) and the original slope-cover proof (IDX-07912, lines473–496) were compared only after the root's written derivations. The second uses a distinct prime-to-degree cover route and agrees with the reconstructed formulas after replacing the quoted high-tail estimate by the retained uniform qualitative repair. The stronger fibration-with-section row IDX-07309 remains separate and pending. A new statement-only worker froze its first IDX-07912 derivation at23:34:19 after starting23:30:10, with no inherited/root/source exposure. Its exact Chern coefficients, degree, separability and invariant maps were fully read by root; its smooth-flag sieve source gate remains explicit. This is additional retained checking of an existing pending main result, not a row promotion or a chapter admission.
"""
for name in ['REPORT.md','TOME_PLAN.md','PROGRESS_LEDGER.md','TOME_II_B_checkpoint_27_out.md']:
 with (T/name).open('a') as f:f.write(brief)
write(T/'records/CHECKPOINT27_FINAL_SCOPE_BEFORE_V30_RETRY1_20261206.json',{
 'recorded_utc':now(),'latest_review':34,'review34_full_inventory_read':ident(T/'records/PROGRESS_REVIEW_34.json'),
 'counter':0,'next_nominal_review_utc':'2026-12-07T00:15:00Z','public_source_and_pdfs_changed_by_this_intake':False,
 'completed_current_surface_packet':ident(T/'records/CH04_SURFACE_ZETA_CURRENT_RECONSTRUCTION_V1_20261206/ROOT_RETENTION_AND_REVIEW_RECEIPT.json'),
 'last_fresh_reproof_intake':ident(dst/'ROOT_INTAKE_READBACK_RECEIPT.json'),
 'retry_helpers_reviewed_and_installed':ident(T/'records/CHECKPOINT27_V30_RETRY1_ROOT_SOURCE_REVIEW_INSTALLATION_V1_20261206.json'),
 'external_source_extract_exclusion':'The V1 fresh-worker source_opening_receipts.json is excluded; V2 sanitized citation metadata and original hash/correction retained.',
 'current_outgoing':ident(T/'TOME_II_B_checkpoint_27_out.md'),
 'pause_scope':'All canonical and owned staging writes now paused after this program; ongoing read-only/memory reasoning is outside the physical snapshot and will be materialized after release.',
 'actual_packaging_result':'Not yet executed; preparer/writer/full/cold/durable-save gates remain.',
 'mathematical_status':'INCOMPLETE; Chapter4 active and unadmitted.'})
print(json.dumps({'status':'PASS','completed_utc':now(),'fresh_files':items,'source_comparison_retained':True,'new_promotions':0,'ready_for_root_final_freeze':True}))

