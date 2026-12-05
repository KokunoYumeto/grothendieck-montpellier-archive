# Chapter 2 supplementary source boundaries

This file contains exact original statement excerpts, separately labelled later cleaned/integration statements, and local proof paths only. No original proof body is included. Source-authored status words remain historical; no current mathematical acceptance is inferred. No accepted Chapter1 item is changed.

## Routing boundary

The two SA17 ring-class statements concern the ordinary crystalline Dieudonne functor for Barsotti–Tate groups on a PD crystalline site relative to the canonical divided powers on p. They do not concern ordinary non-PD infinitesimal crystals. Their current Chapter2 keyword route requires explicit later-Dieudonne routing review. The DE-inf statement concerns ordinary non-PD infinitesimal cohomology over W(k), and must be separated from field, finite-Witt and completed/formal-base variants.

## 1. E:RESEARCH_SA15:thm:DE-inf

Library identity: **229.115**. Exact original statement locator: `grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA15_checkpoint_37_20261120T0635Z_unzipped/sections/D.tex:781-789`.

The original archive locator is recorded in the index, but that native source file is absent from the supplied source tree. Its indexed statement and separately retained same-eid cleaned/integration witnesses remain available below; absence is not equated with an open mathematical claim.

### Native source statement

```tex
\begin{theorem}\label{thm:DE-inf} \status{Proved under stated hypotheses} Let $X/k$ be smooth proper, with $k$ algebraically closed of characteristic $p$, and $W=W(k)$. On the infinitesimal site without divided powers, there is a natural integral isomorphism \[ H^i((X/W)_{\mathrm{inf}},\OO) \cong H^i_{\et}(X,\Zp)\otimes_{\Zp}W \] for every $i$. It includes $p$-power torsion. \end{theorem}
```

Proof location only: `grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA15_checkpoint_37_20261120T0635Z_unzipped/sections/D.tex:790-816`. No proof text copied.

Available structured witness: `/workspace/scratch/0e748bc84120/source/index/LIBRARY_UNITS.jsonl:1412`, fields `statement` and `proof` (3682 proof characters). Version: cleaned library unit. Whole-file SHA256 `2340ad012bf38c33b833faac625ab2dfdfa766faa7c50a75a19de101f55d506b`. The proof field is not reproduced.

Available structured witness: `/workspace/scratch/0e748bc84120/source/index/STACKS_INTEGRATION.jsonl:97`, fields `statement` and `proof` (3816 proof characters). Version: later integration witness. Whole-file SHA256 `8cf3b19e7ccb8bd8ff4e6b4829d199f8b139d7e9919647b227995e1aa84bb836`. The proof field is not reproduced.

### Later cleaned library statement (separate source version)

```tex
The infinitesimal site is formed from ordinary nilpotent thickenings over $W(k)$, with no divided-power operations. The right side uses continuous p-adic étale cohomology and ordinary tensor product with $W(k)$; the finite-generation and completion comparison are part of the proof.

Source-authored status: Proved under stated hypotheses


Let $X/k$ be smooth proper, with $k$ algebraically closed of characteristic $p$, and $W=W(k)$.  On the infinitesimal site without divided powers, there is a natural integral isomorphism
\[
 H^i((X/W)_{\mathrm{inf}},\mathcal O)
   \cong H^i_{\mathrm{\acute et}}(X,\mathbf Z_p)\otimes_{\mathbf Z_p}W
\]
for every $i$.  It includes $p$-power torsion.
```

### Later integration statement (separate source version)

```tex
The infinitesimal site is formed from ordinary nilpotent thickenings over $W(k)$, with no divided-power operations. The right side uses continuous p-adic étale cohomology and ordinary tensor product with $W(k)$; the finite-generation and completion comparison are part of the proof.



Let $X/k$ be smooth proper, with $k$ algebraically closed of characteristic $p$, and $W=W(k)$.  On the infinitesimal site without divided powers, there is a natural integral isomorphism
\[
 H^i((X/W)_{\mathrm{inf}},\mathcal O)
   \cong H^i_{\mathrm{\acute et}}(X,\mathbf Z_p)\otimes_{\mathbf Z_p}W
\]
for every $i$.  It includes $p$-power torsion.
```

Historical event IDs: H-10091f9928e61ca5; H-140187d72fd3534e; H-16b4a096d5d3942d; H-30ce442dc1d7d5f0; H-654f968353991341; H-785e2b5fdaf3b47e; H-b580772b472f0b80; H-bf29f875cf037f73; H-c5829ff4e97b7b2e; H-cd495aa8c7ad596e; H-cdab23766c56a1f1; H-f109021e11459bab; H-f7b1c7bfda2baedc; H-f8e92075138f4198.

Current status preserved: Current tome placement and re-derivation pending; source status preserved separately. Current route preserved pending explicit decision: 02.

**Variant boundary:** the later cleaned statement explicitly chooses ordinary nilpotent W(k)-thickenings, continuous p-adic etale cohomology, ordinary tensor product, and retention of p-power torsion. This is stronger/more specific than an unspecified rational slope-zero slogan. It does not silently identify the Spec/Spf or finite-W_n formulations on manuscript7/017.

## 2. E:RESEARCH_SA17:B:largest-literature-class

Library identity: **699.231**. Exact original statement locator: `grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA17_checkpoint_12_20261119T2037Z_unzipped/RESEARCH_SA17/sections/B.tex:886-910`.

Available local source: `/workspace/scratch/0e748bc84120/source/runs/grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA17_checkpoint_12_20261119T2037Z_unzipped/RESEARCH_SA17/sections/B.tex`. Source SHA256: `bfadd42cd8cb252803afb127609bf14e737c2bd2635810ef8f657ab51bd2b400`.

### Native source statement

```tex
\begin{corollary}[Proved: documented union and its stability]
\label{B:largest-literature-class}
The union of the ordinary-crystal full-faithfulness classes
derived from the opened sources in
Theorem~\ref{B:positive-crystals} and
Proposition~\ref{B:reduced-PD-excellent} is
\[
 \mathcal U=\mathcal Q\cup\mathcal P_F\cup\mathcal P_E.
\]
The classes of local $p$-bases and excellent local complete
intersections are already contained in $\mathcal Q$.
For schemes, the corresponding assertion holds whenever there
is an \'etale cover by spectra from this union, giving the
separate class $\mathcal U_{\text{ét}}$.
Their precise closure properties are:
\[
\begin{array}{c|c|c}
 &\mathcal U&\mathcal U_{\text{ét}}\\ \hline
\text{\'etale extension/localization}&\text{yes}&\text{yes}\\
\text{descent of membership under \'etale covers}&\text{no}&\text{yes}\\
\text{finite direct products of rings}&\text{no}&\text{yes}\\
\text{arbitrary filtered colimits}&\text{no}&\text{no}.
\end{array}
\]
\end{corollary}
```

Proof location only: `grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA17_checkpoint_12_20261119T2037Z_unzipped/RESEARCH_SA17/sections/B.tex:912-931`. No proof text copied.

Available structured witness: `/workspace/scratch/0e748bc84120/source/index/LIBRARY_UNITS.jsonl:2080`, fields `statement` and `proof` (959 proof characters). Version: cleaned library unit. Whole-file SHA256 `2340ad012bf38c33b833faac625ab2dfdfa766faa7c50a75a19de101f55d506b`. The proof field is not reproduced.

Available structured witness: `/workspace/scratch/0e748bc84120/source/index/STACKS_INTEGRATION.jsonl:56`, fields `statement` and `proof` (1003 proof characters). Version: later integration witness. Whole-file SHA256 `8cf3b19e7ccb8bd8ff4e6b4829d199f8b139d7e9919647b227995e1aa84bb836`. The proof field is not reproduced.

### Later cleaned library statement (separate source version)

```tex
Fix a prime $p$. Let $\mathcal Q$ be the class of quasisyntomic $\mathbb F_p$-algebras, meaning here that $L_{R/\mathbb Z_p}$ has Tor amplitude $[-1,0]$. Let $\mathcal P_F$ be the reduced $F$-finite PD-torsion-free $\mathbb F_p$-algebras and $\mathcal P_E$ the reduced excellent noetherian PD-torsion-free $\mathbb F_p$-algebras. Here $F$-finite means finite as a module over the Frobenius image, and PD torsion freeness is the absence of $p$-torsion in the completed universal divided-power envelope of a polynomial, or admitted strong-$p$-basis lift, presentation relative to the canonical divided powers on $(p)$. Put $\mathcal U=\mathcal Q\cup\mathcal P_F\cup\mathcal P_E$ and $\mathcal U_{\text{ét}}=\{R:\operatorname{Spec}R\text{ has an étale cover by spectra of rings in }\mathcal U\}$. The ordinary crystalline Dieudonné functor is the contravariant functor $G\mapsto\mathbb D(G)$ from Barsotti--Tate ($p$-divisible) groups to their ordinary Dieudonné crystals, with Frobenius and Verschiebung, on the crystalline site relative to the canonical divided powers on $p$ over $\mathbb Z_p$.

The literal union of the documented ordinary-crystal full-faithfulness classes is
\[
 \mathcal U=\mathcal Q\cup\mathcal P_F\cup\mathcal P_E.
\]
The classes of local $p$-bases and excellent local complete
intersections are already contained in $\mathcal Q$.
For schemes, the corresponding assertion holds whenever there
is an \'etale cover by spectra from this union, giving the
separate class $\mathcal U_{\text{ét}}$.
Their precise closure properties are:
\[
\begin{array}{c|c|c}
 &\mathcal U&\mathcal U_{\text{ét}}\\ \hline
\text{\'etale extension/localization}&\text{yes}&\text{yes}\\
\text{descent of membership under \'etale covers}&\text{no}&\text{yes}\\
\text{finite direct products of rings}&\text{no}&\text{yes}\\
\text{arbitrary filtered colimits}&\text{no}&\text{no}.
\end{array}
\]
```

### Later integration statement (separate source version)

```tex
Fix a prime $p$. Let $\mathcal Q$ be the class of quasisyntomic $\mathbb F_p$-algebras, meaning here that $L_{R/\mathbb Z_p}$ has Tor amplitude $[-1,0]$. Let $\mathcal P_F$ be the reduced $F$-finite PD-torsion-free $\mathbb F_p$-algebras and $\mathcal P_E$ the reduced excellent noetherian PD-torsion-free $\mathbb F_p$-algebras. Here $F$-finite means finite as a module over the Frobenius image, and PD torsion freeness is the absence of $p$-torsion in the completed universal divided-power envelope of a polynomial, or admitted strong-$p$-basis lift, presentation relative to the canonical divided powers on $(p)$. Put $\mathcal U=\mathcal Q\cup\mathcal P_F\cup\mathcal P_E$ and $\mathcal U_{\text{ét}}=\{R:\operatorname{Spec}R\text{ has an étale cover by spectra of rings in }\mathcal U\}$. The ordinary crystalline Dieudonné functor is the contravariant functor $G\mapsto\mathbb D(G)$ from Barsotti--Tate ($p$-divisible) groups to their ordinary Dieudonné crystals, with Frobenius and Verschiebung, on the crystalline site relative to the canonical divided powers on $p$ over $\mathbb Z_p$.

The literal union of the documented ordinary-crystal full-faithfulness classes is
\[
 \mathcal U=\mathcal Q\cup\mathcal P_F\cup\mathcal P_E.
\]
The classes of local $p$-bases and excellent local complete
intersections are already contained in $\mathcal Q$.
For schemes, the corresponding assertion holds whenever there
is an \'etale cover by spectra from this union, giving the
separate class $\mathcal U_{\text{ét}}$.
Their precise closure properties are:
\[
\begin{array}{c|c|c}
 &\mathcal U&\mathcal U_{\text{ét}}\\ \hline
\text{\'etale extension/localization}&\text{yes}&\text{yes}\\
\text{descent of membership under \'etale covers}&\text{no}&\text{yes}\\
\text{finite direct products of rings}&\text{no}&\text{yes}\\
\text{arbitrary filtered colimits}&\text{no}&\text{no}.
\end{array}
\]
```

Historical event IDs: H-3fac92a329ab83c6; H-446352192180f6dd; H-46ca83306a36e0a1; H-5163b610d03849c7; H-c2634686ff472783; H-f3b41b954018bc85; H-f5bda70d7e39e599; H-f89ff32a9e24ac8c.

Current status preserved: Current tome placement and re-derivation pending; source status preserved separately. Current route preserved pending explicit decision: 02.

**Necessary category distinction:** the term ordinary refers here to the classical crystalline Dieudonne functor for p-divisible groups, equipped with F,V on the crystalline PD site. The U versus U_et distinction is the literal ring-class union versus its etale-local closure; direct products are products of rings/disjoint unions of schemes, not fibre products. None of these source closure assertions is independently certified by extraction.

## 3. E:RESEARCH_SA17:B:positive-closure

Library identity: **699.228**. Exact original statement locator: `grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA17_checkpoint_12_20261119T2037Z_unzipped/RESEARCH_SA17/sections/B.tex:527-557`.

Available local source: `/workspace/scratch/0e748bc84120/source/runs/grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA17_checkpoint_12_20261119T2037Z_unzipped/RESEARCH_SA17/sections/B.tex`. Source SHA256: `bfadd42cd8cb252803afb127609bf14e737c2bd2635810ef8f657ab51bd2b400`.

### Native source statement

```tex
\begin{proposition}[Proved: inclusions and closure statements]
\label{B:positive-closure}
Let $\mathcal Q$ be the class of quasisyntomic
$\mathbb F_p$-algebras. Rings locally admitting a $p$-basis, and
excellent noetherian local complete intersection rings, belong to
$\mathcal Q$. The class $\mathcal Q$ is stable under finite direct
products, arbitrary filtered colimits, and \'etale localization
and descent.

Let $\mathcal P_F$ be the class of reduced $F$-finite PD-torsion-free
$\mathbb F_p$-algebras, and let $\mathcal P_E$ be the class of reduced
excellent noetherian PD-torsion-free $\mathbb F_p$-algebras. Each of
these two classes is stable under finite direct products, adjoining
finitely many polynomial variables, and \'etale localization.
PD torsion freeness itself is stable under \'etale descent and arbitrary
filtered colimits of characteristic-$p$ rings.

Define the literal ring-class union and its \'etale local closure by
\begin{align*}
 \mathcal U&=\mathcal Q\cup\mathcal P_F\cup\mathcal P_E,\\
 \mathcal U_{\text{ét}}
 &=\{R:\operatorname{Spec}R\text{ has an \'etale cover by spectra
 of rings in }\mathcal U\}.
\end{align*}
The ordinary crystalline functor is fully faithful on
$\mathcal U_{\text{ét}}$. This class is stable under
finite direct products and \'etale localization and descent.
Here a direct product means a product of rings; the corresponding
finite schemes form a disjoint union, not a fibre product over
$\mathbb F_p$.
\end{proposition}
```

Proof location only: `grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA17_checkpoint_12_20261119T2037Z_unzipped/RESEARCH_SA17/sections/B.tex:559-654`. No proof text copied.

Available structured witness: `/workspace/scratch/0e748bc84120/source/index/LIBRARY_UNITS.jsonl:2077`, fields `statement` and `proof` (4867 proof characters). Version: cleaned library unit. Whole-file SHA256 `2340ad012bf38c33b833faac625ab2dfdfa766faa7c50a75a19de101f55d506b`. The proof field is not reproduced.

Available structured witness: `/workspace/scratch/0e748bc84120/source/index/STACKS_INTEGRATION.jsonl:53`, fields `statement` and `proof` (4934 proof characters). Version: later integration witness. Whole-file SHA256 `8cf3b19e7ccb8bd8ff4e6b4829d199f8b139d7e9919647b227995e1aa84bb836`. The proof field is not reproduced.

### Later cleaned library statement (separate source version)

```tex
Fix a prime $p$. Let $\mathcal Q$ be the class of quasisyntomic $\mathbb F_p$-algebras, meaning here that the cotangent complex $L_{R/\mathbb Z_p}$ has Tor amplitude in $[-1,0]$; the completeness and bounded-$p$-torsion conditions are automatic in characteristic $p$. Rings locally admitting a $p$-basis, and
excellent noetherian local complete intersection rings, belong to
$\mathcal Q$. The class $\mathcal Q$ is stable under finite direct
products, arbitrary filtered colimits, and \'etale localization
and descent.

Let $\mathcal P_F$ be the class of reduced $F$-finite PD-torsion-free
$\mathbb F_p$-algebras, and let $\mathcal P_E$ be the class of reduced
excellent noetherian PD-torsion-free $\mathbb F_p$-algebras. Each of
these two classes is stable under finite direct products, adjoining
finitely many polynomial variables, and \'etale localization.
PD torsion freeness itself is stable under \'etale descent and arbitrary
filtered colimits of characteristic-$p$ rings.

Define the literal ring-class union and its \'etale local closure by
\begin{align*}
 \mathcal U&=\mathcal Q\cup\mathcal P_F\cup\mathcal P_E,\\
 \mathcal U_{\text{ét}}
 &=\{R:\operatorname{Spec}R\text{ has an \'etale cover by spectra
 of rings in }\mathcal U\}.
\end{align*}
The ordinary crystalline functor is fully faithful on
$\mathcal U_{\text{ét}}$. This class is stable under
finite direct products and \'etale localization and descent.
Here a direct product means a product of rings; the corresponding
finite schemes form a disjoint union, not a fibre product over
$\mathbb F_p$.

Here PD torsion free means that, on affine charts, the $p$-completed universal divided-power envelope of a polynomial lift of the characteristic-$p$ algebra, relative to the canonical divided powers of $p$, has no $p$-torsion. The ordinary crystalline Dieudonne functor is the contravariant functor from Barsotti--Tate groups to their Dieudonne crystals with Frobenius and Verschiebung. The condition $F$-finite means that Frobenius is a finite ring map. A $p$-basis means that the monomials in its elements with exponents less than $p$ form a basis for the ring viewed as a module by restriction of scalars through Frobenius. The local-complete-intersection rings mentioned above are also characteristic-$p$ rings.
```

### Later integration statement (separate source version)

```tex
Fix a prime $p$. Let $\mathcal Q$ be the class of quasisyntomic $\mathbb F_p$-algebras, meaning here that the cotangent complex $L_{R/\mathbb Z_p}$ has Tor amplitude in $[-1,0]$; the completeness and bounded-$p$-torsion conditions are automatic in characteristic $p$. Rings locally admitting a $p$-basis, and
excellent noetherian local complete intersection rings, belong to
$\mathcal Q$. The class $\mathcal Q$ is stable under finite direct
products, arbitrary filtered colimits, and \'etale localization
and descent.

Let $\mathcal P_F$ be the class of reduced $F$-finite PD-torsion-free
$\mathbb F_p$-algebras, and let $\mathcal P_E$ be the class of reduced
excellent noetherian PD-torsion-free $\mathbb F_p$-algebras. Each of
these two classes is stable under finite direct products, adjoining
finitely many polynomial variables, and \'etale localization.
PD torsion freeness itself is stable under \'etale descent and arbitrary
filtered colimits of characteristic-$p$ rings.

Define the literal ring-class union and its \'etale local closure by
\begin{align*}
 \mathcal U&=\mathcal Q\cup\mathcal P_F\cup\mathcal P_E,\\
 \mathcal U_{\text{ét}}
 &=\{R:\operatorname{Spec}R\text{ has an \'etale cover by spectra
 of rings in }\mathcal U\}.
\end{align*}
The ordinary crystalline functor is fully faithful on
$\mathcal U_{\text{ét}}$. This class is stable under
finite direct products and \'etale localization and descent.
Here a direct product means a product of rings; the corresponding
finite schemes form a disjoint union, not a fibre product over
$\mathbb F_p$.

Here PD torsion free means that, on affine charts, the $p$-completed universal divided-power envelope of a polynomial lift of the characteristic-$p$ algebra, relative to the canonical divided powers of $p$, has no $p$-torsion. The ordinary crystalline Dieudonne functor is the contravariant functor from Barsotti--Tate groups to their Dieudonne crystals with Frobenius and Verschiebung. The condition $F$-finite means that Frobenius is a finite ring map. A $p$-basis means that the monomials in its elements with exponents less than $p$ form a basis for the ring viewed as a module by restriction of scalars through Frobenius. The local-complete-intersection rings mentioned above are also characteristic-$p$ rings.
```

Historical event IDs: H-34840cec082cad3f; H-353be357ce484f5c; H-403442c06accb97a; H-4e21b7b71d7254ba; H-51a62a301a11076d; H-6930da6a3596b0e4; H-79d56fa4527c8cd3; H-c755e0519fd7ae69.

Current status preserved: Current tome placement and re-derivation pending; source status preserved separately. Current route preserved pending explicit decision: 02.

**Necessary category distinction:** the term ordinary refers here to the classical crystalline Dieudonne functor for p-divisible groups, equipped with F,V on the crystalline PD site. The U versus U_et distinction is the literal ring-class union versus its etale-local closure; direct products are products of rings/disjoint unions of schemes, not fibre products. None of these source closure assertions is independently certified by extraction.

## 4. E:STACKS_EXT_01_LIBRARY:remark-differential-operators

Library identity: ****. Exact original statement locator: `stacks_format_library/returns/STACKS_EXT_01_LIBRARY_final_20261128T0042Z_unzipped/STACKS_EXT_01_LIBRARY_final/chapter/stratifications.tex:162-210`.

Available local source: `/workspace/scratch/0e748bc84120/source/runs/stacks_format_library/returns/STACKS_EXT_01_LIBRARY_final_20261128T0042Z_unzipped/STACKS_EXT_01_LIBRARY_final/chapter/stratifications.tex`. Source SHA256: `422bad353ef7f25dba64593b67af450e448ca9dcde759fdbece6f66d2b2e8564`.

### Native source statement

```tex
\begin{remark}
\label{remark-differential-operators}
Let $\mathcal P^n_{X/S}=p_{0*}\mathcal O_{D_1(n)}$, with its two
$\mathcal O_X$-module structures. Principal parts represent differential
operators without a smoothness hypothesis; see
\cite[IV, Proposition 16.8.4, p. 41]{EGAFour1967}.
There is a stronger useful statement when $X/S$ is locally of finite
type and differentially smooth in the sense of
\cite[IV, Definition 16.10.1, p. 51]{EGAFour1967}:
$\Omega^1_{X/S}$ is locally projective and, writing
$\mathcal J=\mathcal J_1$, the canonical map
$\operatorname{Sym}(\Omega^1_{X/S})\to
\bigoplus_{n\geq0}\mathcal J^n/\mathcal J^{n+1}$ is an isomorphism.
In this situation the principal-parts modules are finite locally free.
Put
$$
\mathcal D_{X/S}=\mathop{\rm colim}\nolimits_n
\mathcal H\!om_{\mathcal O_X}(\mathcal P^n_{X/S},\mathcal O_X).
$$
Berthelot identifies ordinary stratifications on an arbitrary
$\mathcal O_X$-module with left $\mathcal D_{X/S}$-actions extending its
given $\mathcal O_X$-action:
\cite[II, Propositions 4.1.1--4.1.2 and Corollary 4.1.3,
pp. 134--136]{Berthelot1974}.
The multiplication is the dual of the principal-parts comultiplication.
This statement is more general geometrically than the smooth version
in \cite[Proposition 2.11, pp. 2.13--2.15]{BerthelotOgus1978}.
It is a theorem about stratifications and operators; differential
smoothness alone does not supply the local lifts used for crystals.

See \cite[IV, Proposition 16.10.2, pp. 51--52]{EGAFour1967}
for the implication from formal to differential smoothness.
The converse need not hold, as the monomorphisms in
\cite[IV, Definition 16.10.1 and following discussion, p. 51]{EGAFour1967}
already show. Locally on affine charts, a further consequence of
differential smoothness is Hasse--Schmidt integrability of derivations and the
divided-power
description of the associated graded operator algebra; see
\cite[Theorem 2.14, p. 3008; Corollary 2.16, p. 3009]{NarvaezMacarro2009}.
These are assertions about operators and their symbols, not about
effective ordinary infinitesimal descent on a singular scheme.

For smooth $X/S$ over a $\mathbf Q$-scheme, an integrable connection
extends uniquely to an ordinary stratification
\cite[Theorem 2.15, p. 2.20]{BerthelotOgus1978}.
In positive characteristic the connection only records the first
infinitesimal neighbourhood; see
Remark \ref{remark-cartier-versus-infinite-descent}.
\end{remark}
```

Proof location only: `chapters/02_divided_powers_transport.tex#prop:pp-universal; chapters/02_divided_powers_transport.tex#thm:transport-rational`. No proof text copied.

Historical event IDs: none recorded on this row.

Current status preserved: Current tome placement and re-derivation pending; source status preserved separately. Current route preserved pending explicit decision: 02.

**Necessary hypothesis distinction:** principal-parts representability has no smoothness assumption. Finite-type differential smoothness is an additional condition for finite locally free principal parts and the stratification/D-module equivalence. The cited statement explicitly does not identify differential smoothness with the effective lifting/descent hypotheses for ordinary crystals.

