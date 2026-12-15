#!/usr/bin/env python3
"""First higher-dimensional Picard packet: integrity and two matrix controls."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re, subprocess
import sympy as sp

B=Path(__file__).resolve().parents[1]
ROOT=B.parents[1]
R=B/'records'
P=R/'independent/PICARD_REDUCED_CLOSEDNESS_REVIEW'
checked={}
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bind(p,size=None,expected=None):
    assert p.is_file(),p
    actual=digest(p)
    assert size is None or p.stat().st_size==size,p
    assert expected is None or actual==expected,p
    key=str(p.relative_to(ROOT))
    checked[key]={'path':key,'bytes':p.stat().st_size,'sha256':actual}
def resolve(s,parent):
    p=Path(s)
    return p if p.is_absolute() else ROOT/p if p.parts[0]=='SERIES_BOOK_I' else parent/p

# Every existing individual author seal, including the preserved earlier phases.
for p in P.rglob('*.seal.json'):
    q=json.loads(p.read_text());bind(p)
    bind(resolve(q.get('file',q.get('path')),p.parent),q['bytes'],q['sha256'])
for phase in ('HIGHER_DIMENSION','HIGHER_PLACEMENT'):
    p=P/phase/'FREEZE_MANIFEST.json';q=json.loads(p.read_text());bind(p)
    for a in q['files']:bind(resolve(a['path'],p.parent),a['bytes'],a['sha256'])

diffs=[]
for phase,final,diffname in [('HIGHER_DIMENSION','RESEARCH.md','INITIAL_RESEARCH.diff'),
                             ('HIGHER_PLACEMENT','REPORT.md','INITIAL_REPORT.diff')]:
    oldfile=P/phase/'INITIAL.md';newfile=P/phase/final
    patch=(P/phase/diffname).read_text();lines=patch.splitlines(keepends=True)
    proc=subprocess.run(['diff','-u','--label',lines[0][4:].rstrip('\n'),
                         '--label',lines[1][4:].rstrip('\n'),str(oldfile),str(newfile)],
                        capture_output=True,text=True)
    assert proc.returncode==1 and not proc.stderr and proc.stdout==patch
    old=oldfile.read_text().splitlines(keepends=True);new=newfile.read_text().splitlines(keepends=True)
    i=2;cursor=0;out=[];hunks=plus=minus=0
    while i<len(lines):
        m=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[i]);assert m,lines[i]
        start=int(m[1])-1;assert start>=cursor
        out.extend(old[cursor:start]);cursor=start;i+=1;hunks+=1
        while i<len(lines) and not lines[i].startswith('@@ '):
            line=lines[i];i+=1
            if line.startswith(' '):assert old[cursor]==line[1:];out.append(old[cursor]);cursor+=1
            elif line.startswith('-'):assert old[cursor]==line[1:];cursor+=1;minus+=1
            elif line.startswith('+'):out.append(line[1:]);plus+=1
            else:raise AssertionError(line)
    out.extend(old[cursor:]);assert out==new
    diffs.append({'phase':phase,'regenerated_GNU_diff':True,'applied_exactly':True,
                  'hunks':hunks,'added':plus,'removed':minus})

# The three component classes are h,e,u, with e^2=-1 and u^2=1.
# Gluing on the common curve forces the coefficient of u to be -b.
component_pairing=sp.diag(1,-1,1)
gluing=sp.Matrix([[1,0],[0,1],[0,-1]])
pairing=gluing.T*component_pairing*gluing
assert pairing==sp.diag(1,0)
m=sp.symbols('m',integer=True,positive=True)
polarization=sp.Matrix([m,-1,1])
linear=polarization.T*component_pairing*gluing
assert linear==sp.Matrix([[m,0]])
assert pairing.nullspace()==[sp.Matrix([0,1])]
exceptional=sp.Matrix([0,1,-1])
assert exceptional==gluing*sp.Matrix([0,1])
quadric_gluing=sp.Matrix([[1],[1]])
quadric_pairing=quadric_gluing.T*sp.eye(2)*quadric_gluing
assert quadric_pairing==sp.Matrix([[2]])
quadric_linear=sp.ones(1,2)*quadric_gluing
assert quadric_linear==sp.Matrix([[2]]) and quadric_linear.nullspace()==[]

# A deliberately wrong gluing sign changes the ample covector and must fail.
wrong_gluing=sp.Matrix([[1,0],[0,1],[0,1]])
wrong_linear=polarization.T*component_pairing*wrong_gluing
assert wrong_linear!=linear
report={'verified_at_utc':datetime.now(timezone.utc).isoformat(),
        'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I / TOME_I_B; /root',
        'reasoning_effort':'not exposed; not inferred','status':'PASS',
        'bindings':list(checked.values()),'binding_count':len(checked),'diffs':diffs,
        'matrix_controls':{'blowup_pairing':str(pairing),'blowup_first_degree':str(linear),
                           'blowup_radical':[str(a) for a in pairing.nullspace()],
                           'exceptional_restriction':str(exceptional),
                           'quadric_pairing':str(quadric_pairing),'quadric_first_degree':str(quadric_linear),
                           'wrong_gluing_covector':str(wrong_linear),'wrong_sign_rejected':True},
        'reading_scope':'Root read INITIAL and complete RESEARCH, complete higher placement report and post-freeze precision, exposure and approach logs, source inventories. Diff checked by exact regeneration and application; no claim to have read every URL notice in exhaustive indices.',
        'matrix_scope':'Arithmetic of geometrically established component intersections only; not a proof of Picard geometry.',
        'central_admission':False,'strict_movement_added':0,
        'independent_second_reconstruction':'Running from statements only; not yet available.',
        'code_sha256':digest(Path(__file__))}
target=R/'PICARD_HIGHER_FIRST_ROOT_VERIFICATION_01.json'
with target.open('x') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':digest(target),'bindings':len(checked),'diffs':diffs}))
