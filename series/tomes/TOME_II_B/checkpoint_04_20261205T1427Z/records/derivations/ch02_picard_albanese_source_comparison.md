# Chapter 2 Picard–Albanese derivation: comparison and primary inputs

## 1. Receipt and exposure order

The statement-only derivation was saved at 2026-12-05 13:42:54 UTC:
records/derivations/ch02_picard_albanese_statement_only.md,
SHA256 defb393fc46e87bcdba20a964b1178867379c86ff706b2d690b4f9c7cda7f955.

Its only Chapter 2 input before saving was STATEMENTS_ONLY_CH02.tsv,
SHA256 36ac97191bb446203978e9730c7c1e6fb82a614d689fe888e8e05cbb53b410cb.
Prior incidental exposure to the unrelated cylinder-summary paragraph
was explicitly recorded. No Chapter 2 inherited proof or literature
treatment of the equivalence was read before that receipt.

The first original-proof read was completed by 13:43:40 UTC. It opened
the inherited b_cycle_equivalence.tex at ranges 1–116, 117–176,
190–341 and 342–408. The range beginning at 190 included part of the
Mumford proof and the later integral transposition discussion; those are
post-save exposures, not separately blind reproofs.

Original chapter SHA256:
0ab0143679376b5219734e4cda2e7c71a9a17030aabc148555af513ee40c459d.
Full path:
source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_cycle_equivalence.tex.

Primary literature was opened only afterward. The separate completeness
worker retains the full nonproper/surface/defect tasks. No chapter,
master, aggregate inventory, or aggregate check-event file was edited.

## 2. Exact original-proof comparison

| Original locator | Statement-only result and comparison |
|---|---|
| prop:bce-ideal, lines 56–102 | All asserted ideal, correspondence and endpoint clauses agree with Sections 3–4 of the saved derivation. No integral-coefficient gap found. |
| lines 73–82 | Algebraic containment uses curve generation of degree-zero cycles; functoriality uses integral pull–intersect–push composition. The saved proof gives the same formal reductions. |
| lines 84–91 | Extra source remark compresses a sum into one product parameter. Its two cross terms vanish by degree zero. This was checked after comparison and is valid; it is not mislabelled as a separately saved blind subproof. |
| lines 93–101; eq:bce-endpoints | The use of Pic^0_red in positive characteristic is necessary and present. The zero-cycle correspondence induces an Albanese homomorphism; Delta_X supplies the reverse inclusion N^n⊃K_X. The complete quotient splitting uses a chosen point. |
| prop:bce-squarezero, lines 117–146 | The saved rectangle and divisibility proof matches every clause, including a tau-trivial second factor and multiplication by characteristic powers. No integer is cancelled in the quotient. |
| lines 152–157 | The source additionally extends ideal and rectangle arguments to smooth quasiprojective targets with projective parameters. This is valid because the parameter projection remains proper. It does not extend the endpoint or cohomological assertions. The independent packet proof retained projective targets. |
| prop:bce-parameter, lines 243–278 | Both the positive-multiplier assertion and integral tau-invariance are confirmed. The multiplier realizes the entire prescribed map on Alb_T; it is distinct from choosing an abelian parameter for one class. |
| lines 253–262 | The source chooses one complete-intersection curve whose Jacobian surjects onto Alb_T. The independent proof instead constructs a finite product of Jacobians by dimension growth, then uses complete reducibility. This avoids needing the stronger single-curve formulation as an unproved local step. Both routes require their stated foundational inputs. |
| lines 264–271 | The normalized Poincare divisor gives a correspondence lifting [m] on Alb_T. The resulting equality is in P, as the source expressly states; equality in integral CH is not inferred. |
| lines 273–277 | The source first treats an algebraically trivial family cycle, then uses m phi=0 and divisibility of the DOMAIN Alb_T(k). Writing a=mb proves phi(a)=0. This is sound; it does not cancel m in a divisible target. The independent proof uses the tau-factor rectangle statement directly. |
| lines 280–294 | The extra source examples correctly distinguish a group map already factoring through Albanese from an arbitrary set map, and rule out interpreting one-half of a diagonal as an endomorphism of an integral elliptic point group. These are post-save comparisons. |
| prop:bce-regular, lines 360–373 | The miniversal-cycle assertion agrees with Section 8 of the independent derivation: finitely many Jacobian images give a surjection, split after multiplication. |
| prop:bce-regular, lines 375–389 | The bounded-dimension criterion was not independently derived before source exposure. Its source proof was reviewed afterward and compared with ACMV Proposition 5.3. The lifted fixed miniversal family bounds the degree of every isogeny in the tower by m^(2 dim B), including inseparable degrees; a tower of degree-at-least-two steps therefore terminates. This is a source/primary review, not a blind reproof. |

No substantive gap was found in the assigned basic proper-parameter
statements. The regularity of the zero-cycle Albanese correspondence is
a real prerequisite, rather than a consequence of merely having an
abstract map on point groups. The independent proof spells out its
finite-family/extension/curve-restriction justification.

## 3. Exact meaning of the integral/rational comparison

The independently derived ordinary algebraic-equivalence assertion is
a known theorem and should be **cited in the book**, rather than printed
as a newly discovered long proof.

Its role here is to separate four statements:

1. Curve, Jacobian and abelian parameter descriptions of ordinary
   algebraic triviality agree integrally over the algebraically closed
   field in the packet.
2. On the fixed Alb_T, the entire induced family homomorphism is
   represented by an actual cycle after one positive multiplier.
3. Dividing that cycle by the multiplier is legitimate in rational
   Chow groups; it does not define rational correspondences on integral
   point groups.
4. Curve Albanese kernels themselves are zero. Restricting the
   generators of N to curves is therefore a different, generally
   false, interpretation of statement 1.

The full ordinary/semiabelian affine-versus-projective parameter-ideal
theorem in the related paper is not the same as the known ordinary
algebraic-equivalence theorem. It remains with the separately assigned
worker. The saved proof's nonproper contribution is the precise
open-curve case, using completion and extension of the family.

### Small clarification to a negative-control paragraph

Control 6 in the saved proof should be read with the concrete abelian
surface A=E_1×E_2 over C. It does not identify an arbitrary surface with
its Albanese variety. If a->[a]-[0] were additive on that abelian surface,
every degree-zero class would be represented by one point difference,
contradicting the separate known Mumford obstruction. This clarifies
the wording without modifying the frozen pre-comparison proof.

## 4. Primary inputs actually checked

All fetched original papers and extracted text are outside TOME_II_B,
under /workspace/scratch/5bf771930fc0/tmp_sources. Deliverable records
contain citation metadata, hashes and locators only. No original PDF,
copy or extraction is retained in the deliverable tree.

### A. Ordinary algebraic equivalence and curve interpolation

Achter, J. D., Casalaina-Martin, S., & Vial, C. (2019).
Parameter spaces for algebraic equivalence.
International Mathematics Research Notices, 2019(6), 1863–1893.
https://doi.org/10.1093/imrn/rnx178

Opened version: arXiv:1610.06586v3, 16 October 2019.
https://arxiv.org/pdf/1610.06586v3

Exact used locators:

- Theorem 1 and Proposition 3.14, pp. 1 and 9–10: ordinary curve/abelian
  equivalence, with the perfect-field scope made explicit.
- Lemma 3.8, p. 6: passage from open curves to projective curves.
- Proposition 3.5, p. 5: preservation by the basic Chow operations.
- Theorem A.1, pp. 17–18: interpolation of marked points by curves.
- Introduction and Appendix B, p. 19: the authors explicitly credit the
  algebraically closed case to Weil, citing his 1954 Lemma 9.

The present worker did not separately open Weil's original paper.
The attribution is recorded as ACMV's explicit historical attribution,
not as independent verification of its manuscript history.

PDF SHA256:
625ed6d67a78a3c17e76ef7f9d40b6d5b72b6cb2f9776eaf5753251a3fbefd41.
External working path:
tmp_sources/ch02_acmv_parameter_spaces_1610.06586v3.pdf.

### B. Abelian and Jacobian prerequisites

Milne, J. S. (2008). Abelian varieties (Version 2.00).
https://www.jmilne.org/math/CourseNotes/AV.pdf

The opened PDF identifies Version 2.0, March 16, 2008.
Exact used locators:

- I, Theorem 3.2, printed p. 17: extension into abelian varieties.
- I, Theorem 7.2, p. 33: multiplication by every positive integer is
  an isogeny.
- I, Proposition 10.1 and its proof, p. 42: complete reducibility.
- III, Theorem 1.7, pp. 88–89: normalized universal divisorial family.
- III, Proposition 6.1, p. 104: the pointed Jacobian universal property.

The web tool opened and searched the primary PDF. A separate local
download returned HTTP 406, so no PDF-byte hash is claimed for this
source. No mirror was silently substituted.

### C. Miniversal cycles and endpoint representatives

Achter, J. D., Casalaina-Martin, S., & Vial, C. (2023).
A functorial approach to regular homomorphisms.
Algebraic Geometry, 10(1), 87–129.
https://doi.org/10.14231/AG-2023-003

Opened journal PDF:
https://api.algebraicgeometry.nl/Article/19846/2023-1-003.pdf

Exact used locators:

- Lemma 4.7, pp. 104–106: miniversal cycles and the image abelian variety.
- Proposition 5.3, p. 110: the bounded-dimension criterion.
- Remark 7.4, p. 116: reduced Picard identity component with a rational
  point in the proper geometrically normal case.
- Section 7.2.1 and Lemma 7.6, pp. 116–117: the zero-cycle/pointed
  Albanese correspondence underlying the endpoint universal property.

PDF SHA256:
73ac8f1dcc35734d880e311abc5b9b691fc47c87e1c6273512700022f7e3f3af.
External working path:
tmp_sources/ch02_acmv_regular_2023.pdf.

### D. Foundational Chow machinery still to cite precisely in the book

Refined Gysin fibers, correspondence composition and projection formula
are ordinary integral intersection-theory inputs. The primary papers
above point to Fulton, Intersection Theory (1998), Sections 6.2 and
10.3 for the relevant fiber and algebraic-equivalence conventions.
This worker did not reopen that book in the present task. Its use is
a declared foundational prerequisite, not a fresh verification event.

## 5. Deliverable status

The independent derivation is preserved unchanged with its original
hash. This comparison adds source confirmation, exact known-result
credit, and a distinction between independently derived clauses and
post-comparison reviews.

The accompanying coverage TSV maps the exact statement-only IDs and
subclaims. It does not modify any master inventory and does not
promote the unrelated nonproper, cylinder, sixfold, surface, sheaf or
defect statements.

No new literature-priority claim is made. The ordinary parameter
equivalence and the miniversal/representative results are known inputs.

