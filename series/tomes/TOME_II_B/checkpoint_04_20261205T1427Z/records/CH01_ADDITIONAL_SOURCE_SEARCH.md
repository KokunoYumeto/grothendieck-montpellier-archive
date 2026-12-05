# Chapter 1 additional source and comparison record

Date: 5 December 2026. Writer: root, GPT-6 Astra Pro.

## Resolution input

Opened the published author-hosted PDF of Jarosław Włodarczyk (2005),
*Simple Hironaka resolution in characteristic zero*, Journal of the
American Mathematical Society 18(4), 779–822,
https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf .
The PDF identifies its electronic publication as 13 July 2005.
Theorem 1.0.2 is on printed p.781 (physical PDF page 3); Theorem 1.0.3
is on p.782. The complete statement and ground-field convention were
opened. The first theorem resolves a closed subvariety of a smooth
variety by a sequence of smooth-centre blowups, with smooth strict
transform and no modification over the original smooth locus. This is
enough for the projective degree-one resolution used in
prop:cycle-class-generation: the ambient blowups are projective and the
strict transform is closed in them. No claim is made to have audited
the entire resolution proof in this run. It is an explicitly cited
classical input. Bibliographic DOI: 10.1090/S0894-0347-05-00493-5.
Web open reference: turn812175833view0, statement lines 80–129.

Hironaka's original JSTOR landing page was opened, but yielded only a
tag-manager line, not the original theorem. It is therefore not used as
a claimed directly opened theorem citation. The supplied archive has no
identified original resolution paper; an unrelated Hironaka lemma in
EGA does not fill that role. A contemporary formalization announcement
was also located, but no local Lean replay was performed and no formal
certification is used for this chapter's resolution input.

## Cycle-map and geometric conventions

Reopened Stacks Project Tag 0FGS, Section 45.7:
https://stacks.math.columbia.edu/tag/0FGS .
Data and axioms (D1)–(D3), (A)–(C), Remarks 45.7.2 and Definition45.7.3,
and Lemmas45.7.1,45.7.4–45.7.10 were visible. Exact inputs used are
projection/adjoint composition (45.7.1), product trace (45.7.5), projection
integration (45.7.6), diagonal dual-basis signs (45.7.7), and cycle-map
compatibilities (C)(a)–(c). The classical setup there takes an algebraically
closed base field and characteristic-zero coefficient field. It treats
irreducible varieties; extension to finite disjoint unions is explicit
in the proof of45.7.10. Our pure-dimensional disconnected example follows
by taking the finite direct product of the component cohomology algebras
and the sum of their traces. It does not impose H^0=R on the abstract
Frobenius algebra. Web open reference: turn295784130view0.

## Scope of current comparison searches

The searches below were performed while checking the bivariant morphism
convention and the E^4 odd-kernel counterexample. They did not locate an
exact published occurrence of the latter. This is a limited search result,
not evidence of unrestricted novelty. The supplied correspondence
exposition already warns about parity. Kock supplies the classical object
reconstruction and a different coalgebra-preserving morphism category.
The printed theorem and example make no priority claim.

Queries in the stronger search engine included:

- `"cohomology" "inhomogeneous" "kernel" "seed"`
- `"Grothendieck" "stable" "odd" "correspondences"`
- `site:hexagonmath.org "bivariant" "Frobenius"`
- `"bivariant" "Hua" "Grothendieck"`
- `site:hexagonmath.org "Frobenius algebras"`
- `"Poincaré" "special systems" Grothendieck`

Queries in the other search engine included:

- `"Michel Hua" "Grothendieck" "Frobenius"`
- `"decorated partitions" "inhomogeneous" cohomology`
- `site:hexagonmath.org "seed" "correspondences"`

The returned bivariant references concerned other categorical settings;
no exact source for the inherited `Hua2026` locator was located. That
unverified locator is not cited in the chapter. The local search for
`inhomogeneous` in the canonical library/field/volume/paper trees found
22 matching lines outside the draft tree and no same-line combination
with the restricted seed/kernel/parity/Frobenius/cohomology terms. This
is only a reproducible retrieval observation, not a proof of absence.
The full canonical bivariant statement and proof, the supplied
correspondence exposition, the relevant manuscript leaves, Kock's short
notes and the Stacks treatment were separately read as recorded in the
specific proof-comparison files.

## Additional direct derivations

The product/gauge derivation was saved in
`derivations/ch01_additional_before_source.md` before root opened the full
SA05-1021,SA05-1024,C1027,C1030 indexed strings. The placement worker had
already supplied short proof suggestions; the record makes no blind
independence claim. The resulting proof agrees with the indexed scope
and adds the explicit distinction that trace-preserving pullback implies
c=1 only when the target pairing is nondegenerate. A zero-trace example
checks the necessity of this distinction.
