#!/usr/bin/env python3
"""Apply bounded source/applicability and exposition edits to the unadmitted draft.

No inventory row or check event is promoted. The full before-state and
the exact edits are retained, and the original exposure is not rewritten.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
CH=ROOT/'chapters/03_surface_zero_cycles.tex'
MORETTI=ROOT/'chapters/03_moretti_incidence.tex'
BIB=ROOT/'TOME_references.bib'
HISTORY=ROOT/'records/HISTORY_CH03_BEFORE_FOUNDATION_CLOSURE'
RECEIPT=ROOT/'records/CH03_SURFACE_FOUNDATION_ROOT_INTEGRATION.json'
assert not HISTORY.exists() and not RECEIPT.exists()
def sha(b): return hashlib.sha256(b).hexdigest()
before=CH.read_bytes()
assert sha(before)=='96b165029d8561aa19317a6088391dade4dc4dd8f082415db161aef514b1510b'
s=before.decode()
edits=[]
def replace(old,new,why):
    global s
    assert s.count(old)==1,(why,s.count(old))
    s=s.replace(old,new)
    edits.append({'why':why,'before':old,'after':new})

start=s.index('\\resultstatus{This section is a post-exposure reconstruction')
end=s.index('\n\n\\begin{theorem}',start)
provenance=s[start:end]
replace(provenance,'', 'Move internal exposure/admission prose to the record; no mathematical status promotion.')
outline=r'''The mechanism is a virtual relation on the square of the surface.
We keep both surface factors throughout the Hilbert-scheme recursion,
so the resulting diagonal relation lies in Chow, with its coefficient
selected before numerical evaluation. The proof has six steps.
\begin{enumerate}
\item Construct the determinant-fixed obstruction morphism from the
derived arrow space. Its actual trace map gives the amplitude bound
and controls restriction to the torus-fixed pieces.
\item Factor each fixed rank-one quotient into a divisor and a point
ideal. Relative duality identifies the point obstruction bundle,
and the divisor cosection gives the signed canonical contribution.
\item Push two Chern-character insertions to the surface square.
The forbidden negative equivariant degree forces their fixed
contributions to sum to zero before ordinary codimension two.
\item Extend the nested-Hilbert recursion of
\citet[Sections~1--3, pp.~3--8]{CH03-BlochEGL1999} while retaining
the two output factors. Connected equality graphs produce the
diagonal; separated graphs produce external products.
\item Prove the selected diagonal coefficient is positive.
For lattice rank at least two, use a negative orthogonal class
and a suitable point blowup; for rank one, use the canonical
virtual multiplicity on the auxiliary irregular surface and the
explicit middle coefficient.
\item Let the relation act on degree-zero cycles. External products
act through degree, and Roitman's torsion theorem upgrades rational
vanishing to the integral statement.
\end{enumerate}

'''
replace('Until the final integral argument, Chow groups and correspondences have',outline+'Until the final integral argument, Chow groups and correspondences have','Add the global proof mechanism and six precise steps, with method credit.')
old=s[s.index('Blowing up a smooth point preserves'):s.index('\n\nThe low-Kodaira-dimension theorem')]
new=r'''The integral blowup formula preserves \(\CH_0\) under a point
blowup \cite[Theorem~2.8, pp.~1471--1472]{BCE-Jiang2023}.
The direct-image identities for the structure sheaf preserve \(q\),
and holomorphic two-forms extend across a missing smooth point,
preserving \(p_g\). Weak factorization then gives the same invariance
under a birational map of smooth projective surfaces
\cite[Theorem~0.1.1, pp.~531--532]{BCE-AKMW2002}.'''
replace(old,new,'Cite the known integral blowup formula and factorization instead of repeating their Chow proof.')

anchor='arbitrary classical bases. An automorphism of the source commuting'
insert=r'''arbitrary classical bases. More precisely, a finitely presented
sheaf flat over a classical base \(R\) is relatively perfect of
amplitude \([0,0]\) on \(X\times R\). Smooth relative dimension two
gives absolute perfect amplitude \([-2,0]\)
\cite[Expos\'e~III, Corollary~4.3.1, p.~252, and
Proposition~4.4, p.~253]{CH03-BlochSGA6Core1971}.
The kernel has amplitude \([-1,0]\), by the quotient sequence.
The fibrewise-injection and local-freeness steps use the
finite-presentation forms of
\cite[IV.3, Proposition~11.3.7, p.~135, and
Theorem~11.3.10, pp.~138--139]{CH03-BlochEGAIV31966};
regularity of \(R\) is not required.
An automorphism of the source commuting'''
replace(anchor,insert,'Foundation A: absolute perfection and flatness over arbitrary finitely presented test bases.')
replace('The perfect-complex fiber criterion proves the asserted Tor-amplitude.',r'''The duality is the smooth proper surface case of
\cite[Lemma~48.27.1(5),(7), Tag~0FVV]{CH03-BlochStacksRelativeDuality}.
The perfect-complex fibre criterion proves the asserted Tor-amplitude
\cite[Expos\'e~III, Proposition~4.6 and Corollary~4.6.1,
pp.~254--256]{CH03-BlochSGA6Core1971}.''','Foundation B: exact duality and perfect-fibre criteria.')
replace('A base-flat torsion quotient of a line \\(L\\) on the relative surface',r'''A finitely presented base-flat torsion quotient of a line \(L\)
on \(X\times R\), for a classical test scheme \(R\),''','Foundation C: explicitly quantify finite presentation and the test base.')
replace('space with base-flat successive quotients. A sheaf supported there',r'''space with base-flat successive quotients. Indeed,
\cite[IV.3, Proposition~11.3.7, p.~135]{CH03-BlochEGAIV31966}
applies successively to multiplication by each element: the target
is base-flat and the fibre map is injective, so the total map is
injective with base-flat cokernel. The same criterion applies below
to the nonzero fibre map of lines defining \(\mathcal C\).
A sheaf supported there''','Foundation C: justify each regular-sequence lifting step with its actual hypothesis.')
replace(r'''geometry used here is the smooth surface case recorded in
\cite[Section~1]{CH03-BlochEGL1999}.''',r'''smoothness used here is
\cite[Theorem~2.4, p.~517]{CH03-BlochFogarty1968};
projectivity follows from the fixed-polynomial Hilbert construction
\cite[Theorem~3.2, p.~260]{BCE-FGA221}.
The finite flat universal family supplies the rank-\(r\) tautological
bundles \cite[Lemmas~37.44.1 and~10.78.2, Tags~02LS and~00NX]
{CH03-BlochStacksFiniteFlatFamilies}.''','Foundation D: separate Hilbert smoothness, projectivity and finite-flat tautological bundles.')
replace(r'''The finite-flat pushforward defining \(F_P\) is locally free and
commutes with base change. Relative Serre duality gives the stated
shift \([-2]\). Applying the ideal sequence to the arrow cone
proves \eqref{eq:ch03-surface-arrow-class}.''',r'''The finite-flat pushforward defining \(F_P\) is locally free and
commutes with base change. Put
\(V_P=\pi_*\mathcal O_Z(K-\mathcal C)\), so \(F_P=V_P^\vee\).
Relative duality and perfect biduality give
\[
 \bigl(R\operatorname{Hom}(\mathcal O_Z,\mathcal O(\mathcal C))\bigr)^\vee
 \simeq V_P[2].
\]
Thus the original complex is \(F_P[-2]\)
\cite[Remarks~48.12.5--48.12.6 and Lemma~48.15.7,
Tags~0B6S, 0G81, 0BRT]{CH03-BlochStacksRelativeDuality}.
For an arbitrary classical product base, take the dualizing complex
first over \(\C\), then apply arbitrary base change in Tag~0B6S;
this respects the Noetherian hypothesis printed in Tag~0BRT.
The shift is even. The ideal sequence applied to the arrow cone
therefore gives the minus sign in
\eqref{eq:ch03-surface-arrow-class}.''','Foundation E: show the even duality shift and respect the Noetherian scope.')
replace(r'''including after adjoining either marked output. This proves every
claimed restriction before any use of numerical universality.''',r'''including after adjoining either marked output. The projection is
flat, so these squares are Tor-independent, and the complexes have
finite relative flat amplitude. Derived base change therefore applies
\cite[Expos\'e~IV, Proposition~3.1.0, pp.~290--291]
{CH03-BlochSGA6Core1971}.
Only the base-flat universal ideals are substituted by ordinary
pullbacks. This proves the claimed restriction before numerical
universality is used.''','Foundation F: exact derived-base-change applicability at the actual fibre.')
replace('For the graph term, Grothendieck--Riemann--Roch gives',r'''For the graph term, the smooth-source and smooth-target Chow
form of Grothendieck--Riemann--Roch gives
\cite[\S7, p.~113]{BCE-BorelSerre1958}''','Foundation G: exact GRR scope for the residual graph.')
replace('First put the integrand into the preceding lemma. For projection',r'''First put the integrand into the preceding lemma. The Hilbert
schemes, marked surface factors, and projective-space factors are
smooth. The projection and the residual graph therefore have smooth
source and target, as required for the Chow form of
Grothendieck--Riemann--Roch
\cite[\S7, p.~113]{BCE-BorelSerre1958}.
The dual \(I_i^\vee\) below is the derived dual. For projection''','Foundation G: distinguish smooth Chow GRR from any singular Quot assertion.')
replace(r'''The motives of every power \(S^m\) and every point Hilbert scheme
\(S^{[n]}\) are finite sums of Tate motives.''',r'''Under the additional assumption \(q(S)=0\), the motives of every
power \(S^m\) and every point Hilbert scheme \(S^{[n]}\) are finite
sums of Tate motives.''','Foundation H: repeat q=0 explicitly for powers and Hilbert schemes.')
replace(r'''\(X^2\), the equivariant Chow group is \(\CH^*(X^2)[t]\).''',r'''\(X^2\), the equivariant Chow group is \(\CH^*(X^2)[t]\)
\cite[\S3, Propositions~1--2, p.~5]{CH03-EdidinGraham1996}.''','Cite the actual polynomial-ring assertion used to exclude negative weights.')
replace('Put \\(r=KP\\). Ampleness, \\(m_P\\ge0\\), and Hodge index give',r'''Put \(r=KP\). Ampleness, \(m_P\ge0\), and the surface Hodge
index theorem \cite[Chapter~1, \S\S2.1--2.2, pp.~9--11]
{CH03-HuybrechtsK3Lectures2016} give''','Attach the general-surface Hodge-index locator at its first decisive use.')
replace('Kodaira vanishing gives higher-cohomology vanishing uniformly',r'''Kodaira vanishing \cite[Chapter~2, Theorem~1.8, p.~25]
{CH03-HuybrechtsK3Lectures2016} gives higher-cohomology vanishing uniformly''','Attach the exact general-surface Kodaira locator.')
replace(r'''\(\Pic(X_0)=H^2(X_0,\Z)\). Its free intersection lattice is''',r'''\(\Pic(X_0)=H^2(X_0,\Z)\), since \(q=p_g=0\)
\cite[Theorem~3.7 and its exponential-sequence proof, p.~18]
{BCE-Murre2010Lectures}. Its free intersection lattice is''','Reuse the verified integral exponential-sequence source, including torsion.')
replace('Nakai--Moishezon criterion makes \\(K\\) ample.',r'''Nakai--Moishezon criterion makes \(K\) ample
\cite[Chapter~8, Theorem~1.2, p.~144]{CH03-HuybrechtsK3Lectures2016}.''','Attach the exact general-surface ampleness criterion.')
replace(r'''\(\Alb(S)\), by weak Lefschetz on \(H^1\), and every Jacobian''',r'''\(\Alb(S)\), by weak Lefschetz on \(H^1\)
\cite[\S7, Corollary~7.3, p.~41]{BCE-Milnor1963}, and every Jacobian''','Reuse exact integral weak Lefschetz for Albanese surjectivity.')
replace(r'''\cite[Theorem~6.2.1 and Remark~6.2.2]{CH03-DeCataldoMigliorini2000}.''',r'''\cite[Theorem~6.2.1 and Remark~6.2.2, p.~18]{CH03-DeCataldoMigliorini2000}.''','State the opened author-version page for the Hilbert-motive formula.')

# The projectivization formula is classical; retain only the convention
# conversion and the sign control here, followed by the new marked proof.
label=s.index('\\label{lem:ch03-surface-nested}')
a=s.index('\\begin{proof}',label)
b=s.index('\\end{proof}',a)+len('\\end{proof}')
new=r'''\begin{proof}
The projectivization, exact sequence, smoothness and dimension are
\cite[Section~1, equations~(3)--(6), pp.~3--5]{CH03-BlochEGL1999}.
The Segre pushdown is Lemma~1.1, p.~5. With quotient lines,
its Segre class is \(c(U_1^\vee)/c(U_0^\vee)\), which gives
\eqref{eq:ch03-surface-nested-push}. Over distinct points the
residual-point choice has degree \(r\), giving the factor \(r\).
For \(r=2\), the sign is visible on
\(\operatorname{Bl}_{\Delta_X}(X^2)\): \(\zeta=-E\), so
\(\sigma_*\zeta^2=-[\Delta_X]\).
Flat base change and the projection formula preserve these identities
with the additional Hilbert and surface factors.
\end{proof}'''
replace(s[a:b],new,'Condense the known nested pushdown to its exact source, convention conversion and sign test; retain the new marked-output recursion in full.')

mechanisms={
 'lem:ch03-surface-arrow':r'The arrow space retains the quotient map itself. Fixing its target produces the quotient deformation complex, and torsion-freeness removes the degree-two obstruction without replacing the map by its K-class.',
 'prop:ch03-surface-quot-theory':r'The determinant condition is imposed before truncation. Surjectivity on obstruction spaces gives the required amplitude; the remaining issue is to supply the global presentation needed for virtual localization.',
 'lem:ch03-surface-fixed-map':r'The torus decomposition is applied to the derived arrow and determinant maps. Its weight-zero part is the obstruction morphism of the fixed scheme, so localization uses the actual fixed theory.',
 'lem:ch03-surface-rank-one-family':r'Maximal minors extend the determinant line across the finite singular locus. The base-flat regular sequence makes that extension unique and separates the relative Cartier divisor from the finite flat point scheme.',
 'lem:ch03-surface-point-obstruction':r'The trace-free deformation of a point ideal is the tangent bundle of the smooth Hilbert scheme. The ideal sequence and relative duality then isolate the tautological obstruction bundle with its sign.',
 'lem:ch03-surface-relative-pullback':r'The high quotient supplies a surjective determinant obstruction map. Its homotopy fibre is a relative theory compatible with the absolute theories, allowing the virtual-pullback composition theorem to be applied.',
 'lem:ch03-surface-low-excess':r'The tensor product of the divisor line and the universal ideal defines the comparison map. Its relative cone is the tautological bundle shifted by minus one, so excess intersection supplies its Euler class.',
 'lem:ch03-surface-canonical-sign':r'The divisor cosection restricts support to subdivisions of the unique canonical divisor. Hodge index excludes the intermediate numerical cases, and the local zero order of the cosection gives a strictly negative canonical multiplicity.',
 'prop:ch03-surface-auxiliary-fiber':r'Kodaira vanishing makes the high divisor family a projective bundle over the low Picard component. Compatible virtual pullback restricts it to the actual low point class, preserving both its sign and all marked insertions.',
 'lem:ch03-surface-marked-recursion':r'We use the nested-Hilbert induction of Ellingsrud, G\"ottsche and Lehn, but keep the two marked outputs throughout. Each induction step reduces one Hilbert length and adds only a residual surface coordinate with equality-diagonal decorations.',
 'prop:ch03-surface-chow-universality':r'After the marked recursion, each term is an equality graph on a power of the surface. Its output connectivity separates a scalar multiple of the diagonal from external products; a fixed formal graph rule makes the scalar comparable across surfaces.',
 'lem:ch03-surface-characteristic-vector':r'Integral reflections decrease the positive coordinate of the characteristic vector until a negative unit coordinate appears. The even lattice has rank two and is handled directly.',
 'lem:ch03-surface-positive-pairing':r'The effective divisor is pushed to the minimal surface. Riemann--Roch controls its exceptional coefficients, while strict Hodge index detects the nonzero pairing with the negative orthogonal class.',
}
for label,prose in mechanisms.items():
    start=s.index('\\label{'+label+'}')
    point=s.index('\\begin{proof}',start)
    s=s[:point]+'\\paragraph{Proof mechanism.}\n'+prose+'\n\n'+s[point:]
    edits.append({'why':'Add short mechanism before the long proof '+label,'after':prose})

more_before=MORETTI.read_bytes()
assert sha(more_before)=='9b850b2ab29e06dd5e39ba73dd6a003ac966af79b1f46be2fd57dda31541bb17'
m=more_before.decode()
old='Write $L^2=2d$, put $M=S^{[2]}$, and let $h$ be the divisor'
new='Let $S$ be a complex projective K3 surface with $\\Pic(S)=\\Z L$\nand $L$ ample. Write $L^2=2d$, put $M=S^{[2]}$, and let $h$ be the divisor'
assert m.count(old)==1
m=m.replace(old,new)

bib_before=BIB.read_bytes()
bib=bib_before.decode()
proposals=[ROOT/'records/CH03_BLOCH_CLASSICAL_REFERENCES_PROPOSED.bib', ROOT/'records/research/CH03_BLOCH_BASIC_REFERENCES_PROPOSED.bib', ROOT/'records/CH03_BLOCH_RESIDUAL_REFERENCES_PROPOSED.bib']
newkeys=[]
for p in proposals:
    fragment=p.read_text()
    keys=re.findall(r'@\w+\{([^,]+),',fragment)
    for key in keys:
        assert not re.search(r'@\w+\{'+re.escape(key)+',',bib),key
    bib+='\n'+fragment
    newkeys+=keys
assert len(newkeys)==20
def append_bib_note(key,extra):
    global bib
    a=bib.index('{'+key+',')
    n=bib.index('note',a)
    opening=bib.index('{',n)
    depth=1
    pos=opening+1
    while depth:
        if bib[pos]=='{' and bib[pos-1]!='\\':depth+=1
        elif bib[pos]=='}' and bib[pos-1]!='\\':depth-=1
        pos+=1
    bib=bib[:pos-1]+' '+extra+bib[pos-1:]
append_bib_note('CH03-HuybrechtsK3Lectures2016',r'Additional bounded openings: Chapter 1 sections 2.1--2.2 pp. 9--11 (general-surface Hodge index); Chapter 2 Theorem 1.8 p. 25 (Kodaira--Ramanujam); Chapter 8 Theorem 1.2 p. 144 with setup p. 143 (general-surface Nakai--Moishezon--Kleiman). Full pages 9--12, 23--25, 143--144 opened; these are not K3-only statements.')
append_bib_note('CH03-Demailly2012',r'Additional bounded opening: Chapter VII pp. 333--334, Corollaries 2.3/2.5, Definition 3.1, Theorem 3.3 and its displayed proof, and Theorem 3.5 and its displayed proof. No claim to reopening all antecedents.')
append_bib_note('BCE-Murre2010Lectures',r'Additional prior opening retained: Theorem 3.7 and the complete exponential-sequence proof indication, p. 18; Theorem 4.6 statement p. 25. The latter cites its proof elsewhere and is not recorded as a full proof audit.')

HISTORY.mkdir()
for p,data in [(CH,before),(MORETTI,more_before),(BIB,bib_before)]:
    (HISTORY/p.name).write_bytes(data)
CH.write_text(s)
MORETTI.write_text(m)
BIB.write_text(bib)
record={
 'at_utc':datetime.now(timezone.utc).isoformat(),
 'actor':'/root; TOME_II_B',
 'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
 'human_check':False,
 'global_before_sha256':sha(before),'global_after_sha256':sha(CH.read_bytes()),
 'moretti_before_sha256':sha(more_before),'moretti_after_sha256':sha(MORETTI.read_bytes()),
 'bibliography_before_sha256':sha(bib_before),'bibliography_after_sha256':sha(BIB.read_bytes()),
 'new_bibliography_keys':newkeys,
 'bibliography_proposals':[{'path':str(p.relative_to(ROOT)),'sha256':sha(p.read_bytes())} for p in proposals],
 'edits':edits,'removed_internal_provenance_preserved':provenance,
 'moretti_precision':'Repeat complex projective K3, Picard rank one and ampleness at the explicit degree subsection; no formula or proof-method change.',
 'scope':'The global surface draft remains unintegrated in both edition inputs and unadmitted. No master row or check event changed. The unsuccessful statement-only main-theorem attempts retain their exact provenance.',
 'known_proof_condensation':'The nested projectivization/Segre formula and integral blowup invariance are cited exactly instead of re-proved at length. The two-output Chow extension, map-level obstruction constructions and project-owned positivity proofs remain complete.'
}
RECEIPT.write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:v for k,v in record.items() if k.endswith('sha256') or k=='at_utc'},indent=2))
