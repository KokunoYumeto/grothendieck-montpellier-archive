from datetime import datetime,timezone
import csv,re
from pathlib import Path
now=datetime.now(timezone.utc).isoformat(timespec='seconds')
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, proper42'
read='Primary sources matched at the named places. See records/C2_XV42_PROPER/COMPARISON.md and SOURCE_RECEIPTS.tsv.'
src=Path('proper.tex').read_text()+'\n'+Path('pushout.tex').read_text()
def dump(name,head,rows):
 with open(name+'_candidate.tsv','w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(head);w.writerows(rows)
a,b,c,d='cor:xv-proper ce:xv-proper-vertical prop:xv-pushout cor:xv-presheaf-model'.split()
names={};stmt={}
for i,(env,title,lab,body) in enumerate(re.findall(r'\\begin\{(\w+)\}\[([^\n]+?)\]\s*\\label\{(.+?)\}\s*(.*?)\\end\{\1\}',src,re.S)):
 n=[1,2,5,6][i]
 names[lab]=env.capitalize()+' 42.'+str(n)+' ('+title+') ['+lab+']'
 stmt[lab]=body.strip()
assert set(names)=={a,b,c,d},names
archive='GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV, Montpellier and Paris edition of 5 November 2010'
cis='Cisinski2006 — Denis-Charles Cisinski, Les préfaisceaux comme modèles des types d’homotopie, Astérisque 308'
mag='Malt2005CatXV — Georges Maltsiniotis, La théorie de l’homotopie de Grothendieck, Astérisque 301'
srcs=[
(a,'Grothendieck',archive,'Montpellier 157-4, ms. pp. 37, 41–42, 89, 97–100, scans 163, 167–168, 215, 223–226. Corollary 7.4, especially (7.4.1)–(7.4.3), edition pp. 53–55.',r'The first factorization makes \(P\cap W=L\) available before the second system is known. The earlier diamond gives the missing-factorization check.'),
(a,'Quillen','QuillenLinear33 — Daniel Quillen, Homotopical Algebra, 2022 retypesetting of 1967 text','Axiom M2 p. 15 and Definition 1.5.1, pp. 66–67.','Factorization and closure of the lifting classes have separate roles.'),
(a,'Hovey','Hovey1999 — Mark Hovey, Model Categories','Theorem 2.1.19, p. 35.',r'The criterion with two sets uses the inclusion of the first right class in \(W\).'),
(a,'Smith, Beke','Beke2000 — Tibor Beke, Sheafifiable homotopy model categories','Theorem 1.7 of Jeffrey Smith, author p. 8.','The solution-set theorem requires additional smallness and closure hypotheses when only the first set is specified.'),
(a,'Cisinski',cis,'Definition 1.5.1 and Remark 1.5.2, p. 65.','The original vertical arrow bears the fibration condition.'),
(b,'Grothendieck',archive,'Montpellier 157-4, p. 99, scan 225, (7.4.3) compared with edition p. 55.',r'GPT-6 Astra (OpenAI), ChatGPT Pro mode, commentary on XV p. 99, gives the counterexample. The manuscript points left, the printing right. The distinction was checked against both images.'),
(b,'Quillen, Cisinski',cis,'Theorem 2.1.42 attributed to Quillen, p. 100.','The proper simplicial structure disproves the printing. A horn over the original endpoint inclusion fails to lift.'),
(c,'Grothendieck',archive,'Montpellier 157-4, pp. 100, 103–104, scans 226, 229–230. Lemma 8.2, (8.2.1)–(8.2.4), edition pp. 55 and 57.','Both converses in the edition use reverse sieve excision. The first sign in the manuscript is less distinct.'),
(c,'Maltsiniotis',mag,'Proposition 2.3.10, Remark 2.3.11, Corollary 2.3.12 pp. 92–94 and Corollary 2.3.17 p. 95.',r'Both forward implications for arbitrary \(A\), with no extra square axiom. The total category maps by a fibration with contractible fibres.'),
(c,'Cisinski',cis,'Definition 1.4.1 p. 52, Lemma 4.2.2 and Proposition 4.2.3 p. 183, Corollary 4.2.19 p. 187.','Pushout stability of the weak monos precedes recognition of the local test category.'),
(c,'Hatcher','Hatcher2002 — Allen Hatcher, Algebraic Topology','Example 2.38, p. 142.','The acyclic complex witnesses failure of both reverses. SA32 agent b, GPT-6 Astra (OpenAI), ChatGPT Pro mode, used the collapse variant in item 200789.'),
(d,'Grothendieck',archive,'Montpellier 157-4, pp. 98–100 and 103–104, scans 224–226 and 229–230. Corollaries 7.4 and 8.3, edition pp. 54–55 and 57.',r'The first two systems require no injectivity condition on \(W_A\). Their compatibility is exactly \(TF\subseteq W_A\).'),
(d,'Cisinski',cis,'Proposition 1.2.27 and Corollary 1.2.28 p. 17, Theorem 4.1.19 p. 180, Proposition 4.2.3 p. 183, Definition 4.2.10 p. 185, Corollaries 4.2.18 and 4.2.22 pp. 187–188.',r'The local test condition yields the model structure. We retain the existence of both lifting systems for every small \(A\).')]
dump('PROVENANCE','statement role names sources locators new_and_whose read checked_by checked_at'.split(),[[names[k],'uses',n,t,l,m,read,who,now] for k,n,t,l,m in srcs])
dump('METHOD_CREDITS','label precedent locator method status'.split(),[[k,n+' — '+t,l,m,'Source and scope matched.'] for k,n,t,l,m in srcs]+[[b,'GPT-6 Astra (OpenAI), ChatGPT Pro mode','DER_XV-b commentary, pp. 98–99, lines 329–357, especially 348–357','Pull back opposite endpoints. A horn in the empty source is impossible.','Counterexample to the 2010 printing confirmed.'],[c,'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SA32 agent b','Item 200789, Montpellier 157-4, scans 229–230','Collapse the base of the cone and use the acyclic suspension.','Verified with the earlier double cone and independent presentation checks.']])
dump('READING_FLAGS','cote page_file line transcription_has likely_reading why how_sure'.split(),[
['157-4','157-4_scan229.tex','48',r'\(\Longleftrightarrow\) or \(\Longrightarrow\)',r'\(i\in W_A\Longleftrightarrow i^{\prime}\in W_A\)','A left hook on the double line and the parallel second comparison favour the stronger sign. The 2010 edition prints it on p. 57.','likely'],
['157-4','157-4_scan230.tex','5','XII or XV or XIV after (8.24)','XII after (8.2.4)','The cross-reference is to the immediately preceding pair of comparisons. The numeral is consistent with the reference to XII printed on p. 57. Keep the manuscript punctuation.','likely'],
['157-4','157-4_scan230.tex','12',r'\(C\cap W_A\) or \(C\cap W_a\)',r'\(C\cap W_A\)','The same subscript as in (8.3.2) gives the induced presheaf class. The 2010 p. 57 printing omits it at (8.3.1).','likely']])
M='cor:xvmono-model'
S='sec:xv-selection'
basis={
a:r'Use \(C\subseteq P\) and \(TF\subseteq W\) to obtain the intrinsic factorization needed for \(P\cap W=L\). Thus \(TC=C\cap L\) is pushout-stable already before model recognition.',
b:r'The original scan tests \(f\) over \(Y\) with \(q\) pointing left. Keeping \(f\) after reversing both horizontal arrows gives a false printing. Opposite endpoints in the simplicial interval yield its counterexample.',
c:r'The last element determines an entire simplex of the category of elements. The resulting pushout is homotopy cocartesian, so the reverse sieve condition suffices. Collapsing an acyclic base with nontrivial fundamental group rules out unconditional reflection.',
d:r'Presheaves have the bounded intersection property and pointwise effective unions. The inverse image of the weak class has the required size bound. Both forward pushout assertions suffice for the two systems and the last compatibility condition tests slice injectives.'}
cases=[
('B-02607',[a,S,M,c,d],r'With \(C=\operatorname{Mon}\), \(TC=C\cap W\), \(TF=rC\subseteq W\) and \(F=rTC\), the first system implies \(TF=F\cap W\) and \(W=TF\circ TC\). The second factorization must still be supplied. '+stmt[a],'pp. 37, 41–42, 89, 97–100 and 103–104, scans 163, 167–168, 215, 223–226 and 229–230',r'The marginal equalities on p. 42 follow by cancellation and retraction. Taking all maps in the diamond as cofibrations leaves \(b\to1\) without a second factorization. Closed pairs avoid the failure of the earlier pre-couple claim. Reverse excision is not used in recognition.'),
('B-03404',[a,b,'prop:biloc33-enough'],stmt[a],'pp. 98–100, scans 224–226, Corollary 7.4(4)–(5)',basis[a]+' '+basis[b]),
('B-03424',[d,'cor:xv-elements-rank',c,M,a],stmt[d],'pp. 98–100 and 103–104, scans 224–226 and 229–230, Corollary 8.3',basis[d])]
with open('../../INVENTORY.tsv',newline='') as f:
 rr=csv.DictReader(f,delimiter='\t');header=rr.fieldnames
 old={r['row_id']:r for r in rr if r['row_id'] in {v[0] for v in cases}}
inventory=[];events=[]
for rid,labs,st,loc,why in cases:
 r=old[rid]
 r.update(statement=st,place='Chapter 42, '+labs[0]+', Montpellier 157-4, XV, '+loc,printed_label=labs[0],status='proved',checks=who+' '+now+'. Statement-led derivation with exposure limits in FIRST.md. '+read,credited_to='Alexander Grothendieck, Montpellier 157-4, XV '+loc+'. '+('Maltsiniotis, Corollary 2.3.12 and Cisinski, Corollary 4.2.18.' if rid=='B-03424' else 'Quillen, Definition 1.5.1, Hovey, Theorem 2.1.19, Smith in Beke, Theorem 1.7, Cisinski, Definition 1.5.1.')+' Earlier checks by SA32 agent b, 27 November 2026, and DER XV-b commentary by GPT-6 Astra (OpenAI), ChatGPT Pro mode.',reason=why,processing_state='Adjudicated at the printed scope.',printed_components='; '.join(labs))
 inventory.append([r[k] for k in header])
 events.append([labs[0],now,who,'targeted proof and source check',why,r['source_id']])
events.extend([[b,now,who,'correction of edition',basis[b],'XVb-B046'],[c,now,who,'additional proof and source check',basis[c],'E:SA32:B-item-200789']])
dump('INVENTORY',header,inventory)
dump('CHECK_EVENTS','statement_id date who type outcome original_statement_id'.split(),events)
dump('SOURCE_TIERS','printed_label tier scope human_inputs_access basis search_record'.split(),[[k,'a' if k==a else 'd',names[k].split(' (')[1].split(') [')[0],' / '.join(['a. '+t+' '+l for j,n,t,l,m in srcs if j==k]),basis[k],read] for k in names])
