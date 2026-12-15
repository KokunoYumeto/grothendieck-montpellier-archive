"""Review index SA32 B-link scopes against B-item counterparts. Advisory only."""
from pathlib import Path
from datetime import datetime,timezone
import csv,re,sys
base=Path(__file__).resolve().parent
def get(path):
 with Path(path).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def put(name,columns,rows):
 with (base/name).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(columns.split())
  w.writerows(rows)
a=[r for r in get("input/B/index/ENTRIES_TOME.tsv") if r["source"]=='SA32' and r["eid"].startswith('E:SA32:B-')]
book={r['source_id']:r for r in get("b/INVENTORY.tsv")}
advised={int(r['link_source'][-4:]):r for r in get(base/'LINK_ADVICE.tsv')}
match={}
for e in a:
 if 'B-link-' not in e['eid']:continue
 num=int(e['eid'][-4:])
 k=re.findall('K157-[34]-[0-9]+#[0-9]+',e['text'])
 items=[x for x in a if any('"'+v+'"' in x['text'] for v in k)]
 placements=[book[x['eid']] for x in items]
 if not placements or not all('awaiting' not in r['processing_state'] for r in placements) and num not in [108,186]:continue
 match[num]=(e,k,items,placements)
 if len(sys.argv)>1 and int(sys.argv[1])<=num<=int(sys.argv[2]):
  print(num,e['text'])
  for i,r in zip(items,placements):
   print(r['row_id'],r['statement'],r['printed_components'],r['status'])
scope={
 4:'The forward reference on IX p.19 reaches representability on pp.21–22. The adjunction follows formally by Yoneda if both representing objects exist.',
 5:'IX p.21 recalls p.14 on the comparison with Quillen. It remains a proposed comparison at that point. Representability alone proves only the adjunction.',
 35:'The corollary on ms.85 assumes reversible gluing. The classical Dwyer condition makes each reached boundary presheaf representable, hence its elements have a terminal object. Mere asphericity need not give such an object.',
 36:'At a terminal complement the crossing bimodule has no further variable. The coend is the ordinary presheaf direct image, and the post-change slice is its category of elements.',
 37:'The presheaf d↦π₀(d↓f) gives an ordinary final functor followed by a discrete fibration. Factoring f after the projection of the elements of a presheaf computes its direct image. The fundamental-group consequence is secondary.',
 38:'The earlier consequences on generated cosieves assume reverse excision in the indicated directions. The parallel pair refutes unrestricted boundary recognition by intrinsic cofibrancy.',
 39:'Both generalized Dwyer classes survive cobase change by composition of presheaf direct images or of ordinary final functors. No reverse axiom is needed for this preservation.',
 40:'The right adjoint is to the inclusion into the generated cosieve. Compare Thomason, Definition 4.1 p.313 and Proposition 4.3 p.314. This does not characterize all intrinsic cofibrations.',
 41:'The definitions on ms.88–89 concern a presheaf and then the terminal presheaf of a category. The final-fibre argument uses connected nonempty lift categories.',
 42:'Under W₀-properness the component formula gives the direct image formula. A total final fibre then gives totality of the category.',
 43:'The fibred integral has two transformations to the central inclusion. They give equality after localization even though the original diamond need not commute strictly.',
 44:'Closed pieces retract onto the two branches in the fibred model. Opposite-edge recovery needs the reverse hypothesis. Compare also the separately indexed later clauses at 0180.',
 45:'XII pp.76–77 concern three implications involving intersection, both branches jointly, and union. Use the later separation of the clauses without certifying every marginal number.',
 46:'XII Proposition 13 starts on p.125 and concludes on p.126. Comparing a leg and the opposite inclusion in both directions uses the full W(7 bis).',
 47:'The comparison of two homotopy pushouts reduces to the cover cube. Retain the full cube axiom for all three inferences.',
 48:'The analogous cube assertion occurs on pp.126–127 after Proposition 13. Preserve the reference to p.125 as a possible locator slip.',
 49:'The cartesian comparisons become identities under the map defined by a strict cocone. This explains how a noncommuting integral diamond gives a strict comparison to the last object.',
 50:'Twisted-arrow reversal uses both weakly equivalent projections. The proof uses the category of small categories. Other derivator domains would require closure under the construction.',
 51:'The four comparisons lead to the compatibility question on XII p.143. The later proof uses naturality of reversal and cancellation in the localization.',
 52:'The strict fibre comparison supplies the forward test under smoothness. Recovery of the central fibre from the outside fibres and total requires reverse detection.',
 53:'Theorem 4 and its first three corollaries use forward gluing. The converse steps involving the missing slice in Corollaries 4 and 5 need the stronger hypothesis.',
 54:'The postponed one-point claim on p.85 reappears in Theorem 4, Corollary 4 on p.149. Keep the W(7 bis) assumption. Both source keys concern this return.',
 55:'The lift comparison also applies in the slice at a central object. No reading of the deleted numeral is needed.',
 56:'The p.85 marginal reference points to p.149, Corollary 4 of Theorem 4. Preserve the earlier draft numbering as history and the reverse assumption as a condition.',
 57:'XII pp.152–155 give the integral of slices at a central vertex and the integral of strict fibres. Each strict fibre retains only arrows over an identity.',
 58:'Use the dual Street–Walters factorization. Kelly, Theorem 4.67 and §4.7, pp.70 and 73–75, gives the component account. The prescribed values on representatives force uniqueness over the base.',
 59:'Canonical cartesian lifts map to identity arrows under the strict comparison. This yields the prescribed strict-fibre model without assuming the fibre is full.',
 60:'The mixed Hom sets in the ordinary pushout are computed by left Kan extension. The criterion retains the sieve, pullback and complementary object assumptions.',
 61:'The slice comparison is ordinary final under the stated object conditions and W₀-smoothness. A local isomorphism supplies the necessary lifts.',
 62:'A map of presheaves over a fixed base induces a local isomorphism on elements because arrows with fixed target lift uniquely.',
 63:'A sieve leg and the corresponding smooth vertical map give the homotopy pushout via the strict-fibre test and forward gluing.',
 64:'The local annotation uses only the forward gluing direction on XII p.169. Its mathematical analogue in XVI is (6a). The older note about an unchecked later numeral should not certify a literal reading.',
 65:'The intrinsic W-cofibration test is Definition 2(c), ms.110. Pages 99–100 concern the withdrawn fork. The initials on p.168 are expanded in the edition without specifying a passage.',
 66:'The cancelled W₁ clause returns to the list on p.171. Use sections of local sets and surjectivity for torsor classes with constant groups.',
 67:'The two issues concern the minimum class and invariance of the pointed construction. The edition distinguishes them in notes 113 and 114. Leave unclear marginal signs unresolved.',
 68:'The degree-one tests and based-loop calculation occur on pp.171–172. The reference to beginning again describes the method.',
 69:'For n≥2 and constant coefficients the restriction edge is evaluation on πₙF→πₙX→Hₙ(X). The two uses of alpha have different targets.',
 70:'The degree-two comparison uses the exact rows, corrected source term and Hurewicz. The higher edge is induced by sphere evaluation. These are method attributions.',
 71:'Keep the induction aₙ⇒bₙ⇒cₙ⇒aₙ₋₁. The terminal subscript is forced by connectivity of the fibre.',
 72:'The reference to the degree-one criterion on p.188 reaches manuscript p.171. Page 71 concerns a different discussion.',
 73:'For n≥2 and an (n−1)-connected base, transgression for the contractible based path space identifies degree n−1 loop cohomology with degree n base cohomology.',
 74:'Naturality of the first unit evaluated at the second proves equality of the two composite units. The source of the second component is the value of the second replacement.',
 75:'The full inclusion induces the equivalence after localization. The composite beginning at the original slice can identify distinct arrows.',
 76:'Thomason supplies model factorizations and right properness, which imply the required intrinsic replacements. Use the proof locators pp.318–319, Theorem 4.9 p.321 and Corollary 5.5 p.323. Quillen is background.',
 77:'The reference is to W(4a) on pullbacks and W(4b) on fibre comparison, ms.53. Keep the later localization tests on p.215 distinct.',
 78:'Choosing model-category structure is an analogy for extra data. There is no explicit theorem of Quillen at this pointer.',
 79:'The fence endpoints jointly form a Dwyer sieve for n≥2. Thomason supplies the gluing theorem. The Cartan–Serre comparison indicates the method and identifies no paper in the manuscript.',
 81:'The earlier fence cylinder gives a Dwyer sieve followed by a weak map. The pair of endpoints requires n≥2 in the chapter convention.',
 82:'The weak cylinder projection makes both sections weak. For naturally transformed functors their localization images agree and their W-membership agrees by two out of three.',
 83:'Read the three homotopy-fibre requirements on pp.215–218 alongside the factorization of p.240. The all-fibrant proviso matters for varying bases.',
 84:'Cisinski, Definition 1.1 and Theorem 2.21, pp.321 and 348, realizes the right-extension side for finite direct diagrams. This editorial comparison gives no unrestricted pushout claim.',
 85:'The completion uses the comparison with good cospans and the descent lemma for relative adjunctions. The proof of the postponed comparison is a separate step.',
 86:'The replacement factors a map as a weak map followed by an intrinsic fibration. The dual direction concerns pushouts.',
 87:'The formula on intrinsic pairs descends via the equivalence from the full subcategory of good cospans. Scope includes the proof of that equivalence.',
 88:'Evaluation and constants preserve pointwise weak arrows. Evaluation at a terminal index is right adjoint to constants for presheaves and left adjoint for covariant diagrams.',
 89:'After replacing the first homotopy-cartesian square by a pullback, the same comparison tests the second square and outer rectangle. Keep the first-square hypothesis.',
 165:'Use Loc(1), segment asphericity and the split fibration condition. The sections of the cylinder projection are weak by cancellation. Loc(1c) is needed in the homotopy inverse argument.',
 166:'The p.133 bis pointer returns to XV 9.12. XVI p.13 refers to XII pp.20–22 in substance. The component collapse requires the fibre condition or another repair. The bare absolute axioms do not imply it.',
 168:'Read the interleaved leaves with the component lifting step. Under component preservation a point lifts up to a path, which shortens the representing zigzag.',
 169:'The comparison from the integral and the presheaf monomorphism argument require only forward gluing in the stated relative setting. Recovery of an input is separate.',
 170:'The earlier loci cover the three cube tests, end of the pullback argument and comparison of squares. Preserve the stronger assumptions on the reverse conclusions.',
 180:'The later definitions and gluing lemma separate the forward cylinder argument from the reverse tests. Keep the hypothesis on pushout stability of acyclic cofibrations.',
 181:'The theorem matching the reference to pp.108–113 is VI, Theorem–Scholium 2. It uses agreement between fibrant objects plus replacement. The same XII pages have different content.',
 182:'XII p.218 points to factorization on p.240. The comparison and adjunction with the extra testing class are in VI pp.108–113. Preserve the hypotheses on the objects being compared.',
 193:'The finite-subset poset of an arbitrary family is filtered. Loc(8) applies, whereas Loc(8 bis) only concerns sequences. This establishes preservation under the finite preservation assumption.',
 194:'The note reaches XVI §4.4.15 on ms.66–68. The author explicitly reserves verification. The present proof uses the relative axiom. The factorization-only implication remains separate.',
 198:'For comparison with A5.2 and A5.3 use the finite exceptional-support class and its 58-object witness. Arbitrary decomposition fails for countably many copies. The merger example gives the other separation.'
}
for n,r in advised.items():scope[n]=r['proposed_scope']
replace={
35:'prop:pog41-point prop:sieve-weights-actions par:sa45-near par:sa46-onepoint',
37:'prop:final-truncations prop:total-comprehensive-factorization lem:act27-bases',
43:'prop:weight-pasted-span par:sa47-arms',
54:'par:sa46-onepoint prop:pog41-point',
56:'par:sa46-onepoint prop:pog41-point',
64:'par:sa45-closure prop:pog41-presheaf prop:corrected-axiom-dependencies',
166:'prop:wk27-chain ce:wk27-merge cor:wk27-connected thm:wk27-perfect',
194:'prop:pog41-lists thm:wk27-relative rem:wk27-scope',
198:'prop:wk27-support lem:wk27-access ce:wk27-518 ce:wk27-merge'
}
append={
38:'par:sa45-closure prop:sa45-circle',
39:'prop:weight-cobase-excision',
40:'sec:excision-clauses-dwyer',
44:'prop:corrected-axiom-dependencies',
45:'prop:corrected-axiom-dependencies',
51:'par:sa47-arms',
62:'par:m19-elements',
71:'thm:be41-twisted',
76:'par:choice-loci',
82:'par:match-segment-assumptions',
85:'par:m19-relative',
170:'prop:corrected-axiom-dependencies thm:pog41-cube',
180:'par:sa42-trunc',
193:'sec:wk27-sums',
}
chapter={}
for ch in Path('b/chapters').glob('*.tex'):
 for i,l in enumerate(ch.read_text().splitlines(),1):
  for lab in re.findall(r'\\label\{([^}]+)\}',l):chapter.setdefault(lab,[]).append(ch.name+':'+str(i))
rows=[]
for n in sorted(scope):
 e,k,items,placements=match[n]
 labs=advised[n]['printed_components'] if n in advised else placements[0]['printed_components']
 labs=replace.get(n,labs).replace(';','').split()+append.get(n,'').split()
 for lab in labs:assert len(chapter.get(lab,[]))==1,(n,lab)
 assert labs,n
 group='XVI' if k[0].startswith('K157-4') else 'IX' if n<10 else 'XII'
 kind='mathematical relation'
 if n in [4,5,43,48,54,56,64,65,66,67,68,72,77,86,88,107,108,166,168,170,181,182,186,193,194]:kind='source relation'
 if n in [40,58,76,78,79,84,93,100]:kind='method attribution'
 if n==198:kind='project comparison'
 rows.append([book[e['eid']]['row_id'],e['eid'],group,kind,'; '.join(k),'; '.join(r['row_id'] for r in placements),'; '.join(x['eid'] for x in items),e['statement_at'].rsplit('/',1)[-1],'; '.join(x['statement_at'].rsplit('/',1)[-1] for x in items),'; '.join(labs),'; '.join(chapter[l][0] for l in labs),scope[n],e['text'].split(' K157-')[0]])
put('LINK_FULL.tsv','link_row link_source origin scope key item_row item_source source_link source_item printed_components chapter_loci proposed_scope historical_link',rows)
put('LINK_FLAGS_EXTRA.tsv','cote page_file line transcription_has likely_reading why how_sure',[
['157-4','157-4_scan285.tex','8','XII th. 2 p. 31','XII pp. 20–22','XVI, ms.13, PDF 285, footer 284. The cramped insertion resembles 31. XII p.31, PDF 82, instead contains the end of a slice argument and Proposition 6 on smooth base change. The collapse under the fibre hypothesis is on XII pp.20–22, PDF 71–73. Its first leaf also refers to XV 9.12 on p.133 bis.','certain as a mathematical reference, numeral left as written']])
print('advice',len(rows),'retained subset',len(advised),'new',len(rows)-len(advised))
from collections import Counter
print(Counter(r[2] for r in rows),Counter(r[3] for r in rows))
