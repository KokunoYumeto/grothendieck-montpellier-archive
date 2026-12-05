# Chapter 1 statement-only supplement 1

This supplement preserves an additional indexed assertion found after the main packet was frozen. It does not modify BLIND_STATEMENTS_CHAPTER_01.md or its exposure record. It contains a statement and source provenance only. Both the inventory worker and the architecture worker have seen the source's mathematical discussion and cannot serve as statement-blind re-provers of this addition.

## DP-23. Exact weight bounds for canonical divided powers

Let p be a prime, A a commutative Z_(p)-algebra, and t,N positive integers. The ideal pA has the canonical divided powers

\[
\gamma_m(pa)=\frac{p^m}{m!}a^m\qquad(m\ge1),
\]

where p^m/m! is evaluated as an element of Z_(p). They restrict to p^tA and descend to the image of this ideal in A/p^N A. Completeness, p-adic separatedness, and p-torsion freeness of A are not assumed.

A divided-power monomial of **exact total weight m** is a finite product

\[
\prod_{j=1}^s\gamma_{m_j}(x_j),\qquad
x_j\in p^tA,\quad m_j\ge1,\quad\sum_jm_j=m.
\]

Every such monomial belongs to

\[
p^{e_{p,t}(m)}A,\qquad e_{p,t}(m)=tm-v_p(m!).
\]

This exponent is the greatest uniform lower bound valid for every such A and every monomial of exact weight m. It is attained by gamma_m(p^t) in A=Z_p.

A positive integer K is a uniform cutoff modulo p^N if every divided-power monomial of every total weight m at least K vanishes in A/p^N A for every A. When a finite uniform cutoff exists, its least value is

\[
K_{p,t,N}=1+\max\bigl(\{0\}\cup
\{m\ge1:e_{p,t}(m)<N\}\bigr).
\]

A finite cutoff fails to exist exactly when p=2, t=1, and N at least 2. In all other cases the set in the maximum is bounded. In particular K=2N is a sufficient cutoff for p at least 3 and t=1, and K=N is sufficient for p=2 and t=2. These two sufficient bounds are not asserted to be minimal.

The exact-weight assertion does not identify the divisibility of the full filtration ideal J^[m] with e_(p,t)(m): J^[m] includes monomials of all weights at least m, and the function e_(p,t) need not be monotone.

## Exact source identity and existing record

Existing eid: E:RESEARCH_SA17:B:PD-bounds. Results-library number: 699.224, as recorded by the inventory. The strengthened statement is source/index/STACKS_INTEGRATION.jsonl, physical line 675, ID dpa-additions-lemma-b-pd-bounds. The cleanup record is source/index/LIBRARY_UNITS.jsonl, physical line 2073. The original assertion is located by the index at grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA17_checkpoint_12_20261119T2037Z_unzipped/RESEARCH_SA17/sections/B.tex, lines 37–48; its earlier coarse bounds have a narrower complete-ring formulation.

The integration record classifies the exact weight/cutoff statement as a refinement, not as the literal scope of its classical input. Its canonical-PD input is Stacks Example 23.2.3, Tag 07GN. Earlier proof/check records and any bounded computation remain attributed to their recorded authors. No current mathematical reproof or certificate execution is claimed here.
