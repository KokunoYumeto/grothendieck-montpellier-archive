#!/usr/bin/env python3
"""Exposed root comparison: rebuild all matrices, then use an earlier character.

No dense elimination is repeated. Completeness follows from the already frozen
root character multiplicity, independently of the positive majorant criterion.
"""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction as F
from collections import Counter
from itertools import permutations, product
from math import factorial, prod, gcd
from hashlib import sha256
import ast, gzip, json, sys, stat
sys.dont_write_bytecode = True
B = Path(__file__).resolve().parents[1]
R = B / 'records'
A = R / 'independent/GCT_CHARACTER_KERNEL_EXTRA_HW_33'
OUT = R / 'derived/GCT_EXTRA_HW33_ROOT_COMPARISON_36'
OUT.mkdir(parents=True, exist_ok=False)
started = datetime.now(timezone.utc).isoformat()

def binding(p):
    return {'path': str(p), 'bytes': p.stat().st_size,
            'sha256': sha256(p.read_bytes()).hexdigest(),
            'mode': oct(stat.S_IMODE(p.stat().st_mode))}

def dump(name, x):
    p = OUT / name
    assert not p.exists()
    p.write_text(json.dumps(x, ensure_ascii=False, indent=2) + '\n')
    p.chmod(0o444)
    return binding(p)

exposure = {'recorded_at_utc': started,
    'status': 'targeted exposed root verification, not an independent re-proof',
    'known_before_program': 'Root read the report33 and schemas, knows dimensions11559/1/rank1 and coordinate341=-351/500000. Root computed the character multiplicity1 and majorant0 for d6,nu554 before learning the result33. Reader32 INITIAL has now announced its large witness numbers, but no reader32 file has been opened for this computation.',
    'method': 'Own earlier quadruplet basis and derivations, full sparse matrix comparison, exact annihilation and image. Completeness from own earlier character formula and proved cap n>=nu1; no use of the majorant criterion for completeness, no dense rational elimination repeated.',
    'central_admission': False, 'strict_progress_units': 0}
dump('EXPOSURE_BEFORE_DATA_READ.json', exposure)
manifest = json.loads((A / 'CONTROL33.manifest.json').read_text())
bindings = []
for item in manifest['files']:
    p = A / item['path']; got = binding(p)
    assert got['bytes'] == item['bytes'] and got['sha256'] == item['sha256']
    assert p.stat().st_mode & 0o222 == 0
    bindings.append(got)
seal = json.loads((A / 'CONTROL33.seal.json').read_text())
for key in ['report', 'manifest', 'exact_result']:
    e = seal[key]
    p = Path(e['path'])
    if not p.is_absolute(): p = A / p
    assert binding(p)['sha256'] == e['sha256'] and p.stat().st_size == e['bytes']
rawp = A / 'controls/targeted_3_5_6_16554/bases_and_matrices.json.gz'
exactp = A / 'controls/targeted_3_5_6_16554/exact_result.json'
raw = json.loads(gzip.decompress(rawp.read_bytes()))
exact = json.loads(exactp.read_text())
geometry = B / 'code/verify_gct_padded_geometry_root_01.py'
tree = ast.parse(geometry.read_text())
nodes = [x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name in ['exponent_vectors', 'symmetric_basis']]
gn = {'product': product}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(geometry), 'exec'), gn)
s,n,d,nu = 3,5,6,(5,5,4)
weight = (n*d-sum(nu),*nu)
basis = gn['symmetric_basis'](n,d,weight)
def tailmon(mon): return tuple(sorted(tuple(f[1:]) for f in mon))
def frozenmon(mon): return tuple(tuple(f) for f in mon)
own_tail = [tailmon(m) for m in basis]
other = [frozenmon(m) for m in raw['source_basis']]
other_index = {m:i for i,m in enumerate(other)}
assert len(basis)==len(other)==len(other_index)==11559
assert set(own_tail)==set(other)
colmap = [other_index[m] for m in own_tail]
other_H = {int(i):F(c) for i,c in exact['complete_HW_basis'][0]}
H = [other_H.get(i,F(0)) for i in colmap]
assert any(H) and len(exact['complete_HW_basis'])==1
assert all(x.denominator==1 for x in H)
assert gcd(*(abs(int(x)) for x in H if x))==1
matrices = {}
total_nz = 0
for op, label in enumerate(['E01','E12','E23']):
    target = list(weight); target[op]+=1; target[op+1]-=1
    tb = gn['symmetric_basis'](n,d,tuple(target))
    ti = {m:i for i,m in enumerate(tb)}
    target33 = [frozenmon(m) for m in raw['target_bases'][label]]
    index33 = {m:i for i,m in enumerate(target33)}
    assert len(index33)==len(tb) and set(index33)==set(tailmon(m) for m in tb)
    rowmap = [index33[tailmon(m)] for m in tb]
    rows = [dict() for _ in tb]
    for col,mon in enumerate(basis):
        for f,count in Counter(mon).items():
            if f[op+1]:
                new = list(f); new[op]+=1; new[op+1]-=1
                nxt = list(mon); nxt.remove(f); nxt.append(tuple(new))
                row = rows[ti[tuple(sorted(nxt))]]
                row[col] = row.get(col,0)+count*f[op+1]
    count_nz = 0
    for i,row in enumerate(rows):
        translated = {colmap[j]:c for j,c in row.items()}
        saved = {int(j):int(c) for j,c in raw['raising_matrices'][label][rowmap[i]]}
        assert translated==saved
        assert sum(c*H[j] for j,c in row.items())==0
        count_nz+=len(row)
    total_nz+=count_nz
    matrices[label] = {'target_basis': tb, 'row_permutation_to33': rowmap,
        'rows': [[[j,c] for j,c in sorted(row.items())] for row in rows],
        'number_of_columns': len(basis), 'number_of_rows':len(tb),
        'nonzero_entries':count_nz,'all_entries_equal_after_permutations':True,
        'every_rational_HW_equation_zero':True}
    print(json.dumps({'operator':label,'rows':len(tb),'nonzero_entries':count_nz}),flush=True)
assert total_nz==94470
target_weight = (s*d-sum(nu),*nu)
rb = gn['symmetric_basis'](s,d,target_weight)
target_index = {tailmon(m):i for i,m in enumerate(rb)}
target33 = [frozenmon(m) for m in exact['restriction_target_basis']]
target33_index = {m:i for i,m in enumerate(target33)}
assert len(rb)==len(target33)==914 and set(target_index)==set(target33_index)
diag, im = [], [F(0)]*len(rb)
saved_diag = {int(a):(int(b),F(c)) for a,b,c in exact['restriction_diagonal']}
for j,mon in enumerate(basis):
    value=F(1)
    for f in mon:
        if f[0]<n-s: value=F(0);break
        value*=F(factorial(s)*factorial(f[0]),factorial(n)*factorial(f[0]-n+s))
    diag.append(value)
    if value:
        t=target_index[own_tail[j]]; u=target33_index[own_tail[j]]
        assert saved_diag[colmap[j]]==(u,value)
        im[t]+=H[j]*value
    else: assert colmap[j] not in saved_diag
saved_image = {int(i):F(c) for i,c in exact['restricted_HW_images'][0]}
for i,m in enumerate(rb): assert im[i]==saved_image.get(target33_index[tailmon(m)],F(0))
assert any(im) and sum(bool(c) for c in im)==276

# Recompute the finite character from Newton power traces, not a saved total.
def parts(k, cap=None):
    if k==0: yield ()
    else:
        for x in range(min(k,cap or k),1-1,-1):
            for p in parts(k-x,x): yield (x,)+p
classes=[];ambient=F(0)
for cycles in parts(d):
    z=prod(a**b*factorial(b) for a,b in Counter(cycles).items())
    h=[1]; powers=[]
    for k in range(1,nu[0]+3):
        powers.append(sum(a for a in cycles if k%a==0)-1)
        t=sum(powers[i-1]*h[k-i] for i in range(1,k+1))
        assert t%k==0;h.append(t//k)
    terms=[]
    for p in permutations(range(3)):
        sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        degrees=[nu[i]-i+p[i] for i in range(3)]
        terms.append({'permutation':list(p),'degrees':degrees,'sign':sign,
            'integer_term':sign*prod(h[a] if a>=0 else 0 for a in degrees)})
    trace=sum(t['integer_term'] for t in terms);ambient+=F(trace,z)
    classes.append({'cycles':list(cycles),'z':z,'power_traces':powers,
        'standard_series':h,'alternant_terms':terms,'trace':trace,'contribution':str(F(trace,z))})
oldp=R/'GCT_CHARACTER_KERNEL_SMALL_ROOT_32.json'
old=json.loads(oldp.read_text())
oldcase=next(t for t in old['controls'] if t['d']==6 and t['nu']==list(nu))
oldclasses={tuple(t['cycles']):t for t in oldcase['all_ambient_classes']}
for row in classes:
    before=oldclasses[tuple(row['cycles'])]
    for key in ['z','standard_series','alternant_terms','trace','contribution']:
        assert row[key]==before[key]
assert ambient==oldcase['stable_ambient']==1 and n>=nu[0]
assert sum(weight)==n*d and all(weight[i]>=weight[i+1] for i in range(3))
data={'parameters':{'s':s,'n':n,'d':d,'lambda':weight,'nu':nu},
    'weight_basis':basis,'source_permutation_to33':colmap,'raising':matrices,
    'primitive_HW_vector_in_root_order':[[i,str(c)] for i,c in enumerate(H) if c],
    'restriction_target_basis':rb,'restriction_diagonal_in_root_order':[str(x) for x in diag],
    'entire_image_in_root_order':[str(x) for x in im], 'all_character_classes':classes}
rawout=OUT/'ROOT_COMPLETE_DATA.json.gz'
with gzip.open(rawout,'wt') as f:json.dump(data,f,separators=(',',':'))
rawout.chmod(0o444)
summary={'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
    'status':'PASS','central_admission':False,'strict_progress_units':0,
    'exposure':exposure,'manifest_bindings':bindings,
    'manifest':binding(A/'CONTROL33.manifest.json'),'seal':binding(A/'CONTROL33.seal.json'),
    'root_geometry_program':binding(geometry),'prior_root_character':binding(oldp),
    'program':binding(Path(__file__)),'data':binding(rawout),
    'weight_dimension':len(basis),'matrix_positions':sum(t['number_of_rows']*len(basis) for t in matrices.values()),
    'matrix_nonzero_entries':total_nz,'all_zero_entries_included_by_full_bases':True,
    'all_raising_equations_verified':sum(t['number_of_rows'] for t in matrices.values()),
    'ambient_character':int(ambient),'HW_dimension':1,'restriction_rank':1,'restriction_kernel_dimension':0,
    'completeness_proof':'The proved stable character model applies at n=nu1=5. The independently recomputed S6 invariant multiplicity is1. The nonzero primitive vector is killed exactly by every raising row. It therefore spans the entire HW. Its complete weighted restriction has276 nonzero entries. This proof does not use u=0 or the modular rank reported by33.',
    'character_classes':len(classes),'alternant_terms':6*len(classes),
    'source_program33_executed':False,'modular_elimination_repeated':False,
    'all_manifest_inputs_still_unchanged':True}
for before in bindings: assert binding(Path(before['path']))==before
record=R/'GCT_EXTRA_HW33_ROOT_VERIFICATION_36.json'
assert not record.exists();record.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');record.chmod(0o444)
OUT.chmod(0o555)
print(json.dumps({'status':'PASS','record':binding(record),'ambient':int(ambient),'HW_dimension':1,'restriction_rank':1}),flush=True)
