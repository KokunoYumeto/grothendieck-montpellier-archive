"""Persist authored post-freeze root work with actual relocation times."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

R=Path(__file__).resolve().parents[1]
copies=[
 ('/tmp/ch04_s1_scope_expansion_root_initial_20261206.md','records/derivations/ch04_s1_scope_expansion_root_initial_20261206.md'),
 ('/tmp/ch04_s1_scope_expansion_root_initial_20261206.json','records/CH04_S1_SCOPE_EXPANSION_ROOT_INITIAL_FREEZE_20261206.json'),
 ('/tmp/ch04_s1_general_fibration_root_initial_20261206.md','records/derivations/ch04_s1_general_fibration_root_initial_20261206.md'),
 ('/tmp/ch04_s1_general_fibration_root_initial_20261206.json','records/CH04_S1_GENERAL_FIBRATION_ROOT_INITIAL_FREEZE_20261206.json'),
 ('/tmp/ch04_surface_strictness_controls_20261206.py','code/ch04_surface_strictness_controls_initial_20261206.py'),
 ('/tmp/CH04_SURFACE_STRICTNESS_CONTROLS_20261206.json','records/CH04_SURFACE_STRICTNESS_CONTROLS_INITIAL_20261206.json'),
]
items=[]
for source,target in copies:
 p=Path(source);q=R/target;data=p.read_bytes();assert not q.exists(),q
 q.write_bytes(data);assert q.read_bytes()==data
 items.append({'original_path':source,'path':target,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'actual_relocation_utc':datetime.now(timezone.utc).isoformat()})
keys=['root_surface_strictness_second_initial_review_memory_20261206','root_surface_strictness_inherited_comparison_memory_20261206','root_surface_strictness_full_verification_review_memory_20261206','root_c4b_program_review_memory_20261206']
memory=[]
for key in keys:
 p=R/'records/memory_observations'/(key+'.json');data=p.read_bytes()
 memory.append({'path':str(p.relative_to(R)),'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
receipt={'physical_persistence_utc':datetime.now(timezone.utc).isoformat(),'unchanged_copies':items,'memory_observations_now_physically_present':memory,'chronology':'Initial freeze and review times in the copied records are historical observations. This receipt gives actual later in-tree persistence. Historical pending flags are not silently rewritten.','source_storage':'Only authored analysis, code and computed results; no raw external source bodies.'}
p=R/'records/CH04_POSTCHECKPOINT20_ROOT_PERSISTENCE_20261206.json';assert not p.exists();p.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'physical_persistence_utc':receipt['physical_persistence_utc'],'copied':len(items),'memory_records':len(memory)},indent=2))
