"""One-time Chapter 37 admission. Execute from SERIES_BOOK_VI_C2 workspace."""
from c2_ch36 import *
d=A/'C2_XIV';q=A/'C2_Q_BLIND';u=A/'C2_COHERENT_BLIND'
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','SOURCE_TIERS','METHOD_CREDITS','READING_FLAGS']
items=tables(*names);inv,ev,pr,ti,mc,fl=items;orig=[len(x)for x in items]
ixr={x['row_id']:x for x in inv}
assert len(ti)==1600
c=(B/'chapters/37_squares.tex').read_text()
parts=[None]+[m.groups() for m in numbered(c)];assert len(parts)==10
k=lambda i:parts[i][2] if isinstance(i,int)else i
scope=[];findings=[];new=[]
y='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
a='Alexander Grothendieck'
e='Matthias Künzer, Jean Malgoire and Georges Maltsiniotis'
g='Moritz Groth';h='Mark Hovey';t='Sean Tull'
def check(i,src,body,worker='coordinator',typ='targeted proof check'):
 ev.append(make(k(i),src,typ,body,worker))
def credit(i,key,name,loc,why,role='uses'):
 info='Historical AI contribution. 'if name==y else 'Primary source. '
 pr.append(dict(statement='Chapter 37 ['+k(i)+']',role=role,names=name,sources=key,locators=loc,new_and_whose=why,read=info+'See records/C2_XIV/REVIEW.md, source tables and the book at '+k(i)+'.',checked_by=who+', coordinator',checked_at=now))
 mc.append(dict(label=k(i),precedent=key,locator=loc,method=why,status=info+'Checked for this use, Chapter 37. See records/C2_XIV.'))
 check(i,key,'Comparison with '+name+', '+loc+'. '+why)
def ms(i,loc,why):credit(i,'GrothendieckDerivateursXIV',a,'Montpellier 157-4, '+loc,why)
def ai(i,loc,why,key='DER_XIV'):credit(i,key,y,loc,why,'AI antecedent')
ms(1,'108, 110 and 112','The two inclusions and their common image. The two zero conditions identify the image and give the requested comparison, which need not be invertible.')
credit(1,'Groth2013',g,'Proposition 3.17 p.352','The pointed adjunction gives the degree formula adjacent to the fibre calculation.')
ms(2,'XIV pp.3–8, scans 119–124','The cube, groupoid and Hom conclusions. The reverse implication of the Hom test uses the source corner.')
credit(2,'XIVEditors',e,'XIV pp.3–4, editorial note','The three-face condition suffices for the top square.')
ai(2,'10 November 2026, XIV p.3, cube argument','Reversing the order of pasting gives the fourth-component assertion from the first three rules.')
ms(3,'XIV pp.3–7, scans 119–123','Completion and comparison for a fixed cospan.')
credit(3,'KrauseFlat37','Henning Krause','§1 p.6 before Proposition 1.12','Weak kernel convention. A minimal weak pullback need not represent the cone functor on its own.')
ai(3,'10 November 2026, XIV p.7','Comparison with an existing product and reduction by a diagonal. The proof adds the monic case and the local graph criterion.')
credit(4,'TullPhasesXIV',t,'Remark 2.7 and Definition 3.1 p.5','Quotient by trivial automorphisms. Here naturality moves representatives through the whole pasting rectangle.')
ai(4,'Current statement-only check, records/C2_Q_BLIND/CART_NO_PRODUCTS.md','Independent construction and representative comparison by the same model. The proof treats cancellation and both orientations.','C2_Q_BLIND')
credit(5,'TullPhasesXIV',t,'Examples 3.5 and 3.6 p.6 and Remark 2.7 p.5','Vector spaces modulo scalars and group actions. The tests here concern distinct lifts, missing products and the additional transitivity condition for phased limits.')
ms(6,'XIV pp.1 and 8, scans 117 and 124','Ordinary isomorphism class of a coherent pullback. Keep composition distinct from cancellation.')
credit(6,'Groth2013',g,'Lemma 1.9 pp.324–325, Proposition 1.20 and Lemma 1.21 pp.329–330, Definition 3.9 p.347 and Proposition 3.13 p.350','Use fullness twice, first for the common edge and again for witnesses in the category of arrows. The cited pasting law is coherent.')
credit(6,'QuillenLinear33','Daniel Quillen','Covering homotopy corollary p.20','Lifting representatives of cospan morphisms makes the two triangles commute strictly.')
credit(6,'ChristensenFranklandXIV','J. Daniel Christensen and Martin Frankland','Proposition 6.11 pp.17–18','Related triangle criterion with two prescribed differentials. Its triangulation is unnecessary for the present proof.','compares')
ai(6,'10 November 2026, XIV postface pp.8–9','Application of arrow comparison at two levels. The present proof specifies the actual rectangle of representatives.')
repl='par:xiv-replacement'
credit(repl,'XIVEditors',e,'Postface p.7','The cube over a replaced cospan with one fibration.')
credit(repl,'Hovey1999',h,'Theorem 5.2.5, proof of Lemma 5.2.6 pp.125–127 and Lemma 1.1.12 pp.6–7','Mixed Reedy construction and Brown comparison. The proof checks the constant functor and the right proper variant separately.')
ai(repl,'10 November 2026, XIV postface p.7','The mixed cospan degrees keep the untouched leg in the strict computation.')
credit(7,'XIVEditors',e,'Postface pp.7–9','Their loop and zero-endomorphism example disproves recognition, cancellation and universal invertibility. The additional tests are recorded separately.','known result')
ms(7,'XIV pp.1, 3–4 and 8, scans 117, 119–120 and 124','The equality of ordinary diagrams loses the choice of comparison.')
ai('par:xiv-two','27 November 2026, SA32 agent b, B18 lines 212–222','Translation groupoid chosen to realize the editor obstruction. Four equations reconstructed from the definition.','SA32-B18')
credit('par:xiv-two','Hovey1999',h,'Theorem 3.6.5 and Corollary 3.6.6 p.98','Model category of simplicial sets for the two-point example.')
credit('par:xiv-two','GoerssJardine22','Paul Goerss and John Jardine','II, Corollary 8.6 p.126','Properness needed for the additional uniform test.')
credit('par:xiv-circle','Hatcher2002','Allen Hatcher','Propositions 4.64–66 pp.407–408 and Theorems 4.41 p.376, 4.5 p.346','Path replacement, sequence and weak contractibility criterion in the indicated CW setting.')
ai('par:xiv-circle','December 2026, editorial T26','The double path fibration records the winding difference.','T26')
credit('par:xiv-degree','Hatcher2002','Allen Hatcher','Examples 4.44–45 pp.377–378','Natural circle bundles compute the maps on the second and third homotopy groups.')
ai('par:xiv-degree','December 2026, editorial T26','Projective line and plane separate cohomology through degree three from homotopy. The example does have a 2-connected fibre.','T26')
credit('par:xiv-scalar','XIVEditors',e,'Postface p.8','Their homological example motivates the explicit transport and sign test.')
credit('par:xiv-scalar','HoveySheavesXIV',h,'Theorem 2.2 p.5, Proposition 2.12 p.10','Distinguish the degreewise split epimorphisms and the fibrancy condition.')
credit('par:xiv-scalar','Hovey1999',h,'Theorem 2.3.11 p.44','Projective model for the sign calculation with reversed grading.')
ai('par:xiv-scalar','10 November 2026, XIV postface p.8','Two-term example. The proof computes the full comparison for a scalar filling and the contraction sign.')
credit(8,'XIVEditors',e,'Postface pp.8–9','Use their zero comparison on a loop object as an endomorphism test. A diagonal and its section replace the choice of zero.')
credit(8,'Lurie2009HigherTopos','Jacob Lurie','Example 5.5.6.13 and Lemma 5.5.6.15 pp.495–496','Apply diagonal truncation to the represented spaces, including nonconnected and empty spaces.')
credit(8,'Hovey1999',h,'Theorem 1.2.10(ii),(iv) p.13, Lemma 4.2.2 p.108, Definition 4.2.18 p.114 and §5.4 pp.130–131','Representatives and saturation. The finite horn argument verifies the resolution calculation under the weaker size hypotheses used here.')
credit(8,'DwyerKan1980Function','William Dwyer and Daniel Kan','§1.4(iv) pp.428–429, §4.3, Propositions 4.4–5 and Corollary 4.7 pp.431–432, Corollary 6.4 and §6.7 pp.434–435','Resolve the source cosimplicially. Fibrant targets give invariant complexes, computed pointwise on pullbacks of fibrations.')
ms(9,'XIV p.7, scan 123','The additive claim needs replacement. Coincidence under the literal pointed axioms forces triviality.')
ai(9,'10 November 2026, XIV p.7','The three zero vertices give the collapse. The vector space example needs no stability assumption.')
ai(9,'27 November 2026, SA32, agent b, B19 lines 224–227','The discrete model category of abelian groups witnesses the failure.','SA32-B19')
credit(9,'GrothPontoShulman2014','Moritz Groth, Kate Ponto and Michael Shulman','Theorem 6.1 p.18 and Theorem 7.1 pp.23–24','Triangle with a negative second projection and stability via the suspension equivalence. This concerns coherent squares.')
credit(9,'Cisinski2003','Denis-Charles Cisinski','Theorem 6.11 and Proposition 6.13 pp.235–240','External Hom comparison with the first variable fixed.')
credit(9,'LurieHA2017','Jacob Lurie','Proposition 1.3.4.25 p.119','Comparison in the combinatorial setting at the indicated scope.')
credit('par:xiv-readings','XIVEditors',e,'XIV p.6','Reading of the qualification supported by XIII p.51. Uniformity is tested as an additional condition only.')
check(3,k(3),'Monomorphism and kernel comparison, and the graph argument. See CART_PRODUCTS.md before comparison.','blind37','independent re-proof')
check(4,k(4),'Quotient construction inspected against the definition. CART_NO_PRODUCTS.md and CART_SOURCE_CHECK.md.','blind37','independent re-proof')
check(5,k(5),'The 41050 general rectangles and 4310 terminal tests agree. Distinct lifts and phased condition checked separately.','blind37','computation or formal certificate')
for i,v in [(6,'Choose and rectify the common edge before composing in the category of arrows.'),(8,'Represent the diagonal by a fibration and test the split idempotent over it. Conversely the morphism on components of each mapping object detects equivalence.')]:
 check(i,k(i),v+' See C2_COHERENT_BLIND/FIRST.md.','coherent37','independent re-proof')
for i,v in [('par:xiv-two','Four naturality equations and the failure of the constant-zero transformation. The two endomorphisms induce maps of distinct ranks on components.'),('par:xiv-scalar','Over the integers the wrong sign is not a chain map. Transport acts by minus one. Tested all scalar fillings over six finite prime fields.')]:
 check(i,k(i),v+' code/c2_37_controls.py.','coordinator','computation or formal certificate')
notes=[
('r','The common zero conditions also give the base-change formulas for the induced maps and a counterexample to invertibility of the comparison on the third sheet.'),
('r','Separate the cube and fourth-component implications from existence. The weak pullback test recovers the extension property.'),
('o','Monicity forces uniqueness via a kernel pair. Graphs use only specified products.'),
('o','Transport adjustments through the rectangle by naturality. This proves both directions of the pasting rule in the quotient.'),
('o','Tull’s examples give two structures with nonunique comparisons. The additional tests concern the marked squares of XIV.'),
('o','Two successive arrow comparisons realize adjacent ordinary images in one coherent rectangle.'),
('k','Künzer, Malgoire and Maltsiniotis already give the loop obstruction. The finite, circle and scalar comparisons are worked out in separate paragraphs.'),
('o','The split idempotent on the self-pullback of the diagonal detects all based loops, with no zero object. The converse uses the Yoneda test on components.'),
('r','With the literal axioms coincidence forces triviality, even though in a stable enhancement coherent squares do coincide.')]
rec='See records/C2_XIV/REVIEW.md, C2_COHERENT_BLIND and C2_Q_BLIND for proof comparisons, search scope and source readings.'
for i,(level,reason) in enumerate(notes,1):
 typ,title,label,stmt=parts[i];n='37.'+str(i)
 auth=' / '.join(dict.fromkeys(z['precedent']+' '+z['locator']for z in mc if z['label']==label and z['status'].startswith('Primary')))
 assert auth
 inv.append(dict(row_id='B-PRINTED-C2-37-'+str(i),source='printed statement',source_id=label,kind=typ,statement=stmt.strip(),place='Chapter 37, '+n,printed_label=label,status='known, cited' if level=='k' else 'proved',checks=who+' '+now+'. '+rec,credited_to=auth+'. '+y+'. '+reason,reason=reason,processing_state='Checked at stated scope.',source_title=title,printed_components=label))
 ti.append(dict(printed_label=label,tier='a' if level=='k' else 'd',scope=title,human_inputs_access='a. '+auth,basis=reason,search_record=rec))
 scope.append('|'.join([label,level,reason]))
 if level!='k':findings.append('- '+n+' ['+label+'] '+reason)
 check(i,label,reason+' '+rec)
def between(a,b):return c[c.index(a):c.index(b,c.index(a)+1)].strip()
def adjudicate(n,i,why,more=(),state='proved',text=None,where=''):
 x=ixr['B-%05d'%n if isinstance(n,int)else 'B-IDEA-'+n];assert not x['status']
 if not where:where='Montpellier 157-4, scans '+', '.join(map(str,getentry(x)['scans']))
 txt=text or parts[i][3].strip()
 assert txt in c
 refs='; '.join([k(i)]+[k(j)for j in more])
 x.update(statement=txt,place='Chapter 37, '+k(i)+', '+where,printed_label=k(i),printed_components=refs,status=state,checks=(x['checks']+' '+who+', coordinator, '+now+'. '+rec+' '+where+'.').strip(),credited_to=a+', '+where+'. '+e+' for the postface. Individual contributions at '+refs+' in METHOD_CREDITS.tsv. AI comparisons by '+y+'.',reason=why,processing_state='Adjudicated at the printed scope.')
 check(i,x['source_id'],where+'. '+why+' '+refs)
 if state.startswith('false'):check(i,x['source_id'],'See '+refs+'. '+why,typ="refuted, with the refined statement's id")
 new.append(x)
false='false as stated, with the counterexample and the corrected statement'
qual='proved under the hypotheses of the printed statement'
adjudicate(2587,1,'The two inclusions impose the same pair of zero conditions. Adjunction increases the index by both shifts in the nonnegative degree convention.',['sec:xiv-fibres'],qual,between('Before the numbered pages',r'\end{proposition}'))
ordinary=between("Grothendieck's example on pp.",r'\begin{proposition}[Three')
adjudicate(2588,2,'The ordinary example represents cones, including the completion groupoid and surjectivity. The note on exhaustion supplies no completeness assertion.',['sec:xiv-axioms',3],text=between("Grothendieck's example on pp.",r'\end{proposition}'))
adjudicate(2589,7,'The source audit correctly refutes Cart(5b). The zero map fixes the other three vertices. This decision concerns the positive assertion on XIV p.4.',['par:xiv-two',8],false)
adjudicate(2590,7,'The index correctly records the failure of XIV Proposition 1. Pointed simplicial sets even pass the uniform diagram hypothesis. The editors’ reading of the marginal word is weaker.',['par:xiv-two','par:xiv-readings',8],false)
adjudicate(2591,9,'The audited negative conclusion stands. The positive assertion on p.7 fails on discrete abelian groups. The earlier fibre notation imposes no stability condition.',['sec:xiv-stability'],false)
adjudicate(3262,1,'Pullback of the comparison along the maps with one coordinate zero also proves fibrationality.',state=qual)
adjudicate(3265,1,'The fibre map requested on scan 112 is the canonical inclusion. The identity with one zero factor rules out a general isomorphism.',text=between('Here is the comparison requested',r'\section{The literal'))
adjudicate(3279,2,'The unique representing map gives both inverse composites, and the sets of cones for the rectangle and component are identified.',['sec:xiv-axioms'],text=ordinary)
adjudicate(3280,7,'Zero edges give the same ordinary diagram but a noninvertible comparison. The necessary and sufficient category-wide criterion is the mapping-space condition.',['par:xiv-two','par:xiv-circle','par:xiv-scalar',8],false)
adjudicate(3283,7,'The coherent comparison is invertible over an isomorphism, but the universal ordinary version of Cart(5b) fails. Composition still holds.',['sec:xiv-coherent',6,8],false)
adjudicate(3284,2,'The sentence is a proposal about scope. We give actual implications among the specified conditions. No formal language for exhaustion is provided.',['sec:xiv-axioms'],state='known, cited',text=between('The observation on p.~4',r'\begin{proposition}[Three'))
adjudicate(3285,9,'Three zero vertices contradict the proposed additive conclusion on the remaining nonzero vertex. The coherent stability criterion has a different hypothesis.',state=false)
adjudicate('T26','par:xiv-degree','Draft T26 compared with the corrected degree criterion. Paths and replacement choices preserve the coherent square. Surjectivity one degree higher is indispensable for the last fibre group.',['par:xiv-circle',repl,'par:sa45-levels','prop:sa42-edge','prop:choice-contract',7],qual,between('For XII, pp.~171',r'\label{par:xiv-scalar}').split(r'\paragraph')[0].strip(),'Montpellier 157-3 XII pp.171–217, scans 221–267 and 157-4 XIV pp.1–8, scans 117–124')
adjudicate('T27','sec:xiv-coherent','Draft T27 compared with the XII construction. Right extension is defined on the coherent category. Existence of separate limiting cones in the ordinary homotopy category does not supply the coherent action on morphisms.',['thm:pog41-pull','prop:pog41-integrals',repl,6,8],qual,between('Take a closed model category',r'For a derivator one uses'),'Montpellier 157-3 XII pp.240–264, scans 290–314 and 157-4 XIV pp.1–8, scans 117–124')
for n in [2571,3177]:
 x=ixr['B-%05d'%n];x['printed_components']=x['printed_components'].replace('par:xiii-parity thm:xiii-countable','par:xiii-parity; thm:xiii-countable')
r=q/'reading'
for z in read(r/'INVENTORY_candidate.tsv'):
 x=ixr[z['row_id']];assert x['source_id']==z['source_id'] and not x['status'],x
 if x['checks']:z['checks']=x['checks']+' '+z['checks']
 z['printed_components']=z['printed_components'].replace(', ','; ')
 if z['row_id']=='B-03268':z['statement']=between('Before the numbered pages',r'\end{proposition}')
 if z['row_id']=='B-03287':z['statement']=c[c.index('On XIV, p.~1 (scan~117),'):].strip()
 if z['row_id']=='B-03264':z['statement']=between('The question in the caption','The common fibre calculation')
 if z['row_id']=='B-03293':z['statement']=between('The reference in Proposition~1','The cover of XV')
 if z['row_id']=='B-03286':z['statement']=between('The cover of XV','On XV, p.~3')
 x.update(z);new.append(x)
ev+=read(r/'CHECK_EVENTS_candidate.tsv')
for z in read(r/'READING_FLAGS_candidate.tsv'):
 assert not any((a['page_file'],a['line'])==(z['page_file'],z['line'])for a in fl),z
 fl.append(z)
for x in new:
 if x['printed_label']!='not printed':assert x['printed_label'] in (B/'TOME.aux').read_text(),x['row_id']
ss=[]
for z in read(u/'SOURCES.tsv'):
 ss.append(dict(key={'Groth arXiv v2':'Groth2013','QuillenRetypeset2022':'QuillenLinear33'}.get(z['source'],z['source']),source=z['url'],format='PDF',sha256=z['pdf_sha256'],byte_count=z['bytes'],pdf_pages='',pages_or_locus=z['printed_pages_inspected']+'. '+z['locator']+'. '+z['scope']))
for group in items:
 for z in group: assert set(z)==set(group[0]),z
print(orig,[len(group)for group in items],len(new))
if '--apply'in sys.argv:
 write(u/'SOURCE_RECEIPTS.tsv',ss)
 update(*zip(names,items))
 insert_scopes('\n'.join(scope))
 for nm,j,v in zip(names,orig,items):write(d/('INSERTED_'+nm+'.tsv'),v[j:])
 write(d/'ADJUDICATIONS.tsv',new)
 add('NEW_FINDINGS.md','## Chapter 37. Squares in the homotopy category\n\n'+'\n'.join(findings)+'\n\nThe loop obstruction of the editors is excluded from this list. The scalar transport, extra examples and mapping-space test extend its analysis. See the separate source tables for the individual antecedents.')
