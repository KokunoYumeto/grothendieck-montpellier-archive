"""Restore nineteen approved occurrences from a newly checked full derivative."""
from pathlib import Path
import csv,json,hashlib,datetime,shutil
R=Path(__file__).resolve().parents[1];REC=R/'records/C2_INTEGRATION'
S=Path('/tmp/series_book_i_c2/fresh_old_nerve_recovery')
D=REC/'OLD_NERVE_RECOVERY';D.mkdir(exist_ok=True)
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2; /root/integrate_tome_a'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
src=S/'CHAPTER_OLD_NERVES_EN_RECONSTRUCTED.tex'
assert sha(src)=='cba5abda30bfbcf0241ab2993e000f7bec14a94f144e1e74f853233e9e2881c0'
copied={}
for p in S.iterdir():
 if p.is_file():
  q=D/p.name;shutil.copyfile(p,q);copied[p.name]={'bytes':p.stat().st_size,'sha256':sha(p)}
chapter=R/'chapters/10_old_nerve_examples.tex';shutil.copyfile(src,chapter)
t=R/'TOME.tex';s=t.read_text()
if r'\input{chapters/10_old_nerve_examples.tex}' not in s:
 s=s.replace(r'\input{chapters/10_nerve_defects.tex}',r'\input{chapters/10_nerve_defects.tex}'+'\n'+r'\input{chapters/10_old_nerve_examples.tex}');t.write_text(s)
with (R/'records/ADJUDICATIONS.tsv').open() as f:ad={x['row_id']:x for x in csv.DictReader(f,delimiter='\t')}
m=json.loads((S/'UNIT_MANIFEST_RECONSTRUCTED.json').read_text());assert m['count']==19
units=[];ids=[]
for u in m['units']:
 assert all(i in ad for i in u['ids']),u
 units.append([u['label'],chapter.name,sorted({ad[i]['cluster'] for i in u['ids']}),u['ids']]);ids+=u['ids']
assert len(ids)==len(set(ids))==19
save(REC/'UNIT_MANIFEST_OLD_NERVE_RECOVERED.json',units)
review=REC/'OLD_NERVE_RECONSTRUCTED_DISTINCT_REVIEW.md'
review.write_text(f'''# Complete reconstructed old-nerve chapter: distinct source-aware review

Actual finalization: {NOW}. Reader: {WHO}.
The complete1721-line mathematical draft was read in five contiguous ranges,
with no skipped proof. Its final Methods-line addition was then checked.
Final copied source:73046 bytes, SHA256
cba5abda30bfbcf0241ab2993e000f7bec14a94f144e1e74f853233e9e2881c0.
Verdict: PASS every one of the19 assigned occurrence scopes and all necessary
printed supporting arguments. This is a new source-aware review of a new
derivative, not a recovered old hash or a newly blind reconstruction.

## Foundations and the general décalage calculation

The module left adjoint is represented first on free modules on topos
objects, then on a presentation. The flatness proof uses the pointwise
direct-sum tensor formula followed by exact sheafification. First-total
induction has the correct opposite indexing: arrows j→i contribute g*P_i.
Its exactness and preservation of levelwise flats use cartesian rings.
Goodness, the first base-change axiom, both nerve conventions and all face
maps are defined before use.

The induced action is constructed by the full first-square adjunction
bijection. Its associativity uses coinduction C(N)=s_*t*N and a split
monomorphism M→C(M); cancellation does not assume the missing second square.
The psi compatibility proof computes both actual adjuncts and also covers
repeated vertices. The underived first comparison uses the canonical colimit
cocone and the degree-one square, not a false objectwise identification of
the two coefficient diagrams. The signed split bar permits arbitrary
differentials between induced objects. Descending flat cycles and the two
finite-diagonal filtrations prove adaptedness of the general flat-exact
décalage class. The source/target bar faces and augmentation are identified,
not merely their homology.

The suffix section of inf:J_n→[n] and its natural transformation yield the
displayed prism identity with sign. The terminal-object contraction gives the
augmentation contraction including degree−1. The cone differential has the
correct minus sign, and contractibility versus acyclicity is distinguished.
No levelwise contraction is silently asserted compatible over the whole
total topos. These aggregate/action/compatibility/underived/contraction
supports remain auxiliary exposition: none of their ten blank-status
occurrence IDs is admitted or given independent-main credit.

## Complete unbounded coefficient bar

The exact d0 Kan-extension assumption makes induced objects acyclic. The
integral standard bar therefore computes the derived image, with the correct
coefficient-transport zeroth face. For arbitrary M in D(Ab), a bounded-above
projective diagram resolution P of the constant integral diagram and a
K-projective/K-flat free replacement U of M give a K-projective direct-sum
total P tensor U: Hom(P tensor U,V)=Hom(U,Hom(P,V)) is acyclic for acyclic V.
Pointwise K-flatness proves the quasi-isomorphism to the constant M diagram.
Kan extension commutes with sums/tensor, and the integral evaluated bar is
bounded-above free on connected components. This proves the entire unbounded
scope, without assuming M flat. The general comma resolution fixes variance
and augmentation and supplies the alternative star calculation.

## Stars and integral homology

Every pointed-star Kan extension is evaluation at the terminal point or a
direct sum over an actual discrete fibre, hence exact and flat-preserving.
The last-face right-Kan constant-coefficient comma is connected and nonempty,
which proves first base change in all degrees. Vertex constant inverse image
preserves injectives because its left adjoint is exact terminal evaluation.
The first-face lifts are exactly the prefixes0 through the first vertex;
only x=(1,…,d+1) in level d has two of them. The second comparison is the
fold; the direct set test gives the noninvertible diagonal and proves failure
of two-sidedness. Both nonlocalization arguments are retained: subterminal
count and nonconstant essential image after the same slice-object reduction.

The first full homology method identifies the coefficient bar with two
simplices glued along their boundary, retracts the simplex category to the
finite face poset, and uses the integral short exact union sequence. The
boundary-poset induction is valid: every chain lies in U or W, their
intersection is the lower boundary, and adjoining vertex0 contracts W.
The second method identifies the total comma with D(W), passes to the
opposite Grothendieck construction, uses the comma retraction onto each
contractible fibre, and computes the derived colimit of its simplicial set
of components. Reversal has sign(−1)^(r(r+1)/2). Both methods give H0 and Hd
integrally and over every field and identify the map from x to the basepoint.

The degree-two certificate has chain ranks8,18,12, boundary ranks7,11 and
unit nonzero Smith entries. The displayed cycle, both U_i boundaries−c,
the primitive difference and subdivision sign−z agree. The newly executed
worker controls reproduce these identities and reject the wrong signs;
they do not replace the all-degree proof. The separate sphere specialization
environment gives its own exact primary label for the required ffae row.

## Restricted coefficients in every degree

All attached cell boundaries and retraction words were checked. In particular
d1(y)=x, not a basepoint. The preorder and its retraction are simplicial.
Both first-square arguments are complete: the whole left mate evaluates at
the terminal last-edge-a object; the direct right-Kan proof determines a
cone through the zigzag u→ell(u)←(ell(b),a). All constant coefficients pass
because each first-face comma is connected; both the simplicial-identity
induction and the explicit degeneracy factorization are retained.

For the nonconstant flat Q, the exact degree-three comma has the seven
listed objects. The three linked nonzero coefficients form one Z and the
y coefficient another, while z has zero coefficient. Its colimit is Z²,
and the comparison is the fold. The parallel set-valued empty/singleton
calculation tests the complete adjoint mate, avoiding the false general
claim that arbitrary partial mates preserve isomorphisms. The degree-zero
derived consequence uses right exactness correctly.

## Slices and scalar forks

The slice-square criterion is proved both by evaluating the full left mate
on the terminal slice object and by Yoneda on all objects F over B. Both are
point-free. Peeling last edges gives exactly the Segal maps; peeling first
edges then proves the second square. The source statement makes no enough-
points assumption, and none is inserted.

For the polynomial fork, the three projective generators represent exact
vertex evaluation. The displayed resolution is exact at all three vertices.
After the cokernel left adjoint, its two matrices have the claimed homology.
The chain map to the two-term normalized bar is projection to the second
leaf, so the chosen sigma yields coefficient+1, also in characteristic2.
The transition mate already fails before deriving. The separate general
augmented-algebra proof uses a two-row resolution and a naturally split fold,
giving derived tensor shifted by one with the same comparison orientation.
The dual-number infinite resolution and polynomial two-term specializations
both follow without a boundedness shortcut.

## Exact bindings and recovery chronology

The worker re-opened the original archive index and matched all seven E raw
hashes and all five ffae/cd3f statement/proof pairs. In addition the curator
has now read the recovered original83465 conventions and verified its entire
mathematical body equals currentd62 byte for byte; this closes the original
E-context access limitation prospectively. The separate receipt is
Q27_E_ALIAS_DISTINCT_BINDING_AFTER_CP03.md. The worker's earlier unavailable-
context wording remains historically accurate and unchanged.

The original statement-only INITIAL06:07:48, FINAL06:15:51 and actual diff
bodies were lost. Their hashes, timestamps, original target-release chronology
and exact original delivery receipt survive in the recovery guide. They are
not fabricated or attached to new files. The new complete proof reconstructs
all retained independent methods and valid target alternatives, and its new
source-aware full check is the one recorded here. The older historical
adjudications remain unchanged. The exact set is19 IDs in10 units; no other
claim is admitted. Standalone compilation/selected-page review is the worker's
actual new result; a central full-book build and all-page visual check still
require their own later receipts.
''')
labels=[u[0] for u in units]
events=[dict(statement_id=labels[0],date=NOW,who=WHO,type='complete reconstructed derivative distinct review',outcome='PASS all19 assigned scopes and full supporting proofs',scope='All10 mapped units; unbounded coefficient bar; every retained proof method. Aggregate and other auxiliary IDs remain unadmitted.',evidence=str(review.relative_to(R))+'; records/C2_INTEGRATION/OLD_NERVE_RECOVERY/NEW_EXACT_OCCURRENCE_BINDINGS.json',independence='New source-aware full review. Original INITIAL/FINAL/diff bodies lost; their known execution chronology is disclosed, not recreated.',linked_statement_ids=';'.join(labels)),dict(statement_id=labels[0],date='2026-12-11T07:08:56.853816+00:00',who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_old_nerve',type='new exact integer/sign/finite coefficient controls',outcome='PASS Smith data, primitive class, fork comparison and Q-fold; wrong-sign and wrong-relation controls rejected',scope='Degree-two sphere, polynomial fork matrices, explicit nonconstant coefficient colimit only.',evidence='records/C2_INTEGRATION/OLD_NERVE_RECOVERY/NEW_MATH_CONTROLS.json; new_math_controls.py',independence='Actual source-aware finite controls after source recovery; not a new independent proof or replacement of lost old output.',linked_statement_ids='c2oldnerve-theorem-star;c2oldnerve-example-derived-integral-sphere;c2oldnerve-ex-sphere;c2oldnerve-proposition-derived-fork;c2oldnerve-prop-fork;c2oldnerve-theorem-restricted')]
write(REC/'OLD_NERVE_RECOVERY_CHECK_EVENTS.tsv',list(events[0]),events)
save(REC/'OLD_NERVE_RECONSTRUCTION_INTEGRATION_RECEIPT.json',{'at':NOW,'source_sha256':sha(src),'chapter_sha256':sha(chapter),'review_sha256':sha(review),'occurrences':19,'units':10,'ids':ids,'full_reading':'all1721 mathematical lines plus final Methods paragraph','copied_authored_files':copied,'lost_initial_final_diff_disclosed':True,'no_original_byte_equivalence':True,'original_E_context_current_addendum':'records/C2_INTEGRATION/Q27_E_ALIAS_DISTINCT_BINDING_AFTER_CP03.md','central_build':'pending'})
print(json.dumps({'at':NOW,'occurrences':19,'units':10,'sha256':sha(chapter)}))
