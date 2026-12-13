"""Record the root's actual complete Chapter 5 proof and scope checks, once."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import re

R=Path(__file__).resolve().parents[1]
C=R/'chapters/05_incidence_order.tex'
OUT=R/'records/INCIDENCE_ROOT_CHECK_RECEIPT.json'
assert not OUT.exists()
text=C.read_text()
clean=lambda s:re.sub(r'^\\resultid\{.*\}\n','',s,flags=re.M)
mathsha=hashlib.sha256(clean(text).encode()).hexdigest()
assert mathsha=='5bb0b9b5304f6514bbf9678ef086040cc09a6db446f7c4c91f57d1a033d248bf'
checks={
'io:def-ranked':'The endpoint ranks, full and partial flags, thinness and every completion graph are explicitly defined; infinite face sets remain permitted.',
'io:lem-adjacent-ranks':'Incoming neighbors recover each successive minimal layer. Path refinement proves adjacent covers and the inverse relation construction; retained maxima permit the stated flag extensions.',
'io:ex-rank-gap':'The four-element example has the displayed three height layers and the cover a<d omitted by adjacent-layer recovery.',
'io:ex-order-directions':'Identity on the six vertices preserves every chain, while the three distinct minimal/maximal count pairs rule out either claimed order isomorphism.',
'io:thm-flips':'Thin rank-two intervals give each unique involution. Nonadjacent replacements leave both neighboring entries unchanged and cannot cancel any selected changed entry.',
'io:ex-elementary-flags':'The square has eight incident vertex-edge flags, and the tetrahedron has the 24 ordered-vertex flags with the stated adjacent swaps.',
'io:thm-residues':'Allowed-change paths are exactly the omitted-generator orbits. Regular identification g↦gc turns flips into right multiplication, giving the exact coset fibre. General typed-incidence rigidity is proved by path propagation, with every object extending to a flag.',
'io:ex-octahedron':'Identifying only the two apices preserves all 48 original flags and their changes; the vertex fibre at the identified apex has exactly the two eight-cycle completion components.',
'io:thm-cosets':'Lower/upper parabolic factorization proves transitivity and produces a common coset representative for every chain. Intersection identities prove uniqueness, thinness, all residue connectivity, the full automorphism group and both inverse section maps.',
'io:cor-coxeter-polytope':'Davis support and parabolic presentation theorems give every required subgroup intersection and the nontrivial independent products; the two-generator section agrees with the full polygon classification.',
'io:prop-quotients':'Commuting lower and upper subgroups descend and identify the successive orbit maps. The final faithful-section conclusion explicitly specializes to the regular action F=G. The formerly missing regular-action qualification is documented with the natural S4 quotient map.',
'io:ex-dihedral-quotients':'All four-generator D8 independent products, the lower order drop, the six-generator internal example, and the rank-three (4,4) failure are checked. The added S4 map g↦g(3) witnesses the regular-action qualification by a two-to-one section map.',
'io:def-boolean':'Principal ideals use finite nonempty subsets; the total poset and color set may be infinite, and arrows preserve type and order.',
'io:thm-presheaves':'The category of actual elements and unique lower-face restrictions are inverse on objects and arrows. The colored coproduct retains repeated vertices of a color and does not impose global color injectivity.',
'io:prop-vertex-complex':'Unique lower subsets and least-upper-bound uniqueness prove the equivalence with global vertex-set injectivity and the precise order isomorphism.',
'io:ex-nonboolean-join':'The three atoms and top have every nonempty bounded join but lack all two-vertex subsets in the displayed vertex-set image.',
'io:ex-empty-type':'The singleton empty-type fibre adds an actual least object; deleting it gives the exact one-vertex inverse comparison.',
'io:thm-ordered-simplices':'Distinct vertices distinguish all position subsets. Ordered restrictions and semisimplicial arrows are inverse, including facewise bijections without global injectivity.',
'io:prop-global-orders':'Finite acyclicity gives a topological ordering; the exact-edge partial order requires the oriented relation itself to be transitive. The simplicial inclusion explicitly uses the injective canonical map d↦V_d.',
'io:ex-order-controls':'Opposed parallel edges and a directed triangle block total extension; the transitively ordered triangle boundary supplies the missing three-vertex simplex.',
'io:thm-realization':'The finite support-face gluing relation is closed, making the quotient Hausdorff. The displayed sorted-coordinate barycentric formula gives the inverse, with zero coefficients removing tie choices.',
'io:prop-order-reversal':'Reversing injections respects composition, and coordinate reversal intertwines each affine face map; the two descended maps are continuous inverses.',
'io:ex-two-edges':'Two distinct edge objects glue to a circle; their vertex-set quotient folds the two open edges onto the same interval with the stated fibres.',
'io:thm-overlap':'The omitted indices split on either side of max A. The two generated groups commute, and z=g_R x is an actual common lift under precisely the weaker source hypotheses.',
'io:ex-overlap':'The tetrahedron gives 24 complete flags and the four completions at a fixed edge. The common-transposition action gives the explicit two-element fibre in the overlap surjection.',
'io:thm-contour-involutions':'The two coordinate fibres give the involutions; ar≠br is exactly joint injectivity. Equivariant maps are local bijections, and alternating words identify connected components.',
'io:thm-contour-classification':'Reflection-free stabilizers in the infinite dihedral group are exactly nZ or zero; joint injectivity excludes n=1. The regular action, centralizer, rotations and reflections give the exact automorphism maps, including digons.',
'io:thm-contour-orientations':'Parity classes give both orientation fibres and the split automorphism sequence. Arbitrary oriented contours and fixed-point-free permutations are inverse via outgoing/incoming edges and actual edge objects e_v, on objects and arrows.',
'io:thm-contour-torsors':'The doublet quotient retains two distinct digon edges. Its map to outgoing edges is a bijection, and the associated inversion-twisted cyclic group has the explicit isomorphism [ω,k]↦i(ω)^k.',
'io:prop-contour-adjacency':'Rotation formulas give exactly successor and predecessor. Reflection fixed-point equations block their conjunction, and the four square reflections verify each separate-test failure.',
'io:prop-contour-joins':'A repeated endpoint pair exhausts degree two and forms a digon; all other bounded vertex pairs have their unique edge join. The given vertex-edge maps give polygon duality.',
'io:prop-graph-embedding':'The no-parallel-edge hypothesis is explicit in both existence and fixed-placement uniqueness. Moment-curve affine independence prevents all segment and vertex intersections, including the small-vertex cases.',
'io:prop-orientation-fibres':'Every one of the seven fibre-product bijections has its stated inverse, using a polygon orientation with a vertex or edge, or an edge-square parity class with one coordinate. Digons retain their actual edge objects.',
'io:lem-meet-join':'The upper-bound-set argument proves sup A=inf U(A) in all existing and empty-set cases. Nonempty bounded families and finite pairwise induction have exactly their stated scope.',
'io:thm-meet-criterion':'All bounded pair types are exhausted. The face-face case retains existence of a common edge as well as its two endpoints; the displayed meet/join generation and minimum valency deductions follow.',
'io:cor-vertex-embedding':'Generation by vertices and by incident faces proves both injective order maps and their intersection formulas for bounded meets and joins.',
'io:ex-torus':'The quotient (x,y)↦(x−y mod4,y mod2) has the stated kernel and all 8/16/8 incidences. The neighbor and diagonal images verify all four compressed clauses and the explicit pair of faces without a common-edge meet.',
'io:ex-two-triangles':'The full pairwise lattice operations and both diamond cases hold, while the two full-flag components remain disjoint six-cycles.',
'io:prop-convex-classes':'The minimal-face formula defines a convex face contained in every face through x. Opposite rays in an affine basis prove x is relatively interior; mutual minimal-face containment proves the exact segment-class equality. The one-sided interval control is separate.',
'io:thm-convex-faces':'Active constraints identify precisely the open classes and closed exposed faces of a compact polyhedron, including closure, affine-hull intersection, face intersections and faces of faces. Closed convex saturated subsets give exactly the same closed faces.',
'io:prop-convex-endpoints':'An essential inequality produces a relative facet, while the empty endpoint handles vertices. Compact line sections reduce each point inductively to a convex combination of finitely many vertices.',
'io:thm-polar':'Nearest-point separation proves the bipolar identity; positive averages expose dual faces, strict inequalities give the exact dimension, and both endpoints including dimension zero are retained.',
'io:thm-convex-interval':'The active cone has the face direction space as its lineality. The negative sum of active forms gives a compact positive section; homogenizing a face functional constructs the inverse interval map, including both endpoints and the empty lower face.',
'io:thm-lower-spheres':'Purity gives intrinsic ranks and cover increments. The link of a maximal chain through x is exactly the order complex of (x,y); Rourke–Sanderson supplies the PL link input. The topological purity extension uses Hatcher invariance of dimension only.',
'io:prop-link-dimensions':'Removing and adjoining τ give inverse upper-face/link poset maps. Simplex boundaries give both lower and internal dimensions; the upper sphere conclusion retains the interior/no-boundary hypothesis.',
'io:thm-topological-control':'The barycentric join homeomorphism and Cannon input give K≈S5. Difference and union with a circle edge identify the defective interval with the Poincaré sphere. The two-maxima join and reversed-chain maps verify the Q and opposite-poset controls.',
'io:ex-link-index':'Above a vertex of the triangular circle are exactly its two incomparable incident edges, giving S0 and the corrected upper-link dimension.',
'io:thm-coxeter-flags':'The singleton chamber determines w and the nested proper parabolic types determine a unique ordering. Internal swaps and right multiplication by the final generator give all changes, including rank one.',
'io:ex-coxeter-a2':'The two orderings over six chambers give twelve flags. The adjacent product has two six-orbits and each generator changes the stated parity, producing the full twelve-cycle.',
'io:prop-generating-torsor':'Equal labelled generating tuples differ exactly by the center. A torsor automorphism is forced by its value at one point, and generation gives A=Ad_w, yielding the exact automorphism-group isomorphism without a finiteness assumption on I.',
'io:prop-exceptional-order':'Torsor coordinates turn the last operation into right multiplication. The exceptional product squares to multiplication by a_j a_i; odd iterates exchange the final labels, proving the factor two and least-common-multiple formula with infinite order retained.'
}
pattern=re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|definition|remark|example)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}',re.S)
formal=pattern.findall(text)
assert len(formal)==51 and {label for _,label in formal}==set(checks)
now=datetime.now(timezone.utc).isoformat()
with (R/'CHECK_EVENTS.tsv').open(newline='') as f: events=list(csv.DictReader(f,delimiter='\t'))
before=len(events)
for kind,label in formal:
    events.append({'statement_id':label,'date':now,
        'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
        'type':'used and rechecked in this run' if kind=='definition' else 'targeted proof check',
        'outcome':checks[label]+' Complete printed statement/proof and source scope read; this full-chapter pass is post-exposure. Frozen mathematical source SHA256 '+mathsha+'.'})
with (R/'CHECK_EVENTS.tsv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(events[0]),delimiter='\t')
    writer.writeheader();writer.writerows(events)
record={'checked_at':now,'chapter_sha256':hashlib.sha256(C.read_bytes()).hexdigest(),
 'mathematical_text_sha256':mathsha,'formal_count':51,'checks':checks,
 'events_before':before,'events_after':len(events),'inventory_mutated':False,
 'read_scope':'All 51 full blocks and proofs; all 93 proposed full-source candidate scopes; all context entries and the separately recorded final clarifications.',
 'reading_route':'Whole chapter and source comparison after main derivation exposure. The supporting reconstruction and its separate source boundary are preserved at ROOT_SUPPORT_RECONSTRUCTION_FREEZE.json. No whole-chapter blind reproof claim.',
 'source_receipts':['records/sources/INCIDENCE_ROOT_TOPOLOGICAL_CONTROL.json','records/sources/INCIDENCE_ROOT_LINK_INPUTS.json'],
 'targeted_additions':'records/INCIDENCE_SCOPE_COMPLETIONS.json',
 'quotient_correction_certificate':'records/INCIDENCE_REGULAR_ACTION_CONTROL.json',
 'pending':'Final separate per-label/context/row audit and PDF admission.'}
OUT.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in record.items() if k!='checks'},indent=2))
