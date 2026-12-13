from c2_source48 import *
import os
g=Path('input/005')
a=B/'records/C2_005'
a.mkdir(exist_ok=True)
assert digest(g/'final/agent_b_code_seventh_checks.py')==next(t.split()[0]for t in (g/'SHA256SUMS.txt').read_text().splitlines() if 'seventh' in t)
l=[]
for v in (g/'SHA256SUMS.txt').read_text().splitlines():
 h,f=v.split();f=f.lstrip("*")
 p=g/f
 assert digest(p)==h
 if 'checkpoint_01' in f:assert (g/'final'/p.name).read_bytes().startswith(p.read_bytes())
 l.append(dict(file=f,sha256=h,bytes=p.stat().st_size,checked='yes',prefix_of_final='yes'if 'checkpoint_01'in f else 'final'))
write(a/'FILES.tsv',l)
raw=subprocess.check_output([sys.executable,g/'final/agent_b_code_seventh_checks.py'],env={**os.environ,'PYTHONHASHSEED':'0'})
assert b'[2, 24, 386, 6200]' in raw and b'{1: 1, 2: 23, 3: 363}'in raw and raw.count(b'H1,H2 dimensions 0 0')==2
(a/'seventh.out').write_bytes(raw)
inv,ev=tables('INVENTORY','CHECK_EVENTS')
m=[]
for x in inv:
 if x['source_id'] not in ix:continue
 y=ix[x['source_id']]
 for f in ('mathematical_checks.md','seventh_checks.py'):
  if f in str(y):
   m.append(dict(row=x['row_id'],key=x['source_id'],file=f,at=y['proof_at'],printed_label=x['printed_label'],status=x['status']))
write(a/'TARGETS.tsv',m)
z={x['row_id']:x for x in inv}
items={
2528:'B-10, lines 162–165. The cells of CP-infinity in dimensions at least four preserve the calculation through degree three, by even cellular grading. Pi three is lost. This confirms the single counterexample. It does not imply strictness at every degree. Retain the separate low-degree hypotheses.',
2534:'B-11, lines 166–173. With a fixed D the two transformations to the product with D contract the nerve. The passage does not prove filteredness. Interchange restricts the proposed group example to abelian groups. The separate equalizer obstruction and proof in Chapter 34 stand.',
2550:'B-12, lines 174–183. The cellular matrix has determinant 5 minus 6. The suspension of the acyclic presentation complex is contractible. In the second square both maps out of the space collapse. Their homotopy pushout is its suspension. This confirms the failed reverse implication and leaves forward gluing untouched.',
2554:'B-13, lines 184–191. The initial object contracts the full opposite two-size category. Two-term cochains would give nonzero first cohomology. The C2 ranks 1,23,363 give zero in degrees one and two, as the independent longer argument requires. They alone do not settle higher degrees.',
2559:'B-14, lines 192–197. Relabel the two common arrows as the equator. The two cones give a sphere, and evaluation at their common source prevents the proposed product. No inference against the actual-product theorem follows.',
2561:'B-15, lines 198–201. The missing centre has empty slice. The boundary comparison ends at the generated cosieve, and the corner obstruction uses the suspension of a sphere. This confirms the base case. The simultaneous replacements require the additional argument now printed.',
2614:'B26, lines 327–340. The connected equivalence example is precisely the second argument of cor:wk27-old. An open equivalence inclusion contains each missing object by the sieve condition, hence equals the whole. Adding a point breaks preservation for the chaotic pair. This corroborates the stated separation under the weak axioms only. Keep the additional assumptions for XV 9.1. Add the exact project comparison at that second site on the next proof pass.',
2621:'B29, lines 383 to end. The join of n+1 pairs is an n-sphere, and adjoining two incomparable maxima suspends it. For n=0 the intersection is disconnected. Otherwise its nth group survives. This agrees with the failure of reverse detection and has no adverse effect on forward gluing.'}
for n in (2553,2555,2558,2554,3086,3104,3105):
 x=z['B-%05d'%n]
 assert 'seventh_checks' in str(ix[x['source_id']]),x['source_id']
 items[n]=items.get(n,'')+' The supplied agent b program was rerun with its original code. Addition distinguishes the cosets for 2,3,4,6. Both additive maps out of C2 occur. Its line displaying the three quotient classes is a literal list, not a test. Identifying the two zero representatives and no others gives three classes directly. The actual normalized chain and product tests pass for both groups. No change to the conclusion.'
ad=[]
for n,text in items.items():
 x=z['B-%05d'%n]
 ad.append(make(x['printed_label'],x['source_id'],'targeted proof check','C2 message 005. SA32 final, agent b. '+text+' See records/C2_005.'))
write(a/'CHECK_EVENTS.tsv',ad)
if '--apply' in sys.argv:
 assert len(ev)==8759
 update(('CHECK_EVENTS',ev+ad))
print(len(m),len(ad),len(ev)+len(ad))
