"""Preserve actual build2 and reflow its sole remaining overfull paragraph."""
from pathlib import Path
import datetime,difflib,hashlib,json,shutil
R=Path(__file__).resolve().parents[1]
D=R/'records/CH04_QUATERNIONIC_TYPESET_REPAIR_V2_20261206'
assert not D.exists()
D.mkdir()
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
names=['chapters/04_quaternionic_joint.tex','records/BUILD_REPORT.json']
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
    names += [stem+'.'+ext for ext in ('pdf','aux','log','bbl','blg','out','toc')]
    names += ['logs/'+stem+'_full_parallel_'+str(i)+'.txt' for i in range(1,6)]
    names += ['logs/bibtex_'+stem+'.txt']
kept=[]
for name in names:
    p=R/name
    if p.is_file():
        q=D/'before'/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
        assert p.read_bytes()==q.read_bytes()
        kept.append({'path':name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
for p in sorted(Path('/tmp/tome_quaternionic_public_build2_20261206T2002Z/runtime').iterdir()):
    assert p.is_file()
    q=D/'actual_build2_runtime'/p.name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    assert p.read_bytes()==q.read_bytes()
p=R/'chapters/04_quaternionic_joint.tex'
before=p.read_text()
old='In a nondegenerate Hermitian space, split the subspace into\na nondegenerate part and its radical. Adding hyperbolic partners\nfor the radical gives'
new='Let $A$ be a subspace of a nondegenerate Hermitian space.\nChoose a nondegenerate complement to its radical. Adjoin hyperbolic\npartners for the radical to obtain'
assert before.count(old)==1
after=before.replace(old,new)
(D/'JOINT_PARAGRAPH.diff').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='build2',tofile='build3')))
p.write_text(after)
(D/'REPAIR_RECORD.json').write_text(json.dumps({'started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'before_overflows_each_edition_above_2pt':[4.4139],'preserved':kept,'after_source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'scope':'Only the Hermitian subspace paragraph is reflowed. Formula and mathematical content are unchanged.','build3':'pending','visual_review':'pending'},indent=2)+'\n')
print(json.dumps({'record':str(D/'REPAIR_RECORD.json'),'preserved':len(kept),'after_source_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}))
