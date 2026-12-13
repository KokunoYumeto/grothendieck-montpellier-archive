from c2_38_i import *
from hashlib import sha256
import fitz
p=B/'chapters/38_cells.tex'
d=A/'C2_XV_ORD'
def rows(s):return read(d/(s+'_candidate.tsv'))
for x in rows('INVENTORY'):
 v=ixr[x['row_id']];assert v['source_id']==x['source_id']and not v['status'] and x['statement']in c,x['row_id']
 x['checks']=(v['checks']+' '+x['checks']).strip()
 x['credited_to']=x['credited_to'].replace('SA32 agent b, 27','SA32 agent b, '+y+', 27')
 v.update(x);new.append(v)
for x in rows('PRINTED'):
 assert x['statement'] in c
 inv.append(x)
 i=int(x['place'].split('.')[-1]);l=x['printed_label']
 level='r' if i in (1,2,8,9) else 'o'
 scope.append('|'.join([l,level,x['reason']]))
 findings.append('- 38.'+str(i)+' ['+l+'] '+x['reason'])
for v,n in [(ti,'SOURCE_TIERS'),(mc,'METHOD_CREDITS'),(ev,'CHECK_EVENTS'),(pr,'PROVENANCE')]:v.extend(rows(n))
for v,f in [(pr,'locators'),(mc,'locator')]:
 for z in v:
  if z[f]=='I Proposition 7.2(i) pp.29–30':z[f]='I Proposition 7.2(i) p.47, proof pp.49–50'
for z in [*pr,*mc]:
 for f in ('sources','precedent'):
  if f in z:z[f]=z[f].replace('When does Ind commute with diagram formation?, arXiv:2307.06664v2',r'When does Ind_κ(C^I) ≃ Ind_κ(C)^I?, arXiv:2307.06664v2')
check('par:size13-finite','SGA4IAction','The strict-generation source is I Proposition 7.2(i) p.47, proof pp.49–50. Corrected the locator in the text and both live credit tables. Earlier readings retained in the old checkpoint.')
check(1,'C2_XV_ORD/controls.py','Coordinator repeated all tests. Byte-identical output including 6,427 pairs of squares, two generator tests and 1,222 relabelling tests.',typ='computation or formal certificate')
p0='par:xv-group'
par=r'''\paragraph{The single-object test.}
\label{par:xv-group}
There is an even smaller example for the Hom estimate,
given in the commentary on XV, p.~19, and draft T35 by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Let every level be the category with one object and
endomorphism group \(G\). Every filtered diagram has a
colimit there. Transport from a fixed term to another
through a common successor, inverting the second arrow.
Two choices agree by taking a common further successor
and equalizing parallel arrows. This gives a trivialization
of the diagram, so the Hom functor of the unique object
preserves the colimit. Every span has a pushout, since
its legs are isomorphisms. Constant one-term presentations
give the filtration starting at \(\aleph_0\).

From the arrow \(g\) to \(h\) there is an isomorphism
with components \(1,hg^{-1}\). Thus \(C_1=1\), but
\(|G|\) may be any infinite cardinal, for instance by
taking a free abelian group. Even for one generator the
attaching squares are indexed by \(G\), since the upper
edge determines the lower. All these cells are invertible,
so the resulting object stays at the same level.
The vector space example is needed to see actual growth.
A nontrivial such groupoid has no binary coproduct of
its object with itself. The two components of a map out
of a proposed coproduct cannot be chosen independently.
'''
c=c.replace(r'\subsection{The number of isomorphism',par+'\n'+r'\subsection{The number of isomorphism')
c=c.replace('For the transfinite construction in a cocomplete category see',r'''In a locally presentable category Beke
\cite[Proposition~1.3, pp.~6--7]{Beke2000}
indexes the coproduct by actual squares.
For the transfinite construction in a cocomplete category see''')
credit(1,'Beke2000 — Tibor Beke, Sheafifiable homotopy model categories','Beke','Proposition 1.3 pp.6–7 of preprint','The coproduct in the usual construction uses every lifting square.')
ms(p0,'XV, Proposition 3.1 p.19, (3.8), scan 145','The single-object calculation tests the use of an orbit count in a fixed Hom set. '+y+' gave it in DER_XV-a and T35.')
ai(p0,'T35 and DER_XV-a, XV3-015','One object has all arrows in one orbit but arbitrarily large Hom. The attachment itself is invertible.')
txt=par.split('}\n',2)[-1].strip()
import c2_38_i
c2_38_i.c=c
closed('T35',p0,'The draft gives the coproduct construction and the one-object test. The groupoid does have pushouts of spans. The field example shows actual growth and the new systems show that even the orbit estimate fails.',[1,2,3,6,7,8,9,'par:xv-two-counts'],qual,'T35, 157-4 scans 125–153, DER_XV-a XV3-015 and records/C2_XV_ORD/COMPARISON.md.',txt)
for n in (2594,3300):ixr['B-%05d'%n]['printed_components']+='; '+p0
t=sorted(inv[-9:],key=lambda z:int(z['place'].split('.')[-1]));assert [z['printed_label']for z in t]==[k(i) for i in range(1,10)];inv[-9:]=t
ti[-9:]=sorted(ti[-9:],key=lambda z:[k(i)for i in range(1,10)].index(z['printed_label']))
def switch(ch,old,new):
 p=B/'chapters'/(ch+'.tex');u=p.read_text();assert u.count(old)==1,old
 if '--apply'in sys.argv:p.write_text(u.replace(old,new))
switch('36_lifting','monomorphisms are closed under transfinite composition.',r'''monomorphisms are closed under transfinite composition
and pushout. For pushout stability one can first push out
in presheaves, where the assertion holds at each object,
and then apply left exact sheafification
\cite[II, Theorems~3.4 and 4.1, pp.~234--236]{SGA4IIXV}.''')
switch('ordinary_counit','colimits are exact objectwise. Hence monomorphisms are generated',r'''colimits are exact objectwise. Pushouts of monomorphisms
stay monic by the quotient formula for pushouts of modules,
applied in each degree. Hence monomorphisms are generated''')
switch('36_lifting',r'''Curien \cite[Proposition~2.4''',r'''There is a shorter route from \(C\cap l(F)\subseteq W\)
to strong saturation. Use the dual of Quillen's
Lemma~1.5.1 \cite[pp.~67--69]{QuillenLinear33}.
For a map inverted by localization take a map of cofibrant
replacements using a lift against the trivial fibration
of the target. Extend to a map of fibrant replacements
using the trivial cofibration of the source. Both objects
are now bifibrant. The two comparison squares preserve
invertibility in the localization and reflect weakness by
cancellation. Factor the new map as a cofibration followed
by a trivial fibration. The middle object is again bifibrant,
being cofibrant by the first factor and fibrant by the second.
The cofibration is inverted, so the dual lemma puts it in
\(l(F)\). Thus it is weak, as required. This argument uses
the lemma before the closedness hypothesis of Quillen's
Proposition~1.5.1.

Curien \cite[Proposition~2.4''')
switch('37_squares',r'\begin{proposition}[Pasting after',r'''For spaces with given homotopies, the pasting theorem is
Mather's Lemma~12 \cite[\S1, p.~225, and pp.~231--233]{MatherXIV}.
He replaces one leg by a fibration and compares the two
successive pullbacks. Here one must first arrange compatible
representatives of the common edge of two ordinary squares.

\begin{proposition}[Pasting after''')
switch('cofibrations_families','Theorem~1.7, pp.~8--9, and Proposition~1.15, p.~13','Theorem~1.7, pp.~8--10, and Proposition~1.15, p.~12')
for z in pr:
 if 'thm:po35-model'in z['statement']:z['locators']=z['locators'].replace('Theorem~1.7, pp.~8--9, and Proposition~1.15, p.~13','Theorem~1.7, pp.~8--10, and Proposition~1.15, p.~12')
check('thm:po35-model','Beke2000','The preprint proof of Theorem 1.7 ends on p.10, and Proposition 1.15 is on p.12. Corrected the live page references.')
for l,ref,name,loc,rem in [
('prop:xiii-projective','SGA4IIXV — J.-L. Verdier, SGA 4 II','Verdier','II Theorems 3.4 and 4.1, pp.234–236','Left exactness of the left adjoint gives closure of sheaf monomorphisms under cobase change.'),
('thm:xiii-countable','QuillenLinear33 — Daniel Quillen, Homotopical Algebra','Quillen','Lemma 1.5.1 pp.67–69','The shorter proof of strong saturation applies the dual lemma to a cofibration between bifibrant objects. C2_Q_MORE/GATES.md, separate reader blind31, '+y+'.'),
('prop:xiv-paste','MatherXIV — Michael Mather, Pull-backs in Homotopy Theory','Mather','§1 p.225 and Lemma 12 pp.231–233','Pasting for spaces with given homotopies. The conclusion after forgetting representatives needs a separate coherence argument.'),
('thm:dlc37-realization','Beke2000 — Tibor Beke, Sheafifiable homotopy model categories','Beke','Proposition 1.12 and proof pp.11–12','The module case has pushout stability by the component quotient, in addition to the three printed hypotheses.'),
('prop:xiii-projective','Beke2000 — Tibor Beke, Sheafifiable homotopy model categories','Beke','Proposition 1.12 and proof pp.11–12','For sheaves one also has pushout stability since sheafification is left exact.')]:
 credit(l,ref,name,loc,rem)
 pr[-1]['statement']='Proposition 36.17 (Free tests and the two Kan adjoints) [prop:xiii-projective]' if l=='prop:xiii-projective'else next(z['statement'] for z in pr[:-1]if z['statement'].endswith('['+l+']'))
 mc[-1]['status']='Primary source checked in supplementary pass on Chapters 24, 36 and 37.'
if '--apply'in sys.argv:
 p.write_text(c)
commit('Attachments')
