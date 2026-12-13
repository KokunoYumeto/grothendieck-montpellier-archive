"""11 Dec 2026, C2 Book VI B, worker blind31. Register candidates only.
Run in this folder after scans.py. The logic test does not claim to test categorical axioms.
"""
import csv,datetime,itertools,hashlib,json,re
from pathlib import Path
P=Path(__file__).resolve().parent
B=P.parents[1]; W=P.parents[3]; I=W/'input/B'; L=W/'input/new/txt'
me='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, worker blind31'
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def source(path):return list(csv.DictReader(path.open(),delimiter='\t'))
def raw(pat):
 f=next(L.glob(pat));return [(n,re.split(r'\xa0{8}',s)) for n,s in enumerate(f.read_text().splitlines(),1) if s.strip()]
def h(name):return (B/(name+'.tsv')).open().readline().rstrip().split('\t')
def save(name,head,rows):
 with (P/(name+'.tsv')).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(head)
  for r in rows:
   assert len(r)==len(head),(r,head)
   w.writerow(r)
truth=[]
for a,b,c in itertools.product([0,1],repeat=3):
 tests=[int(not(a and b) or c),int(not(b and c) or a),int(not(a and c) or b)]
 assert all(tests)==(a+b+c!=2)
 truth.append([a,b,c,*tests,int(all(tests))])
save('LOGIC','a b c ab_implies_c bc_implies_a ac_implies_b all'.split(),truth)
identifiers=sorted('B-03%03d'%i for i in [63,64,66,69,70,71,72,73,75,76,77,78,79,81,82])
select=[r for r in source(P.parent/'C2_LATE/CROSSWALK.tsv') if r['message']=='004' and r['row_id'] in identifiers]
assert len(select)==15
orig={r['eid']:r for r in source(I/'index/ENTRIES_TOME.tsv') if r['eid'] in [s['eid'] for s in select]}
d2={t[0]:(n,t) for n,t in raw('04*INV*') if t[0] in identifiers}
d3={t[-1]:(n,t) for n,t in raw('02_TOME*') if t[-1] in orig}
assert len(d2)==len(d3)==15
for no,t in raw('05*INV*'):
 if t[0] in d2 and d2[t[0]][1]!=t:print('D02 003 to 004 changed',t[0])
for no,t in raw('04_TOME*CHECK*'):
 if t[-1] in d3 and d3[t[-1]][1]!=t:print('D03 003 to 004 changed',t[-1])
save('D02_history',h('INVENTORY'),[d2[id][1] for id in identifiers])
save('D03_history',h('CHECK_EVENTS'),[d3[id][1] for id in orig])
i='prop:pog41-integrals';q='thm:pog41-cube';u='ce:pog41-cart';v='cor:pog41-scope';x='par:sa42-trunc';z='par:sa48-cubewords';a='par:sa45-base';l='prop:pog41-lists';k='prop:pog41-lifts'
spec={
63:([i,q,z],'XII, 157-3/312–326, ms.262–275 and following contents leaf','Proposition 20 is the comparison to the specified target. Section 8 on ms.265 starts the cube argument. The next contents leaf separately ranges over Appendix I.','Chapter 31 plus cube.tex',''),
64:([i,a,v,x],'XII, ms.78,149,263–265, 157-3/129,200,313–315','After replacing both legs by sieves the pushout is a union of two sieves. A chain belongs to the sieve containing its last term. The degenerate comparison of covers gives W(7) ⇒ W(7bis). No grid calculation suffices for the first claim.','Chapter 31 plus base.tex and trunc.tex',''),
66:([u,q,'ce:pog41-covers',x],'XII, ms.273–275, 157-3/323–325','The interval endpoints refute the pullback reading. Under the chapter hypotheses, replacing the initial vertex by a terminal object gives two retracts. For the map clause the n=0 cover of two cones over a two-point set has connected union but changes a branch from two components to one. Conservativity is missing.','Chapter 31 and existing truncations paragraph','Under the hypotheses of the conditional cube theorem, conservativity implies the cofibre test and the corrected pushout test. Closure of aspherical objects under retracts suffices for the object assertion but cannot alone imply the corresponding assertion for all maps of squares.'),
69:([a,i],'XII, Proposition 20, ms.262–264, 157-3/312–314','The three input corners are a span, and the canonical comparison targets the fourth. The conclusion on ms.264 expressly identifies the cocartesian test.','base.tex',''),
70:([q,z],'XII, ms.265–266,272, 157-3/315–316,322','The digit resembles a second 2. Its branch is over Y₁ via f₁, with f₂ already assigned to the rear. The diagram on 322 confirms the intended subscript. D02 and D03 treated another occurrence of X₁ on ms.263 and are not evidence for this reading.','cube.tex corrects the key','In the two cube diagrams the upper front vertex over Y₁ must be interpreted as X₁. The handwriting alone does not settle the digit.'),
71:([i,k,a],'XII, Theorem 4 and Corollaries 1–3, ms.146–149,262, 157-3/197–200,312','Theorem 4 uses the smooth integral of the three fibres. Corollary 1 assumes smoothness and aspherical fibre integrals, Corollary 2 specializes to a sieve pushout with smooth opposite leg, and Corollary 3 to two sieves. Only forward comparison enters.','Chapter 31 plus base.tex',''),
72:([i,a,x],'XII, ms.263, 157-3/313 and note 134 printed p.171. XVI, ms.3, 157-4/271','Read the marginal note on ms.263. The common-base axiom tests X/s→Y/s for every s, specializing to the weaker version at Y=S. The D03 manuscript locator 264 is displaced.','Corrected trunc.tex and Chapter 31','The margin of XII, manuscript p.263, invokes the common-base localization test of XVI, Loc (3 bis), manuscript p.3.'),
73:([q,v,l,x],'XII, ms.76–78,265, 157-3/127–129,315. XVI, ms.16–17, 157-4/290,293','Proposition 6 gives the cube-to-square direction. XVI lists the two directions separately and brackets the third clause. W₀ has the forward implication without reverse detection. The margin does not identify a single replacement theorem.','Chapter 31 plus trunc.tex',''),
75:([q,z,x],'XII, ms.76–77,267–268,270, 157-3/127–128,317–318,320','The four arrows to the terminal category test asphericity separately, with the middle two grouped. The reverse branch test for arbitrary comparisons is not a formal consequence.','cube.tex',''),
76:([q,v,x],'XII, ms.78,272–273, 157-3/129,322–323. XV, §3, Prop.3.1, ms.19, 157-4/145. XVI, §3.2, Lemma 3.2.1 and Corollary 3.2.2, ms.20–21, 157-4/296–297','Compare to the degenerate square by (i,1,j,1). The reverse clause then detects i from j. XV §3 concerns a cardinal filtration. XVI §3.2 treats the gluing criterion with four conditions including stability of weak members under pushout.','Chapter 31 plus trunc.tex','The degenerate cube derives conservativity from the reverse cube comparison. The gluing argument referred to in note 137 occurs in XVI §3.2. The reference there to XV §3 is misplaced.'),
77:([q,z],'XII, ms.272–275, 157-3/322–325. Contents 326. Appendix I ms.1–16 and II ms.17, 157-3/327,347,349–353','The first contents item assigns pp.1–16 to counterexamples with an aspherical open inclusion failing the cofibration test. The second begins on p.17. The letters in Corollary 2 come from p.272.','cube.tex','The three letters in Corollary 2 refer to the cube conditions on p.272. The range 1–16 on the separate contents leaf belongs to the counterexamples of Appendix I.'),
78:([q,z],'XII, ms.265,272,275, 157-3/315,322,325','The b condition groups both branch tests. Among the eight possible triples exactly 110, 101 and 011 violate the conjunction. This is a truth-table statement only.','cube.tex and LOGIC.tsv',''),
79:([i,a],'XII, ms.149,264, 157-3/200,314','Use both replacements and work over the given target. The formula holds strictly on the two pieces and transitions. Two out of three cancels the weak cover comparison.','Chapter 31 plus base.tex','After replacement the comparison factors through the ordinary pushout by φ_Q = πφ_Q′, where φ_Q′ is weak. Hence π is weak exactly when φ_Q is.'),
81:([i,a],'XII, ms.263, 157-3/313','The integral transformation has component p₁ at the first branch and identities elsewhere. Contravariance in the index does not reverse a natural transformation of input functors. The drawn λ must be reversed.','Chapter 31 plus base.tex',''),
82:([u,q,x],'XII, Cons.2, ms.273, 157-3/323','The pullback of the distinct endpoint inclusions into [1] has empty intersection. Both arrows from the initial object are intrinsic cofibrations for homology equivalences. Conservativity applied to the opposite branches of a pushout gives the corrected conclusion.','Chapter 31 and existing truncations paragraph','')}
save('SCOPES',['row_id','primary','additional','status','source','printed_support','comparison'],[[id,spec[int(id[-2:])][0][0],'; '.join(spec[int(id[-2:])][0][1:]),'proved at stated scope',spec[int(id[-2:])][1],spec[int(id[-2:])][3],spec[int(id[-2:])][2]] for id in identifiers])
rows=[]; events=[]; historical=[];loc=[]
for id in identifiers:
 m=int(id[-2:]); labs,src,out,scope,rev=spec[m]
 n,row=d2[id]; row=row.copy()
 eid=row[2]; n3,ev=d3[eid]
 d=orig[eid]; j=json.JSONDecoder().raw_decode(d['text'])[0]
 assert eid==ev[-1] and ev[0]==row[6]
 loc.append([id,eid,d['statement_at'],j['lines'],j['his_words'],n,n3,src,scope])
 if rev:row[4]=rev
 row[5]={'prop:pog41-integrals':'Chapter 31, 31.8 and Chapter 32, section 4','thm:pog41-cube':'Chapter 31, 31.4 and Chapter 32, section 4','ce:pog41-cart':'Chapter 31, 31.5 and Chapter 32, section 4','par:sa45-base':'Chapter 32, section 4 and Chapter 31, 31.8'}[labs[0]]
 row[6]=labs[0]
 if m==70:row[8]='The earlier record treats another passage. See records/C2_LATE_31/D03_history.tsv for the superseded link.'
 else:historical.append(ev)
 row[8]+=' '+me+', '+now+'. '+out+' See records/C2_LATE_31.'
 row[9]='A. Grothendieck, Les Dérivateurs, '+src+'.'
 if m==78:row[9]+=' The truth-table observation is credited to SA32-200444.'
 if m==76:row[9]+=' See also Brown and Rădulescu-Banu as distinguished in par:sa42-trunc.'
 row[10]=out
 row[11]='Checked at the scope of the amended text. Production evidence is separate.'
 row[13]='; '.join(labs)
 rows.append(row)
 events.append([labs[0],now,me,'targeted proof check',src+'. '+out,eid])
 if m==78:events.append([z,now,me,'computation or formal certificate','Checked all eight assignments by direct evaluation of the three implications. Exactly the assignments of weight two fail. See records/C2_LATE_31/LOGIC.tsv.',eid])
save('INVENTORY_candidate',h('INVENTORY'),rows)
save('CHECK_EVENTS_candidate',h('CHECK_EVENTS'),historical+events)
save('CHECK_EVENTS_C2_only',h('CHECK_EVENTS'),events)
save('LOCATORS','row_id eid indexed_source indexed_lines reading D02_line D03_line primary_source support'.split(),loc)
print(now,me,len(rows),'records',len(historical),'historical events,',len(events),'current events')
methods=[
 [a,'GrothendieckDerivateursXIIc33','XII, Proposition 20, ms.262–264, 157-3/312–314','Dwyer replacement and comparison from the integral over the three corners to the specified target. Only the cocartesian reading fits. The natural map on integrals has the direction of the replaced diagram.'],
 [a,'GrothendieckDerivateursXII','XII, Theorem 4 and Corollaries 1–3, ms.146–149, 157-3/197–200','Apply the forward comparison for a cover by two sieves. Then cancel its weak arrow in the comparison to the target.'],
 [z,'GrothendieckDerivateursXIIc33','XII, ms.265–275, 157-3/315–325','Compare the two vertical branches with the diagram on ms.272. Keep the two middle tests together, and retain conservativity for recovery of map tests from object tests.'],
 [z,'GrothendieckDerivateursXII','XII, ms.76–78, 157-3/127–129','Specialize to the constant terminal cover for objects. The comparison with the cover by X and the second open is a different degenerate cube.'],
 [z,'GrothendieckDerivateursAppendix','157-3/326,327 and 352–353','The separate contents leaf assigns pp.1–16 to counterexamples. The next problem begins at p.17.'],
 [x,'GrothendieckDerivateursXVI','XVI, ms.3,16–17 and 20–21, 157-4/271,290,293,296–297','Compare the over-commas over every base object in Loc (3 bis). Separate the three cube clauses. The Brown criterion of §3.2 uses all four hypotheses.'],
 [x,'GrothendieckDerivateursXVwk','XV, §3, Proposition 3.1, ms.19, 157-4/145','The proposed XV locator in note 137 concerns a cardinal filtration. XVI §3.2 gives the relevant gluing criterion.']]
save('METHOD_CREDITS','label precedent locator method status'.split(),[[*r,'Reviewed as specified in records/C2_LATE_31/READING.md.'] for r in methods])
prov=[]
for label,title,credit in [(a,'Changing the base before pasting, the prescribed corner','C2 clarifies the direction of λ and the wording in the light of the actual comparison on ms.264, following Proposition 31.8 and the historical SA32 readings.'),(z,'Reading the three conditions','The SA32 reading question and the logical check SA32-200444 are earlier project work. The C2 check uses the explicit diagram on ms.272 to distinguish the two subscripts. No claim about priority or exact handwriting.'),(x,'Truncations and the converse, manuscript cross-references','The corrected localization and Brown references compare the earlier project reading to the marginal notes. The separate gluing proof and human literature are documented with the companion truncations addition.')] :
 sub=[r for r in methods if r[0]==label]
 prov.append(['Chapter 32 §4 ('+title+') ['+label+']','uses','Alexander Grothendieck','; '.join(r[1] for r in sub),' / '.join(r[2] for r in sub),credit,'French manuscript transcripts and targeted facsimile comparison. See records/C2_LATE_31/READING.md, SCANS.tsv and LOCATORS.tsv.',me,now])
save('PROVENANCE_candidate',h('PROVENANCE'),prov)
save('PROJECT_METHODS','label work date model_with_setting locator method'.split(),[[z,'SA32','2026-11-27 (archive directory date)','Earlier SA32 team. See original project attribution.','SA32-200436 and SA32-200444, indexed parts/agent_b/items.json:8208–8225,8383–8400','Question about the front upper digit, and the truth-table test of three compound conditions.'],[a,'SERIES_BOOK_VI TOME_VI_B','2026-12-11',d3['E:SA32:B-item-200435'][1][2],'004 D03 lines 677–683','Compare the first branch and the induced arrows with the prescribed corner. The first-branch observation is distinct from the cube digit.']])
tested=(B/'chapters/32_cocones.tex').read_text()
for name in ('base.tex','cube.tex'):
 print(name,'present after whitespace normalization', ' '.join((P/name).read_text().split()) in ' '.join(tested.split()))
for n in [3,4]:
 pages=([127,128,129,197,198,199,200,*range(312,328),347,349,352,353] if n==3 else [145,271,290,293,296,297])
 with (P/('TRANSCRIPTS_'+str(n)+'.sha256')).open('w') as s:
  for page in pages:
   path=I/f'his_french/157-{n}/157-{n}_scan{page:03}.tex'
   print(hashlib.sha256(path.read_bytes()).hexdigest(),path.relative_to(I),file=s)
