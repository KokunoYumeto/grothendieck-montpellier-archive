"""Preserve and integrate the full Hilbert scope, then refresh documentation."""
from pathlib import Path
from datetime import datetime, timezone
import csv,hashlib,json,re,shutil

R=Path(__file__).resolve().parents[1]
H=R/'records/history/ch04_before_full_hilbert_scope_20261206';H.mkdir(exist_ok=False)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
changes=[]
def write(rel,s):
 p=R/rel;before=sha(p) if p.exists() else None
 if p.exists():
  q=H/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
 p.write_text(s)
 changes.append({'path':rel,'before_sha256':before,'after_sha256':sha(p),'written_utc':datetime.now(timezone.utc).isoformat()})

p=R/'records/derivations/ch04_surface_hilbert_full_scope_candidate_v3_2026-12-06.tex'
assert sha(p)=='aad776c1bbd5ad3e624206d7badf39e3d7b40dca837561f444399aea940eb5d3'
assert sha(R/'chapters/04_surface_hilbert_alternative.tex')=='72d2d5b1cc1212e7052a0c5872579c9a91214eb178d20b67510b5ef70c375aec'
write('chapters/04_surface_hilbert_alternative.tex',p.read_text())

path='chapters/04_standard_conjectures.tex';s=(R/path).read_text()
old=r'''see Theorem~\ref{thm:ch04-integral-universal-action}.
\par\smallskip'''
new=r'''see Theorem~\ref{thm:ch04-integral-universal-action}.
For weighted classical lowering, degree corners instead give a finite
integral order, with indices \(1,32,2^{13}3^{10}\) in the first three
ranks and explicit fiber-product presentations;
see Theorem~\ref{ch04-classical-order-indices}.
\par\smallskip'''
assert old in s;s=s.replace(old,new,1)
old=r'''Proposition~\ref{prop:ch04-integral-tate-isogeny}.
\par\smallskip'''
new=r'''Proposition~\ref{prop:ch04-integral-tate-isogeny}.
\par\smallskip
\textbf{Integral odd-degree correspondences.}
A one-cycle on \(X\times Y\) gives an actual map from the reduced
Picard variety of \(X\) to the Albanese variety of \(Y\).
Its inverse divisor, when it exists, has the full-kernel denominator;
the integral cokernel also detects Neron--Severi torsion.
The normalized diagonal fixes both signs, and a curve section gives
mixed ample Lefschetz in degree one;
see Theorem~\ref{thm:ch04-picalb-integral-correspondence}
and Corollary~\ref{cor:ch04-picalb-mixed-ample-lefschetz}.
\par\smallskip'''
assert old in s;s=s.replace(old,new,1)
old=r'''and Proposition~\ref{prop:ch04-surface-hilbert-correspondence}.
\par\smallskip'''
new=r'''and Proposition~\ref{prop:ch04-surface-hilbert-correspondence}.
The general section theorem preserves the full geometric group,
and cyclic quotients show the strictness of the simply connected
restriction; see Propositions~\ref{prop:ch04-surface-sections-prescribed-field}
and~\ref{prop:ch04-surface-cyclic-quotients}.
\par\smallskip'''
assert old in s;s=s.replace(old,new,1)
old=r'''and~\ref{thm:ch04-incidence-smooth-axis-fixed-part}.
\par\smallskip'''
new=r'''and~\ref{thm:ch04-incidence-smooth-axis-fixed-part}.
For codimension-two algebraic representatives, the same closure
mechanism gives the actual trace over the original constant field,
as a quotient of the ambient representative;
see Proposition~\ref{prop:ch04-codim-two-original-field-trace}.
\par\smallskip'''
assert old in s;s=s.replace(old,new,1)
s=s.replace('length, yielding every integral matrix unit without division.',
'''length, yielding every integral matrix unit without division.
For weighted lowering, return paths and their evaluation determinants
instead compute the integral corner indices.''',1)
s=s.replace('denominator.\n\\item Duality',
'''denominator. The normalized Picard pairing identifies the odd-degree
map with a dual Tate map, including the torsion in its integral target.
\\item Duality''',1)
s=s.replace('and identifies the constant part.\n\\item',
'''and identifies the constant part. In codimension two, a miniversal
cycle family and actual trace universality remove the constant-field
qualification.
\\item''',1)
write(path,s)

now=datetime.now(timezone.utc).isoformat()
notation=r'''

## Chapter 4 general scopes and integral normalizations — integration 6 December 2026

- `P_W=Pic^0_{W/k,red}`, `A_W=P_W^vee`, and the pointed map `a_W` are the reduced Picard and Albanese objects. A normalized divisor is trivial along both chosen zero slices and is unique modulo linear equivalence. The cycle-induced actual homomorphism is `u_Z:P_X -> A_Y`; its rational inverse corresponds to `D_v`, whose **transpose** acts as the positive inverse on cohomology. The Kummer convention uses `rho_X(e)=-a_X^*e_l(-,e)` and the high-degree trace factor comes first. The curve identity is `delta_C=-lambda_Theta` for translation `t_x(z)=z+x`. High-degree torsion is the dual of `NS(X)[ell^infinity]`.
- The codimension-two algebraic representative is `A_X^{(2)}=Ab^2(X/k)`, distinct from the Albanese `A_X`. The actual trace map is `tau:T_K -> Ab^2(Y/K)`, and `h:A_X^{(2)} -> T` is surjective. Only `tau` has the asserted finite kernel.
- In the weighted string order, `D v_(i,a)=a(n-i-a+1)v_(i,a-1)`, whereas `Lambda` is unit lowering. `O_n` is the ring generated by `L,D` and the total-degree projectors in `A_n=product_i Mat_(n-i+1)(Z)`. The ordinary-power integral lattice is never replaced by a divided-power lattice.
- The Hilbert-square degree-two map is canonically the universal length-two family, `q:B -> M`. The integral boundary class is always `beta=q_*[E]`; in characteristic two it equals twice the reduced boundary. The original chosen very ample class `h` stays fixed when `A` is replaced by a common positive power. The general fourfold cut has integral class `i_*[Y]=md L^2`.
- General abelian-fibration finiteness is `prop:ch04-abelian-fibration-finite-group`; general prescribed-field sections are `prop:ch04-surface-sections-prescribed-field`; strictness is `prop:ch04-surface-cyclic-quotients`. In the general section proof `d_W` is the ambient dimension, while `D` denotes one divisor. The former specialized finiteness and cut subarguments are printed at these general statements and invoked from the Jacobian-factor proof.
- Source-to-public labels for the four Hilbert scope expansions are retained in `records/derivations/ch04_surface_hilbert_full_scope_candidate_v3_2026-12-06_scope_map.json`. All fifteen preceding public labels remain unchanged.
'''
write('NOTATION.md',(R/'NOTATION.md').read_text()+notation)
decisive=r'''

## Chapter 4: integral correspondences, original-field trace and complete surface scopes

For `thm:ch04-picalb-integral-correspondence`, the decisive equality is the actual cycle-induced Picard-to-Albanese map under the integral dual Tate identifications. The two graded signs must cancel. The independently authored exterior-algebra program solves the curve diagonal from six trace equations and checks sixteen pairings; the signless transpose, extra minus, and reversed high-degree trace controls all give the wrong composite. Its four exterior cases, six lattice cases, two torsion-target cases and 23 expected rejections pass. Root read the entire 695-line program and reran it independently; both result files have SHA256 `a9271fd69fa04d3a27d2fad3e03f719984ffe5e01650c3682212771e936495e8`. The matrix [[2,2],[4,10]] tensored with I_2 gives Smith factors 2,2,6,6, denominator 6 and degree 144, with local indices 16 at 2, 9 at 3 and 1 at 5. The abstract torsion presentation separately rejects dropping Neron–Severi torsion. These finite controls supplement the geometric proof; they do not prove existence of a variety with an arbitrarily prescribed torsion presentation.

For `ch04-classical-order-indices`, root's independently written integer-Hermite closure computes the actual unsaturated word lattice, giving ranks 1,5,14,30 and indices 1,1,32,483729408 for n=0,1,2,3. Projectors missing from the generating set and accidental saturation are adverse controls. The constructive fiber products have both inclusions proved by explicit coupled lifts and kernel words; an index calculation alone is not used as their proof. The all-n evaluation-determinant formula is recorded separately from the required inherited small cases and does not by itself count as main-task movement.

For `prop:ch04-codim-two-original-field-trace`, the decisive mechanism is an actual regular cycle family on the blowup, normalization by its zero fiber, absorption of the exceptional Picard part, and the finite kernel of the trace map. The algebraic representative-to-trace map is only asserted surjective. The independent Chow-ring calculation for Bl_(P^2)(P^4) gives the pairing diag(1,-1); replacing the signed exceptional inverse by its opposite fails. A degree-one constant family also fails the required zero normalization. The root and separate full reproof records remain distinct.

For `prop:ch04-abelian-fibration-finite-group`, abelianity precedes the Artin–Schreier exclusion of p-quotients. The connected-cover proof and the open homotopy-sequence proof establish the full generic-fiber surjection; neither uses a homotopy exact sequence across singular special fibers. The fixed Picard-torsion group bounds every finite quotient order. No numerical experiment is represented as verifying that geometric argument.

For `prop:ch04-surface-sections-prescribed-field`, smoothness must be imposed on the entire chosen smooth closed fiber. Properness then removes the nonsmooth locus from the generic point. Poonen's two-stratum theorem permits a nonrational closed base point and arbitrary sufficiently large degrees over the same field. The independent two-density method uses the checked bound delta_s >= (1-Q^(-1))^B. Generic H^1 injectivity and full fundamental-group preservation are checked at each cut. The exact cubic Chern calculation was independently controlled in the surface programs.

For `prop:ch04-surface-cyclic-quotients`, every nonidentity element must be checked, and the quotient canonical bundle must be made very ample on the quotient. The controls give 33 positive checks and 8 expected rejections: composite group weights, characteristic dividing the Fermat degree, noninvertible trace, the wrong middle Chern sign, insufficient regular-representation copies, and failure of a fixed seed alone to give growth. The independent regular-representation construction and inherited Fermat construction remain separate proofs.

The Hilbert-square identities are integral graph-cycle identities before realization. The local quadratic chart and conjugation use no inverse of two; beta is not silently replaced by the reduced boundary in characteristic two. Existing exact chart, exceptional-pairing and Chern controls continue to apply to the wider quantifiers. No extra experiment is claimed merely because the same proof is now stated in its full scope.
'''
write('DECISIVE_STEPS.md',(R/'DECISIVE_STEPS.md').read_text()+decisive)

report=f'''

## Complete checked Chapter 4 proof integration — {now}

The integral Picard–Albanese correspondence, mixed ample degree-one inverse, exact weighted-string order and constructive small-rank presentations, and actual codimension-two trace proof are now in the public chapter source. The stronger already printed inverse-denominator and integral Tate propositions are reused; the separate finite-level Tate proof remains beside the original rational-lattice proof. No isogeny on all separable-closure points is assumed in the finite-level argument.

The surface part now states the two general fibration lemmas at their full inherited scopes, keeps both generic-cover and open homotopy methods, retains Poonen's local-conditions and two-density constructions and both genus-growth calculations, and prints both cyclic strictness methods. The generic construction supplies C2 in odd characteristic and C3 in characteristic two; the Fermat construction supplies C5 or C7. Four Hilbert-square scope expansions now cover the arbitrary-field universal family, integral graph identities acting on all degrees, every prescribed very ample h, and every suitable simply connected fourfold with its chosen very ample L. The four missing retained 766-series result-library numbers have been restored alongside their separate retained 465-series numbers.

Root read the entire 36,247-character Hilbert replacement in three bounded outputs and compared the full scopes with the earlier physically frozen derivation and inherited source. The three new auxiliary/strictness candidates and the full source audit were also read in full. Earlier unsuccessful or truncated read outputs are not counted as reading. The prior independent worker's extra SGA2 scan access remains expressly disclosed; its exact later recheck used the supplied LaTeX. No raw primary source or extraction was inserted into this deliverable.

These are source integration and analytical review, not chapter admission. Exact occurrence placement, the new full builds, visual acceptance and the unchanged finish checker are still pending. The unrestricted quaternionic independent reproof remains open. REPORT remains INCOMPLETE.
'''
write('REPORT.md',(R/'REPORT.md').read_text()+report)
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'

# Keep the prior fully accepted PDFs and their actual logs/auxiliary anchors.
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 for ext in ['pdf','log','aux']:
  p=R/f'{stem}.{ext}';q=H/p.name;shutil.copyfile(p,q)
  assert sha(p)==sha(q)
shutil.copyfile(R/'records/BUILD_REPORT.json',H/'BUILD_REPORT.json')

receipt={'completed_utc':datetime.now(timezone.utc).isoformat(),
 'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B root',
 'hilbert_candidate_sha256':sha(R/'chapters/04_surface_hilbert_alternative.tex'),
 'hilbert_full_read_chunks_characters':[[0,12500],[12500,24500],[24500,36247]],
 'all_four_scopes_analytical_review':'PASS',
 'candidate_unchanged':True,'changes':changes,'accepted_pdf_baseline':str(H.relative_to(R)),
 'new_build_status':'PENDING','master_admission_status':'PENDING'}
p=R/'records/CH04_FULL_SCOPE_INTEGRATION_ROOT_REVIEW_20261206.json'
p.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(changes),'receipt':str(p),'sha256':sha(p)}))
