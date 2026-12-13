"""Build candidate files within this directory only. Run python3 records.py here."""
import csv, hashlib, datetime, json, re
from pathlib import Path
from datetime import datetime, timezone
B=Path('../..')
D=Path('../../../../input')
me='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31'
when=datetime.now(timezone.utc).isoformat()
first=Path('SEAL.txt').read_text().splitlines()[0]
assert hashlib.sha256(Path('attempt.md').read_bytes()).hexdigest() in Path('SEAL.txt').read_text()
assert hashlib.sha256(Path('size.tex').read_bytes()).hexdigest()=='d200731c038f7fdf8949d0ef349b25d06a944b3dea5a2cd11bade75e64233c29'
test=Path('checks.out').read_text().split()[0]
rows={r['source_id']:r for r in csv.DictReader((B/'INVENTORY.tsv').open(),delimiter='\t')}
def output(filename,header,body):
 if not header:header=(B/(filename.replace('_candidate','')+'.tsv')).open().readline().strip().split('\t')
 if isinstance(header,str):header=header.split()
 with open(filename+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header)
  for r in body:
   if type(r) is dict:r=[r[k] for k in header]
   assert len(r)==len(header),(header,r)
   w.writerow(r)
 print(filename,len(body))
events=[];inv=[];prov=[];methods=[];projects=[]
labels=['prop:size13-'+i for i in ['ranks','adapt','ambient','slices']]
titles=re.findall(r'\\begin\{proposition\}\[(.*?)\]',Path('size.tex').read_text())
assert len(titles)==4
loc=['size.tex 4–85','size.tex 89–143','size.tex 145–222','size.tex 226–327']
credits=['A. Grothendieck, XIII ms.77 and XV mss.16–19,67. A. Grothendieck and J.-L. Verdier, SGA 4 I 9.0–3, 9.12, 9.16–17. J. König, 1905, §§2–3. SA32 B16.','A. Grothendieck, XIII mss.78–86. A. Grothendieck and J.-L. Verdier, SGA 4 I 9.21.15–16. SA32 B16.','A. Grothendieck, XIII mss.87–90,96–97. A. Grothendieck and J.-L. Verdier, SGA 4 I 9.12.2. SA32 B17.','A. Grothendieck, XIII mss.90–97. A. Grothendieck and J.-L. Verdier, SGA 4 I 8.1.6, 9.3, 9.13.1.']
P='proved'; H='proved under the hypotheses of the printed statement'; F='false as stated, with the counterexample and the corrected statement'; K='known, cited'
data={
120:(0,F,'The filtration covers E. The power bound holds at powers of two. The general GCH assertion fails at aleph omega. Matching accessibility ranks are cofinal under accessibility of the initial stage.','084:6–26, 142–143, 145:29, 192–193:5','König’s omitted sequence, then split an idempotent over the successor of the initial rank.'),
606:(0,F,'Coverage and the power-of-two bound hold. The unrestricted consequence attributed to GCH is false.','084:15–26','Closure at the index size gives coverage. At aleph omega use a countable diagonal.'),
617:(0,K,'The index, filtration and coverage conventions are those of SGA 4 I 9.1, 9.12 and 9.12.1.','084:6–26','The source cites SGA 4 I §9 directly. The upper bound is on each subset of size at most the indicated cardinal.'),
669:(0,F,'Even GCH does not make κ^λ equal κ for all infinite κ greater than λ. The stated power-of-two case holds.','143:7, 145:29','The sign at 143 remains uncertain. The explicit sentence at 145 fails for κ = aleph omega and λ = aleph zero.'),
729:(0,H,'If objects of the first stage are accessible, filtration and accessibility agree at arbitrarily large ranks.','142:7 ff., 143:4–7, 192, 193:5','Use SGA 4 I 9.16–17 after bounding a small skeleton.'),
121:(1,P,'One can obtain adapted presentations at all ranks and perfectly adapted ones under strictness. The recursive enlargement also works from size at most π under its power bound.','085–093','Adjoin one upper bound for the whole bounded union. The stronger closure under specified bounds uses π₀⁺ stages.'),
607:(1,P,'Bounded subposets give the same colimit. A family large over π₀ has a union large over π₀, with the analogous directed assertion in the strict case.','086–093','Check coverage of order relations as well as objects. A merely directed family does not generally preserve largeness over π₀.'),
613:(1,P,'The proof allows both starting and union bounds to be π. The smaller displayed bounds remain sufficient for their weaker statements.','087:8–10, 090:4,24','Count at most π choices at each stage under the power bound. The smaller family in Proposition 1(b) has a greatest element.'),
610:(1,K,'The cancelled subobject attempt leaves a gap concerning a common bounded subobject. The construction uses maps into X.','085 whole sheet','Keep the cancellation. The subsequent presentation argument needs no common bounded subobject.'),
122:(2,F,'The ambient version of bπ implies aπ without individual accessibility hypotheses. The literal implication fails. The ambient converse also fails at one rank.','094:6–8, 095:6,16–26, 096:5–12, 097, 103–104','Use bounded subposets with maxima. Singletons and large sets refute the literal version. Successors and nonzero limits separate the converse.'),
608:(2,F,'Literal bπ does not imply aπ. With the ambient correction, aπ need not imply bπ at the same rank either.','094:6–8, 095:6–30, 096:4–8, 104:8–16','One counterexample is vacuous and one has singleton stages. The ordinal example also addresses the repaired equivalence.'),
611:(2,K,'The proposed condition e′ and the unrestricted-term lemma are cancelled. The marginal warning distinguishes a large index from an adapted presentation.','096:4, 097:8–20','Only the replacement Lemma 2 is live. Preserve the scope of the deleted text.'),
640:(2,P,'For systems in E, bπ implies aπ without invoking accessibility of objects.','096:8–12, 103, 104:4–6','Upper bounds make subposets with greatest element cofinal. Their colimits are original terms.'),
123:(3,H,'Individual π-accessibility gives the slice and flattened presentation. Closure in M follows under aπ or ambient bπ. Generation alone fails to imply membership.','097:20, 098–102, 104:6','Pass from triples to a final large poset. Sets of size at most π show why the converse half of aπ is needed.'),
609:(3,H,'Under π-accessibility of Mπ objects the live lemma gives closure from aπ or ambient bπ.','097:20, 100:17, 104:6','Use accessibility in the Hom sense. No identification with an undefined notion of admissibility is assumed.'),
624:(3,P,'The colimit on triples is the iterated colimit over the slices and the index.','098:10–27, 099:4–15','Horizontal arrows with identity on the small object impose the transition relations between fibre cocones.'),
625:(3,H,'A presentation of X by π-accessible Mπ objects over an index large over π gives cocones for all diagrams of at most π arrows in Mπ/X, assuming each Mπ object is π-accessible.','100:6–19','Lift maps and enforce all equations at a later common index.'),
626:(3,P,'Under the stated hypotheses the cofinal restriction gives a presentation. Cofinality alone does not guarantee the comparison with bounded suprema.','100:19–34, 101–102:18','Close bounded collections of arrows under composition and finite cones. A cofinal set of successor ordinals can lose the colimit comparison at omega.'),
639:(3,K,'The citation in the note on ms.97 points to the final Lemma 2 on ms.90. The adjective changes between the two leaves.','097:18–20, 100:17, 104:6','Distinguish admissible from accessible, using only the latter with the meaning in SGA 4 I 9.3.')}
firstproof=['Diagonal and retract calculation.','Recursive closure, bounded unions and cocones. The single upper bound for the general case is an additional simplification in the draft.','Cofinal maxima, singleton variant of the size counterexample and the ordinal example.','Simultaneous factorization, cocones on triples and final poset with a fresh terminal object.']
for i,(k,status,statement,where,why) in data.items():
 eid='E:SA32:B-'+('item-' if i>500 else '')+'200'+str(i)
 r=rows[eid].copy();l=labels[k]
 r.update(statement=statement,place='Chapter 36, 36.'+str(20+k),printed_label=l,status=status,checks=me+' '+when+'. See records/C2_XIII_SIZE/comparison.md and '+loc[k]+'.',credited_to=credits[k]+' Current comparison and additions by '+me+'.',reason='157-4 '+where+'. '+why,processing_state='Scope checked against the drafted text. Production is separate.',printed_components=l)
 inv.append(r)
 if i<=123:
  events.append([l,first,me,'pre-comparison derivation',firstproof[k]+' The method hints and source fragments seen beforehand are recorded at the start of records/C2_XIII_SIZE/attempt.md. See SEAL.txt.',eid])
 events.append([l,when,me,'targeted proof check' if status!=K else 'used and rechecked in this run','157-4 '+where+'. '+why+' See records/C2_XIII_SIZE/'+loc[k]+'.',eid])
 if i in [121,123]:
  events.append([l,test,me,'computation or formal certificate',('407 finite posets, 2132 top enlargements and 146424 directed unions. A negative control finds 2624 bad unions.' if i==121 else '10 objects, 75 arrows, 500 composable pairs. The two-point target gives eight independent fibre choices and two compatible cones. Fresh apex tested.')+' Structural tests only. See records/C2_XIII_SIZE/checks.py and checks.out.',eid])
output('INVENTORY_candidate',None,sorted(inv,key=lambda r:r['row_id']))
output('CHECK_EVENTS_candidate',None,events)
SG='SGA4IAction';GK='GrothendieckDerivateursXIII'; XV='GrothendieckDerivateursXVwk';KO='KoenigSize13'
A='A. Grothendieck'; G='A. Grothendieck and J.-L. Verdier'
def method(k,role,names,key,where,how):
 l=labels[k]
 rd={SG:'Supplied SGA4I text, original marginal pagination.',GK:'Montpellier 157-4 autograph selections and supplied his_french TeX, manuscript pagination.',XV:'Montpellier 157-4 autograph selections and supplied his_french TeX, manuscript pagination.',KO:'IMU ICM 1904 proceedings, published 1905. Page images 154–157.'}[key]
 prov.append(['Proposition 36.'+str(20+k)+' '+titles[k]+' ['+l+']',role,names,key,where,how+' See records/C2_XIII_SIZE/'+loc[k]+'.',rd,me,when])
 methods.append([l,key,where,how,'Read at the cited place. See C2_XIII_SIZE/comparison.md.'])
method(0,'idea','Pierre Deligne, credited by '+G,SG,'I 9.0 p.139','Suggestion to study commutation with specified kinds of filtered colimits.')
method(0,'uses',G,SG,'I 9.1–3 pp.139–141 and 9.12–9.12.1 pp.149–150','Fix the large indices, accessible objects and filtration. Cover by increasing the stage to bound a presentation.')
method(0,'uses',G,SG,'I 9.16, 9.16.2 and 9.17 pp.155–156','Bound initial accessibility ranks and factor the identity through a presentation term. For retracts use a split idempotent on strict transitions over a limit ordinal.')
method(0,'uses','Julius König',KO,'§2 pp.145–146 and §3 p.146','At a countable-cofinality singular cardinal escape the nth sublist in coordinate n.')
method(0,'corrects',A,GK,'§7 ms.77, 157-4 scan 084:6–26','Retain the power-of-two calculation. The uniform assertion under GCH fails by König’s theorem.')
method(0,'corrects',A,XV,'§3 mss.16–17,19 and 66–67, scans 142–143,145,192–193','Use cofinal powers of two for the rank comparison. The assertion on ms.19 cannot justify arbitrary larger ranks.')
method(1,'extends',A,GK,'§7 mss.78–86, scans 085–093. Lemmas 1 and 2 and Propositions 1 and 1 bis.','Index by bounded subposets, take partial colimits and use unions for suprema. C2 uses a single upper bound throughout in the absence of specified choices.')
method(1,'idea',G,SG,'I 9.21.15–9.21.16 pp.169–170','Bounded subsets enlarged by transfinite closure under chosen bounds and a self-map. Compare the proof with the iteration on XIII mss.80–82.')
method(2,'completes',A,GK,'§7 mss.87–90 and 96–97, scans 094–097 and 103–104','Use the ambient diagram implicit in the proof and restrict to a cofinal family of partial diagrams with maxima. Preserve the distinct literal quantifier.')
method(2,'uses',G,SG,'I 9.12.2 p.150','Sets filtered by cardinality supply the ambient test for the literal quantifier.')
method(3,'completes',A,GK,'§7 mss.90–97, scans 097–104. Lemma 2, triples on ms.91 and margin of ms.93.','Simultaneous factorization in a slice, total category of slice objects and cocones in two stages. C2 makes the degree of filteredness explicit and supplies the conversion to a large poset.')
method(3,'extends',G,SG,'I 8.1.6 pp.65–67','Enlarge the finite construction with a fresh terminal vertex by replacing the countable ordinal by the successor of π and allowing at most π arrows.')
method(3,'idea',G,SG,'I 9.13.1 p.152','Compare bounded full filtered subcategories under a bound on hom sets. C2 uses bounded collections of arrows and closure under finite cones without fullness.')
output('PROVENANCE_candidate',None,prov)
output('METHOD_CREDITS_candidate',None,methods)
prior='SA32 agent b, individual runtime settings not identified in the supplied checks.'
for k,n,t in [(0,'B16 lines 202–205','Application of the König diagonal to XIII and the power-of-two check.'),(1,'B16 lines 206–207','Initial size π in the majorant recursion.'),(2,'B17 lines 208–211','Sets larger than π make the literal cofinality test vacuous.')]:
 projects.append([labels[k],'SA32','2026-11-27 (archive date)',prior,'005/final/agent_b_mathematical_checks.md '+n,t])
for k,t in enumerate(['Common-stage proof with the successor ordinal made explicit.','Single upper bound simplifies the reindexing, including non-strict stages.','Nonvacuous variant with singletons. Successor versus nonzero limit ordinals at the same rank.','A fresh terminal object at a larger ordinal for bounded diagrams. Generation-only control using bounded sets.']):
 projects.append([labels[k],'SERIES_BOOK_VI_C2 TOME_VI_B','2026-12-11',me,'C2_XIII_SIZE/attempt.md and '+loc[k],t])
output('PROJECT_METHODS','label work date model_with_setting locator method',projects)
flags=[]
def flag(n,j,t,v,why,c='likely'):
 fn='157-4_scan%03d.tex'%n
 assert len((D/'B/his_french/157-4'/fn).read_text().splitlines())>=j
 flags.append(['157-4',fn,j,t,v,why,c])
flag(87,10,'Starting size at most π₀','Use the stronger bound at most π in the application.','Line 8 only bounds the union by π. The written recursion under its exponent hypothesis also works from this size. Keep the weaker literal lemma.','certain as a strengthening')
flag(90,24,'J of size at most π₀','Use size at most π for the union argument.','Lemma 2 on the same sheet uses π. The smaller version is automatic since a poset large over π₀ of size at most π₀ has a greatest element.','certain as a strengthening')
flag(92,13,r'\varprojlim over the family A',r'\varinjlim','The comparison with the term at the union is the direct-colimit map. See ms.86, scan 093:5.')
flag(95,22,'Systems in M, as also in line 6','Systems in E for the ambient cofinality test.','Mss.87,89,96–97 test a presentation in the ambient category. The literal reading can be vacuous when the bounded stage of M is empty.','certain as a mathematical correction')
flag(97,20,'π-admissible','Use the explicit hypothesis π-accessible for the Hom argument.','The margin of ms.93 and the note on ms.97 specify accessibility. Preserve the earlier wording without assuming equivalence of two terms.')
flag(98,27,r'\mathrm{Filt}^{\pi}/X_i',r'M^\pi/X_i','The triples on line 10 restrict the source to M at the indicated stage. See also mss.92–93, scans 099:7 and 100:6.')
flag(100,23,r'p:\widetilde C\to C',r'p:\widetilde C\to I','The indicated fibres are indexed by i in I. The order in lines 28–31 compares the indices first and then the transported arrows.')
flag(143,7,r'\pi^{\pi_0} with uncertain relation to \pi','Keep the sign uncertain. The asserted consequence uses equality.','Scan 145:29 gives the proposed equality explicitly. At aleph omega the corresponding blanket consequence of GCH is false, regardless of this mark.','possible')
output('READING_FLAGS_candidate',None,flags)
