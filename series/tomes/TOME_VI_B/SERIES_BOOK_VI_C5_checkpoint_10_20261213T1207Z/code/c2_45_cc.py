from c2_ch36 import *
D=A/'C2_XVI_CC'
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS']
iv,ev,pr,mc,fl=t=tables(*names);old=list(map(len,t))
ix={x['row_id']:x for x in iv}
path=B/'chapters/45_descent.tex'
c=src('XVI_CC','interlines.tex').replace(r'''On the other p.~16 (scan~290) the interline reads
\emph{ou lemme des 5}. The numeral belongs to the name
of the lemma. The axiom is numbered \(6\).''',r'''On the other p.~16 (scan~290) the interline names
the Five Lemma. The numeral belongs to this name.
Reading it as an earlier number for the axiom would
confuse it with the test on components on scan~282.
The axiom here is numbered \(6\).''')
assert 'ou lemme'not in c
c=c.replace('A dash means that the conclusion only tests identities.',r'''A dash means that the conclusion only tests identities.''')
lim=src('XVI_LIMITS','limits.tex')
assert len(numbered(lim))==4
f=path.read_text();assert 'sec:xvi-cubes'not in f
dec=[]
for n,a in zip(names,t):
 for x in read(D/(n+'_candidate.tsv')):
  if n=='INVENTORY':
   y=ix[x['row_id']];assert not y['status'] and x['source_id']==y['source_id']
   y.update(x)
   k=y['printed_label'];assert r'\label{'+k+'}'in c
   w=c.split(r'\label{'+k+'}',1)[1].split(r'\paragraph{')[0].strip()
   if y['row_id']=='B-03522':
    y['reason']='The superseded reading at K157-4-19 S2 and SA32-200888 takes the 5 to be a possible variant axiom number. '+y['reason']
    y['status']='false as stated, with the counterexample and the corrected statement'
   y['statement']=w;y['checks']+=' Coordinator, '+who+', '+now+'.'
   dec.append(y)
  else:
   if n=='PROVENANCE':
    x['names']=x['names'].split()[-1];x['checked_by']+=' and coordinator, '+who
   if n=='READING_FLAGS' and x in a:continue
   a.append(x)
for k,r0,kind,msg in [
 ('par:xvi-descent','XVI_OPEN/COORDINATOR.md','targeted proof check','Theorem 12 on the eight tests has relative hypotheses. Use only its positive ordinary case here and reduce the forward implication to absolute tests at the minimum reference in cor:xvi-absolute-eight. The two statements of uniqueness and the exclusion of totality are unchanged.'),
 ('par:xvi-five','XVI_CC/interlines.tex','targeted proof check','In Q, the three unchanged conditions mean 6a sends i to j, 6b is vacuous, 6c sends j to i. In the opposite substitution it is the first implication that is vacuous. The Five Lemma heading has no effect on the numbering.'),
 ('par:xvi-brown','XVI_CC/interlines.tex','targeted proof check','The dual uses right and left conventions in the right order. For presheaves each simplex of the category of elements is determined by a base chain and one final element, hence the nerve preserves pushouts and monomorphisms here.'),
 ('par:xvi-later','XVI_CC/interlines.tex','targeted proof check','The later sketch adds the relative axiom. Retain E:RESIDUE:B.10 as open under the bare assumption, with the relative case settled.'),
 ('thm:xvi-fibre-size','XVI_OPEN/FILTERED_FIRST.md','independent re-proof','Separate derivation for fibre detection with an ordinal sweep through the objects. Under the chosen path convention P(e) is terminal. With a general Q the key condition is Q(X→e) isomorphic to X→e. A separate comparison justifies the stronger sequential method.'),
 ('lem:xvi-bounded','XVI_OPEN/FILTERED_FIRST.md','targeted proof check','Arbitrary filtered closure requires constructing a bounded good filtered subdiagram with equality witnesses. Start with a nonempty set of indices even for the empty prescribed piece. Generate a bounded subcategory from the set image before enlarging.'),
 ('thm:xvi-fibre-size','XVI_OPEN/checks.py','computation or formal certificate','Alternating successes for two points of the base with singleton fibres at the colimit. A common later good stage cannot be required at a successor.'),
 ('ce:xvi-transfer','XVI_OPEN/INDEPENDENT.md','targeted proof check','Detector in the initial pentagon note also inverts maps to the top. Either enlarge the class as in the chapter, or set the value there to a three-element set, as in the control. Both break B. Also checked a different Cat example, using integer translations.'),
 ('ce:xvi-base-change','XVI_OPEN/BASE_OTHER.md','targeted proof check','Independent variant after learning the degree-two idea, using integral first homology modulo torsion on pairs of distinct components. The same missing odd generator.'),
 ('ce:xvi-base-change','XVI_OPEN/checks.py','computation or formal certificate','6,084 additive cocycle comparisons. The integer class 1 lifts for degree one and fails for degree two.')]:
 ev.append(make(k,'records/C2_'+r0,kind,msg))
assert len(dec)==4
print(old,list(map(len,t)))
if '--apply'in sys.argv:
 update(*zip(names,t));write(D/'DECISIONS.tsv',dec)
 for n,a,l in zip(names,t,old):
  if len(a)>l:write(D/('APPLIED_'+n+'.tsv'),a[l:])
 path.write_text(f.rstrip()+'\n\n'+c+'\n\n% XVI FIBRATION SECTION\n\n'+lim+'\n')
 add('DECISIVE_STEPS.md','## The cube letters and simultaneous fibres\n\nFor XVI, 3.1 the identity slot in Q and in the other cube changes, giving opposite directions. See records/C2_XVI_CC. The bounded generation step takes the colimit of an interleaved sequence, allowing an intermediate index for each point. In records/C2_XVI_OPEN/checks.py two fibres alternate between size one and size two with constant transitions. Requiring their success at the same intermediate index would be false. See FILTERED_FIRST.md and FILTERED_COMPARISON.md there.')
