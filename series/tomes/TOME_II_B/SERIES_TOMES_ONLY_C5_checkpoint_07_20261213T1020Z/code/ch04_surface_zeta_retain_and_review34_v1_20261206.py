#!/usr/bin/env python3
"""Retain completed original surface work; complete review34 with an actual inventory read."""
import collections,csv,datetime,hashlib,json,os,pathlib,shutil
R=pathlib.Path('/workspace/scratch/5bf771930fc0');T=R/'TOME_II_B'
ME=pathlib.Path(__file__);csv.field_size_limit(1<<28)
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def ident(p):return {'bytes':p.stat().st_size,'sha256':sha(p)}
def write(p,obj):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
def copy(p,q,expected=None):
 if expected:assert ident(p)==expected,(str(p),ident(p),expected)
 assert not q.exists(),str(q)
 q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
 assert ident(p)==ident(q)
 return {'source':str(p),'destination':str(q.relative_to(T)),**ident(q)}
started=now()
assert (T/'records/CHECKPOINT27_V30_INTERRUPTION_AND_RELEASE_V1_20261206.json').is_file()
dest=T/'records/CH04_SURFACE_ZETA_CURRENT_RECONSTRUCTION_V1_20261206'
assert not dest.exists()
retained=[]
packets=[
 ('s1',R/'offline_exact_20261206/s1/post_return_20261206T2319Z/surface_zeta_flag_audit','FINAL_CENSUS_V1.json','aa03a64321afd80e09e3bb0e815fd5e62afe4e7afa4a1bb4d7b5279fd83f12e3'),
 ('s2',R/'offline_exact_20261206/s2/post_return_20261206T2319Z/surface_zeta_descent_audit','PACKET_CENSUS_V2.json','c2db9568b635e3f9a32d40c56f01a91cd797eb84a4c9053a5abb7e79568e41a4')]
for label,base,census,digest in packets:
 cp=base/census;assert sha(cp)==digest
 c=json.loads(cp.read_text());allowed=[]
 for e in c['files']:
  rel=e.get('path',e.get('name'));allowed.append(rel)
  retained.append(copy(base/rel,dest/label/rel,{'bytes':e['bytes'],'sha256':e['sha256']}))
 retained.append(copy(cp,dest/label/census));allowed.append(census)
 assert sorted(allowed)==sorted(p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_file())
v2=R/'offline_exact_20261206/fresh_surface_zeta_retention_v2_20261206T2327Z'
cp=v2/'intended_retention_census_v2.json'
assert sha(cp)=='03df846e52c15a16ac80183052508a6bd0ad5073f04e01cb11553e05a85c79dd'
c=json.loads(cp.read_text());excluded={x['workspaceRelativePath'] for x in c['excluded']}
for e in c['files']:
 rel=e['workspaceRelativePath'];assert rel not in excluded
 src=R/rel;which='v2' if src.is_relative_to(v2) else 'v1'
 base=v2 if which=='v2' else pathlib.Path(c['v1Root'])
 retained.append(copy(src,dest/'fresh'/which/src.relative_to(base),{'bytes':e['bytes'],'sha256':e['sha256']}))
for rel in c['selfExcludedButIntendedToRetain']:
 src=R/rel;retained.append(copy(src,dest/'fresh/v2'/src.relative_to(v2)))
assert len([x for x in retained if '/fresh/' in x['destination']])==47
san=json.loads((dest/'fresh/v2/source_opening_receipts_sanitized_v2.json').read_text())
def check_no_raw(x):
 if isinstance(x,dict):
  assert 'sourceMetadata' not in x
  for v in x.values():check_no_raw(v)
 elif isinstance(x,list):
  for v in x:check_no_raw(v)
check_no_raw(san)
assert not (dest/'fresh/v1/receipts/source_opening_receipts.json').exists()
rootstage=R/'offline_exact_20261206/root/post_return_20261206T2325Z'
for p in sorted(rootstage.rglob('*')):
 if p.is_file():retained.append(copy(p,dest/'root'/p.relative_to(rootstage)))
bundle=json.loads((rootstage/'root_surface_zeta_memory_bundle.json').read_text())
for key,obj in bundle['artifacts'].items():
 write(dest/'root_memory_objects'/f'{key}.json',obj)
 if 'body' in obj:
  p=dest/'root_readable'/f'{key}.md';p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('x',encoding='utf-8') as f:f.write(obj['body'])
 if 'code' in obj:
  p=T/'code'/f'{key.lower()}.js'
  with p.open('x',encoding='utf-8') as f:f.write(obj['code'])
  assert p.read_text()==obj['code']
  retained.append({'source':str(rootstage/'root_surface_zeta_memory_bundle.json')+'#'+key+'.code','destination':str(p.relative_to(T)),**ident(p)})
for p in sorted((dest/'fresh').rglob('*')):
 if p.is_file() and p.suffix in ('.py','.js','.cjs'):
  rel=p.relative_to(dest/'fresh')
  retained.append(copy(p,T/'code/CH04_SURFACE_ZETA_FRESH_20261206'/rel))
# This program itself is new performed code and is retained in its entirety.
if ME.resolve()!= (T/'code/ch04_surface_zeta_retain_and_review34_v1_20261206.py').resolve():
 retained.append(copy(ME,T/'code/ch04_surface_zeta_retain_and_review34_v1_20261206.py'))
inv=T/'INVENTORY.tsv'
with inv.open(newline='') as f:rows=list(csv.DictReader(f,delimiter='\t'))
assert len(rows)==9776
with (R/'source/index/ENTRIES_TOME.tsv').open(newline='') as f:source_ids=[x['eid'] for x in csv.DictReader(f,delimiter='\t')]
assert len(source_ids)==8436
assert [x['source_id'] for x in rows if x['source']=='index']==source_ids
snapshot=T/'records/PROGRESS_STATE_34.tsv'
with snapshot.open('x',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['row_id','source','source_id','printed_label','status'],delimiter='\t');w.writeheader()
 for row in rows:w.writerow({k:row[k] for k in w.fieldnames})
targets=[{k:x[k] for k in ['row_id','source_id','printed_label','status']} for x in rows if x['row_id'] in ['IDX-07311','IDX-07912','IDX-07309']]
review={'number':34,'memory_review_utc':bundle['artifacts']['ROOT_PROGRESS_REVIEW_34_MEMORY_ONLY_20261206']['actual_review_utc'],
 'actual_full_inventory_read_utc':now(),'inventory':ident(inv),'rows_read':len(rows),'original_index_rows_checked_in_order':8436,
 'snapshot':{'path':str(snapshot.relative_to(T)),**ident(snapshot)},'target_current_states':targets,
 'decision':'MOVEMENT: previously open prescribed-zeta construction and original-field Tate implication now have two written pre-comparison derivations, exact controls, corrected smooth-flag sieve and full exposed audits; public and source-method reconciliation still required.',
 'canonical_target_row_promotions':0,'consecutive_no_movement':0,'next_nominal_review_utc':'2026-12-07T00:15:00Z',
 'not_recounted':['geometric and Telegram004 closure counted in review33','later master publication','checker completion','packaging and restoration'],
 'no_chapter_admission':True,'ledger_scope':'Every current row and status is in the actual-read snapshot; prior memory review was explicitly partial.'}
write(T/'records/PROGRESS_REVIEW_34.json',review)
cp26=R/'checkpoint26_library_restore_20261206T2322Z/TOME_II_B_checkpoint_26.zip'
assert ident(cp26)=={'bytes':534199749,'sha256':'a232edcd585681b6235655b9ad437b6b98afd75d1fd7453d83b4c55467d42b31'}
assert os.getxattr(cp26,'user.library-file-id').decode()=='libfile_fde3_f-af05e2a978208191b58b4273d3fa93f6_c6789dc4b4d481919ad633aabe6d84d0'
write(dest/'CP26_RECOVERED_EXACT_BYTES_RECEIPT.json',{'actual_readback_utc':now(),'path':str(cp26),**ident(cp26),'library_file_id':os.getxattr(cp26,'user.library-file-id').decode(),'version':os.getxattr(cp26,'user.library-file-version').decode(),'helper_exit_code':0,'expected_digest_checked_by_helper':True,'new_library_save':False})
stamp=now()
text=f"""
## {stamp} — Prescribed zeta segment: current proof reconstruction and review 34

The target IDX-07311 now has two separate written statement-only reconstructions, frozen before exchange at22:41:31 and22:41:52 UTC. The main construction uses Weil restriction, a rational projective-space fiber, compatible first jets, a smooth ample flag, and proportional multidegrees. The decisive original-field Tate step is the invariant sum of conjugate pullbacks, primitive cross-term cancellation and norm descent. Root has actually read the full fresh proof and both exposed audits. Root controls:243 assertions/59 cases/26 adverse controls; exact medium-bound counterexample:5 checks; independent worker:3694 assertions/474 cases/2 adverse controls. The latter physical replay matches its original memory execution. These are finite controls, not substitutes for the proofs.

The qualitative smooth-flag sieve is repaired explicitly. Bucur--Kedlaya2012, Theorem1.2/Corollary2.2, uses a finite restriction space whose correct size is q^(kz); Lemma2.5's printed exponent and global bound have exact adverse examples. The corrected medium tail is O(q^(-R)); the fixed-ambient derivative argument gives a uniform polynomial(t) q^(-kappa t) high tail. No claim is made that every rate in the published theorem is refuted. Exact primary Stacks inputs for pi_1, coherent duality/vanishing, Kunneth, very ampleness and HRR were opened. A separate positive Koszul--Hilbert leading-term proof of p_g growth is retained.

The original target proof was first compared after these derivations. It uses a different two-stage route through a pointed surface and a prime-to-degree slope cover. Root wrote a separate derivation of the latter from its statement before reading its printed proof. IDX-07912 and the stronger fibration-with-section criterion IDX-07309 remain separately pending; no stronger fibration assertion is inferred from the current proof.

Review34 was first conducted in memory at23:15:44, explicitly without an inventory reread. Its actual full reread is now recorded in records/PROGRESS_REVIEW_34.json and PROGRESS_STATE_34.tsv:9776 rows, all8436 original index identities/order preserved. New target promotions:0. Counter remains0 because the main mathematical proof gate has decreased; geometric/004 publication and packaging were not counted again. Next nominal review00:15UTC. Chapter4 remains active and unadmitted; the tome is INCOMPLETE.

The interrupted v30 attempt was explicitly released. Its missing runtime carries no invented process exit, byte count or ZIP. The guard audit whose first retention failed is now retained exactly. The8998 supplied original files were restored and byte checked; current canonical masters/PDFs remained exact. CP26's exact saved bytes were recovered with their expected digest and identity, without saving a duplicate checkpoint. A mistaken metadata receipt containing external search excerpts is excluded from all packaging; its hash, the correction and a strictly sanitized citation receipt are retained. The mathematical files were unchanged by that correction.

Remaining gates: original-method reconciliation; full public theorem and auxiliary proofs; literature/credit/findings/notation reconciliation; actual printed-label check events; dual compilation and visual review. The accepted existing PDF pair remains the current public state.
"""
assert (T/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
for name in ['REPORT.md','TOME_PLAN.md','PROGRESS_LEDGER.md','OPEN_DECISIONS.md','TOME_II_B_checkpoint_27_out.md']:
 with (T/name).open('a',encoding='utf-8') as f:f.write(text)
how="""
\n## Prescribed finite zeta data: origin of the current methods

The original source statement was taken without its following proof. Root's first construction used large coprime extension degrees in a Weil restriction to supply enough low-degree points; the separate worker instead used a rational projective-space fiber after any extension having a point. Both independently used the Frobenius-invariant conjugate sum to avoid assuming Tate after base extension. The subsequent primary-source comparison exposed the finite-jet normalizer and medium-tail errors, which forced an explicit qualitative sieve repair. The full fixed-ambient high-tail audit shows why arbitrary previous equations do not invalidate uniformity. The independent Hilbert alternatives were written before sharing, and remove HRR from the geometric-genus-growth step. Only after these written arguments did root read the inherited prescribed-zeta proof and identify its distinct prime-to-degree cover route. Full chronological freezes, actual finite computations, source metadata, exposure declarations and exact body hashes are retained in CH04_SURFACE_ZETA_CURRENT_RECONSTRUCTION_V1_20261206.
"""
with (T/'records/HOW_THE_RUN_WORKED.md').open('a',encoding='utf-8') as f:f.write(how)
write(dest/'ROOT_RETENTION_AND_REVIEW_RECEIPT.json',{'actual_started_utc':started,'actual_completed_utc':now(),'retained':retained,'excluded_external_source_receipt':c['excluded'],'all_earlier_own_work_preserved':True,'review34':ident(T/'records/PROGRESS_REVIEW_34.json'),'mathematical_status':'INCOMPLETE; no new printed theorem/master promotion'})
print(json.dumps({'status':'PASS','completed_utc':now(),'retention_root':str(dest),'retained_records':len(retained),'inventory_rows_read':len(rows),'review':34,'new_target_promotions':0,'counter':0,'source_extract_excluded':True}))

