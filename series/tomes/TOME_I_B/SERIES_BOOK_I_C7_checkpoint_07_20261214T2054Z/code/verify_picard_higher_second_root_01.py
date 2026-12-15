#!/usr/bin/env python3
"""Read-only root comparison of the fresh higher-dimensional Picard dossier."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import difflib,json,re,subprocess,sys
import sympy as sp

B=Path(__file__).resolve().parents[1]
BASE=B.parents[1]
R=B/'records'
P=R/'independent/PICARD_HIGHER_DIMENSION_SECOND_REVIEW_03'
W=BASE/'work/root_picard_higher_second_verification_01'
W.mkdir(exist_ok=True)
checked={}
def digest(p):return sha256(p.read_bytes()).hexdigest()
def bind(p,expected=None,size=None):
    p=p.resolve()
    assert p.is_file(),p
    actual=digest(p)
    assert expected is None or actual==expected,(p,expected,actual)
    assert size is None or p.stat().st_size==size,p
    checked[str(p)]={'path':str(p),'bytes':p.stat().st_size,'sha256':actual}
def resolve(s):
    p=Path(s)
    return p if p.is_absolute() else BASE/p

first=R/'PICARD_HIGHER_FIRST_ROOT_VERIFICATION_01.json'
bind(first,'7243ce402c49c01ad927fcf8e28e0ee88d5dd2f63fa8a20e674c89f17c57802f')
for item in json.loads(first.read_text())['bindings']:
    bind(resolve(item['path']),item['sha256'],item['bytes'])

for phase,expected,manifest_key,manifest_name in [
    ('FINAL_FREEZE.json','94bceb3a2ef1a77e651b55b27f591da4b78587d9618ba45de263fa4c67d2c1e0','manifest_sha256','SHA256SUMS'),
    ('POST_FREEZE.json','7d1c76fd689577b5504a59f3f0214763a5c9393fc453c70c9d498250f50fb84c','post_manifest_sha256','POST_SHA256SUMS')]:
    seal=P/phase;bind(seal,expected)
    data=json.loads(seal.read_text())
    bind(P/manifest_name,data[manifest_key])
    for name,value in data['payload_sha256'].items():bind(P/name,value)
    for line in (P/manifest_name).read_text().splitlines():
        value,name=line.split('  ',1)
        bind(P/name,value)

for item in json.loads((P/'SOURCES_HASHES.json').read_text()):
    bind(Path(item['path']),item['sha256'])
for item in json.loads((P/'POST_REPLAYS_RESULTS.json').read_text())['bindings']:
    bind(Path(item['path']),item['sha256'],item['bytes'])

delta=(P/'INITIAL_FINAL.diff').read_text()
lines=delta.splitlines(keepends=True)
old=(P/'INITIAL.md').read_text().splitlines(keepends=True)
target=(P/'FINAL.md').read_text().splitlines(keepends=True)
regenerated=''.join(difflib.unified_diff(old,target,fromfile=lines[0][4:].strip(),
                                        tofile=lines[1][4:].strip()))
assert regenerated==delta
out=[];cursor=0;i=2;hunks=added=removed=0
while i<len(lines):
    match=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[i])
    assert match,lines[i]
    old_start,old_count,new_start,new_count=[int(match[1]),int(match[2] or 1),int(match[3]),int(match[4] or 1)]
    start=old_start-1 if old_count else old_start
    assert start>=cursor
    out.extend(old[cursor:start]);cursor=start
    assert len(out)==(new_start-1 if new_count else new_start)
    consumed=produced=0;hunks+=1;i+=1
    while i<len(lines) and not lines[i].startswith('@@ '):
        line=lines[i];i+=1
        if line.startswith(' '):
            assert old[cursor]==line[1:]
            out.append(old[cursor]);cursor+=1;consumed+=1;produced+=1
        elif line.startswith('-'):
            assert old[cursor]==line[1:]
            cursor+=1;removed+=1;consumed+=1
        elif line.startswith('+'):
            out.append(line[1:]);added+=1;produced+=1
        else:raise AssertionError(line)
    assert consumed==old_count and produced==new_count
out.extend(old[cursor:]);assert out==target

replays=[]
for program,saved,expected_count in [('CHECKS.py','CHECKS_RESULTS.json',22),
                                     ('POST_REPLAYS.py','POST_REPLAYS_RESULTS.json',20)]:
    fresh=W/(program+'.replay.json')
    assert not fresh.exists(),fresh
    proc=subprocess.run([sys.executable,str(P/program),'--output',str(fresh)],
                        cwd=BASE,capture_output=True,text=True)
    assert proc.returncode==0,(program,proc.stdout,proc.stderr)
    new=json.loads(fresh.read_text());old_result=json.loads((P/saved).read_text())
    assert new['all_passed'] and new['number_of_controls']==expected_count
    for result in (new,old_result):result.pop('utc')
    assert new==old_result,(program,'changed mathematical result')
    replays.append({'program':str(P/program),'summary':json.loads(proc.stdout),
                    'all_values_equal_to_frozen_result_except_actual_time':True,
                    'fresh_result_sha256':digest(fresh)})

# Root independently checked the blowup charts before reading the fresh FINAL;
# this record is written afterwards and does not backdate that reconstruction.
# Over the algebraic closure, the chart t=v^p*w has Cartier fibre v^p*w=0.
# Localizing at (v) makes w invertible; the residue algebra has length p.
length_controls=[]
for prime in (2,3,5,7):
    mult_v=sp.zeros(prime)
    for j in range(prime-1):mult_v[j+1,j]=1
    assert mult_v**prime==sp.zeros(prime) and mult_v**(prime-1)!=sp.zeros(prime)
    assert mult_v.rank()==prime-1
    length_controls.append({'characteristic':prime,'basis_exponents':list(range(prime)),
                            'generic_length_on_exceptional_component':prime,
                            'multiplication_rank':mult_v.rank()})
m,p=sp.symbols('m p',integer=True,positive=True)
# On D=P(O_L+O_L(-p)): h^2=0, h*xi=1, xi^2=-p.
ruled_pairing=sp.Matrix([[0,1],[1,-p]])
pullback_h=sp.Matrix([1,0]);ample=sp.Matrix([m,1])
assert (pullback_h.T*ruled_pairing*ample)[0]==1
assert (ample.T*ruled_pairing*ample)[0]==2*m-p
assert sp.expand((m-p)+p*(pullback_h.T*ruled_pairing*ample)[0])==m
assert sp.expand((m-p)+(pullback_h.T*ruled_pairing*ample)[0]-m)==1-p
assert (pullback_h.T*ruled_pairing*pullback_h)[0]==0

# Verify all bound frozen files are unchanged after the read-only replays.
for item in list(checked.values()):bind(Path(item['path']),item['sha256'],item['bytes'])
report={
    'verified_at_utc':datetime.now(timezone.utc).isoformat(),
    'status':'PASS','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; SERIES_BOOK_I / TOME_I_B',
    'reasoning_effort':'not exposed; not inferred',
    'bindings':list(checked.values()),'binding_count':len(checked),
    'fresh_initial_final_diff':{'regenerated_difflib_unified_diff':True,'applied_exactly':True,
                              'hunks':hunks,'added':added,'removed':removed},
    'replays':replays,
    'root_geometric_multiplicity_controls':{'chart':'t=v^p*w',
        'geometric_cycle':'[A]+p[D]','length_controls':length_controls,
        'D_pairing':str(ruled_pairing),'correct_first_degree':str(m),
        'unweighted_error':str(1-p),'bilinear_square':1},
    'reading_scope':'Root read both complete proof states of the fresh reader, its sources/approaches/exposures, the complete POST and its code and journals. The actual diff is read by the exact controller, regenerated and applied; both complete endpoint texts were read separately. First higher proof and placement already fully read in earlier root control.',
    'geometry_scope':'Proof of the blowup cycle and ruled-surface description is by geometric reconstruction, not inferred from the finite length matrices. These controls test its resulting identities and reject omission of multiplicity.',
    'controller_incident':'First attempt incorrectly assumed the fresh diff had been produced by GNU diff. That differs in matching choices from the actual difflib patch. The assertion stopped before any replay/output or central mutation. Exact regeneration with difflib and complete in-memory application now both pass; no author file changed.',
    'central_admission':False,'strict_movement_added':0,
    'code_sha256':digest(Path(__file__)),
}
target=R/'PICARD_HIGHER_SECOND_ROOT_VERIFICATION_01.json'
with target.open('x') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':digest(target),
                  'bindings':len(checked),'diff':report['fresh_initial_final_diff'],
                  'replayed_controls':42}))
