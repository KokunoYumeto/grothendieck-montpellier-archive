from c2_ch36 import *
D=A/'C2_XVI_OPEN'
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS']
iv,ev,pr,mc,fl,ti=t=tables(*names);old=list(map(len,t))
c=(B/'chapters/45_descent.tex').read_text();main=B/'TOME.tex'
ms=numbered(c);assert len(ms)==7
u={m[3]:m for m in ms}
sc=[];fnd=[];mp=main.read_text();additions=[]
for n,m in enumerate(ms,1):
 nr='45.'+str(n); k=m[3];t0=next(x for x in ti if x['printed_label']==k)
 rows=[x for x in pr if x['statement'].endswith('['+k+']')]
 assert rows,k
 for x in rows:
  if nr not in x['statement']:x['statement']=m[1].capitalize()+' '+nr+' ('+m[2]+') ['+k+']'
  assert nr in x['statement'],x['statement']
 status='proved' if n not in [1,3]else'false as stated, with the counterexample and the corrected statement'
 kind='o'if n in [1,3,6]else'r'
 basis=t0['basis'];ref=' / '.join(dict.fromkeys(x['sources']+' '+x['locators']for x in rows))
 adds=dict(row_id='B-PRINTED-C2-'+nr.replace('.','-'),source='printed statement',source_id=k,kind=m[1],statement=m[4].strip(),place='Chapter 45, '+nr,printed_label=k,status=status,checks=who+' with section writers and coordinating comparisons at '+now+'. '+t0['search_record'],credited_to='At the stated scope, '+who+'. '+ref,reason=basis,processing_state='Checked at stated scope.',source_title=m[2],printed_components=k)
 assert all(x['row_id']!=adds['row_id']for x in iv)
 additions.append(adds)
 sc.append('|'.join([k,kind,basis.replace('\n',' ')]));fnd.append('- '+nr+' ['+k+'] '+status.capitalize()+'. '+basis)
iv.extend(additions)
ev.extend([
make('ce:xvi-transfer','records/C2_XVI_OPEN/checks.py','computation or formal certificate','Direct enumeration of maps over the fork gives 1,0,1,1. The two copies prevent any weak comparison to the identity. The five-element model also passes with either corrected detector.'),
make('cor:xvi-absolute-eight','records/C2_XVI_OPEN/INDEPENDENT.md','targeted proof check','Restrict A or B to a minimum class before using the Brown implication. Each class has identities and a factorization. C on the minimal Grothendieck class gives C on perfect maps by the ordinary split comparison. No relative assumption at V.'),
make('lem:xvi-bounded','records/C2_XVI_LIMITS/run2.out','computation or formal certificate','Coordinator repeated the tests including 729 comparisons with 513 false positives, 499 maps and 21 intermediate factorizations. Output identical.'),
make('par:xvi-five','records/C2_XVI_CC/run2.out','computation or formal certificate','The four pairs of truth values, the distinct logical control and 709 finite presheaf tests repeated with identical output.'),
make('par:xvi-two-units','records/C2_XVI_FIB/fib.tex','targeted proof check','On a fixed finite support, cutting the first segment keeps the terminal endpoint. Relative A at t then compares the entire pullbacks. Sequential closure by itself cannot replace relative A, as seen on two components.')])
findings=r'''Under the absolute comma axiom a split fibration may
pass every contractible-base test and still fail on a
homotopy equivalence. A disjoint point changes the answer
in Counterexample~\ref{ce:xvi-base-change} on
p.~\pageref{ce:xvi-base-change}. Nevertheless each of
the eighteen conditions of XVI forces the same dichotomy
by restriction to the minimum class
(p.~\pageref{cor:xvi-absolute-eight}). Separate replacements
of the objects in a slice do not transfer the comparison
of all weak maps between them, even for ordinary
equivalences (p.~\pageref{ce:xvi-transfer}).

The path projection reduces the two colimit tests to perfect
maps (p.~\pageref{prop:xvi-perfect-colimits}). At a fixed
infinite bound, generation can be checked by enlarging
bounded subcategories (p.~\pageref{lem:xvi-bounded}).
For a projection construction preserving that bound and
filtered colimits and fixing maps to a point, the test
on all fibres transfers the same bound from categories
to arrows and back (p.~\pageref{thm:xvi-fibre-size}).
The application to XVI, Lemma~5.5, needs a separate
hypothesis for the restriction to connected categories
(p.~\pageref{cor:xvi-perfect-size}).

'''
mp=mp.replace('% C2 END FINDINGS',findings+'% C2 END FINDINGS')
print(old,list(map(len,t)))
if '--apply'in sys.argv:
 update(*zip(names,t));write(D/'PRINTED.tsv',additions)
 main.write_text(mp);insert_scopes('\n'.join(sc));add('NEW_FINDINGS.md','## Chapter 45. What the axioms of XVI determine\n\n'+'\n'.join(fnd))
 add('DECISIVE_STEPS.md','## XVI. Absolute fibration tests\n\nSee records/C2_XVI_OPEN/INDEPENDENT.md, BASE_OTHER.md and checks.py, and records/C2_XVI_FIB. The connected test omits integral degree one, restored by adding a disjoint point. Cutting the path support needs the relative axiom to globalize from T/t. In the transfer example the fork projection is cartesian without a section. One must also exclude weak comparisons with the identity. The two copies ensure this by the number of components.')
