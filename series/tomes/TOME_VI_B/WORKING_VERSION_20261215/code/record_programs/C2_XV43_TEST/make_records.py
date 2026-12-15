from datetime import datetime,timezone
import csv,re,hashlib,fitz
from pathlib import Path
now=datetime.now(timezone.utc).isoformat(timespec='seconds')
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind37'
read='Sources checked at the specified locations. See records/C2_XV43_TEST/COMPARISON.md and SOURCE_RECEIPTS.tsv.'
src=Path('tests.tex').read_text()
def dump(name,head,rows):
 with open(name+('_candidate' if name!='SOURCE_RECEIPTS' else '')+'.tsv','w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(head);w.writerows(rows)
a,b,c,d='prop:xv-weak-test lem:xv-test-cylinder thm:xv-local-test prop:xv-four-tests'.split()
names={};stmt={}
for i,(env,title,lab,body) in enumerate(re.findall(r'\\begin\{(\w+)\}\[([^\n]+?)\]\s*\\label\{(.+?)\}\s*(.*?)\\end\{\1\}',src,re.S),3):
 names[lab]=env.capitalize()+' 43.'+str(i)+' ('+title+') ['+lab+']'
 stmt[lab]=body.strip()
assert set(names)=={a,b,c,d},names
archive='GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV, edition of 5 November 2010'
ps='PursuingStacks134Tests — Alexander Grothendieck, Pursuing Stacks, Montpellier 134-4'
ps3='PursuingStacks134Hot — Alexander Grothendieck, Pursuing Stacks, Montpellier 134-3'
cis='Cisinski2006 — Denis-Charles Cisinski, Les préfaisceaux comme modèles des types d’homotopie, Astérisque 308'
mag='Malt2005CatXV — Georges Maltsiniotis, La théorie de l’homotopie de Grothendieck, Astérisque 301'
cub='BuchholtzMorehouseXV — Ulrik Buchholtz and Edward Morehouse, Varieties of Cubical Sets'
srcs=[
(a,'Grothendieck',ps,'§64 pp. 163–165 and §65 Proposition 2 p. 172.','The weak test criterion with a terminal object test on the right adjoint. The counit comma category is computed over each object.'),
(a,'Grothendieck',archive,'Montpellier 157-4, ms. p. 106 scan 232, (8.4.2)–(8.4.3), edition p. 59.',r'The presheaf unit lies in \(W_B\), as in the edition. Forget the structure map after passing to the slice to test this in \(W_A\).'),
(a,'Maltsiniotis',mag,'Proposition 1.3.9 p. 38.','The category of elements and its right adjoint induce an equivalence.'),
(a,'Cisinski',cis,'Definition 4.1.8 and Proposition 4.1.10 pp. 177–178.','Identification of the weak test condition by the counit.'),
(b,'Grothendieck',archive,'Montpellier 157-4, pp. 105–108, scans 231–235, Theorem 8.4, edition pp. 58–60.','Classifiers extend over a monomorphism by composing subobject inclusions. The interval follows from disjoint truth values.'),
(b,'Cisinski',cis,'1.4.12 and Lemma 1.4.13 pp. 56–57.','A relative homotopy joins the identity to the composite through a section. Cisinski allows varying cylinders. Only the split case of weak saturation is needed.'),
(c,'Grothendieck',ps,'§65 pp. 169–170 and 173, Proposition 3 and Corollary 1.','The Lawvere object, separating interval and local tests. The universal condition on every weak arrow in the marginal addition needs restriction.'),
(c,'Grothendieck',archive,'Montpellier 157-4, pp. 105–108 and 114–115, scans 231–235 and 240–241, Theorem 8.4 and revised axioms, edition pp. 58–60 note 38 and pp. 62–63.','The terminal projection test works. Requiring every functor with both adjoints to have universally weak image forces totality on a nonempty base.'),
(c,'Maltsiniotis',mag,'Proposition 1.5.3 and Theorem 1.5.6 pp. 46–48.','Products by representables test preservation on slices. The result for arbitrary pullbacks has a stricter quantifier.'),
(c,'Cisinski',cis,'Proposition 4.1.14, Lemmas 4.1.16–17, Proposition 4.1.18 and Theorem 4.1.19 pp. 178–180.','Extend functors on a full sieve by a terminal object. The proof here uses only absolute Theorem A, terminal objects and the split rule with identities and two out of three.'),
(d,'Grothendieck',archive,'Montpellier 157-4 pp. 107–108 scans 233–234, Corollary 8.5, edition p. 59.','Products with one interval suffice. The manuscript parenthesis and the edition limit the immediate product comparison to the enlarged cubes.'),
(d,'Grothendieck',ps3,'§34 pp. 47–50, especially p. 49.',r'The ordinary categories fail \(T2^{\prime}\). The diagonal is available in the enlarged cubes.'),
(d,'Grothendieck',ps,'§65 p. 171.','The prism argument for simplices is an alternative to the direct classifier contraction.'),
(d,'Maltsiniotis',mag,'Corollary 1.5.7 p. 48, Lemma 1.5.12 and Proposition 1.5.13 pp. 49–50.','Products with an interval and the simplex example.'),
(d,'Cisinski',cis,'Proposition 8.4.2 p. 336, Lemma 8.4.11, Proposition 8.4.12 and Corollary 8.4.13 pp. 338–340.','The coordinate description fixes the ordinary category. Apply the two face construction directly to sieves, yielding a proof under reduced axioms.'),
(d,'Buchholtz, Morehouse',cub,'Corollaries 2–3 pp. 12–13, arXiv:1701.08189v2.','Test properties of a wider range of cubical categories for ordinary homotopy types.')]
dump('PROVENANCE','statement role names sources locators new_and_whose read checked_by checked_at'.split(),[[names[k],'uses',n,t,l,m,read,who,now] for k,n,t,l,m in srcs])
dump('METHOD_CREDITS','label precedent locator method status'.split(),[[k,n+' — '+t,l,m,'Source and scope matched.'] for k,n,t,l,m in srcs]+[[c,'GPT-6 Astra (OpenAI), ChatGPT Pro mode','DER XV-b commentary pp. 106–107, lines 397–420','The opposite endpoint pullback for ordinary homotopy is adapted to both adjoints and every nontotal class here.','Scope strengthened by the middle vertex test.'],[d,'GPT-6 Astra (OpenAI), ChatGPT Pro mode','C2_XV43/TEST_FIRST.md and C2_XV43_TEST/FIRST.md','The coordinator uses the sieve supported on the old face, retained here. The companion calculation for cubes uses a full-sieve endpoint.','Both versions verified with coordinate substitutions.']])
dump('READING_FLAGS','cote page_file line transcription_has likely_reading why how_sure'.split(),[['157-4',f'157-4_scan{j}.tex',str(n),t,r,h,s] for j,n,t,r,h,s in [
(232,16,'flèches à fct adjoint or fonc. adjoints',r'Compare the 2010 edition p. 59 note 38, which has all maps in \(W\).','Certain terminal projections work. Neither the broader reading nor even functors with both adjoints works in general. Mathematics alone does not identify the handwriting.','tentative'),
(232,51,r'\(W_A\)',r'\(W_B\) before forgetting the slice','The manuscript has A. The unit has source in presheaves on B and the edition p. 59 gives the appropriate subscript.','certain'),
(234,6,'et cube tilde, qui tombent','(et cube tilde, qui tombe en fait dans le cas b)','The scan shows an opening parenthesis before et and the closing sign after b. The 2010 edition p. 59 and Pursuing Stacks p. 49 support this restricted scope.','likely'),
(234,23,'168 or 468','168','Pursuing Stacks §65 starts on p. 168. The named Proposition 3 is on p. 173.','certain'),
(235,26,r'\(b\Rightarrow a\)',r'Compare \(c\Rightarrow a\) in the edition p. 60.','Both readings supply the interval used after the inserted lemma. The earlier heading persists on scan 236.','tentative'),
(236,21,r'\(i\in W\)',r'\(f\in W\)','The lift exhibits f as a retract of p. The printed i on p. 60 can fail under retract closure alone.','certain'),
(236,23,r'\(d\Rightarrow a\)','Retain the earlier heading.','The sentence continuing on scan 237 resumes the revised plan from scan 235 across Lemma 8.6.','likely'),
(237,22,r'\(X\times I\to I\)',r'\(X\times I\to X\)','This is a correction of the handwritten marginal target. The projection retracts both sections, and its composite with f induces the map back to Y.','certain')]])
M='cor:xv-presheaf-model'
R='lem:xv-weak-retract'
P='prop:xv-cylinder-test'
Q='prop:xv-pushout'
basis={a:'The counit comma category is the category of elements of the right adjoint on a terminal-ended slice. Apply absolute Theorem A, then use the triangles.',b:'Extend a classifier along a mono by composition. A section of each lifting map and a relative homotopy give weakness by the split rule.',c:'On slices the weak test criterion applies to terminal projections. Pulling back the inclusion of the endpoints of a three-element chain at its middle object forces totality for the unrestricted assertion on a nonempty base.',d:'Adjoin a vertex or coordinate and extend the sieve along the old face. The other face restricts to the empty sieve. The ordinary squares require nine maps where the candidates have ten and eight.'}
hyp=r'Assume identities, two out of three, the split rule, terminal asphericity and absolute Theorem A for \(W\). '
cases=[
(2609,[c,a,b,M],hyp+stmt[c],'pp. 104–108 and 114–115 scans 230–235 and 240–241','Grothendieck, Pursuing Stacks §65 pp. 172–173, Maltsiniotis, Theorem 1.5.6, Cisinski, Theorem 4.1.19.',basis[c]),
(2610,[d,c],hyp+stmt[d],'pp. 107–108 scans 233–234','Grothendieck, Pursuing Stacks §34 pp. 47–50, Cisinski, 8.4.11–13, Buchholtz and Morehouse, Corollaries 2–3.',basis[d]),
(3425,[a,c],r'Pursuing Stacks §65 gives the weak test criterion in Proposition 2 and the local tests by the classifier and a separating interval in Proposition 3.','pp. 106–108 scans 232–234','Grothendieck, Pursuing Stacks pp. 172–173.',basis[a]+' '+basis[c]),
(3426,[d],r'The ordinary simplex and cube categories fail the representable interval product test. The manuscript parenthesis favours applying case (b) to the enlarged cubes alone in this sentence.','p. 108 scan 234','Grothendieck, Pursuing Stacks p. 49, XV edition p. 59.',basis[d]+' The error attaches to the unrestricted reading.'),
(3427,[b],r'The subobject classifier lifts against every monomorphism as an object.','p. 108 scan 234','Cisinski, Lemma 1.4.13.',basis[b]),
(3428,[c,b,M],hyp+r'The local test criterion needs no size bound. For a set-generated fundamental localizer with relative Theorem A the model exists on each local test category.','pp. 104–108 and 114–115 scans 230–235 and 240–241','Cisinski, Lemma 1.4.13, Theorem 4.1.19 and Corollary 4.2.18.','The cylinder supplies the lifting test. The separate recognition argument supplies the size bound and forward stability in this sufficient model theorem.'),
(3430,[d,b,c],r'The revised proof of Theorem 8.4 uses a separating interval, with (b) in the transcription and (c) in the edition. The old (d) heading persists on scan 236.','pp. 108–111 scans 234–237','Grothendieck, XV edition pp. 59–60.','The sentence ending scan 235 resumes on scan 237 across Lemma 8.6. The argument from either (b) or (c) works.'),
(3433,[R],r'In Lemma 8.6 the last conclusion is \(f\in W\).','p. 109 scan 236','Hovey, Lemma 1.1.9.','The lifting square exhibits f as an arrow retract of p. A factorization of a singleton identity through two points refutes membership of i for the split epimorphism class.'),
(3434,[P],r'The projection in (8.6.1) has type \(X\times I\to X\).','p. 111 scan 237','Grothendieck, XV edition pp. 60–61.','It retracts both endpoints and its composite with f is the cylinder-side map to Y.'),
(3435,[a],r'The presheaf unit for \(B=A/a\) belongs to \(W_B\).','p. 106 scan 232','Grothendieck, Pursuing Stacks p. 172, XV edition p. 59.',basis[a]+' The slice identification permits a subsequent test in the ambient category.'),
(3436,[Q],r'The reference (8.24) concerns the two comparisons in (8.2.4). XII is the likely numeral.','pp. 103–104 scans 229–230','Grothendieck, XV edition p. 57.','The diagram and adjacent text identify the comparisons. The scan and 2010 edition favour XII. The mathematical identification alone does not settle the numeral.')]
with open('../../INVENTORY.tsv',newline='') as f:
 rr=csv.DictReader(f,delimiter='\t');header=rr.fieldnames
 old={r['row_id']:r for r in rr if r['row_id'] in {f'B-{v[0]:05}' for v in cases}}
inventory=[];events=[]
for num,labs,st,loc,credit,why in cases:
 r=old[f'B-{num:05}']
 r.update(statement=st,place=('Chapter 42, ' if labs[0]==Q else 'Chapter 43, ')+labs[0]+', Montpellier 157-4, XV, '+loc,printed_label=labs[0],status='proved',checks=who+' '+now+'. Statement-led derivation with exposure limits in FIRST.md. '+read,credited_to='Alexander Grothendieck, Montpellier 157-4, XV '+loc+'. '+credit+' Earlier checks by SA32 agent b, 27 November 2026, and DER XV-b commentary by GPT-6 Astra (OpenAI), ChatGPT Pro mode.',reason=why,processing_state='Adjudicated at the printed scope.',printed_components='; '.join(labs))
 inventory.append([r[k] for k in header]);events.append([labs[0],now,who,'targeted proof and source check',why,r['source_id']])
dump('INVENTORY',header,inventory)
dump('CHECK_EVENTS','statement_id date who type outcome original_statement_id'.split(),events)
dump('SOURCE_TIERS','printed_label tier scope human_inputs_access basis search_record'.split(),[[k,'a' if k in [a,b] else 'd',names[k].split(' (')[1].split(') [')[0],' / '.join(['a. '+t+' '+l for j,n,t,l,m in srcs if j==k]),basis[k],read] for k in names])
base=next(p for p in Path.cwd().parents if (p/'reading/XV43').is_dir())
receipts=[]
for key,where,url,loc in [
('Grothendieck157_4_XV','reading/XV41/157-4.pdf','https://grothendieck.umontpellier.fr/157-4.pdf','Selected visual comparisons on scans 230, 232, 234–237. Read transcriptions 229–238 and 240–241.'),
(archive.split()[0],'reading/XV41/Der-ChXV-05-11-10.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXV-05-11-10.pdf','pp. 57–60 and 62–63, especially note 38.'),
(ps3.split()[0],'reading/XV43/PS134-3.pdf','https://grothendieck.umontpellier.fr/134-3.pdf','§34 pp. 47–50 file pp. 48–51.'),
(ps.split()[0],'reading/XV43/PS134-4.pdf','https://grothendieck.umontpellier.fr/134-4.pdf','§§64–65 pp. 163–165, 168–173 file pp. 76–78, 81–83, 85–87.'),
(mag.split()[0],'reading/XV42proper/M.pdf','https://www.numdam.org/item/AST_2005__301__R1_0.pdf','Proposition 1.3.9, Proposition 1.5.3, Theorem 1.5.6, Corollary 1.5.7, Lemma 1.5.12 and Proposition 1.5.13, pp. 38 and 46–50.'),
(mag.split()[0],'input/B/library/Malt2005Book/Malt2005Book.txt','','Same locations, text comparison.'),
(cis.split()[0],'reading/XV43/AST.pdf','https://www.numdam.org/item/AST_2006__308__R1_0.pdf','Coordinate description p. 336.'),
(cis.split()[0],'input/B/library/Cisinski2006/Cisinski2006.txt','','1.4.12–13, 4.1.2, 4.1.8–10, 4.1.12–19, 8.4.2 and 8.4.11–13, pp. 56–57, 175–180, 336 and 338–340.'),
(cub.split()[0],'reading/XV43/t1.pdf','https://arxiv.org/pdf/1701.08189','Corollaries 2–3 pp. 12–13.'),
('AraCisinskiMoerdijkComparator','reading/XV43/t0.pdf','https://arxiv.org/pdf/1703.07098','Theorem 5.6 p. 11, comparator only.')]:
 path=base/where
 receipts.append([key,url or where,path.suffix[1:].upper(),hashlib.sha256(path.read_bytes()).hexdigest(),path.stat().st_size,len(fitz.open(path)) if path.suffix=='.pdf' else '',loc])
dump('SOURCE_RECEIPTS','key source format sha256 byte_count pdf_pages pages_or_locus'.split(),receipts)
