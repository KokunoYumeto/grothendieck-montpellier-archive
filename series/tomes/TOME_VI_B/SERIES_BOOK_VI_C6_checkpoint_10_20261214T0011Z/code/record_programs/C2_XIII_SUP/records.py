import csv,hashlib,json,datetime
from pathlib import Path
D=Path(__file__).resolve().parent
B=Path('input/B')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
model='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
who=model+' (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, worker texruntime'
def save(n,rows):
 t=D.parent/'C2_SA_NEXT'/(n+'.tsv')
 if n=='PROJECT_METHODS':t=D.parent/'C2_XIII_SIZE'/(n+'.tsv')
 with open(D/(n+'.tsv'),'w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(open(t).readline().strip().split('\t'));w.writerows(rows)
data=r"""par:size13-arith|KoenigSize13|§§2–3, pp.145–146|Generalize the diagonal by partitioning the list over a cofinal sequence. The bounded range calculation supplies the positive direction under GCH.
par:size13-modules|SGA4IAction|I 9.12 and 9.12.2 pp.149–150|Use cardinality filtration and bounded subobjects for modules. Relations as well as chosen generators must be realized at one stage.
prop:size13-slices|Lurie2009HigherTopos|Proposition 5.3.1.18, chap5sec3-filtered.tex 259–328|Use a spare vertex outside the bounded indexing diagram and adjoining cones to build a final map from a filtered poset. The ordinary proof uses the spare ordinal, not the higher categorical retraction.
par:size13-finite|SGA4IAction|I Proposition 7.2(i) pp.29–30|Identify strict generation with the canonical slice colimit taken in the generating ambient category.
par:size13-finite|GrothendieckDerivateursXIII|157-4 ms.88 scan 095, edition p.48|Separate strict generation from simultaneous stability and ordinary filteredness because the manuscript gives distinct conditions.
par:size13-finite|SGA4IAction|I Corollary 9.18(a) p.156, sufficient direction|Take the outer limit of Hom sets, then use accessibility for each inner directed colimit.
par:size13-ind|SGA4IAction|I Proposition 8.7.5(a) pp.93–94 and Corollary 9.18(a) p.156|Use the constant source in the ind-category. The argument gives necessity only for diagrams taking values in the given subcategory.
par:size13-image|GrothendieckDerivateursXIII|157-4 ms.93 scan 100, edition pp.50,63|Count arrows in the indexing category. The weaker image-size reading does not control colimits. Retain the bound in the glossary.
prop:size13-shift|CMSup|arXiv:1312.0432v1 Definition 1.2 p.3, Theorem 2.1 pp.4–5, Lemmas 2.2–2.3 pp.5–6|Alternate factorizations and enlarge for eventual equality. In the transfinite version impose every earlier triangle at once. The source proves the sequence version.
prop:size13-shift|LRVSup|arXiv:1902.06777v3 p.24 after Lemma 8.4|Comparison only. Club agreement for smooth filtrations of suitable regular sizes does not alone give the arbitrary presentation test.
par:size13-later|DerXVIIISup|XVIII Definition 4.13.1 ms.281 ed.104–105 and Lemma 4.16.7.11 ms.488–490 ed.189–190|Use cofinality of the small-object slice within the canonical ambient slice. Derive existence of one presentation, not all-presentations cofinality."""
names={'SGA4IAction':'Alexander Grothendieck and Jean-Louis Verdier','Lurie2009HigherTopos':'Jacob Lurie','GrothendieckDerivateursXIII':'Alexander Grothendieck','DerXVIIISup':'Alexander Grothendieck','KoenigSize13':'Julius König','CMSup':'Vincenzo Marra and Luca Spada','LRVSup':'Michael Lieberman, Jiří Rosický and Sebastien Vasey'}
pr=[];mc=[];ev=[]
for line in data.splitlines():
 l,k,x,m=line.split('|')
 mc.append([l,k,x,m,'Inspected. Qualification, earlier project witnesses and dates in C2_XIII_SUP/COMPARISON.md.'])
 pr.append([l,'uses' if k!='LRVSup' else 'idea',names[k],k,x,m+' Current comparison after DER_XIII-b where indicated in PROJECT_METHODS.tsv.','records/C2_XIII_SUP/COMPARISON.md and SOURCE_RECEIPTS.tsv. Same model. No human review claimed.',who,now])
save('METHOD_CREDITS',mc);save('PROVENANCE',pr)
pm=[]
for x in """par:size13-arith|414–435|Cofinality criterion under GCH and singular diagonal.
prop:size13-adapt|437–462|Separate a single bound from chosen bounds and give the successor improvement.
par:size13-modules|465–480|Bounded generators and relations for modules, together with the glossary correction.
prop:size13-ambient|494–509|Successor and limit ordinals inside the power set at the countable rank. C2 uses the ordinal interval at arbitrary rank.
par:size13-finite|511–527|Finite subsets and top satisfy the joint conditions but fail the large presentation test. C2 extends the countable rank.
prop:size13-slices|530–548,561–568|The canonical slice by simultaneous equations. The triple category and the repair to the projection.
par:size13-image|549–568,591|Use injections from standard finite sets to disprove an image bound. C2 distinguishes the manuscript and edition.
prop:size13-shift|596–644|Successor case with stronger presentability assumptions. Move through bounded subdiagrams, alternate factorizations, impose earlier equalities and take the supremum.
par:size13-later|646–653|Contrast XVIII’s canonical criterion with arbitrary presentations. C2 supplies the explicit proof.""".splitlines():
 l,y,m=x.split('|')
 pm.append([l,'DER_XIII-b','2026-11-10',model,'notes/DER_XIII-b__DER_XIII-b_blocks.tex '+y,m])
save('PROJECT_METHODS',pm)
for y in r"""par:size13-arith|B-02582|Comparison of the necessary cofinality bound under GCH with the diagonal for arbitrary singular cardinals. The cofinal partition also handles cofinality equal to the exponent.
par:size13-modules|B-02583|Check kernel size by bounding the underlying free module, then impose equations and equalities together.
par:size13-modules|B-02583|Four simultaneous lifts satisfy the relation immediately, eight after quotienting the common source by the late relation.
prop:size13-slices|B-02585|Lurie provides the higher analogue of a fresh apex. Supplying the spare ordinal keeps ordinary families of constraints bounded.
par:size13-finite|B-03242|Manuscript and edition differ at 095. For the finite-subsets example both manuscript conditions hold and no large-index diagram of finite sets presents the top.
par:size13-ind|SGA4 I 9.18(a)|Necessity as printed fails for a singleton full subcategory on the top of an ordinal interval. The corrected test restricts the target diagrams. Part (b) and the slices proof use only sufficiency.
par:size13-image|B-03260|The scan reads Fl. The electronic edition image-size reading fails on the filtered injection category. The original bounded-index proof survives.
par:size13-image|B-03260|On four points there are 65 objects and 2013 arrows, with only 89 image arrows. All pairs and colimit identifications checked.
prop:size13-shift|B-02586|Compared the two mixed identities with Marra–Spada. The initial reverse step also needs eventual equality. The second identity at limits cannot follow by induction on adjacent pairs.
prop:size13-shift|B-02586|Two blocks with involutions agree within each block. Two of four choices fail the cross-block equation in every sampled size.
par:xiii-sharp|B-02586|Checked the powerset obstruction. A subposet containing all singletons and bounding every indicated family is cofinal. The diagonal at countable cofinality avoids the entire alleged family.
par:xiii-sharp|B-02586|The finite forced-subset analogue passes in all 35 combinations of ground-set size and allowed subset size.
par:size13-later|B-02586|XVIII uses cofinality in the small canonical slice. This cannot be read as a statement about every continuous presentation at that rank.""".splitlines():
 l,o,m=y.split('|')
 if o.startswith('B-'):
  o=next(r['source_id'] for r in csv.DictReader(open('b/INVENTORY.tsv'),delimiter='\t') if r['row_id']==o)
 tp='computation or formal certificate' if m.startswith(('Four ','On four','Two blocks','The finite forced')) else 'targeted proof check'
 ev.append([l,now,who,tp,m,o])
save('CHECK_EVENTS',ev)
rec=[]
for k,x in [('CMSup','pp.1 and 3–6'),('LRVSup','pp.1,24,26'),('BGLSup','context, Lemma 6.11 p.22'),('RRSup','context, Proposition 2.2 p.4')]:
 t=json.loads((D/(k+'.json')).read_text());rec.append([k,t['url'],'PDF',t['sha256'],t['size'],t['pages'],x])
for r in csv.DictReader(open(D.parent/'C2_XIII_DIAGRAM'/'SOURCE_RECEIPTS.tsv'),delimiter='\t'):
 if r['key']=='GrothendieckDerivateursXIII' and r['format']=='PDF':rec.append(list(r.values())[:6]+['Visual review leaves 093,095,100,104,105 at 1470 pixels high'])
for k,p,x in [('SGA4IAction','library/SGA4I/SGA4I.txt','2635–2704,4653–4729,6799–6846,7113–7159,7379–7403'),('SGA4IAction','../French/latex_sources/SGA4_FR/SGA4_FR/current/01/01.tex','3986–4005,4029–4050 and 6497–6528'),('Lurie2009HigherTopos','library/Lurie2009HTT/chap5sec3-filtered.tex','259–328'),('DerXVIIISup','library/DerXVIII/DerXVIII.txt','12098–12134 and 21655–21761'),('GrothendieckDerivateursXIII','library/GrothendieckDerXIII/GrothendieckDerXIII.txt','4965–4993,5231,5507–5547,6030–6075'),('Stacks0G8P','stacks/algebra.tex','1630–1675, finite comparison'),('DER_XIII-b','notes/DER_XIII-b__DER_XIII-b_blocks.tex','387–654'),('DER_XIII-b','notes/DER_XIII-b__DER_XIII-b_report.md','lines 1–10,70–101')]:
 q=B/p;rec.append([k,p,'supplied source',hashlib.sha256(q.read_bytes()).hexdigest(),q.stat().st_size,'',x])
save('SOURCE_RECEIPTS',rec)
