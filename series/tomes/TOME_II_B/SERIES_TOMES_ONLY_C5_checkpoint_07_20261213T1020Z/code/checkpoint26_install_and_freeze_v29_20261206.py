"""Install reviewed sources, retain final work, and establish the actual root freeze."""
from pathlib import Path
import csv,datetime,hashlib,json,os,shutil
R=Path(__file__).resolve().parents[1]
P=R/'records/CHECKPOINT26_V29_REVIEWED_SOURCE_PACKET_20261206'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def ident(p):return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':sha(p)}
params=json.loads((P/'ROOT_EXECUTION_PARAMETERS_V29_R2.json').read_text())
handoff=json.loads((P/'FINAL_SOURCE_HANDOFF_V29.json').read_text())
freeze_path=R/params['freeze_receipt_relative_path'];assert not freeze_path.exists()
assert datetime.datetime.now(datetime.timezone.utc)>=datetime.datetime.fromisoformat('2026-12-06T20:14:53+00:00')
installed=[]
for row in handoff['sources']:
 n=Path(row['path']).name;source=P/'code'/n;dst=R/'code'/n
 assert source.stat().st_size==row['bytes'] and sha(source)==row['sha256'] and not dst.exists()
 shutil.copy2(source,dst);assert sha(dst)==row['sha256'];installed.append(ident(dst))
history=R/'records/history/CHECKPOINT26_CP25_BASELINE_V29_20261206/PACKAGE_MANIFEST_CHECKPOINT25.json'
assert not history.exists();history.parent.mkdir(parents=True,exist_ok=True)
manifest=R/'PACKAGE_MANIFEST.json'
assert manifest.stat().st_size==1765150 and sha(manifest)=='7494a53160e710f45f162f1532577bb674c6596b7294cf4ee60ab7ab8fc95305'
shutil.copy2(manifest,history);assert sha(history)==sha(manifest)
# These four newly authored files were physically paused before execution; retain them too.
source=R.parent/'offline_exact_20261206/s2/post_checkpoint26/geometric_exact_controls_v1'
target=R/'records/THIRD_OUTAGE_RETAINED_20261206/s2/post_checkpoint26/geometric_exact_controls_v1'
specs=[('PROTOCOL_BEFORE_EXECUTION_V1.md',4243,'116c9a80d7d0e5ae2dec96b5d2cdc40c1dd0a0ac76adc5db68f46abf886ea512'),('INPUT_V1.json',583,'2e1f1ff272a2a1d82bc1131a07c97b3a3d7fd54ec33fb0f689b1b832fc513516'),('code/geometric_exact_controls_v1.py',12382,'8538811a67b5a2d96bce975eb9eda840a85c079198f283c198ef7e99b7a58977'),('PRE_EXECUTION_FREEZE_RECEIPT_V1.json',613,'7dd87e2a95748be18d1ce84021a98a793b1b89528e8d81ba8e1e614b4346d9e6')]
assert {str(p.relative_to(source)) for p in source.rglob('*') if p.is_file()}=={x[0] for x in specs}
retained=[]
for name,size,digest in specs:
 p=source/name;q=target/name;assert p.stat().st_size==size and sha(p)==digest and not q.exists()
 q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q);assert sha(q)==digest;retained.append(ident(q))
masters={}
for name,expected in params['root_supplied_latest_master_guards'].items():
 p=R/name;assert p.stat().st_size==expected['bytes'] and sha(p)==expected['sha256'];masters[name]=ident(p)
masters['LITERATURE.tsv']=ident(R/'LITERATURE.tsv');assert masters['LITERATURE.tsv']['sha256']=='1a35d9096d2993df239a5a55c822d6db1d99e5ae9683b188657715410fee570f'
gate=R/'records/CH04_QUATERNIONIC_PUBLIC_BUILD3_ACCEPTANCE_V2_20261206/VISUAL_AND_BUILD_ACCEPTANCE.json'
g=json.loads(gate.read_text())
for edition in ['TOME','TOME_WITH_HIS_TEXT']:
 key='TOME' if edition=='TOME' else 'TOME_WITH_HIS_TEXT'
 if key not in g['editions']:key='reader'
 expected=g['editions'][key]
 assert sha(R/(edition+'.pdf'))==expected['pdf_sha256']
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
archive=Path(params['freeze_template']['archive']);runtime=archive.parent/'runtime';prep=Path(params['preparation_directory'])
assert not archive.parent.exists() and not prep.exists()
runtime.mkdir(parents=True);prep.mkdir(parents=True)
capacity={str(p):os.statvfs(p).f_bavail*os.statvfs(p).f_frsize for p in [archive.parent,prep]}
assert capacity[str(archive.parent)]>=535822336+160*1024*1024
assert capacity[str(prep)]>=160*1024*1024
review={'reviewed_utc':now(),'source_scope':'Root read the complete schema, concrete execution recipe and parameters, both complete reciprocal reviews, all50 bounded control outcomes, the independent capacity comparison, final source handoffs and preparer main implementation. Full changed-definition/unchanged-AST and complete cold-source reviews are separately performed by the two same-model workers. Root does not claim an additional full fresh line-by-line source reading.','source_identities':installed,'schema_sha256':sha(P/'SCHEMA_CONTRACT_V29.md'),'verifier_review_sha256':sha(P/'verifier_review/INDEPENDENT_VERIFIER_AND_RECIPROCAL_SOURCE_REVIEW_V29.md'),'producer_reciprocal_review_sha256':sha(P/'review/RECIPROCAL_VERIFIER_V29_SOURCE_REVIEW.md'),'producer_controls':20,'independent_verifier_controls':30,'virtual_transport_scope':'Only the original nonlogical CP25 encoding is physically omitted; all196 original members and the entire exact original compressed encoding must reconstruct and pass independent full EOF. Every logical file and prior proof/log/PDF history remains.','preserved_abandoned_packets':['records/CHECKPOINT26_V27_REVIEWED_UNEXECUTED_PACKET_20261206','records/CHECKPOINT26_V28_UNEXECUTED_MEASUREMENTS_20261206'],'new_preexecution_work_retained':retained,'new_geometric_controls_executed':False,'actual_capacity_before_production':capacity,'authorization':'Proceed under the concrete stable freeze. No preparation, fit, archive, verification, cold replay or save success is inferred.'}
rp=R/'records/CHECKPOINT26_ROOT_SOURCE_REVIEW_V29_20261206.json';assert not rp.exists();rp.write_text(json.dumps(review,indent=2)+'\n')
note='''\n\n### Checkpoint26 exact representation decision — '''+now()+'''\n\nThe successor format retains every logical file, proof, log, old PDF and abandoned preparation. The original CP25 text encoding was explicitly transport-only, so it may be represented virtually only if all196 original members and the complete original5,819,464 compressed bytes are reconstructed exactly and independently decoded through EOF. Its192 nonmaster entries are immutable captured leaves; the four old masters are exact COPY/LITERAL reconstructions from CP24. Current master/PDF recipes have bounded acyclic immutable bases. This decision changes storage representation only and authorizes no deletion of logical work or weakening of identity/source/EOF checks. The original CP25 ZIP stays unchanged and is not nested. Both reviewed physical encodings will be written outside the deliverable tree. The delayed checkpoint awaits these required exact size and reconstruction gates; no future success is claimed.\n'''
for name in ['OPEN_DECISIONS.md','REPORT.md']:
 with (R/name).open('a') as f:f.write(note)
freeze=dict(params['freeze_template'])
freeze.update(format='checkpoint26-v29-root-actual-stable-freeze-v1',operator='/root',frozen_utc=now(),previous_durable_save_utc='2026-12-06T19:29:53+00:00',pause_scope='All canonical and owned staging filesystem writes paused through actual preparation, archive construction, independent full archive/frozen/source verification and bounded cold replay. Read-only and in-memory activity permitted. Root alone creates the one authorized logical index; actual logs are external.',worker_pause_observed={'s1':'2026-12-06T20:49:19.168144+00:00','guard':'2026-12-06T20:52:29.790566+00:00','s2':'2026-12-06T20:53:17+00:00'},source_review=ident(rp),programs=installed,logger=ident(R/'code/checkpoint25_run_gate_v1_20261206.py'),runtime_directory=str(runtime),full_verification_receipt=str(runtime/'verification.stdout'),cold_replay_output=str(archive.parent/'COLD_REPLAY_RESULT.json'),actual_masters=masters,actual_state={'inventory':9764,'check_events':18770,'library_links':147,'literature':230,'original_index_rows':8436,'admitted_chapters':[1,2,3],'active_unadmitted_chapter':4,'tome_status':'INCOMPLETE','public_gate':ident(gate),'review31_actual_utc':'2026-12-06T20:33:24.850968+00:00','consecutive_no_movement':0,'next_review_scheduled_utc':'2026-12-06T21:15:00+00:00','geometric_full_proposed_proofs_retained':True,'geometric_application_admitted':False},new_checkpoint_created_or_saved=False)
freeze_path.write_text(json.dumps(freeze,indent=2)+'\n')
print(json.dumps({'freeze':ident(freeze_path),'frozen_utc':freeze['frozen_utc'],'archive':str(archive),'runtime':str(runtime),'preparation_directory':str(prep),'capacity':capacity,'source_review':ident(rp),'programs':installed},indent=2))
