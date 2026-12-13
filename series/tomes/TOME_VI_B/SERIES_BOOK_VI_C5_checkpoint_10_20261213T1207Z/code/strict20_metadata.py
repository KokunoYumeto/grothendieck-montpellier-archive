from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'





V=B/'records/strict20';F=B/'records/independent_ind_strict'
def append(p,t):
 prev=p.read_text()
 if t.strip() not in prev:p.write_text(prev.rstrip()+'\n\n'+t.strip()+'\n')
lit=rows(B/'LITERATURE.tsv')
for z in rows(F/'READINGS.tsv'):
 if not z['role'].startswith('human primary'):continue
 x=next(v for v in lit if v['key']==z['item'])
 x['access_tier']='a';t='records/independent_ind_strict/READINGS.tsv'
 if t not in x['reading_record']:
  x['reading_record']=t+('; '+x['reading_record'] if x['reading_record'] and not x['reading_record'].startswith('Metadata registration') else '')
 if x['scope'].startswith('Metadata registration'):x['scope']=z['read']
 elif z['read'] not in x['scope']:x['scope']+=' '+z['read']
save(B/'LITERATURE.tsv',lit)
(V/'COMPARISON.md').write_text("""# The two strict classifications, 4.183–192

10 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B, root and collar_methods. No human review. For each of the eight source assertions see records/independent_ind_strict/SOURCE_MAP.tsv, the readings with URLs, exact pages and hashes in READINGS.tsv and the scope of prior exposure in EXPOSURE.md. The admissible source statements are indexed by their EIDs; unchanged inputs used during the derivation are not redistributed. The proof text called first.md precedes comparison; the separate argument with cells in dimensions two and three was added after that point. The controlled acyclic resolution is a previously proved input, not counted as independently rediscovered here. Verification is by the same model.

## Claims and credits

The Gray cylinders are ordered. Naturality on degeneracies uses that a repeated pair survives at least one cut factor. We do not assert symmetry. Gagna supplies the comparison before quotienting, Ara and Maltsiniotis the tensor on simplex complexes, Ara the cylinder conventions, and Steiner the chain adjunction. In 4.185 a cocycle on a triangle is a degree-two label and the tetrahedral sum is zero. The unique strict functor misses a nonzero class. This corrects the proposed extrapolation, not the source count. E.4 concerns categories of transformations before passage to components. For strict functors from groups the endomorphism squares must be invertible even if the vertical component is not.

The unrestricted index proof uses full extension over the acyclic map, or a bounded-category splitting. The filtered proof uses preservation of injections. Taking products is done in functor categories before passing to components. In 4.190–192 use Bousfield 1975, Theorems 5.2, 5.5 and the constructions on pp.138–141 for the group localization. Our added arguments pin down the relative dimension and cardinal bound in one universe, realize the units on the given classes of components, and keep the indexing diagram. A homology equivalence need not be acyclic. No original-proof comparison is claimed for A.2; the auxiliary remark in the research materials has not been admitted as that receipt.

Compared the eight INDLOCAL statements with their sources and searched the B library, earlier papers and field for Street nerve, invariant ind-object, ind-representable and Bousfield group localization. The attached Hubert text dktheta.tex line 2310 uses the nerve; it is not the small-colimit comparison. External queries: “site:hexagonmath.org groupoids invariant ind representability Street nerves homotopy localizers strict category”, “Strict omega categories weak equivalences invariant functors ind-representable Bousfield localization groupoids Street nerve small colimit Gagna” and “site:arxiv.org strict categories construction Bousfield localization groupoids small colimits representable homotopy types Grothendieck”. The search returned a related general reference to the Street nerve, no match for the strict on-index classifications. We cite verified primary texts only. No claim of priority follows from these searches.
""")
append(B/'TOME_PLAN.md',"""## Chapter 4, §§4.34–35

Strict higher categories follow the ordinary classification. Retain all three comparisons for Street invariance, the strict two-groupoid counterexample, and the integral result for arbitrary presheaf colimits on the specified small diagram. No identification of diagrams in the presheaf category with homotopy colimits of spaces.""")
append(B/'NOTATION.md',r"""## Strict conventions

INDLOCAL B.1, B.4, E.1–6: $N_n$ is Street's nerve, $B_n$ its realization, $\mathcal H_n$ the transformation quotient of strict categories with one of the three specified cylinder conventions. Infinity denotes strict globular omega-categories. $\Pi$ imposes the triangle relations and inverts every arrow. $S$ in §4.35 means maps of groups inducing an integral isomorphism on $H_1$ and an epimorphism on $H_2$. $E_{\mathbb Z}$ is the resulting reflection. Original ranges and label concordance: records/independent_ind_strict/SOURCE_MAP.tsv.""")
append(B/'DECISIVE_STEPS.md',"""## Classifications 4.188 and 4.192

A transformation over a group is a homomorphism to an automorphism group of squares. A bound just on possible source and target functors misses the two transformations for the quotient C2 to the trivial group. Counts 16 against 16 for the projection from A5 times C2 check the positive finite case. This does not simulate the infinite cardinal bound. The binary cocycle example checks one strict functor against two classes, with 16 interchange tests; the ordered simplex calculation checks 6,427 ordinal maps. The unfiltered parallel-pair control identifies two classes after taking a colimit. To preserve injections use a filtered index; to cover arbitrary diagrams use the demonstrated extension or the splitting. For the integral reflection, extension without uniqueness does not give a unit. Apply the same lifting to the fold: the two maps out of the amalgam must agree. A free-group map adjoining an extra generator has the extension property into any nontrivial group but fails uniqueness, and fails the H1 test, as required. See records/independent_ind_strict/checks.out and VERIFICATION.md.""")
append(B/'REFEREE.md',"""## E:INDLOCAL B.1, B.4 and E.1–6

See records/strict20/COMPARISON.md. Check extensions into an arbitrary target using the chosen lifts of the two-cells. On relative chains the boundary from the three-cells is the identity over the universal cover. This is a statement about the relative pair, not a contraction of the absolute chains. In the separate integral argument countable restrictions are made in both groups with bounding chains adjoined in the next pair. The optional mapping-space application is not a ninth admission.""")
print(len(lit),NOW)
