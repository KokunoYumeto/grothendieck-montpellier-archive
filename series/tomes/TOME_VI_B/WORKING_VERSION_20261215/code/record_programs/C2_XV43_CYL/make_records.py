import csv,re
from datetime import datetime,timezone
from pathlib import Path
now=datetime.now(timezone.utc).isoformat(timespec='seconds')
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, coherent37'
read='Matched at the named places. See records/C2_XV43_CYL/COMPARISON.md and SOURCE_RECEIPTS.tsv.'
src=Path('cylinder.tex').read_text()
def dump(name,head,rows):
 with open(name+'_candidate.tsv','w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(head);w.writerows(rows)
a,b,c='lem:xv-weak-retract prop:xv-cylinder-test ce:xv-cylinder-fail'.split()
names={};stmt={}
for i,(env,title,lab,body) in enumerate(re.findall(r'\\begin\{(\w+)\}\[([^\n]+?)\]\s*\\label\{(.+?)\}\s*(.*?)\\end\{\1\}',src,re.S)):
 names[lab]=env.capitalize()+' 43.'+str(7+i)+' ('+title+') ['+lab+']'
 stmt[lab]=body.strip()
assert set(names)=={a,b,c},names
xv='GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV, Montpellier and Paris edition of 5 November 2010'
hov='Hovey1999 — Mark Hovey, Model Categories'
srcs=[
(a,'Grothendieck',xv,'Montpellier 157-4, XV pp. 28, 108, 109, scans 154, 234, 236. Definition 4.1 and Lemma 8.6, edition p. 60 for the lemma.',r'The pre-couple is sufficient. The proof should end with \(f\in W\), and a split epimorphism tests the printed error.'),
(a,'Hovey',hov,'Lemma 1.1.9, p. 5.','Right-hand half of the retract argument. The restricted factorization test only uses the given lifts and retract closure.'),
(b,'Grothendieck',xv,'Montpellier 157-4, XV pp. 111–114, scans 237–240, (8.6.1), Lemma 8.7 and (8.7.1), edition pp. 60–62.','The general proof handles the incoming map. Its preceding presheaf application uses a separate pushout condition for the projection. The exact condition for a fixed cylinder tests one endpoint.'),
(b,'Grothendieck','GrothendieckDerivateursXII — Alexander Grothendieck, Les Dérivateurs XII','Montpellier 157-3, XII pp. 229–230, scans 279–280.','The full diagram has the second coproduct injection. A weak Dwyer inclusion supplies couniversal weakness.'),
(b,'Hovey',hov,'Definition after Remark 1.1.7 p. 4 and Definition 1.2.4 p. 8.','Ordinary cofibrancy of the target gives the specified injection. The source alone can fail to do so.'),
(b,'Brown','BrownBiloc33 — Kenneth S. Brown, Abstract homotopy theory and generalized sheaf cohomology','Part I, §1, axiom (C), Factorization lemma and Remark, pp. 420–422.','The dual path construction uses the separate stability of trivial fibrations under pullback.'),
(b,'Berger, Ratković','BRpof — Clemens Berger and Kruna Ratković, Gabriel–Morita theory for excisive model categories','Lemma 3.1 and Remark 3.2, PDF p. 20.','Conditions (3a) and (3b) separate the two closure properties. Their gluing comparison assumes (4).'),
(b,'Cisinski','Cisinski2006 — Denis-Charles Cisinski, Les préfaisceaux comme modèles des types d’homotopie, Astérisque 308','Definition 1.4.11, 1.4.12 and Lemma 1.4.13 pp. 56–57.','The direct lifting argument for trivial fibrations under weak saturation avoids pushout.'),
(c,'Grothendieck',xv,'Montpellier 157-4, XV pp. 112–114 and 116, scans 238–240 and 242. Lemma 8.7, edition pp. 61–62, and manuscript Loc (1)c.','These are the hypotheses under test, including the opposite composites clause. The examples are subsequent project contributions.')]
dump('PROVENANCE','statement role names sources locators new_and_whose read checked_by checked_at'.split(),[[names[k],'uses',n,t,l,m,read,who,now] for k,n,t,l,m in srcs])
ai='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
methods=[
(a,ai+', coherent37','FIRST.md, Retracts, and cylinder.tex after comparison.','Retract proof and split epimorphism control.','The latter tests the erroneous last membership.'),
(b,ai+', commentary on XV','DER_XV-b blocks lines 433–478.','Weak endpoint pushout suffices.','Verified in the general argument.'),
(b,ai+', coherent37 and coordinator','C2_XV43_CYL/FIRST.md and C2_XV43/CYL_FIRST.md.','Characterize the fixed cylinder by one endpoint. The former adds two cofibrancy controls.','Separate arguments with known negative target.'),
(c,ai+', commentary on XV','DER_XV-b blocks lines 452–478.','Test groups against the cyclic group of order two.','Separated the two conjugates in the symmetric group.'),
(c,ai+', SA32 agent b, 27 November 2026','ENTRIES_TOME.tsv, B-200149 and item 200808.','Use the core equivalence test on small categories and impose an idempotent equal to the identity.','Verified the units and the universal property of the categorical pushout.'),
(c,ai+', coherent37','C2_XV43_CYL/FIRST.md.','Test injections from a three-element set with a basepoint.','The cylinder fails for an injective map.'),
(c,ai+', coordinator','C2_XV43/CYL_FIRST.md.','Test products of pairs.','No left-then-weak factorization exists in the second example.')]
dump('METHOD_CREDITS','label precedent locator method status'.split(),[[k,n+' — '+t,l,m,'Source and scope matched.'] for k,n,t,l,m in srcs]+methods)
dump('READING_FLAGS','cote page_file line transcription_has likely_reading why how_sure'.split(),[
['157-4','157-4_scan236.tex','19',r'\(i\in TC\) or \(i\in C\)',r'\(i\in C\)','The statement, the lift on the next lines and edition p. 60 agree. Acyclicity of the left factor is unnecessary.','likely'],
['157-4','157-4_scan238.tex','11','supplémentaire with uncertainty','sempiternel in the edition','The 2010 edition p. 61 favours this adjective. The scan does not settle every letter. Preserve the uncertainty.','tentative'],
['157-4','157-4_scan239.tex','16','(8.?.1)','(8.7.1)','This is the diagram of Lemma 8.7. Edition p. 62 gives this number.','likely'],
['157-4','157-4_scan242.tex','35','XII or XIV','XIV in the cancelled line','The lower numeral appears to end in V. The uncancelled upper note instead has XVII at line 6.','likely']])
basis={a:r'A lift makes \(f\) a retract of \(p\), giving the asserted test without closure of the pre-couple. A split epimorphism disproves the erroneous last membership.',
b:r'The projection retracts the pushout of the attaching endpoint. Two out of three gives equivalence of their weakness. The second coproduct injection and the pushout of the boundary control the incoming map separately.',
c:r'The pointed injection test gives a map of size seven to one. The pair product test gives a case with no factorization at all. Both tests pull back isomorphisms and satisfy the opposite composites clause. The earlier group and monoid examples are retained.'}
neg=r'In a category with finite colimits, let \(C\) be closed under composition and pushout and \(W\) moderately saturated. Suppose for every \(Y\) the second inclusion \(X\to Y\amalg X\) is in \(C\), and the fold factors as \(X\amalg X\xrightarrow{(d_0,d_1)}I_X\xrightarrow{s}X\) in \(C\) then \(W\). For \(f:X\to Y\), the projection \((1_Y,fs):Y\amalg_{X,d_0} I_X\to Y\) need not be weak. This failure persists for strongly saturated \(W\).'
cases=[
('B-02611',[c,b],neg,'pp. 112–114, 116, scans 238–240, 242',basis[c]),
('B-03437',[a],'Grothendieck proposes moving the pre-couple retract criterion of Lemma 8.6 to the end of §4 on Quillen triples.','pp. 108–109, scans 234 and 236','The proposal is at the foot of scan 234. The statement itself is on scan 236.'),
('B-03438',[b],'The reference to XII p. 230 at XV p. 112 identifies the complete cylinder diagram on Montpellier 157-3 scan 280.','p. 112, scan 238','Compared XII pp. 229–230, scans 279–280. The diagram displays both pushouts.'),
('B-03439',[c],'On XV p. 116 the upper marginal note points forward to XVII. The lower reference read as XIV belongs to the cancelled fibration axiom.','p. 116, scan 242','The active note does not identify any specific theorem. The lower numeral is a probable reading.'),
('B-03441',[b],r'The \(C(f)\) of Lemma 8.7 and the \(Z(f)\) of its diagram denote the same pushout of the attaching endpoint along \(f\).','p. 113, scan 239','The reference to (8.6.1) and the altered letter in (8.7.1) identify the construction.'),
('B-03442',[c,b],neg+' There need not even be another factorization of this map in the indicated classes.','pp. 112–114, 116, scans 238–240, 242',basis[b]+' '+basis[c])]
with open('../../INVENTORY.tsv',newline='') as f:
 rr=csv.DictReader(f,delimiter='\t');header=rr.fieldnames
 old={r['row_id']:r for r in rr if r['row_id'] in {v[0] for v in cases}}
inventory=[]; events=[]
for rid,labs,st,loc,why in cases:
 r=old[rid]
 r.update(statement=st,place='Chapter 43, '+labs[0]+', Montpellier 157-4, XV, '+loc,printed_label=labs[0],status='proved',checks=who+' '+now+'. Statement-led derivation with exposure limits in FIRST.md. '+read,credited_to='Alexander Grothendieck, Montpellier 157-4, XV '+loc+'. '+('XII pp. 229–230, Montpellier 157-3 scans 279–280. ' if rid=='B-03438' else '')+'Earlier checks by SA32 agent b, 27 November 2026, and DER XV-b commentary by '+ai+'. '+('Additional finite examples by coherent37 and coordinator, same model and mode.' if rid in ['B-02611','B-03442'] else ''),reason=why,processing_state='Adjudicated at the printed scope.',printed_components='; '.join(labs))
 inventory.append([r[k] for k in header])
 events.append([labs[0],now,who,'targeted proof and source check',why,r['source_id']])
events.extend([[k,now,who,'additional proof and source check',basis[k],'XV, Lemma '+num] for k,num in [(a,'8.6'),(b,'8.7')]])
dump('INVENTORY',header,inventory)
dump('CHECK_EVENTS','statement_id date who type outcome original_statement_id'.split(),events)
dump('SOURCE_TIERS','printed_label tier scope human_inputs_access basis search_record'.split(),[[k,'a' if k==a else 'd',names[k].split(' (')[1].split(') [')[0],' / '.join(['a. '+t+' '+l for j,n,t,l,m in srcs if j==k]),basis[k],read] for k in names])
