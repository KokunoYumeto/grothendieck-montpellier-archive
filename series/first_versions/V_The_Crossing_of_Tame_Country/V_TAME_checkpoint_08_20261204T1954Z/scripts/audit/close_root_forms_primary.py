"""Close explicitly identified primary-page revisions after root's full rereading of the additions."""
from pathlib import Path
import csv
D=Path(__file__).resolve().parents[2]
p=D/'audit/PART_E_root_forms_rows.tsv'
with p.open() as f:
 reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
closures={}
def add(cote,pages,text):
 for n in pages:closures[f'{cote}/{cote}_scan{n:03}.tex']=text
add('156-8',[13,14], 'Independently reread the entire added relative-compatibility proposition and proof: least carriers over the intersection give both compatibility and disjointness biconditionals; matching families glue only when the union is admitted. The Raff inverse-limit formula and locality of incidence/refinement/compatibility are proved, with their quantifiers. See prop:workshops-relative-compatibility and eq:workshops-refinement-limit.')
add('156-8',[18,33], 'Independently reread the explicit set-like classification by an elementary-figure subcollection closed under faces and containing point figures, including residual reconstruction and reflection hypotheses. The distinction between actual empty/point loci and formal objects is maintained. See eq:workshops-setlike-classification.')
add('156-8',[22,23], 'Independently reread the separate-sort reconstruction: both sorts are separated, each element has a least incident figure, bounded unions are literal unions, incidence is recovered by the displayed order, and all lower subfigures are admitted. It is not conflated with abstract lattice primality. See eq:workshops-two-sort-order.')
add('156-8',[29,30], 'Independently reread the full open-refinement/incidence factorization, exchange axiom and proofs of uniqueness, transitivity, antisymmetry and least-carrier recovery. The carrier argument proves precisely the claimed reconstructed full-refinement order.')
add('156-8',[53,54,55,56,57], 'Independently reread the inclusion/surjection factorization, typed direct and inverse images, projection formulas, ambient versus relative unit, complement rule, and three-point calculation. The inclusion operation has its correct target, and the relative-unit identity is explicit. See eq:workshops-inclusion-projection.')
add('156-8',[59], 'Independently reread the worked product with a fixed non-elementary figure: the image need not be elementary, and the calculation distinguishes that operation from elementary-image morphisms.')
add('156-8',[60,61,62,63], 'Independently reread the incidence-lower substore construction and carrier-closure proof, redundancy of the extra retention clause, inherited figures and admitted unions/nonempty intersections, and failure to preserve the empty meet without the top. Locus inheritance assumes all relevant loci are retained; geometric/cofinal-subdivision proposals remain qualified. See subsec:morphisms-figures.')
add('156-8',[67], 'Independently reread the injective face-isomorphism implication and the least-carrier proof that full-refinement reflection plus injectivity gives open-refinement reflection. Disjointness reflection is separate and has its counterexample; support reconstruction is cross-referenced.')
add('156-8',[71,72], 'Independently reread the normalized external-shadow cover, membership-profile quotient and duplicate-point example. Faithfulness is distinguished from set realization; the withdrawn pseudo-segment claim and proposed distance threshold are explicitly qualified rather than asserted.')
add('156-8',[98,99,104,107,108,109,110], 'Independently reread the connected-prefigure parametrization F_T minus selected outer endpoints and its converse/uniqueness, the positional component ordering, and the distinction between compatible touching pieces and strongly separated components at a shared endpoint. Empty cases are included; H alone does not imply ambient openness, as the discrete-chain counterexample shows. See eq:workshops-connected-prefigure.')
add('156-8',[100,101,102,112], 'Independently reread the exact H hypothesis (minimal means least; maximal means greatest), the four endpoint-sensitive interval support formulas, and the exterior-interval witness proof including extremal cases. Endpoint deletion removes point objects rather than interval objects. See eq:workshops-endpoint-supports.')
add('156-8',[116,117,118,125], 'Independently reread irredundant composition, the exact open-shadow union under H, recovery of maximal intervals and full-refinement-maximal points, endpoint recovery, and least closed constructible envelope sigma(closure Phi). The touching-interval example explicitly exhibits a vertex returning redundantly after closure. See eq:workshops-irredundant-support and eq:workshops-constructible-envelope.')
add('156-8',[126,127], 'Independently reread the no-unused-vertices flag encoding and exact cosupport formula, including both exterior positional regions. The artificial-flag example shows why the hypothesis is needed. See eq:workshops-no-unused-vertices and eq:workshops-flag-cosupport.')
add('156-9',[13,16], 'Independently reread the ordinary/generalized flag encoding and exact complementary-shadow formula with its no-unused-vertices and endpoint qualifications. A formal unused flag point cannot be inferred from the figure. See eq:workshops-no-unused-vertices and eq:workshops-flag-cosupport.')
add('156-9',[14,18,19,20], 'Independently reread the five-type endpoint-status duality table and the finite complement/double-complement computation. Internal cut vertices disappear permanently under composition while relevant extremal vertices can disappear and return; no unqualified equality of all raw shadows is claimed.')
add('156-9',[21], 'Independently reread raw-open-shadow recovery using full-refinement-maximal isolated point objects, rather than open-maximal retained endpoints; interval and endpoint recovery are treated separately.')
add('156-9',[27,28], 'Independently reread the lexicographic residual-point order with endpoint markers and the explicit three-versus-four-object retained-cut counterexample. Point order alone reconstructs a polar completion, not every raw open-shadow store. See ex:workshops-raw-cut.')
add('156-9',[30], 'Independently reread the refinement-connected component decomposition and its necessary cross-disjointness hypothesis; the universal coproduct failure remains separately demonstrated.')
add('156-9',[31,32], 'Independently reread the positive open-shadow carrier-closure argument: exchange gives the intermediate open carrier and uniqueness in the common figure identifies it with the original carrier. The triangle example still refutes the stronger statement for an arbitrary polar subset.')
add('156-9',[76], 'Independently reread the complement-graph description with the extra radical choice and the one-vertex example. The strict nonorthogonality graph alone does not determine reflexive radical behavior.')
add('156-9',[79,80], 'Independently reread the canonical singleton-polar comparison preorder and its separation qualification; order and complement recovery are connected explicitly to the principal-ideal representation.')
add('156-9',[85,86,88], 'Independently reread the lower-approximant density test, including membership in the dense family, the orthogonality/complement proof recognizing joins, and the compatible-preorder variant. Order density is not conflated with topological density. See eq:workshops-lower-density.')
add('156-9',[130,131], 'Independently reread the admitted-figure induced maquette, strict residual full-refinement closure, broad residual disjointness and compatibility carrier proof, and the separate density condition needed for support embedding. See subsec:morphisms-figures.')
n=0
for r in rows:
 if r['verdict']=='revision requested':
  if r['row_key'] not in closures:raise ValueError(r['row_key'])
  r['verdict']='pass after revision';r['evidence']+=' CLOSURE: '+closures[r['row_key']];n+=1
with p.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
print(f'Closed {n} independently reread revision rows; total {len(rows)} primary rows.')
