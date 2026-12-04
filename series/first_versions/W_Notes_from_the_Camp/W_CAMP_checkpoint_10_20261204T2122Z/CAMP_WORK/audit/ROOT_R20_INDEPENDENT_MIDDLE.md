# Independent audit of r20: abelian motives

Auditor: /root/read_middle, GPT-6 Astra Pro, inherited effort. Date:4 December2026. This is the first nonauthor audit. All repaired passages were reread against their specified sources. Per-row decisions are in MIDDLE_ROOT_ROW_AUDIT.tsv; audit_r20_middle.py has already run once.

## Raw and record scope

The complete French/English pairs for119/208–209,230–232 were reread. The entire French66/002 was reread; it has no supplied English. Complete119/062–077 pairs were independently read in r16–r19. The original709line chapter was read completely before editing. Private assessments are excluded. Multi-topic pages' other mathematical portions retain their own substantive sections; their separate prose is not declared audited merely because this audit read the same raw page.

## Primary sources actually read

- van Hoften–Sempliner, Hexagon2610.00259v2: all four mathematical TeX files, Introduction75lines, Reduction129, Picard105, Theta318.
- ChatGPT–Claude, Hexagon2610.00226v1, contributor Keerthi Madapusi: all1,215lines, every proof, marked-transport appendix and bibliography.
- Hazama2003: complete printed pp625–628,632–637,641–655. The valid character-space proof repairs the already reported overstrong Lemmas7.11–7.12. Auxiliary-power contractions are distinct from positive generation of one fixed Hodge ring.
- Milne1999: complete author pp1–3,19–30, including the character-lattice intersection and Proposition7.4.
- Milne2002: the complete11page article, including quotient-polarization descent, Rosati trace positivity and signed primitive specialization.
- Milne2026 report: all11pages of the November29 author version. Related Hexagon history: v1 November9, v2 November27; the displayed header differs.
- OpenAI, Milne's rationality conjecture for abelian varieties: all36pages, dated October7. AlphaXiv indexed it December3. Its PDF and the official repository PDF are identical: SHA256 640701a0ea8d8026d2f019e571e052f2d106cad3f5216cf6f7fca0d643873234;595,267bytes.

The36page source was found by a fresh actual web/arXiv query. It is not conflated with the15page cleanup. Published Liu, Bergeron–Millson–Mœglin, Gan–Qiu–Takeda, Kisin–Zhou, Pappas–Rapoport, Gleason–Lim–Xu and Colmez–Fontaine inputs are explicitly named. The connecting arguments were checked at those inputs. This is not a claim to have rebuilt every external theory, replayed a formal certificate, or independently certified a breakthrough theorem.

## Repairs and checks

### Operator-valued conductor question

The original chapter computed the fixed-point character of a single abelian variety but missed topic5's explicit Ogg–Shafarevich connection. For an abelian scheme over a curve, a split semisimple coefficient operator algebra decomposes the sheaf into simple operator modules tensored with lisse multiplicity sheaves. Matrix idempotents commute with compactly supported cohomology. Applying the sourced conductor theorem to each multiplicity sheaf gives the identity in the operator algebra's Grothendieck group. The opposite-algebra convention is explicit. The constant CM family over the three-punctured projective line has Euler class−[S_i]−[S_−i], dimension−2.

### Comparison before Tate invariants

The original text passed from G=P for numerical motives directly to cohomological invariants. Milne's Proposition7.4 supplies the missing step. For semisimple Frobenius, the commuting-algebra dimension is r(f)=sum m_Q²deg Q. Numerical endomorphisms have that dimension when G=P; homological endomorphisms lie inside the cohomological commuting algebra and surject onto the numerical ones. Equal characteristic polynomials force equality on both sides. Direct sums give faithfulness on every Hom space. Only then are numerical motivic invariants identified with Tate classes.

### Filtration, marking and a common rational scalar

The36page source gives a direct constrained-filtration construction. Rosati symmetry and invertibility make B(x,y)=beta(x,uy) alternating nondegenerate. Semisimplicity of u² supplies orthogonal symplectic blocks. Generic Lagrangian intersections satisfy Newton bounds. Their minors have one uniform degree bound over a fixed field. Powers of an algebraic element of sufficiently large prime degree make all these minors nonzero simultaneously. The field of definition is a finite local field. A unique largest maximizer of the total defect t_H−t_N is stable under the operators, so checking stable subobjects checks all subobjects.

The chapter distinguishes this construction from its realization. A framed point over the admissible crystalline period has integral tensors and a special-fibre marking. Integral uniformization is the external input realizing it by an abelian lift; connected-stabilizer and residue-characteristic2 hypotheses remain explicit. Polarization intersections make every local similitude scalar one rational scalar. Its power and the auxiliary trace degree normalize the transported rational Hodge class.

The final divisor expression is concrete: the pure coefficient in (sum tau(e)²D_tau)^s is the nonzero determinant form D_tau^s. Rational-point density and faithful scalar extension put every rational Weil class in the rational span of divisor products. This supplements the shorter source's equivariant projector argument.

### Other calculations retained

The four divisor intersection matrix on the square of y²=x³−x has determinant−4; its primitive signed pairing is2I_3. The CM fixed-point count is2, while its coherent character is1+i. Reductions at5 and3 give8 and4 rational points, respectively; the stated ordinary/supersingular Tate dimensions follow. The primitive sign is taken from Milne2002, correcting its omission in the2026 overview.

## Record decisions

FIELD_ROOT now has one row each for the2026 report,1999 Tate implication and2002 polarization theorem. The new OpenAI work has its own literature, field, bibliography, hash and check-event rows. W-M059's stale locator/example were corrected. W-R21 calls the new results preprint claims. The indirect Kleiman r20 locator was removed because this chapter directly develops and cites Milne; Kleiman remains in its substantive sections.

Source copies remain in excluded cache directories. Classical implications retain their stated Hodge hypothesis. General Hodge for arbitrary complex abelian varieties and standard conjectures for arbitrary varieties are not asserted.

## Search record

Actual queries on2026-12-04:

1. site:hexagonmath.org "The Hodge conjecture for CM abelian varieties",60day recency.
2. site:arxiv.org "Milne" "rationality" "2026",90day recency.
3. site:jmilne.org "November 29, 2026" "Hodge",60day recency.

Primary version histories were verified. No distinct newer arXiv proof was returned. The December3 alphaXiv entry was followed to the official repository and the complete proof read; the index date is not a new theorem date. Other broad Hodge-motive search excerpts were not used as mathematical authorities.
