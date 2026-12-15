"""Generate Chapter 36 candidate records within the current folder."""
import csv,hashlib
from datetime import datetime,timezone
from pathlib import Path
B=Path('../..')
I=Path('../../../../input')
me='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31'
when=datetime.now(timezone.utc).isoformat()
first=Path('SEAL.txt').read_text().splitlines()[0]
assert hashlib.sha256(Path('attempt.md').read_bytes()).hexdigest() in Path('SEAL.txt').read_text()
test=Path('checks.out').read_text().split()[0]
rows={r['source_id']:r for r in csv.DictReader((B/'INVENTORY.tsv').open(),delimiter='\t')}
def out(name,body,header=None):
 if not header:header=(B/(name.replace('_candidate','')+'.tsv')).open().readline().strip().split('\t')
 if isinstance(header,str):header=header.split()
 with open(name+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header)
  for r in body:
   if type(r) is dict:r=[r[k] for k in header]
   assert len(r)==len(header)
   w.writerow(r)
 print(name,len(body))
events=[];inv=[];prov=[];methods=[]
P='prop:size13-shift';Q='par:xiii-sharp';A='prop:size13-adapt';S='prop:size13-slices'
titles={P:'Proposition 36.24 A change of rank',Q:'Why the size condition is sharp',A:'Proposition 36.21 Presentations that preserve bounded suprema',S:'Proposition 36.23 Slices and colimits of presentations'}
chapter=(B/'chapters/36_lifting.tex').read_text()
for label in titles:assert '\\label{'+label+'}' in chapter
assert 'scan~153' in chapter and 'scan~099' in chapter
F='false as stated, with the counterexample and the corrected statement'
cred='A. Grothendieck, XIII mss.97–98. Makkai and Paré, Adámek and Rosický via the readings in C2_XIII_SHIFT. DER_XIII-b, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 10 November 2026, successor comparison. Coordinator and blind31, SERIES_BOOK_VI_C2, extension and sharp example.'
where='157-4, scans 104:8–16, 105:4–13'
why='Reindex via bounded directed subposets and impose the long triangle identities at limits. The power set of the poset of bounded subsets detects failure. No missing text of Lemma 3 is supplied.'
data={
124:(P,'36.24',F,'With a strict filtration, π-accessibility of the generators Mπ and κ-accessibility of the stage Fκ, aπ implies ambient bκ uniformly exactly when cof([κ]^{≤π}) ≤ κ. In particular κ = π⁺ works. The unrestricted larger-cardinal claim fails.',where+' and 099:15–17',why,cred),
627:(P,'36.24',F,'The proposed change of rank works at the successor under both accessibility bounds. The cofinal family criterion is sharp for the uniform claim. The comparison lemma in the source breaks off.',where,why,cred),
629:(S,'36.23','known, cited','The lower attempt on manuscript page 92 is cancelled. Its warning about hypotheses on the terms is distinct from the live preceding calculation over the fibres.','157-4, scan 099:7–17','The warning records a gap to address. The disputed word in an earlier reading is unnecessary.','A. Grothendieck, XIII ms.92. K157-4-07 and SA32-200629 are documentary leads.'),
695:(A,'36.21',F,'For an infinite initial ordinal to be large over θ its cofinality must exceed θ. The cardinal successor of θ works. An arbitrary larger initial ordinal can fail.','157-4, scans 133:3 and 153:30–35','The supremum of the first countably many successive cardinals above θ has cofinality omega. This corrects only the sufficient size example.','A. Grothendieck, XV mss.7 and 27. Earlier warning K157-4-10 R153, SA32-200695.')}
for i,(l,n,status,statement,loc,reason,credit) in data.items():
 eid='E:SA32:B-'+('item-' if i>500 else '')+'200'+str(i)
 r=rows[eid].copy()
 r.update(statement=statement,place='Chapter 36, '+n,printed_label=l,status=status,checks=me+' '+when+'. See records/C2_XIII_SHIFT/comparison.md.',credited_to=credit+' Current check by '+me+'.',reason=loc+'. '+reason,processing_state='Scope checked against the proposed chapter. Production is separate.',printed_components=(P+', '+Q if l==P else l))
 inv.append(r)
 events.append([l,when,me,'targeted proof check' if i!=629 else 'used and rechecked in this run',loc+'. '+reason+' See C2_XIII_SHIFT/comparison.md.',eid])
 if i==124:
  events.extend([[P,first,me,'pre-comparison derivation','C2_XIII_SHIFT/attempt.md, sealed before the chapter, its proof and the DER_XIII-b successor comparison were read. The cofinality criterion was supplied. At limits impose all earlier equations, then use the union of the chain of second indices.',eid],
   [Q,first,me,'independent re-proof','Power-set example using singletons and all subposets large over π, derived before comparison in C2_XIII_SHIFT/attempt.md. The request concerned only sufficiency. The counterexample was supplied to the coordinator for inclusion.',eid],
   [P,test,me,'computation or formal certificate','checks.py tested 393216 pairs in 65536 chains on two points. Of 4096 additional transition tests 2816 fail naturality if the long equation is omitted. See C2_XIII_SHIFT/checks.out. Finite structure only.',eid],
   [Q,test,me,'computation or formal certificate','Finite test of the singleton-witness equivalence on 2200 families. 14 are cofinal. See C2_XIII_SHIFT/checks.out. This does not decide any infinite cardinal calculation.',eid]])
 if i==627:events.append([Q,when,me,'targeted proof check','The singular example at aleph omega rules out arbitrary larger κ. The first κ singleton subsets together require cofinality of any compatible term in M.',eid])
out('INVENTORY_candidate',inv)
out('CHECK_EVENTS_candidate',events)
def cite(label,role,names,key,site,how,rd,core=True):
 p=[titles[label]+' ['+label+']',role,names,key,site,how,rd,me,when]
 m=[label,key,site,how,rd]
 (prov if core else suppl).append(p);(methods if core else suppm).append(m)
suppl=[];suppm=[]
g='A. Grothendieck';x='GrothendieckDerivateursXIII';v='GrothendieckDerivateursXVwk'
aut='Read Montpellier 157-4 selected page images and supplied French TeX. See C2_XIII_SHIFT/comparison.md.'
cite(P,'question',g,x,'XIII mss.97–98, scans 104:8–16 and 105:4–13','Change the rank in comparing two presentations. The original breaks off before the homomorphisms are specified.',aut)
cite(P,'idea','Tibor Beke and Jiří Rosický','BekeRosickyShift','Author preprint pp.3, 7, Proposition 4.1, references [1] and [10] p.19','Reindex by bounded directed subdiagrams under the directed colimit hypothesis. Page 3 traces the sharply smaller condition to Makkai and Paré and Adámek and Rosický.','Read the author PDF. The historical monographs are reported indirectly.')
cite(P,'idea','Z. L. Low','LowSharp','Definition 0.2.32, Example 0.2.33, Theorem 0.2.34(i)–(ii), printed p.21','Successor by proper initial segments. The cofinal subsets criterion and the bounded directed enlargement principle are equivalent.','Read the author PDF of 20 February 2015, p.21. The proof is referred to Adámek and Rosický, Theorem 2.11.')
cite(P,'idea','M. Makkai and R. Paré, J. Adámek and J. Rosický','LowSharp','Makkai and Paré §2.3 and 2.3.10 via Beke and Rosický p.3. Adámek and Rosický Theorem 2.11 via Low 0.2.34 p.21.','Sharp comparison of regular cardinals π⁺ and κ⁺. The proof here supplies the subposet enlargement directly.','Indirect credit via the cited authors. The two monographs were unavailable for direct verification.')
cite(P,'idea','Michael Lieberman, Jiří Rosický and Sebastien Vasey','LRVSup','arXiv:1902.06777v3 Definition 2.1(5) p.5 and Fact 2.11 p.7','Change the accessibility index by a directed system of bounded directed colimits. For this proof the larger regular cardinal is κ⁺ and the smaller one is π⁺.','Read author version 3 at the cited places. Fact 2.11 explicitly refers to Makkai and Paré 2.3.10.')
cite(Q,'idea','Julius König','KoenigSize13','§2 pp.145–146 and §3 p.146','Partition a candidate list by a cofinal sequence and choose a point missing from each successive union. This adaptation bounds the cofinality of a family of subsets.','The 1905 ICM proceedings images were read for C2_XIII_SIZE. See its comparison.md.')
cite(Q,'idea','Tibor Beke and Jiří Rosický','BekeRosickyShift','Author preprint p.3, discussion of Posλ','Precedent for detecting gaps between accessibility ranks using directed posets. Here the witness is a particular full subcategory of a power set.','Read author PDF after sealing the witness. No claim that the paper gives this example.')
cite(A,'corrects',g,v,'XV ms.7 Corollary 2 and ms.27 clause 1, scans 133:3 and 153:30–35','Check the actual cofinality of an infinite initial ordinal chosen to stop the factorization. The first candidate is a successor cardinal. The later proposed generalization may be singular.','Read the supplied French TeX at both points and the image at 153.')
cite(S,'uses',g,x,'XIII ms.92, scan 099:7–17','The lower bounded-subcategory argument is cancelled. The live construction above it compares cocones through fibre colimits.',aut)
cite(P,'idea','Vincenzo Marra and Luca Spada','CMSup','arXiv:1312.0432 Definition 1.2 p.3, Theorem 2.1 pp.4–5 and Lemma 2.3 pp.5–6','The two triangle conditions and factorization followed by eventual equality for sequences precede the transfinite comparison.','Independently checked in the author PDF at the stated pages.',False)
cite(P,'idea','Michael Lieberman, Jiří Rosický and Sebastien Vasey','LRVSup','arXiv:1902.06777v3 after Lemma 8.4 p.24','Comparison with agreement of two smooth filtrations on a closed unbounded set at the indicated ranks. No smoothness hypothesis is imposed on both systems here.','Independently checked in the author PDF at the stated page.',False)
out('PROVENANCE_candidate',prov)
out('METHOD_CREDITS_candidate',methods)
out('SUPPLEMENT_ALT_PROVENANCE',suppl,(B/'PROVENANCE.tsv').open().readline().strip().split('\t'))
out('SUPPLEMENT_ALT_METHODS',suppm,(B/'METHOD_CREDITS.tsv').open().readline().strip().split('\t'))
prior='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
projects=[[P,'DER_XIII-b','2026-11-10',prior,'DER_XIII-b_blocks.tex 586–644, especially 596–643 and equations 621–627. DER_XIII-b_report.md 3–4 and 93–99.','Successor-rank comparison by bounded subposets and an alternating chain of length π⁺, enforcing all earlier triangle equations.'],
[P,'SERIES_BOOK_VI_C2 TOME_VI_B','2026-12-11',me+' and coordinator','C2_XIII_SHIFT/attempt.md §§1–2 and Chapter 36.24','Coordinator proposed the cofinal-family bound to this worker. Both arguments use the larger bound in the reindexing.'],
[Q,'SERIES_BOOK_VI_C2 TOME_VI_B','2026-12-11',me,'C2_XIII_SHIFT/attempt.md, converse as a uniform criterion','The power set of bounded subsets, tested above all singletons.'],
[A,'K157-4-10','date not established from this witness','Earlier model settings not stated in the consulted note.','K157-4-10__K157-4-10_mathnotes.md line 61, R153. Also SA32-200695.','Earlier doubt about replacing a cofinality condition by a mere size inequality.']]
out('PROJECT_METHODS',projects,'label work date model_with_setting locator method')
flags=[['157-4','157-4_scan099.tex',17,'Warning about a further hypothesis. K157-4-07 also suggests the doubtful word faux.','Keep the warning without relying on that word.','The lower bounded-subcategory argument is cancelled. The slanted margin refers to accessibility and the adjacent ink is crowded.','possible'],
['157-4','157-4_scan100.tex',8,'Arrow count in French TeX. The edition prints the image under the source functor.','Count arrows of the indexing subcategory.','The hand suggests F or Fl. The 2004 edition p.50 prints a different symbol. The image-size interpretation is insufficient by the finite-injection example.','likely'],
['157-4','157-4_scan104.tex',16,'Primed rank in the French TeX, unprimed in the edition p.52','Keep the prime on the rank in the target condition.','The prime is visible in the manuscript display. Scan 105 also uses the increased rank. The comparison maps are left unspecified.','likely']]
out('READING_FLAGS_candidate',flags)
