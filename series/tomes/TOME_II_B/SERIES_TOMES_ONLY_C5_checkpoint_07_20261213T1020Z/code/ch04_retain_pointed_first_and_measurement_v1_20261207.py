"""Retain frozen authored proofs and bounded textual compression evidence."""
from pathlib import Path
import datetime,hashlib,json,shutil
B=Path('/workspace/scratch/5bf771930fc0');R=B/'TOME_II_B'
def ident(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def retain(src,dst):
 assert not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst);assert ident(src)==ident(dst)
 return {'source':str(src),'path':str(dst.relative_to(R)),**ident(dst)}
P=B/'offline_exact_20261207/pointed_fibration_fresh_20261207T000942Z'
D=R/'records/CH04_POINTED_FIBRATION_FRESH_REPROOF_V1_20261207';assert not D.exists()
expected={'FIRST_FREEZE_PROOF.md':'d129d11bdbdc754eeceeee73dbe139317814616acd11553203f53c487f49fda4',
 'SOURCE_CHECKED_PROOF.md':'7593d1a80fc5b3efcbc89b3d4ff9cda3c42022b2fd607ca288b11e32a4aeab18',
 'PROVENANCE_AND_EXPOSURE.md':'6f59af51aefa14629ace7203f74bfa09164b10a6cc6e2edb275c5fcc3b325589',
 'INPUT_B_DOCUMENTARY_BINDING.md':'09e24574df131d0730cf4364cb46ed27cd6eadf9b36915e603e5811fd5ebcbe7',
 'FINAL_READBACK_AND_CENSUS.json':'8069200ef3b18d942e61c78db319024cdf8f4e5cfe5019121005ad953eae2947'}
assert len(list(P.iterdir()))==5
rows=[]
for name,digest in expected.items():
 assert ident(P/name)['sha256']==digest;rows.append(retain(P/name,D/name))
receipt={'actual_retained_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,
 'root_read_scope':'Full first proof and provenance; entire source-checked delta against first proof; full input-B binding. Root first inherited-corollary proof exposure00:31:37.084875 UTC, after root first derivation00:07:48 and separate proof freeze00:16:58.',
 'dependency':'The independently reconstructed prescribed-zeta theorem, not the inherited zeta proof which itself used this pointed criterion.',
 'current_status':'Independent mathematical reconstruction retained; exposed comparison/public printing not yet complete; no inventory or event promotion.',
 'root_exact_controls':'records/CH04_POINTED_FIBRATION_ROOT_CONTROLS_V1_20261207.json'}
(D/'ROOT_RETENTION_AND_READ_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
M=Path('/tmp/tome_checkpoint27_fixed_tar_measurement_v1_retry2_20261207T0013Z')
MD=R/'records/CHECKPOINT27_FIXED_TAR_MEASUREMENT_SOURCE_REVIEW_V1_20261207/actual_retry2_runtime';assert not MD.exists()
names={'BOTH_EXACT_ORIGINAL_REPRODUCTIONS_PASS.json','FAILED_MEASUREMENT.json','MEMORY_PREREQUISITES_PASS.json','PLAN_AND_VERSIONS.json','ACTUAL_EXECUTION.json','PRE_EXECUTION.json','stderr.txt','stdout.txt'}
mr=[]
for p in sorted(M.rglob('*')):
 if p.is_file() and p.name in names:
  assert p.stat().st_size<=128*1024;p.read_text(encoding='utf-8');mr.append(retain(p,MD/p.relative_to(M)))
assert len(mr)==44
(MD/'RETENTION_RECEIPT.json').write_text(json.dumps({'actual_retained_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':mr,'large_streams_and_raw_TARs_not_copied':True,'status':'Both original reproductions and CP24-16 valid; fresh16 invalid partial after actual exit-9; no cause asserted.'},indent=2)+'\n')
print(json.dumps({'pointed_files':len(rows),'measurement_text_files':len(mr),'actual_completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}))
