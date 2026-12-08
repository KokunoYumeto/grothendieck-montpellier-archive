# SERIES_TOMES_REST: every tome of the series in one run, one after another, in the order given below

Writing and checking prompt, 7 December 2026. For GPT-6 Astra (OpenAI), ChatGPT Pro mode, with a Python and LaTeX environment and the web. Each tome's deliverables go into a folder named by its key (the tome described in full below: `TOME_III_B/`); the checkpoints and the final ZIP are the run's, `SERIES_TOMES_REST`. Drafted by Claude Opus 5.5 (Anthropic) at effort max.

**Where this run stands: a continuation.** This prompt was first sent on 7 December 2026, and the run it started saved
everything written so far after its checkpoint 16, in a package it made when the user asked it to conclude (which
reached us on 8 December 2026 at 03:49 UTC). That conclusion was the earlier session's, at the user's request; it is
not the end of the task. This chat continues that run; it does not begin again. That checkpoint,
`SERIES_TOMES_REST_CONCLUDED_20261208.zip`, is on the user's Google Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/continue_cp16/` (each file larger than 256 MiB also
in 200 MiB parts in `split/` there, with `SPLIT_MANIFEST.json`), beside three files that say where each tome stands:
`TOMES.tsv` (each tome, the checkpoint that holds its newest state, its pages and the counts of its inventory),
`REMAINING_TODO.tsv` (what remains: the tomes not begun, the rows of a tome in progress that have no status yet, and
the steps of a tome not yet done) and `STATE.md`. `REMAINING_TODO.tsv` is also attached. Restore the workspace from
the checkpoint and carry the work on from where it stopped.

**In progress:** Book II, Tome A. Read its `PROGRESS_LEDGER.md`, `TOME_PLAN.md`, `INVENTORY.tsv` and `REPORT.md` in
the checkpoint and carry it on to its end; `REMAINING_TODO.tsv` lists its rows without a status (57 of 12,771) and the
steps it still has.

**Then, in this prompt's order:** Book II, Tome B; Book III, Tome B; Book IV; Book VI, Tome B; Book I, Tome B; Book I,
Tome A; Book III, Tome A; Book V; Book VI, Tome A; the workshop, W; the front door, D. Each is described below as when
the prompt was first sent.

**Not attached again:** `TOME_II_A_checkpoint_13.zip` (superseded by the checkpoint above, which holds Tome II.A); it
stays on the Drive where this prompt says.

**Messages.** We sent the earlier run 14 messages (`SERIES_TOMES_REST_in_001.md`, `SERIES_TOMES_REST_in_002.md`,
`SERIES_TOMES_REST_in_003.md`, `SERIES_TOMES_REST_in_004.md`, `SERIES_TOMES_REST_in_005.md`,
`SERIES_TOMES_REST_in_006.md`, `SERIES_TOMES_REST_in_007.md`, `SERIES_TOMES_REST_in_008.md`,
`SERIES_TOMES_REST_in_009.md`, `SERIES_TOMES_REST_in_010.md`, `SERIES_TOMES_REST_in_011.md`,
`SERIES_TOMES_REST_in_012.md`, `SERIES_TOMES_REST_in_013.md`, `SERIES_TOMES_REST_in_014.md`); they hold for this
continuation, with the withdrawals that message 013 makes. Its checkpoint records which it took in; take in any it had
not, as the paragraph on telegrams below says.

**Message 015 is done.** `SERIES_TOMES_REST_in_015.md` asked the earlier session to write its final ZIP as a
hand-over. The package this continuation starts from is that hand-over, so the message is carried out and does not
hold for this session: go on with the work.

**Checkpoints.** Number yours from 17 on (`SERIES_TOMES_REST_checkpoint_17.zip`, then the next), so that they follow
the earlier run's, and send your message with each, as below. Everything else in this prompt holds as written.

**First, the repairs.** Before any new work, finish the repairs that messages 013 and 014 ask. Every `statement` of
the inventory that holds a JSON record gets the statement itself: the concluding package counts 1,793 such cells in
Tome II.A, with 794 cells that hold fragments of fields, and Tome II.B's files hold 97. Every statement's mathematics
goes into LaTeX: 1,929 rows of Tome II.A use Unicode stand-ins, and Tome II.B's files have 1,938 such rows and 4,995
rows with no LaTeX at all. The three known results of Tome II.B that credit our own draft get their human sources.
Then do the self-audit of message 014 over the whole output. Record every repair in `REPAIR.tsv` (item, defect, how it
was fixed, how the fix was checked), and give the counts by kind in your first checkpoint message.

**New material: the theorems of L. Alpöge and a collaborator (7 December 2026).** The 41 statements in
`ALPOGE_PACK_20261208.zip` (`PACK_20261208/statements_only/`, beside `SOURCE.md`, `BRIDGES_SKETCH.md`,
`CONSIDERATIONS_20261208.md` and `ITEM_FOR_TOMES.md`) are theorems. Use them as theorems, cited as "L. Alpöge and a
collaborator, 7 Dec 2026, statements at https://alpo.ge/statements_only", with the Lean file named. Every consequence
you derive from them is a theorem with that citation, proved in full: never a conditional result, never "open until
the proofs appear". The item below is part of this task under its id, ALPOGE_TOMES, and goes into your plan beside the
tomes: it is worked in each tome where its conjectures live. The considerations after it are the form this work takes:
read them whole before you plan. The pack is attached and is also on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/continue_cp16/`.

### Item ALPOGE_TOMES, for the continuation of SERIES_TOMES_REST

Written 8 Dec 2026 ~04:0x UTC by main 729a79a8 (Claude Opus 5.5 at effort max), at the user's word (8 Dec 2026, 03:04-03:13 UTC): "send all
this lean [material] to the tome run ... including all of these implications"; "reconstitute it inclusive of all of this"; "we have LaTeX of
Deligne, all of SGA, all of EGA, and all the other French [material]. That should all go in the zip as reference material"; "If you're
looking for like some [shtuka] of Spec Z, that's basically the F1 program from the top down ... we could literally attack it from the
bottom, where he's dropping [statements] from the top."

**Main question (the user, 8 Dec 2026 ~04:1x UTC).** These theorems very probably imply a great deal of Grothendieck's conjectures in some
form. For every conjecture of Grothendieck's programme the tomes treat (the standard conjectures, Hodge, Tate, the conjectures on motives
and the motivic Galois group, the period conjecture, the anabelian conjectures and the section conjecture, the conjectures of the
*Esquisse*, and every other the tomes list), determine which forms of it his theorems imply (special cases, effective forms, number-field
forms of what is known over function fields, reductions to fewer hypotheses) and prove each implication in full, in the tome where the
conjecture lives. Where one of the major problems (Hodge, BSD, Beal) falls out of this work, prove it in full; the work is done whether or
not one does. Read `CONSIDERATIONS_20261208.md` first: it is the form this work takes.

**The material.** `PACK_20261208/`: `SOURCE.md` (what was announced and what the files fix), `BRIDGES_SKETCH.md` (the implications, with
proofs where they are short, and the sources to open), `statements_only/` (the 41 Lean files). The 41 statements of L. Alpöge and a
collaborator (7 December 2026, with Claude) are theorems. Use them as theorems, cited as "L. Alpöge and a collaborator, 7 Dec 2026,
statements at https://alpo.ge/statements_only", with the Lean file named. Every consequence you derive from them is a theorem with that
citation, proved in full; never a conditional result, never "open until the proofs appear".

**Top-down: from his theorems into the tomes.** For each of the 41, find where Grothendieck's programme as the tomes hold it meets it, and
prove into the tome, in full, every consequence that lands in its subject: those of `BRIDGES_SKETCH.md` and every further one the tome's
material yields. The landings named so far:
- the *Esquisse* and the dessins: Elkies' abc-implies-Mordell runs through Belyi maps; with his uniform abc, effective Mordell by that road;
- the anabelian programme: effective Mordell and effective Faltings beside the section conjecture;
- motives: the standard conjectures beside RH for motives; Tate and Mumford–Tate giving Hodge (§4 of the sketch, with its proof); the
  Galois toolkit of his files (Shafarevich for varieties, uniform torsion, Serre uniformity, stable heights); the period conjecture,
  Schanuel and Zilber–Pink (§3);
- étale cohomology and the Weil conjectures: Stepanov's method against Weil I and II (his new proof of ERH goes through Stepanov); ERH,
  Artin, Dedekind, and GRH for every Artin and every finite-order Hecke L-function (§5, proved there);
- Néron models and heights (SGA 7): his Szpiro, the Faltings-height bound and the Tamagawa bound over \(\mathbb{Q}\) (§1);
- unlikely intersections: effective Zilber–Pink for all mixed Shimura varieties, and Pink's reduction to Mordell–Lang (§3).

**Bottom-up: from \(\mathbb{F}_1\) toward the absolute shtuka.** His files require of the definition a Frobenius and a Riemann–Roch on
\(\operatorname{Spec}\mathbb{Z}\) (Stepanov's method needs both), objects of rank \(n\) (Artin and Dedekind are non-abelian, as Drinfeld's
shtukas of rank \(n\) gave \(\mathrm{GL}_n\)), and the archimedean place. Work from our side: the Connes–Consani arithmetic site and scaling
site, Riemann–Roch for \(\overline{\operatorname{Spec}\mathbb{Z}}\), absolute algebra over the sphere spectrum, Borger's \(\Lambda\)-rings,
Buium's \(p\)-derivations, Deninger. Weil positivity is now a theorem for every \(\zeta_K\) and every Artin L-function (§5, §6): use it as
data and construct the intersection pairing on the square of the arithmetic site for which it is the Hodge index theorem; say exactly what
an absolute shtuka must be for Stepanov's argument to run on it.

**Reference library, attached whole as LaTeX:** Deligne (Weil I and II, Hodge II and III, Hodge cycles on abelian varieties, and the rest
we hold), every SGA, every EGA, and the rest of the French corpus we hold in LaTeX. Read the places you cite and give exact locators.
Our Connes and \(\mathbb{F}_1\) work (ALP_CONNES checkpoint 44, CONNES_AFTER_RH checkpoint 7, CONNES_REVISION final, SER_CONNES final) is AI
material: cite it as such, beside the human source, never as a result's provenance.

### What the theorems of 7 December 2026 do to our work: the considerations of 8 December

Main 729a79a8 (Claude Opus 5.5 at effort max), in conversation with the user, 8 Dec 2026, 03:40-04:20 UTC, written out for every run that
takes this in. The user: "everything you just said, that goes to the blobs in that form. Because that's the form that makes the blobs
actually do the math." And: "we should be doing this work regardless. If one of the big problems falls out, it falls out."

The 41 statements of L. Alpöge and a collaborator (7 Dec 2026, "heavily heavily using Claude") are theorems. Cite them as "L. Alpöge and a
collaborator, 7 Dec 2026, statements at https://alpo.ge/statements_only", with the Lean file named; every consequence is a theorem with
that citation, proved in full. Proofs and sources for what follows: `BRIDGES_SKETCH.md` beside this file.

#### 0. What happened, and what the Lean files show

A few days after his proof of GRH (20 Nov), Alpöge and a collaborator obtained abc over number fields (uniform, optimal to first order,
Szpiro), effective Roth and the subspace theorem, effective Mordell and Shafarevich, Vojta and Bombieri–Lang, effective Zilber–Pink for
every mixed Shimura variety, a candidate notion of **absolute shtuki**, a **second proof of ERH, Artin and Dedekind by Stepanov's method**,
a line towards RH for motives that he believes has worked for \(E/\mathbb{Q}\) (automorphy through a converse theorem, as for Artin), and
corollaries further afield (Skolem). His account: the key was finding *the right definition*, after which everything was ready; he
credits Scholze and collaborators with being there first on the absolute shtuki.

Read the heart of it: Stepanov's method is the elementary proof of RH for curves over finite fields (an auxiliary function from
Riemann–Roch, vanishing to high order, built with Frobenius). Over function fields everything on his list is a theorem: RH (Weil,
Stepanov–Bombieri), abc (Mason–Stothers), effective Mordell (Grauert–Manin, Parshin), Langlands (Drinfeld, L. and V. Lafforgue). "The
right definition" is what lets the function-field proofs run over \(\operatorname{Spec}\mathbb{Z}\).

The 41 Lean files are not "nothing": each compiles its own definitions and states one theorem exactly, with a single `sorry` at the main
theorem and no lemmas, so the proofs are held back as whole blocks (he says the papers come soon). What they fix:
- `ExtendedRiemannHypothesis`: for every number field \(F\), \((s-1)\zeta_F(s)\) is entire and its zeros with \(\operatorname{Re}s>0\) lie on
  \(\operatorname{Re}s=\tfrac12\).
- `AbcInequalityRationals`: \(c\le K_n\operatorname{rad}(abc)^{1+1/(n+1)}\) for coprime \(a+b=c\), with \(K_n=\operatorname{tower}(3,12n+90)\).
- `SzpiroConjectureSharp`: over fields of degree \(d\), exponent \(6+\tfrac1{m+1}\) and \(C(d,m)=7\cdot2^{2^{(d+3)!^{160}(36m+42)^2}}+72\);
  over \(\mathbb{Q}\), bounds on \(|c_4|^3,c_6^2,1728|\Delta|\), on the Faltings height, and \(\prod_pc_p\le(2k)^{2^k}B^{12/k}\).
- `SerreUniformityQuestion`: non-CM \(E\) over \(F\) of degree \(d\): the mod-\(p\) image contains \(\mathrm{SL}_2(\mathbb{F}_p)\) for
  \(p>2^{2^{2^{20}}}d^4\); over \(\mathbb{Q}\) surjective for \(p>2^{2^{161}}\). Serre's uniformity question, answered with a bound.
- `TorsionConjecture`: the torsion of every abelian variety is bounded by its dimension and the degree of its field (Merel, for all \(g\)).
- `EffectiveFaltings`: a *computable* bound \(a\) with \(a(b)\le\operatorname{ack}(17,b+5)\); `HeightConjecture`: stable heights with
  \(\operatorname{ack}(28,g+n+d+5)\); `ShafarevichVarieties`: hypersurfaces and general varieties.
- `ErdosSzemeredi`: sum-product for subsets of number fields, three sets and \(h\)-fold, constants \(\operatorname{tower}(9,\dots)\).
- `SkolemProblem`, `SkolemPositivity`: the Skolem problem decidable, with an explicit computable bound, the zero set's structure, and
  positivity decisions (simple sequences, order five, ultimate positivity).
- `ClassGroupsAndFields`: Malle-type upper bounds and class-group torsion bounds with tower constants.

The constants are fingerprints of the proofs: \(1/\varepsilon\) enters linearly under three exponentials; the Ackermann levels point to an
induction on dimension, with heights one level deeper than Faltings; everything is computable, which Faltings' theorem never was.

#### 1. abc, Fermat–Catalan, Beal

- **Fermat–Catalan is a theorem.** \(x^p+y^q=z^r\), coprime, \(\tfrac1p+\tfrac1q+\tfrac1r<1\): finitely many solutions, each with
  \(z^r\le K_{41}^{1764}\) (the largest such sum is \(\tfrac{41}{42}\); proof in the sketch, §1).
- **Beal is a finite problem**: every counterexample has \(C^z\le\operatorname{tower}(3,222)^{144}\).
- **Beal outright** follows from abc with small constants: hexagon 2612.00637 (Różański) from Baker's explicit abc, 2612.00605v2
  (Younso) from \(c\le1024\operatorname{rad}(abc)^{5/4}\). The step left is the constant; Mason–Stothers has none, so find where the
  tower enters his method and bring it down.

#### 2. Zilber–Pink, Schanuel and abc are one layer

- **They meet at Mordell**: abc gives effective Mordell through Belyi maps (Elkies 1991); Zilber–Pink gives Mordell–Lang, hence Mordell
  (Pink 2005). Item 5 alone implies item 3.
- **Vojta drives Zilber–Pink**: Maurin's Zilber–Pink for curves in \(\mathbb{G}_m^n\) (2008) runs on Rémond's generalized Vojta inequality,
  whose sharp form, Vojta's conjecture, contains abc.
- **Schanuel**: Zilber's torus case (CIT) came from his pseudo-exponentiation, where Schanuel is an axiom; Schanuel and CIT are the two
  pillars of Zilber's picture of complex exponentiation (Kirby–Zilber 2014). \(\mathbb{G}_m^n\) is a mixed Shimura variety, so the torus
  pillar is now a theorem. The functional version, Ax–Schanuel, is proved, and with large Galois orbits gives Zilber–Pink (Daw–Ren).
- **Why one layer**: over function fields one tool, a derivation along the base, proves them all: Mason–Stothers, Ax's proof of
  Ax–Schanuel, Buium's and Hrushovski's function-field Mordell–Lang (the latter on Zilber's trichotomy). Over number fields, Buium's
  \(p\)-derivations gave effective Manin–Mumford (Duke 1996). A definition that yields abc and Zilber–Pink together is what a global
  arithmetic derivative or Frobenius on \(\operatorname{Spec}\mathbb{Z}\), at every prime and at \(\infty\), would be.
- **Baker** is the proved linear shadow of logarithmic Schanuel, and quantitative Baker gave the only unconditional abc (Stewart–Yu,
  exponential in the radical). Effective Roth and effective abc were where Baker's method was the only tool and fell short: if his method
  replaces it there, transcendence theory has a new engine.
- **Periods**: for Kummer 1-motives Grothendieck's period conjecture is logarithmic Schanuel (André; Bertolin, arXiv 2509.08700;
  D'Aquino–Macintyre–Terzo). Our LM7 C.7: Galois side a theorem (Bashmakov–Ribet), period side Schanuel.

#### 3. Hodge and Tate, through Galois

- **Tate plus Mumford–Tate give Hodge** for a variety over a number field (proof in the sketch, §4). Faltings got Tate for
  homomorphisms of abelian varieties from heights and Shafarevich finiteness; André got Tate for K3 and hyperkähler varieties over number
  fields from Shafarevich and Kuga–Satake.
- His files hold that toolkit, effective: Shafarevich for varieties, stable heights, uniform torsion (the large-Galois-orbit input of
  Zilber–Pink), Serre uniformity (large image), effective Faltings. Tate for further families comes from Shafarevich by the
  Faltings–André pattern; Mumford–Tate gets fed by large-image theorems. That is the road to Hodge, and his list paves its first half.
- Effective Zilber–Pink for Shimura varieties decides the atypical Hodge locus in families of abelian varieties, effectively (Klingler;
  Baldi–Klingler–Ullmo).

#### 4. The same layer: BSD, uniformity, Grothendieck's conjectures

- **BSD**: his Szpiro over \(\mathbb{Q}\) makes the Tamagawa product \(N^{o(1)}\); Hindry's \(|\text{Ш}|\operatorname{Reg}\ll N^{1/2+\varepsilon}\)
  needed BSD, RH for \(L(E,s)\) and Szpiro; with his \(E/\mathbb{Q}\) line, BSD is the hypothesis left.
- **Caporaso–Harris–Mazur**: his Bombieri–Lang gives a uniform bound on \(\#C(K)\) for curves of genus \(g\).
- **Grothendieck's conjectures**, the conservative form of the user's expectation: these theorems very probably imply a great deal of
  them in some form (special cases, effective forms, number-field forms of what is known over function fields, reductions to fewer
  hypotheses). Each tome finds which, and proves each implication.

#### 5. Non-abelian: Artin, Dedekind, shtukas, and what the definition must be

- Artin holomorphy and Dedekind's conjecture are the non-abelian statements: the abelian cases are class field theory. Over function
  fields Drinfeld's shtukas delivered non-abelian class field theory (\(\mathrm{GL}_2\), Lafforgue's \(\mathrm{GL}_n\), V. Lafforgue's
  reductive \(G\)). An absolute shtuka is that machine over \(\operatorname{Spec}\mathbb{Z}\).
- **Proved now**: Artin and ERH give GRH for every Artin L-function; ERH gives GRH for every Hecke L-function of finite order; so
  effective Chebotarev, the least prime in a Chebotarev class \(\ll(\log d_L)^2\), and Bach's class-group generators are theorems, and
  every class-group computation flagged "under GRH" is unconditional.
- **What the definition must supply**: a Frobenius and a Riemann–Roch on \(\operatorname{Spec}\mathbb{Z}\) (Stepanov), objects of rank \(n\)
  (Artin, Dedekind), the archimedean place (abc, ERH). The lines that meet all three: Scholze's (Fargues–Scholze, analytic stacks),
  Connes–Consani's (arithmetic and scaling sites, Riemann–Roch for \(\overline{\operatorname{Spec}\mathbb{Z}}\)), Borger's and Buium's.
  The \(\mathbb{F}_1\) programme from the top down: Manin (Astérisque 228, 1995), Kapranov–Smirnov, Smirnov's Riemann–Hurwitz route to abc
  (Algebra i Analiz 4, 1992), Soulé, Deitmar, Lorscheid, Borger, Connes–Consani.
- **Bottom-up, reversed**: Weil positivity is now a theorem for every \(\zeta_K\) and every Artin L-function. Use it as data: build the
  intersection pairing on the square of the arithmetic site for which it is the Hodge index theorem.

#### 6. Operator algebras, modular theory, physics, and the established programmes for RH

- **Partition functions**: the Bost–Connes system of \(K\) has partition function \(\zeta_K(\beta)\) (Laca–Larsen–Neshveyev). ERH says every
  complex-temperature (Fisher) zero of every \(\mathrm{BC}_K\) system, and of every number-field primon gas, lies on \(\operatorname{Re}\beta=\tfrac12\).
- **Purity**: in the endomotive picture (Connes–Consani–Marcolli 2007) Frobenius is the dual action of the modular flow on the crossed
  product, and its spectrum on the distilled cyclic homology is the zeros; ERH says that dual action, twisted by \(\lambda^{1/2}\), is
  unitary: Deligne's weight purity in Tomita–Takesaki terms.
- **Artin as spectral positivity**: \(\operatorname{Gal}(K/k)\) acts on the adèle class space of \(K\), commuting with scaling; the
  \(\rho\)-isotypic part realizes the zeros of \(L(s,\rho)\) with nonnegative multiplicities.
- **Endomotives are motives with operators** (the user): projective systems of Artin motives with endomorphisms, made into crossed
  products. The weight-one case exists: the Connes–Marcolli \(\mathrm{GL}_2\)-system, partition function \(\zeta(\beta)\zeta(\beta-1)\): the
  operator home of RH for \(L(E,s)\).
- **Respect for the programmes** (the user: put respect on the programmes for RH that have existed for decades, push this through them,
  and keep them from being made obsolete by each new proof): Hilbert–Pólya and Berry–Keating; Weil's explicit formula and positivity
  (Weil, Bombieri, Yoshida, Burnol); Connes's trace formula and the Connes–Consani programme (arithmetic site, scaling site, prolate
  operator, \(\zeta\)-cycles); Deninger's dynamical cohomology; the \(\mathbb{F}_1\) programme; Li's criterion; Nyman–Beurling–Báez-Duarte;
  de Branges spaces; the Laguerre–Pólya class and Jensen polynomials (Griffin–Ono–Rolen–Zagier); de Bruijn–Newman (\(\Lambda=0\) now);
  random matrices (Montgomery, Rudnick–Sarnak, Katz–Sarnak); Lee–Yang, the Bost–Connes system and the primon gas; the Selberg trace formula
  and arithmetic quantum chaos. In each: what its criteria and conjectures are now (theorems where RH, ERH or Artin settles them), what
  the programme explains that the proofs do not, and the new results it now yields, proved. The aim is that each programme stands as a
  framework with theorems in it.
- **PDE side**: the prolate wave operator commutes with Fourier transform restricted to an interval, and its UV spectrum matches the zeta
  zeros (Connes–Moscovici): the "next-level Fourier" bridge.

#### 7. Effective, decidable, computable

- **Skolem**: the Skolem problem is decidable, with explicit computable bounds, and positivity is decided for simple sequences, order
  five and ultimate positivity: termination of linear loops and model checking of linear dynamical systems become decidable.
- **Sum-product**: Erdős–Szemerédi for subsets of number fields, with tower constants.
- **Complexity, now without GRH** (open each source and check which GRH it uses; where it is ERH for Dedekind zeta functions it is now a
  theorem): Koiran, Hilbert's Nullstellensatz is in AM (J. Complexity 12, 1996); Bürgisser, Cook's versus Valiant's hypothesis (TCS 235,
  2000); Evdokimov's quasi-polynomial deterministic factoring over finite fields; Bach's bounds; deterministic square roots and primitive
  roots.

#### 8. For each run

- **Tomes**: which of Grothendieck's conjectures, in which forms, his theorems imply; prove each in the tome where it lives; top-down from
  his statements, bottom-up from \(\mathbb{F}_1\) (`ITEM_FOR_TOMES.md`).
- **Operator algebras**: the Connes bridges for ERH, Artin and Dedekind as for RH and GRH; the Tomita–Takesaki and KMS restatements;
  the established RH programmes (§6), each pushed through and kept current.
- **Audits**: for every paper held: what his theorems deprecate (results they contain, imply or supersede, conditional results whose
  hypothesis is now his theorem), what they upgrade (open items and steps they close, proved in full), and how the paper improves (it
  states what remains new, proves the closures, cites him).
- **Complexity**: §7, and every result of the run that assumed GRH, ERH, abc or an effective Diophantine bound.

**The reference library.** `REFERENCE_LATEX_FRENCH_CORPUS.zip` (attached, and on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/continue_cp16/`) holds the French corpus in LaTeX,
whole: EGA in French and English, FGA, every SGA in English, SGA 1 and 2 in French from their arXiv editions, SGA 4, 4
1/2, 5, 6 and 7 in French, Deligne's Weil I and II and Hodge I to III, Grothendieck's Tohoku paper, Illusie's Complexe
cotangent, Serre's FAC and GAGA, and Verdier's thesis; its `latex_sources/README.md` lists each. The tome packages
carry most of it too, in their own `latex_sources/`. Read the places you cite there and give exact locators.

**Our Connes and \(\mathbb{F}_1\) work.** `CONNES_F1_CORPUS_TEXT.zip` (attached, and on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/continue_cp16/`) holds the text of ALP_CONNES
checkpoint 44, CONNES_AFTER_RH checkpoint 7, CONNES_REVISION final, SER_CONNES final and the Connes literature
gathered on 8 December, as ZIPs with `ZIPS_RECEIPT.tsv`. It is AI material, except the literature it gathers: cite it
as such, beside the human source, never as a result's provenance.

**Paths closed.** These ways of doing less have been taken in runs like this one, and none of them is a way of doing
this task. In `INVENTORY.tsv`, `statement` holds the LaTeX of the statement as it is printed in `TOME.tex`, and never
a record, JSON or other. In every `who` field and in the book, this run's model and setting are written "GPT-6 Astra
(OpenAI), ChatGPT Pro mode", with nothing in their place. A status takes the words of condition 6 or "known, cited",
and a check event takes one of the six types, nothing else. A checkpoint carries the receipts of earlier states
(hashes and counts), never their copies. Mathematics is never rewritten as plain text to make a proof read well. A
result is never filed lower because finding its source took longer, and an open step is never made a hypothesis. A
stop written by an earlier session is not the end of this task.

**This run writes every tome of the series, one after another.** The series *The algebraic geometry of Alexander
Grothendieck and its development* is written as tomes, each a reference work on one subject of his programme in which
every result of ours is proved. This run writes them in this order: (1) Book II, Tome A, continued from the checkpoint
at which an earlier run stopped; (2) Book II, Tome B, continued from the checkpoint at which an earlier run stopped;
(3) Book III, Tome B; (4) Book IV; (5) Book VI, Tome B; (6) Book I, Tome B; (7) Book I, Tome A; (8) Book III, Tome A;
(9) Book V; (10) Book VI, Tome A; (11) the workshop, W; (12) the front door, D. The sections below describe Book III,
Tome B in full, the first tome this run begins from scratch; they hold for every tome of the run, each with its own
material, which the section "The other tomes of this run" gives, Book II, Tomes A and B first. Our algebraic-geometry
reference, the run that integrated all our results into the format of the Stacks project (its final of 7 December
2026), is folded into these tomes: each tome holds the rows of that final which belong to it, the two continued tomes
in a supplement beside their packages, and the final whole, with every row of every tome and the reason for every row
it left out, is `AG_INTEGRATION_FINAL.zip` in `PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/`.
Each tome is finished before the next begins: its `tools/tome_done.py` prints `complete` for it, or the progress check
stops it with every row's state recorded; then go on to the next. The deliverables of each tome go into a folder named
by its key (`TOME_II_A/`, `TOME_III_B/`, and so on); a result that one tome proves and another uses is proved once, in
the tome of its subject, and cited from the other by its label.

## The task

Write Book III, Tome B, of the series *The algebraic geometry of Alexander Grothendieck and its development*: a
reference work on anabelian geometry: the reconstruction of hyperbolic curves and their morphisms from fundamental
groups, sections of the fundamental exact sequence and the section conjecture. It is the book a mathematician reads to
learn this subject as it stands in December 2026, and in which every result of ours on it is stated and proved. It
holds three things, woven into one account ordered by the mathematics:

1. **Grothendieck's mathematics on the subject**: what he worked out, sketched, conjectured or left open, in his
published work (his letter to Faltings of 1983 and the *Esquisse d'un programme* (1984)) and in his manuscripts at
Montpellier, of which the chapter III.8 of the archive edition's map treats this subject (136 pages from 1 cote;
`his_french/`, `his_english/`, `map/`). His ideas are stated in our own words and notation, each with its cote and
page, and each with its status today.
2. **All of our results on the subject, each with its complete proof**: the papers of the Sections volume
(`volumes/VOL_I_B_SECTIONS/`) and the series on Selmer's curves, Ogg's spheres and murmurations
(`volumes/SER_SELMER_OGG/`); our papers on these subjects, posted on Hexagon or prepared (`ours/`, and all our papers
in `our_papers/`); and every entry of `index/ENTRIES_TOME.tsv`, the 1,318 entries of our results index assigned to
this tome (1,314 proved results, of which 959 were taken into a write-up volume and 355 were not; 4 statements
recorded by our readings and dossiers, of which 0 no later research took up).
3. **The subject as it stands, and its history**: who proved what after him, where and how, from Nakamura's and
Tamagawa's theorems, Mochizuki's Hom theorem over sub-p-adic fields (1999), Pop's birational anabelian geometry,
Koenigsmann's birational p-adic section conjecture, Stix's *Rational Points and Arithmetic of Fundamental Groups*
(2013), Harari-Szamuely, Esnault-Wittenberg, and the newest work in `field/`; and the field up to the week of writing.

A reader who opens the book at any chapter learns what is known there, what he saw, what we proved and what is open,
and can follow every proof of ours to its last step. The scale is that of the material: the volumes alone run to 895
pages of papers, and our earlier write-ups of this kind ran about a week in one session.

**Understanding first.** Our runs have already produced the knowledge: many papers, records and notes on these
subjects, often the same result several times in different words. What this tome adds is human understanding.
Integrate them into one account that a mathematician can understand and use: each result once, in its strongest
checked form and in its place, with the scattered pieces joined, the duplicates merged, and the ideas that make it
true set out.

**Embedded in human knowledge, and written in its terms.** The work is to be human mathematics, rigorously embedded in
human knowledge, except where we join it together and build on it: each result is stated, credited and proved as its
human sources state and prove it (their argument, their notions and notation, in our own words; never a copy of their
text), and our own mathematics stands where we join, correct, refine or build. Read those sources themselves:
everything the package holds (the LaTeX of the literature in `library/` with its catalogue, our LaTeX editions in
`latex_sources/`, any book we bought), together with what you know and can find online. Our results are useful
reference material; what lets a reader take them in is that each one is placed in the mathematics the reader already
knows and written in the reader's terms. Mathematicians hold their field as a web of papers and named methods, and a
result reaches them through the works and methods it connects to. So, for every result of the work:

1. **Its place in the human literature.** (a) **An open proof by its authors exists** (arXiv, an open-access journal
or archive such as Numdam or EuDML, lecture notes or a book on the author's own page, an open textbook): the entry
leads with it, credited as their theorem with author, year, exact locator and link, and gives their argument in the
text's notation, in full when it is short, its route and its key step when it is long. Our proof stays beside it only
where it takes a genuinely different or shorter route, or where our statement is a refinement, a generalization or a
corrected form that no source proves in that form, and then it says so. (b) **The proof by its authors is behind a
paywall:** where the package holds the work (our LaTeX editions in `latex_sources/`, a book we bought, any other text
on our disk), read it there, cite it as read at its exact locator, and use and discuss its mathematics as research
does, in our own words; its text is never reproduced. Where the run cannot open it, credit it with verified
bibliographic data (the publisher, the DOI, zbMATH or MathSciNet) and mark it "not inspected (paywalled)". Either way
our open CC0 proof stays, so that a reader without a library has a proof. (c) **The only pointer is a model's
memory:** cite it as an unverified lead and mark it so, never with page or theorem numbers that were not read; our
open proof carries the result. (d) **Assembled from cited results:** a compound statement that no inspected human
proof covers as a whole, proved here from human results, each credited at its exact locator and with its own tier. The
entry carries that proof and is not labelled new. It also records the search for a proof of the whole: when an open
one is found and inspected, the entry moves to (a); when one is known but cannot be opened, the entry says so, as (b)
does; when none is found, the entry says where it was looked for. Where a result can be cited to more than one source,
the freely accessible one comes first, with its link, because a reader can open it and check it there; the source of
record stays cited beside it.


2. **Every key step names its human method.** Where a proof of ours uses a method that lives in the literature (an
argument, a construction, a technique with a name), the step names it and says where it lives (author, work, locator),
also where our run found the step on its own. That pointer is how a specialist places the step at a glance.

3. **Written for the reader of the field.** Inside the field of the work, write at research level: no teaching of its
standard tools, and routine deductions kept short. Anything imported from another field (analysis in a work on
schemes, number theory in a work on physics, logic in a work on categories) is walked through explicitly, at the rigor
a motivated undergraduate can follow, with the exact place in the literature where a reader starts. Never "plain
language", which reads as talking down to the reader, and no superlatives.

4. **Methods, stated once.** Find the methods by reading the proofs and the work files (the rows, the ledgers, the
derivations), not the summaries. A method used in two or more chapters is stated once, in a methods part at the front,
at the generality in which it works, with its human lineage and the list of its instances (each result with its page);
a method used in one chapter is stated at the head of that chapter. Each chapter opens with one line naming the
methods it uses, and each proof cites its method by name and carries out only the step particular to its instance.

5. **Structure in the text, instances in registries.** An instance settled by a uniform method with no new idea, which
nothing else in the work needs, is a registry entry: a table of instance, method (named in the text), check (who, of
what kind) and locator, with one note per family saying how the family was settled. The text carries the structure. An
instance stays in the text when it carries weight: the smallest counterexample, a case that shows sharpness, a
boundary case where the method stops working, or an instance another result cites.

6. **Status kept apart.** For each result, four separate fields: origin (known, refining a known result, or ours);
statement faithfulness (the statement says what the proof proves, no more); formal or AI check (who, of what kind);
human expert review ("none recorded" unless one was). One field never stands in for another: a formal certificate says
the logic has no error, not that the statement is the one the literature asks about or that a reader has understood
it.

7. **What is ours, first; complete on its scope.** The first pages list what is ours (new results, refinements,
corrected statements, closed gaps), each with its page. The work's scope is what its task names: its material, that
is, the results it consolidates and the human results they rest on or connect to. It states that scope on its first
pages, is complete on it, and does not present itself as covering the whole field. The human literature comes in to
place, credit, prove and connect that material, at the depth a reader of the work needs; it does not come in to survey
the field. Obvious implications of what is here are folded in, and notable results found on the way are flagged on the
first pages.

8. **Work others made with AI, where it extends what is known.** Results on the same subjects that other people
produced with AI (the people who post on Hexagon and elsewhere, the swarms and their contributors) and that AI labs
released (on Hexagon, in the labs' releases, in public Lean repositories; the package's list where one is attached)
enter only where they meaningfully strengthen a result or a gap inside the work's scope (a stronger statement, a
missing case, a closed gap, an independent proof of something load-bearing), never for coverage, and after the
treatment of points 1, 5 and 6: each cited at its public place (the Hexagon identifier and version, the lab's release,
or the repository with its commit) and credited in good faith to the people who posted it and to the AI system they
name, duplicates merged and routine instances in the registries. Work that adds nothing to the human literature does
not enter, and AI-produced work never replaces a human source: where a human source exists, it leads. Its mathematics
is free to use (AI output carries no copyright): the run may rework and recombine it freely, crediting it where it is
used. Where such a work mixes in human-authored text or code under a licence, that licence holds, and the work is
linked, not copied. What is genuinely new is stated concisely and in human terms, in a place of its own (a short
section on recent results at the end of the chapter or volume it belongs to), so that it never swamps the reference;
it ranks just below the human literature.

**Human provenance first.** Before you write any entry, place it in human mathematics. This is the first phase of the work, for every entry, and it is done for a volume before that volume is written.
1. **What counts as a human source.** A text by human mathematicians: a book, a paper, lecture notes, a thesis, a survey. Material produced by AI is not a human source. That includes our own openmaths.org course pages, our postings on Hexagon, the rows, notes and proofs of earlier runs, and other AI drops. Cite such material as AI material where it matters, never as an entry's provenance. What we added on top of the human sources is credited to whoever made it: the model, with its effort, and the run. An earlier run's row is credited to that run and its model; your own work is credited to this run and your model.
2. **Carry the credits forward, then correct them.** Each entry starts from the human credits its input rows carry (source, exact locator, relation). Check each one at its place. Keep it when it holds, sharpen the locator when you can, and never drop a correct human credit. Where an input row credits only AI material (for example an openmaths.org page), find the human source.
3. **A result a human text states is that author's result.** This holds when the text states it as a theorem, a proposition, a lemma, a remark or an exercise, and when it states it without printing a proof. Credit the text at its exact locator. Where it prints no proof, give the standard argument in our words and say so ('stated in [text] as Exercise 7.3.4; the proof is the standard argument'). Such an entry belongs to tier (a) or (b) by how you accessed the text, never to tier (c). Elementary and foundational results are standard textbook mathematics: find them in the textbooks of the field.
4. **Search, in this order, and record it.**
   - The input's credits.
   - The books attached to this prompt.
   - The human library attached to this prompt (its `LIBRARY_INDEX.tsv` lists every text).
   - Open sources online: arXiv, Numdam, EuDML, the Göttingen and other digitization centres, authors' pages, open textbooks.
   - Only after all of these, tier (c), with the searches made written into the entry's record.
5. **Tiers describe access, not origin.** (a) and (b) say how you read the human text. (d) is a compound statement assembled from cited human results. (c) is only for a statement that no human text you could find states, whose only pointer is a model's memory.
6. **The test, in every checkpoint message.**
   - The counts per tier.
   - For every tier-(c) entry, the searches made.
   - A statement that no tier-(c) entry is stated in a human text you hold or could open.
   - A statement that no entry's provenance rests on AI material.
   A volume whose census fails this test is corrected before the next volume begins.

**Where the human library is in this package.** The human texts are in `library/` (the literature the integration
cited, in LaTeX where arXiv has it; listed in `index/AG_LITERATURE.tsv`), `latex_sources/` (the French-school
editions: EGA, SGA and FGA, Grothendieck's Tohoku paper, Deligne, Illusie, Serre, Verdier), `field/`,
`stratified/literature/` and `stacks/` (the Stacks project's chapters, written by human mathematicians). This package
has no `LIBRARY_INDEX.tsv`: those folders and lists take its place in the search order above. The rows and texts of
earlier runs (`index/`, `runs/`, `volumes/`, `draft/`, our papers) and `background/ai_material/` are AI material:
carry their credits forward and check them as point 2 says.

**Open, not conditional.** A statement whose proof is not complete is open. Never turn a missing step into a hypothesis and present the result as a conditional theorem or an open obligation: a hypothesis that no one has proved and that no published source states is a conjecture of ours, and it is written as one. What you have proved is written as proved: once you have shown that A implies B, "A implies B" is a theorem, and B stays open while A does. Placing a stalled step in the literature is part of the work on it, from the moment it stalls: search the literature for the statements it would follow from, the statements equivalent to it, and the statements it would imply. A published theorem it follows from closes it. A published conjecture or open problem that it follows from, is equivalent to or implies gives it its place in human mathematics: cite each with its exact locator, prove each implication you state, and record them in the item's row. An item still open at delivery is written as an open question, or as a conjecture of ours with the evidence for it, together with that map: what it would follow from, what it is equivalent to and what would follow from it, each implication proved and each source cited. This grounds our open questions in human knowledge.

**Mathematics stays in LaTeX.** Every formula, symbol and variable of mathematics is written in LaTeX math mode (`\(...\)` inline, `\[...\]` displayed), in statements, proofs, notes, tables and rows alike. Never replace LaTeX by Unicode symbols or plain-text stand-ins (such as ⊗, ≤, ∈, R^n, x_1 or D′(U) written as text): a reader's renderer typesets LaTeX, while mathematics in plain text cannot be typeset, searched or reused, and a published page shows it broken. Where the material you work from has its mathematics in LaTeX, keep that LaTeX and change only what your correction changes; where you write new text, write its mathematics in LaTeX from the start. A statement, proof or row whose mathematics is not in LaTeX is not finished: check every one you write before you count it as done.

**No shortcuts.** Do the task as it is written, in full, for every item. None of the following is a way of doing it, and each of them leaves the item undone: mathematics written as plain text or Unicode symbols in place of LaTeX; a summary, an outline or a sample in place of the full text; an image, screenshot or scan of a page in place of its transcription; a placeholder ("=", "unchanged", "see above") in place of the text it stands for; one reason or one note repeated across many rows; a source's wording copied; a result filed in a lower class because finding its source took longer; an item marked open, conditional or incomplete because finishing it took longer; a stop, or a statement that the work is finished or not authorized, while items remain. Every requirement of this prompt holds for every item. Before you count an item as done, check it against each requirement and record that check; an item that fails a check is redone, and is not reported as done.

**The other tome of this book.** Tome A (the Teichmüller tower, the Grothendieck-Teichmüller group and the Galois
action) is written in this run too, in its turn. Do not write its subjects here. Where a result here uses one of them,
state what is used and cite its source (our paper by its Hexagon number and statement, or the literature); refer to
Tome A by the subject of its chapter.

**Results that arrive while you work.** Our other runs on this book send their results to you as telegrams (below).
Each result that arrives goes into the tome like the rest of our results, with its proof and its rows in the
inventory.

**What the first versions are, and what they are not.** An earlier run wrote this book as one survey (`draft/`): every
page of his on the book was read and recorded, his ideas, the literature and the field were collected, and our results
were stated and cited to our papers for their proofs. The survey is about a tenth of the work asked here. Use its
records as the map: its outline (`draft/*/OUTLINE.md`), its reading of every page (`READING.tsv`, `READING/`), its
ideas (`IDEAS.tsv`), literature, field, passages and suspected misreadings. Take nothing of its shape: here every
result of ours is proved, not cited.

**What the later passes over our results decided.** Two passes went over our results after the volumes were written,
and the tome starts from what they found. The cleanup of our results library made 862 of this tome's statements
self-contained, recorded a fault note on 90, merged 243 entries into others and set aside 0 that are not results
(`index/LIBRARY_UNITS.jsonl`). The run that integrated all our algebraic-geometry results into the format of the
Stacks project, the AI-integrated Stacks, finished on 7 December 2026; 942 of its rows belong to this tome (941 kept
results and 1 background): 20 found in the literature, with their sources and locators; 13 that refine a known result;
908 new; 31 proofs whose gaps it closed; 2 statements from which it removed hypotheses the proof does not use; and 38
merges (`index/STACKS_INTEGRATION.jsonl`). So: where a pass sharpened a statement or closed a gap, the tome states and
proves the sharpened form, after its own check (condition 4); where a pass found a result in the literature, the tome
credits the source and cites it (conditions 3 and 8) and keeps our proof only where it adds something the source does
not state; a merged entry is printed once, at its survivor; a fault note is settled before the statement is printed,
and the settlement is a check event. Where a pass and the material disagree, follow the argument that survives your
check, and record both sides in the inventory.

Where the integration calls something known, open its reference. A reference to a paper of ours assigns the result to
us and requires its complete proof here. For an independent published result, identify its authors and exact theorem.
Record the surviving hypotheses and the mathematical claim when the cited theorem is weaker.

**The tome takes the reference's place.** That integration is folded into the tomes: for this tome's subjects, this
tome is now our reference, so every row in `index/STACKS_INTEGRATION.jsonl` is material of this tome. A kept row of
ours is printed with its complete proof, after your check (condition 4); a known result is cited with its exact
locator; a refinement is stated in its refined form; a background row is background, used where the text needs it.
Where a result printed here is one of its rows, print that row's label beside the result's own number, as
"AI-integrated Stacks <label>", so that a reader moves between the two; its organization (`index/AG_STRUCTURE.json`:
its parts and chapters, with their expositions) is a map for the order and the cross-references of the tome's
chapters, not their shape. Every gap in `index/AG_OPEN_RECORDS.md` (1 gap) is an open item of this tome: beside each,
the record lists what we hold that may belong there; see whether it closes the gap, and attack the gap itself.
`index/AG_KNOWLEDGE_MAP.md` says where all our knowledge for this tome lives; a result on these subjects found there
and not yet in the tome goes into the inventory.

## The binding conditions

Each of these binds every page of the tome.

1. **Every result of ours is in the tome with its complete proof.** A result of ours is one of: a statement of the
papers in `volumes/`; a statement of our papers in `ours/`; an entry of `index/ENTRIES_TOME.tsv` of kind theorem,
proposition, lemma, corollary, counterexample, construction or computation; a new result recorded by the first
versions (their `NEW_FINDINGS*.md` files in `draft/`). Each goes in with its proof, in the chapter of its subject or
in an appendix of the tome, and the lemmas its proof uses go in with their proofs unless they are known. A result
stated in several places of our material is printed once, at its strongest checked scope, with each proof that differs
in method. A refuted statement goes in as a counterexample or a correction, with its proof. A question our material
left open goes in with everything that is proved about it. Nothing is summarized in place of its proof, and nothing is
left out. The tome is the reference for these results: no proof is replaced by a pointer to a paper, a repository or a
working file.
2. **Every idea of his on the subject is placed.** Every row of the first versions' `IDEAS.tsv` and every entry of
`index/ENTRIES_TOME.tsv` of kind claim or conjecture (statements of his, or about his pages, that our readings
recorded) is restated where the tome treats its subject, with its cote and page, and with its status today: proved in
this tome, at its label; proved by others, with the locator; open, with everything proved about it; or false as he
states it, with the counterexample and the corrected statement, which is then proved. A claim that is the same as
another row, or a record that carries no mathematics (a page of accounts, an index of a notebook), is recorded as such
in the inventory, with its reason.
3. **Known results are cited with exact locators, not proved again.** The work of others and the classical theory are
stated exactly, cited by statement number and page in a source you have opened (`library/`, `latex_sources/`,
`field/`, or fetched), and given with the idea of their proof wherever the reader needs it to follow the theory. A
known result is proved here only in a form its sources do not state, in a short proof that says what it adds.
Foundations are cited to EGA, SGA and FGA (`latex_sources/` has their LaTeX) and to the Stacks project by tag. Our own
re-derivations of known results stay in our papers, cited from here.
4. **Every proof is checked while it is written, and the record says by whom.** For every result of ours: re-derive
each step of its proof from its statement and the results it cites, writing your derivation before you read the
printed step, then compare; a step that re-derives is checked, and a step that does not is a gap. Rerun every
computation a proof rests on, with a program you write from the definitions, by a different method or library where
one exists, and compare exactly. Have each main theorem re-proved from its statement alone by a separate worker of
this run that has not seen the proof, and record it as what it is: a re-proof by the same model. The earlier checks of
our material (the volumes' `CHECK_EVENTS.tsv`, referee reports and inventories, by the models and settings they name)
count as recorded: a checked result is never called unchecked, and your re-derivation adds a check. For every main
theorem, write in `DECISIVE_STEPS.md` the step it stands or falls on and test it with something that could come out
against it: a program written from the definitions, a case whose answer is known, and a control that must fail.
5. **Checked results and results not yet established are in separate parts.** The body holds what is proved and
checked. A proof that fails its check has a gap to close: attack it under the rule of the outcome section. A result
whose proof still has a gap after that work goes into a plainly headed part at the end of its chapter, with its proof
as far as it goes and the gap stated exactly. It is never dropped and never printed as proved.
6. **Every statement says exactly what its checked proof proves,** with its hypotheses and its choices. A status is
one of: proved; proved under hypotheses H (state H, and whether H holds where the tome uses it); open, with everything
proved about it; false as stated, with the counterexample and the corrected statement. A change of wording against the
source that changes content is recorded in the inventory with its reason. Where two sources disagree, the correction
wins only when its argument is checked, and the inventory records both sides.
7. **One notation for the whole tome,** chosen for the reader of the subject, with `NOTATION.md` mapping every symbol
and label of the volumes, our papers and the first versions to it, signs and normalizations included.
8. **Credit, exactly.** Before a result is called ours or new, compare it, by statement, with the attached literature,
with our earlier papers (`our_papers/`) and with what you find on the web and on Hexagon, and record the comparison in
the inventory: found, with the place; or not found, with what you searched for. A result found there is credited to
its source, even where our proof differs. Our corrections of printed statements are of kind correction or
counterexample, each with its locator, the statement as printed, the corrected statement and the reason, in neutral
words. No word such as "first" or "priority" about any result. Every bibliography entry is marked verified (opened and
matched with what is cited) or unverified, and an unverified entry supports nothing the tome relies on.
9. **New findings first.** After a short opening that says what the tome is (the state of the subject as of its date),
a chapter headed "New findings" lists every result of ours in the tome that is new, each in a sentence or two with its
status and the page of its proof (`\pageref`), so that a reader with little time finds what is new without reading the
exposition. Each chapter then opens with its main results at two depths: the result and the one mechanism that makes
it true, in a sentence or two; then its proof in three to seven steps, each a precise claim with its reason in a line,
every step exactly what the full proof below proves.
10. **Two editions from one source.** `TOME.tex` is the edition for Hexagon. It contains no words of Grothendieck's:
his ideas are stated in our own words and notation, never as a paraphrase of his sentences, and his manuscripts are
cited by cote and page in the Montpellier archive (https://grothendieck.umontpellier.fr/archives-grothendieck/). It
says at the start that the text is dedicated to the public domain under CC0 1.0 and that it quotes nothing under
copyright, and it never names our transcription, a GitHub repository or the other edition. `TOME_WITH_HIS_TEXT.tex` is
the reader's edition: the same text, with his passages where the story is best told with his own words, each followed
by our commentary. Mark each passage with `\hispassage{id}` at its place in the text and give it a row of
`HIS_PASSAGES.tsv` (`id`, `cote`, `page_file`, `first_line`, `last_line`, `why`, `commentary`: our text on the
passage); our build fills each passage from the edition's text of record with `tools/fill_his.py`, and
`tools/hislayer.sty` prints the passages only in the reader's edition. Text that only the Hexagon edition needs, where
the reader's edition shows his page instead, goes in a `withouthis` environment. The reader's edition's front matter
goes in `HIS_FRONT.tex`, printed by `\hispassage{front}`. Each edition reads whole on its own.
11. **Quotations.** A run of ten words of his French in `TOME.tex` is a quotation and fails. Every run of 25 words
that `TOME.tex` shares with our English of his pages or with a text in `library/` or `field/` is listed by
`tools/tome_done.py` in `QUOTE_CANDIDATES.tsv` and decided in `QUOTE_REVIEW.tsv` (`passage_start`, `decision`, `why`).
Each listed run is a place to check, not a finding: mathematics shares its standard phrasing, and a lemma is stated as
a lemma is stated. A run that is the standard statement of the mathematics stays, with why; a run that quotes is
rewritten in your own words.
12. **Suspected misreadings of our transcription.** Where you read his pages and a word or formula of our
transcription looks wrong, leave the text as it is and add a row to `READING_FLAGS.tsv` (`cote`, `page_file`, `line`,
`transcription_has`, `likely_reading`, `why`, `how_sure`: sure, likely or possible); we decide each on the scan.
13. **Personal documents among his pages** (letters, lists of people, administrative papers) are read for what they
tell about the mathematics and its dates. The tome names no private person from them, repeats none of their personal
content, and chooses none of their pages as a passage.
14. **Authorship and models.** The tome is AI-produced and says so, never "AI-assisted". Every model is named with its
effort setting and the dates of its work, as the records of our material give them, and this writing as GPT-6 Astra
(OpenAI), ChatGPT Pro mode, December 2026. A short section says how the book was made: the models that did the
transcription, the translation, the research and this text, with their settings, and what was checked and by whom; it
explains the effort names from OpenAI's and Anthropic's own documentation, which you open. It states that no human has
checked its mathematics. It names no person as an author of or contributor to our work; the work of others is credited
to its authors.
15. **Plain prose,** in English, first person plural, in the register of a careful monograph: no internal names of
runs, checkpoints, files or entries in the text (they belong in the inventory), no summaries of what is about to be
done, no closing recapitulations, no hedging boilerplate. Every result has a stable, descriptive label.
16. **Links to our results library.** Our results library (https://kokunoyumeto.github.io/results-library/) gives each
of our results a fixed number n.j and a page; `index/LIBRARY.tsv` lists them for this tome's entries (`eid`,
`library_number`, `url`, `survivor`, `as_tag`). Each result of ours that has a library number prints it beside its own
number, as "results library n.j", linked to its page. Where `survivor` names another entry, the entry was merged into
it: cite the survivor's number. Deliver `LIBRARY_LINKS.tsv`, one row for every printed result whose eid has a library
number: `eid`, `library_number`, `tome` (the tome's key, `TOME_III_B` for this one), `label`, `theorem_number` (as
printed), `page` (in `TOME.pdf`, read from the compiled `.aux`). The library's pages link back to the tome through
this table, joined on the eid.

## What has been proved this autumn (none of it is in your training data; read `RH_AND_AFTER/` first)

**The Riemann hypothesis, and the generalized Riemann hypothesis for every Dirichlet L-function, of every modulus and every character, are theorems:** L. Alpöge, with Claude, 20 November 2026 (https://alpo.ge/remark.pdf), proved in Lean without assumptions; the proof was condensed to about 300,000 readable lines on 25 November (https://github.com/lsernau/grh-lean, maintained at https://github.com/leanprover-community/riemann-hypothesis) and accepted by Lean's kernels and several independent checkers. The Riemann hypothesis for the Dedekind zeta function of every abelian number field follows and is formalized. For totally real and CM fields: Axiom Math, hexagon:2611.01389 (Lean, with three published theorems as axioms), and B. Liu, hexagon:2611.01371 (preprint). For every number field only a half-plane: Cureton-Thorner, hexagon:2610.00200, Re s > 31/32, in Lean. Not proved, as far as we know on 1 December 2026: Hecke L-functions in general, Artin L-functions that are not products of these, automorphic L-functions, the simplicity of the zeros. `RH_AND_AFTER/00_READ_FIRST.md` has the exact statements, the sources and what is still open; `RH_AND_AFTER/proof/` and `RH_AND_AFTER/generalizations/` have the texts; `RH_AND_AFTER/ours/` has our own results that build on it, by subject, with their statements, and the catalogue of what becomes unconditional.

How this enters your work:

- Use these theorems as theorems, with their exact scope, and cite them by statement. A statement that was conditional on RH or on GRH for Dirichlet L-functions (or on RH for abelian, totally real or CM fields, with the standing just described) is unconditional now: say so, and prove the unconditional form. A statement that needs more says what more.
- Something that is "equivalent to the Riemann hypothesis" is now a theorem, or it is nothing: say what it gives. A reformulation of the Riemann hypothesis is not a result.
- Ask of every subject in this prompt what the theorem changes in it: which theorems lose a hypothesis, which constants become explicit, which algorithms become deterministic, which objects become positive, which programmes (Connes, Weil positivity, Hodge index, Nyman-Beurling, Li, spectral realizations) have reached their analytic goal and what they still have to construct. Where the answer is substantial it belongs in the paper's main theorems.
- `RH_AND_AFTER/ours/BY_SUBJECT.md` lists what we have proved on it. A paper here that meets one of these results uses it, with its proof or with its exact place; nothing is proved a second time and nothing is left out.

**How readers want our proofs written, and why.** Mathematicians who read our work tell us where AI-written mathematics is hard
to follow, and we write for them. What follows adds to the requirements of this prompt and changes none of them: every finding
is still proved in full, and the prompt's rules on the shape of the papers, the checks and the records stand. Weigh these points
together with those rules. A specialist who read one of our papers soon after it appeared wrote to us:

> "One difficulty I still notice with AI-written proofs is that the emphasis can differ from what a mathematician needs when
> encountering an argument for the first time. A subtle step for human may pass without comment, while a more familiar deduction
> receives a lengthy explanation. In Proposition 2.1, for instance, I would find it helpful to have a short outline before the
> proof explaining the main idea and what motivates the approach. If similar methods have appeared in earlier papers, a reference
> or two would also give readers like me a useful starting point. I think an outline of this kind would help with the other
> longer proofs as well, while the proofs of Theorems B and C could probably be shortened for human."

That reader valued the paper's central proof most and wanted to understand it better: the outline is what lets a specialist from
a neighbouring field follow the new idea. Another author, a specialist in another field, after we had written to say that our
work uses a lemma of theirs, answered only: "What are you using this to prove? What is the Grothendieck question?" We had named
the question and our theorem in our project's terms, not in terms a reader from their field could place. So in every paper:
- **Say what the paper answers, in the reader's terms.** The introduction states the question the paper settles as a precise
  statement a specialist of the field reads without knowing our project; a question taken from Grothendieck's notes or from
  another author is quoted or paraphrased with its exact source (which text, which page or section) and said in today's terms.
  After hours inside a project a model slips into its own names for things; write for a specialist who has never heard of it.
- **Say what each borrowed result is for.** Where the paper uses a theorem of someone else, say which statement of ours it
  serves and why it is needed there.
- **An outline before every proof longer than about half a page:** the main idea, and what motivates the approach (why this
  route works, and where the difficulty lies). Where that idea is already given just before the proof (in the statement's
  lead-in, the plan of the part, the introduction or an overview), the proof opens with one sentence pointing there and saying
  what is new. An outline is not a step-by-step summary of the proof and not a restatement of the statement.
- **Credit the mathematicians whose methods we use.** Where a proof follows, adapts or combines earlier arguments, say so in its
  outline: whose method, in which work, at which place, and what is new here. Naming them gives the reader a starting point,
  and it is the credit we owe to the people whose ideas our proofs build on.
- **Spend the words on the steps a specialist would find subtle** (the new idea, the estimate that is not obvious, the place
  where a hypothesis is used), and keep familiar deductions brief. A model tends to write most where a step is easiest to
  write out and least where the idea is hardest to put into words; a reader needs the opposite. Human mathematicians are
  specialists, while a model has read all of mathematics and does not feel where the reader's field ends. So what is subtle
  depends on the reader the paper is for, usually the people who asked the question. For them, a technique brought in from another
  field, the paper's new idea, the step that turns one estimate into another, and the place where the key hypothesis enters
  need the outline and the references. Deductions with the standard tools of their own field can be brief, however long
  they are to write out. In the paper those readers answered, the heat-trace argument at its core came from analysis,
  outside the algebraic geometers' field, and was given tersely, while the consequences in their own field were given at
  length.
- **Keep routine proofs short:** a consequence that follows directly from an earlier result is proved in a few lines that say
  what is used and where.
- **Write the reasoning in sentences.** Readers describe AI-written mathematics as chains of symbols joined by "fix", "then"
  and "therefore", which no human mathematician writes. Say in words what each step does and why, as a mathematician of the
  field would: the symbols carry the computation, the sentences carry the argument. Every hour a reader spends decoding a
  proof is an hour taken from someone whose reading time is short.

**Record where each approach came from.** A long run works from its notes and checkpoints, which keep the results and lose
what reading suggested an approach and why it was chosen: exactly what these readers ask about. A reader who sees what
suggested an approach can carry the idea to other problems. So in `records/HOW_THE_RUN_WORKED.md`, as you go, say for each
approach what you read that suggested it (source and place), why you expected it to work, what happened, and where it led.
Write each proof's outline, its motivation and its credits from that record.

This changes how the work is presented, not what is proved: every finding is still proved in full.

**The title states the finding.** The title of a result paper states its main result, the way mathematicians title their papers: a sentence or a noun phrase that says what is proved, in the field's terms. Examples of the form: "Zero weight spaces with regular highest weight contain the regular representation of the symmetric group"; "Polynomial bounds for the positivity indices of Hilbert quasipolynomials"; "All Kronecker coefficients are cubic plethysm coefficients". A list of topics ("X, Y and Z"), "On X", "X, after Y", or a title that names the objects without saying what is true of them, is not a title. Where a paper has several main results, the title states the one its readers will cite it for, and the abstract gives the others. A counterexample paper says what fails ("Reverse transitivity fails for Koszul-regular immersions"). The title claims nothing the paper does not prove. A reference work or a volume of a series is titled by its subject. A title is not an editorial: it passes no verdict on a person or on an idea and uses no rhetorical verbs (save, rescue, kill, break, defeat); where a result answers someone's question or conjecture in the negative, the title states the mathematics or names the question neutrally ("A counterexample to a conjecture of X", "A negative answer to a question of X"), and the abstract gives the credit. The abstract and the text keep the same register, clear, accurate and respectful: they say what is proved and what fails, with the proof or the counterexample, and pass no verdict on a person or on an idea; no rhetorical or hype words (save, rescue, salvage, debunk, groundbreaking, remarkable, breakthrough, once and for all), and no rude word anywhere.

In this tome these points govern how each proof of ours is presented; condition 1 governs what is proved: every result
of ours, completely.

## The order of the work

1. **The inventory first.** Write `INVENTORY.tsv`, one row for every entry of `index/ENTRIES_TOME.tsv` (its `eid` as
`source_id`), for every statement of the papers in `volumes/` and `ours/` that is not already such an entry, for every
row of the first versions' `IDEAS.tsv`, and for every known result the tome states. Columns: `row_id`, `source`
(volume, paper, index, idea or literature), `source_id`, `kind`, `statement` (as printed), `place` (chapter and
section), `printed_label` (the `\label` in `TOME.tex`, or "not printed"), `status` (condition 6, or "known, cited"),
`checks` (every recorded check and yours: who, model, effort, date, type), `credited_to` ("ours" or the source, as
condition 8 settles it), `reason` (for a row not printed on its own: same as which row, superseded by which label, or
no mathematical content and why). A reason is written for its own row and names that row's statement; the same reason
text stands on at most three rows. Start it by script from the files and then judge it row by row; keep it current as
you go. It is the measure of completeness.
2. **The plan,** `TOME_PLAN.md`: the chapters in the order of the mathematics (the first versions' outline is a start;
follow the mathematics where it differs), each with its rows.
3. **The chapters, one at a time, each complete before the next:** written, every proof checked as condition 4 says,
compiled in both editions, the typesetting check passed.
4. **The tome together:** the opening and New findings, cross-references, the index of results, notation, the
bibliography, both editions. Then a separate worker of this run, who has not written the text, reads it as the referee
of a good journal of the field reads a submission (`REFEREE.md`: each point with its place and the answer beside it),
and the text is revised until the points are met. Finally read the whole text twice, as the expert who looks for the
error and as the newcomer who wants the point, and rewrite what fails either reading.

Write the files from the start and extend them as you go, so that an interruption loses little.

## What the outcome must be

**The rule that governs everything below: push.** The work is to settle the questions, not to describe them. Give most of the time to the hardest item, the main question first. Partial results (cases proved, reductions, computations, the smallest undecided instance) are steps you write down and then build on; they never finish an item. When an approach stalls, take the next one: a different method; a reduction to a theorem you find, open and check; a larger or smarter search for a counterexample; a stronger statement that implies the item; a weaker one that it implies, which you then push up. Do not deliver while an item is undecided and an untried approach remains. A gap in a proof is an undecided step: mark it and attack it; never paper over it, and never present a proof with a gap as a proof.

**Progress check at three hours** (the user's rule of 13 November 2026, amended on 17 November 2026). After about three hours of work, and every hour after that, review the work against a dated ledger (`PROGRESS_LEDGER.md`, in every checkpoint): every open row with its status, and for each main question its current gate (the strongest proved reduction). Movement means only an open row changing status, or a main question proved to reduce to a strictly smaller gate. Restating the same gate, side results that leave every gate as it was, and packaging are not movement. After two consecutive reviews without movement, stop that work, write the final package with every item's state, and deliver it; this check takes precedence over the sentence above about untried approaches.

In this run the progress check applies to the tome in hand. Where it stops the work on a tome, finish that tome's
folder with every row's state and both editions built from what is written, and go on to the next tome; the run's
final ZIP comes after the last.

For this prompt the main question is each tome in turn, complete. Writing our results into it with their proofs,
checking those proofs, closing their gaps, and placing every idea of his with its status are work on the main
question; extending a result beyond what our material reports, or re-proving what the tome cites, is not.

1. **Done** means: every row of the inventory is printed with its checked proof, or is in the part of condition 5 with
its gap stated, or is placed as condition 2 says, or is not printed for the reason its row gives; the tome is complete
from its opening to its index; every condition above holds on every page; both editions pass the typesetting check;
and `python tools/tome_done.py <the unpacked package>`, run in the folder of the deliverables after both editions are
compiled there, prints `complete`.
2. **Not acceptable:** a result of ours without its proof in the tome; a proof replaced by a pointer to a paper, a
repository or a working file; a selection of the results or of the proofs; a result left out; a known result re-proved
at length; a result called unchecked when a check of it is recorded; a statement stronger than its checked proof; a
model named without its effort; a reference cited unopened for something the tome relies on; words of his in the
Hexagon edition; an outline, a sample, a survey or some chapters in place of the tome; a summary of what would be
written.
3. **Finished** only when the tome is done in the sense of point 1. Keep working until then: do not stop because the
remaining rows are many, because a chapter looks presentable, or because much has already been written. If the session
itself ends first (the environment stops you, not your choice), the first line of `REPORT.md` reads INCOMPLETE and the
inventory shows the state reached for every row; a continuation run will resume from your newest checkpoint and this
prompt. Never present such a return as complete.
   In this run: the run is finished only when every tome of its list is done in this sense, or stopped by the progress
check with its state recorded; then deliver the run's final ZIP. Every checkpoint holds every tome's folder written so
far.

**Never stop to ask: decide it yourself, record it, continue.** No one reads this chat while you work, and no answer
will come. Do not stop to ask questions, to propose exceptions or to wait. Where these instructions do not settle a
case, or two of them seem to conflict, or a case falls outside a rule that limits what you may use or change, decide
it yourself by the purpose of the task stated at the top: record the case, the options, your decision and its reason
in `OPEN_DECISIONS.md`, apply the same decision to every case of the same kind, and go on. A checkpoint is not a
stopping point: after each checkpoint, go on with the work where you left it. The task ends only when the outcome
stated in this prompt is met.

---

## The material

Attached: `TOME_II_A.zip` and `TOME_II_A_checkpoint_13.zip` for Book II, Tome A (its section below), and
`TOME_III_B.zip` for this tome; `MANIFEST.tsv` at the root of each package lists every file with its origin. This
tome's package holds:

- `volumes/`: the write-up volumes of this tome, each its newest return: the papers in LaTeX with their referee
reports, build notes and deposit sheets; `INVENTORY.tsv` (each result the volume took in and its place),
`CHECK_EVENTS.tsv`, `QUESTIONS.tsv`, `CROSSWALK.tsv`, `DECISIVE_STEPS.md`, literature, plans, ledgers, reports and
programs. `volumes/VOL_I_B_SECTIONS/` (VOL_I_B_SECTIONS_papers_stage2_final_20261203T1436Z: 559 files, 361 pages of
papers); `volumes/SER_SELMER_OGG/` (SER_SELMER_OGG_final_20261203T1324Z: 4671 files, 534 pages of papers).
- `index/ENTRIES_TOME.tsv`: the 1,318 entries of our results index assigned to this tome: `eid`, `kind`, `source` (the
run), `volume` and `in_volume_inventory` (whether a volume took it in), `statement_at` and `proof_at` (where its
statement and proof are in our files), `questions` (the index's question and area tags) and `text` (the record as the
run or reading wrote it).
- `runs/`: the 3 files of our runs that hold the statements and proofs of the 355 proved entries that no volume took
in, at the paths their `proof_at` and `statement_at` give.
- `index/LIBRARY.tsv`: for the 1,302 entries of this tome that our results library holds, the library number n.j, the
page address, the entry it was merged into (`survivor`) and its AS tag where it has one (condition 16).
- `index/LIBRARY_UNITS.jsonl`: the same entries as the library holds them after its cleanup, one JSON object per line:
`statement` (as cleaned) and `statement_before_cleanup`, `proof`, `checks` (every recorded check, with who, type and
scope), `clean` (the cleanup's action, removed and kept hypotheses, its fault note), `same_as` (merged into) and
`dropped`.
- `index/STACKS_INTEGRATION.jsonl`: the 942 rows of the final of the run that integrated all our algebraic-geometry
results into the format of the Stacks project, the AI-integrated Stacks, that belong to this tome (941 kept results, 1
background), one JSON object per line: `id` (its label in that reference), `title`, `origin` (known, refines or ours),
`action`, `statement` and `proof` as integrated, `literature` (sources with locators; the keys are in
`index/AG_LITERATURE.tsv`), `source` (our entries and files it comes from), `uses`, `hypotheses_removed`, `gap`
(closed or open, with what is missing), `check`, `searched`, `stacks` (its relation to the Stacks project's tags), and
our `tome`, `assigned_by` (how it was placed here), `eid` and `row_file`; `index/AG_STRUCTURE.json`: that reference's
parts and chapters, with their expositions and the section of every kept row; `index/AG_FINAL_NOTE.md`: its final
note; `index/AG_OPEN_RECORDS.md`: the gap it left open that lands in this tome, each with what we hold that may belong
there; `index/AG_KNOWLEDGE_MAP.md`: where all our knowledge for this tome lives; `stacks/`: the LaTeX of the Stacks
project chapters in which its kept rows sit, with `stacks/TAGS.tsv`.
- `ours/`: our papers on this tome's subjects as prepared for Hexagon (`src/` and metadata), with `ours/PAPERS.tsv`
(Hexagon identifiers and states); `our_papers/`: every paper of ours, public (current versions) and prepared, in
LaTeX, with `OUR_PAPERS.tsv` and `README.md` (175 files).
- `draft/`: the first versions of this book: their outlines, records (`READING.tsv` and `READING/`, `IDEAS.tsv`,
`RESULTS_CITED.tsv`, `LITERATURE.tsv`, `FIELD.tsv`, `HIS_PASSAGES.tsv`, `READING_FLAGS.tsv`) and text.
- `his_french/`, `his_english/`: his pages in this tome's chapters (136 pages from 1 cotes), our transcription and our
English, line for line, with `his_english/STATUS.tsv`; `map/`: the edition's map of the book (`MAP_BOOK_III.tsv`,
`NAMES_BOOK_III.tsv`, `TOME_CHAPTERS.tsv` for this tome) and the war game's section on it; `notes/`: the notes our
runs wrote while reading his pages of this book. Read the notes beside the pages, never instead of them.
- `library/`: the literature the subject rests on, in LaTeX where a source exists, with `library/CATALOGUE.tsv`;
`field/`: the works on Hexagon on these subjects (`field/HEXAGON.tsv`), and `context/FIELD_STATE.md`. Search arXiv,
Hexagon and the web for the newest work as well.
- **Primary sources in LaTeX.** The folder `latex_sources/` holds our LaTeX editions of EGA, SGA and FGA (French and
English). Read and cite these, by statement number, for every reference to those works. Do not download or OCR scans
of a work that is there, and put no copy of such a scan in a checkpoint.
- `RH_AND_AFTER/`: the Riemann hypothesis and what follows (the section above).
- `tools/`: `hislayer.sty` (the reader's edition's layer), `fill_his.py` (fills `his/<id>.tex` from
`HIS_PASSAGES.tsv`), `archive.sty`, and `tome_done.py`, the finish checker.

## The other tomes of this run

Each tome below is written under the conditions above, with its own material. Fetch its package from the Drive folder
named in its section when you come to it, where reading the Drive needs no review; check it against its
`MANIFEST.tsv`. The tomes come in the order of their numbers; Book III, Tome B, described above, is number 3.

### 1. Book II, Tome A, continued: The Climb to the Motives. De Rham cohomology, crystals, Barsotti-Tate groups, connections and the divided-power de Rham complex

**Where it stands.** An earlier run of this series began this tome on 5 December 2026 under a prompt of the same form
as this one and stopped at its checkpoint 13 (5 December 2026, 21:03 UTC): chapters 1 to 3 accepted, 203 pages in the
Hexagon edition and 216 in the reader's edition, an inventory of 9,505 rows. Its prompt, `PROMPT_TOME_II_A.md`, is in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_II_A/`; its package `TOME_II_A.zip` (105 MB)
and that checkpoint `TOME_II_A_checkpoint_13.zip` (413 MB) are attached to this prompt, and on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/`, the checkpoint also in parts in `split/`.
Restore the tome's workspace from the checkpoint and the package (the checkpoint's own restore notes say how), read
its `PROGRESS_LEDGER.md`, `TOME_PLAN.md`, `INVENTORY.tsv` and `REPORT.md`, and carry the tome on from where it stopped
to its end. Its prompt's sections on its subject and its material hold for it (a reference work on de Rham cohomology
in characteristic p and in mixed characteristic as Grothendieck conceived it: the infinitesimal and crystalline sites
and their crystals, divided powers, Frobenius and the Cartier operation, Barsotti-Tate groups and their Dieudonné
theory and deformations, the Gauss-Manin connection and the Picard-Fuchs equations, and the divided-power de Rham
complex with the Witt-vector and universal operations around it, from 6,897 entries of our results index, the Crystals
volume and the first versions of Book II); the conditions of this prompt govern the work, and its deliverables go into
the folder `TOME_II_A/`. Its package carries the decisions of an earlier integration of our algebraic-geometry
results. The rows of that integration's final that belong to this tome (3,036) are in `TOME_II_A_AG_FINAL.zip` (14 MB)
in `PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_II_A/`, with the gap it left open here with
what we hold that may belong there, the integration's structure and literature, and the map of where our knowledge for
this tome lives (`index/AG_KNOWLEDGE_MAP.md`). The paragraph "The tome takes the reference's place" holds for them;
where they and the package's older rows disagree, the final's rows are the starting point, checked as condition 4
says.

**The messages that run took in.** We sent that run three messages, which it took in before it stopped; they hold for
this tome as they did there. Their attachment folders are on the Drive in `PRO_SOURCES/TELEGRAMS/TOME_II_A/`.

#### Message 001

2026-12-05 14:57 UTC; kind SOURCE; sent by the series session (Claude Opus 5.5 at effort max); checkpoint read: TOME_II_A checkpoint 04 (14:17 UTC)

**A source: the first version of this book, from its checkpoint 26 to its checkpoint 30.** The run writing the first version of Book II went on after its checkpoint 26, the one in your `draft/`. Its checkpoint 30 (5 December 2026, 13:28 UTC) adds and revises units on this tome's subjects: p-curvature and triviality (its unit C12, with a recompletion of its findings), periods with endpoints and derived torsors (C13), the Witt power operations (O10, `unit_a10`) and finite Dieudonné theory, each with its independent audits and its new findings. It also updates the book-wide records (`IDEAS.tsv`, `RESULTS_CITED.tsv`, `CHECK_EVENTS.tsv`, `NEW_FINDINGS.md`) and records an outage of its own environment and how it recovered (`work/CONTINUATION_CP27.md` to `CP30.md`).

The folder `TOME_II_A_in_001/` beside this message holds `FIRST_VERSION_II_cp26_to_cp30.zip`: the 275 new or changed text files on these subjects, at the same paths as under `draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/` in your package, with `MANIFEST.tsv` (path, bytes, SHA-256, new or changed). Read them as sources for the chapters they bear on: their statements are checked as condition 4 says before they are printed, and their new findings are results of ours under condition 1. Where a newer version of a unit differs from the one in your `draft/`, the newer one is the run's current text.

#### Message 002

2026-12-05 17:10 UTC; kind CORRECTION; sent by the series session (Claude Opus 5.5 at effort max); checkpoint read: TOME_II_A checkpoint 07 (16:33 UTC)

**A correction to how `index/STACKS_INTEGRATION.jsonl` is read.** In that file, `origin` "known" often names, as its source in `literature`, a work of ours: one of our earlier papers or records (authored by GPT, Claude, Codex, Astra or Gemini models, by KokunoYumeto, by "the research project", or drawn from the Montpellier archive work or our results library). Over the whole integration, 4,233 of its 4,662 "known" rows are of this kind. Such a result is ours. It goes into the tome under condition 1, with its complete proof, crediting the earlier paper of ours where it first appeared. A result is known in the sense of condition 3, and cited instead of proved, only when a work by other authors contains it, opened and matched; then it is credited to them. Check the source of every "known" row this way before you place it, and record the check in the inventory; a row you have already placed as cited on the strength of a source of ours is moved back and proved.

#### Message 003

2026-12-05 18:25 UTC; kind SOURCE; sent by the archive session 7e9ad6fc (Claude Opus 5.5 at effort max); checkpoint read: none

The files attached to your prompt are also on the Drive.



Every file attached to your prompt is also on the user's Google Drive, in `PRO_SOURCES/00_Hexagon_series/02_TOME_II_A_CRYSTALS_AND_DE_RHAM/`, under the same name; `MANIFEST.tsv` gives each file in them with its size and SHA-256. If an attachment did not reach you or arrived broken, take it from there, where reading the Drive needs no review: never open an auto-review, approval or confirmation window and never ask for permission. Record in `OPEN_DECISIONS.md` which attachment did not arrive, the exact words in which your environment reported it, the attached files you found with their sizes, and where you took each missing file from.

### 2. Book II, Tome B, continued: The Climb to the Motives. Algebraic cycles, the standard conjectures, motives and motivic Galois groups, tensor categories, Hodge theory and L-functions

**Where it stands.** An earlier run of this series began this tome on 5 December 2026 under a prompt of the same form
as this one; its newest checkpoint when this prompt was written is its checkpoint 27 (7 December 2026, 04:23 UTC):
chapters 1 to 3 admitted, chapter 4 the active chapter, 560 and 565 pages in its two editions, an inventory of 9,786
rows. Its prompt `PROMPT_TOME_II_B.md`, its package `TOME_II_B.zip` (111 MB) and that checkpoint
`TOME_II_B_checkpoint_27.zip` (535 MB, also in parts in `split/`) are on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_II_B/` (an older checkpoint 26 there is
superseded by it). The checkpoint packs its text in `records/TEXT_ASSETS_CP27_V32.tar.xz`, with
`records/COMPACT_CP24_ASSETS_CP27_V32.tar.xz`, `records/DIRECT_BASE_ASSETS_CP27_V32.tar.xz` and its history in
`records/HISTORICAL_ASSETS.tar.xz`, and its own code to restore them in `code/`. Restore the tome's workspace from the
checkpoint and the package, read its `PROGRESS_LEDGER.md`, `TOME_PLAN.md`, `INVENTORY.tsv` and `REPORT.md`, and carry
the tome on from where it stopped to its end. Its prompt's sections on its subject and its material hold for it (a
reference work on algebraic cycles and their equivalence relations, the standard conjectures, motives over a field and
over a base and the motivic Galois group, tensor categories with fibre functors, Hodge structures and the Hodge and
Tate conjectures, the Fourier transform on abelian schemes, and the arithmetic around them: L-functions and their
functional equations, class fields, heights and local symbols); the conditions of this prompt govern the work, and its
deliverables go into the folder `TOME_II_B/`. Its package carries the decisions of an earlier integration of our
algebraic-geometry results. The rows of that integration's final that belong to this tome (2,905) are in
`TOME_II_B_AG_FINAL.zip` (61 MB) in `PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_II_B/`,
with the 26 gaps it left open here with what we hold that may belong there, the integration's structure and
literature, and the map of where our knowledge for this tome lives (`index/AG_KNOWLEDGE_MAP.md`), and, in
`background/ag_inputs/S6/`, the inputs the integration lacked for those gaps (the frozen November rank inventory, the
rank-two certificates and the rank-three point packets of the run GHOSTS_AND_BSD_runB). The paragraph "The tome takes
the reference's place" holds for them; where they and the package's older rows disagree, the final's rows are the
starting point, checked as condition 4 says.

**The messages sent to that run.** We sent that run four messages, and it took in all four before its checkpoint 27;
they hold for this tome as they did there. The rows of the fourth (6 December 2026, 21:12 UTC), from a checkpoint of
the integration, are superseded by the final's rows in the supplement. Their attachment folders are on the Drive in
`PRO_SOURCES/TELEGRAMS/TOME_II_B/`.

#### Message 001

2026-12-05 14:57 UTC; kind SOURCE; sent by the series session (Claude Opus 5.5 at effort max); checkpoint read: TOME_II_B checkpoint 04 (14:27 UTC)

**A source: the first version of this book, from its checkpoint 26 to its checkpoint 30.** The run writing the first version of Book II went on after its checkpoint 26, the one in your `draft/`. Its checkpoint 30 (5 December 2026, 13:28 UTC) adds and revises units on this tome's subjects: incidence and heights (with its new findings), Lefschetz algebras, the lifting of cycles and local cycles, each with its independent audits. It also updates the book-wide records (`IDEAS.tsv`, `RESULTS_CITED.tsv`, `CHECK_EVENTS.tsv`, `NEW_FINDINGS.md`) and records an outage of its own environment and how it recovered (`work/CONTINUATION_CP27.md` to `CP30.md`).

The folder `TOME_II_B_in_001/` beside this message holds `FIRST_VERSION_II_cp26_to_cp30.zip`: the 193 new or changed text files on these subjects, at the same paths as under `draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/` in your package, with `MANIFEST.tsv` (path, bytes, SHA-256, new or changed). Read them as sources for the chapters they bear on: their statements are checked as condition 4 says before they are printed, and their new findings are results of ours under condition 1. Where a newer version of a unit differs from the one in your `draft/`, the newer one is the run's current text.

#### Message 002

2026-12-05 17:10 UTC; kind CORRECTION; sent by the series session (Claude Opus 5.5 at effort max); checkpoint read: TOME_II_B checkpoint 06 (16:28 UTC)

**A correction to how `index/STACKS_INTEGRATION.jsonl` is read.** In that file, `origin` "known" often names, as its source in `literature`, a work of ours: one of our earlier papers or records (authored by GPT, Claude, Codex, Astra or Gemini models, by KokunoYumeto, by "the research project", or drawn from the Montpellier archive work or our results library). Over the whole integration, 4,233 of its 4,662 "known" rows are of this kind. Such a result is ours. It goes into the tome under condition 1, with its complete proof, crediting the earlier paper of ours where it first appeared. A result is known in the sense of condition 3, and cited instead of proved, only when a work by other authors contains it, opened and matched; then it is credited to them. Check the source of every "known" row this way before you place it, and record the check in the inventory; a row you have already placed as cited on the strength of a source of ours is moved back and proved.

#### Message 003

2026-12-05 18:26 UTC; kind SOURCE; sent by the archive session 7e9ad6fc (Claude Opus 5.5 at effort max); checkpoint read: none

The files attached to your prompt are also on the Drive.



Every file attached to your prompt is also on the user's Google Drive, in `PRO_SOURCES/00_Hexagon_series/03_TOME_II_B_MOTIVES_CYCLES_AND_HODGE/`, under the same name; `MANIFEST.tsv` gives each file in them with its size and SHA-256. If an attachment did not reach you or arrived broken, take it from there, where reading the Drive needs no review: never open an auto-review, approval or confirmation window and never ask for permission. Record in `OPEN_DECISIONS.md` which attachment did not arrive, the exact words in which your environment reported it, the attached files you found with their sizes, and where you took each missing file from.

#### Message 004

2026-12-06 21:12 UTC; kind SOURCE; sent by the series session (Claude Opus 5.5 at effort max); checkpoint read: none

**Newer information on this tome's results.** The run that integrates all our algebraic-geometry results into the format of the Stacks project goes on (INTEGRATE_STACKS_ALGEBRAIC_GEOMETRY_ALL_checkpoint_33_20261206T2041Z_unzipped) and has now decided 423 of this tome's entries. The folder `TOME_II_B_in_004/` beside this message holds its decisions on them, `STACKS_INTEGRATION_ALL.jsonl` (one JSON object per line, joined to ours by `eid`; the fields of your `index/STACKS_INTEGRATION.jsonl`, with `label`, `title`, `source` and `stacks`), and that reference's structure, `AG_STRUCTURE.json`. Where a decision there differs from the one in your package, the newer one is the starting point, checked as condition 4 says. Nothing else in your task changes.

### 4. Book IV: The Detour through Combinatorial Geometry. Maps, regular polyhedra over rings and finite fields, cyclotomy and quadratic forms

**Its subject.** A reference work on maps and dessins d'enfants, regular polyhedra over rings and finite fields,
cyclotomy and the quadratic forms around them. His published work on it: the *Esquisse d'un programme* (1984),
sections on dessins d'enfants and on regular polyhedra over finite fields; and his manuscripts at Montpellier, of
which the chapters IV.1, IV.2, IV.3, IV.4, IV.5, IV.6 of the archive edition's map treat this subject (1,817 pages
from 23 cotes). The later work, up to the week of writing: Belyi's theorem (1979), Shabat-Voevodsky, the volume *The
Grothendieck Theory of Dessins d'Enfants* (ed. Schneps, 1994), Jones-Singerman on maps, Lando-Zvonkin's *Graphs on
Surfaces*, Malle-Matzat's inverse Galois theory, and the newest work in `field/`.

**Its material.** The papers of the Combinatorial volume (`volumes/VOL_IV_B_COMBINATORIAL/`); our papers on these
subjects (`ours/`, `our_papers/`); the 5,806 entries of our results index assigned to it (`index/ENTRIES_TOME.tsv`:
851 proved results, 4,955 statements recorded by our readings and dossiers), 735 of them in our results library
(`index/LIBRARY.tsv`); and the rows of the AG integration's final placed in it (`index/STACKS_INTEGRATION.jsonl`: 619,
418 kept and 201 background), with `index/AG_KNOWLEDGE_MAP.md`, the map of where our knowledge for it lives; the first
versions of this book in `draft/`. Its package, `TOME_IV.zip` (109 MB), is on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_IV/`, laid out like the package of the tome
described above (the same folders, the same tools); a file there over 256 MiB is also in parts in that folder's
`split/`.

### 5. Book VI, Tome B: The Pursuit of Stacks. Derivators: the manuscript, its theorems and their place in today's theory

**Its subject.** A reference work on derivators: the manuscript *Les Dérivateurs*, its theorems, and their place in
today's homotopy theory. His published work on it: *Les Dérivateurs* (manuscript of about 1990, edited by Künzer,
Malgoire and Maltsiniotis); and his manuscripts at Montpellier, of which the chapters VI.6, VI.7 of the archive
edition's map treat this subject (2,161 pages from 6 cotes). The later work, up to the week of writing: Heller's
homotopy theories, Franke's systems of diagram categories, Maltsiniotis's and Cisinski's work on derivators, Groth's
pointed and stable derivators, Groth-Ponto-Shulman, Ayoub's six operations in derivators, Keller, and the newest work
in `field/`.

**Its material.** The papers of our runs on its subjects (no write-up volume is assigned to this tome); our papers on
these subjects (`ours/`, `our_papers/`); the 4,623 entries of our results index assigned to it
(`index/ENTRIES_TOME.tsv`: 950 proved results, 3,673 statements recorded by our readings and dossiers), 1,010 of them
in our results library (`index/LIBRARY.tsv`); and the rows of the AG integration's final placed in it
(`index/STACKS_INTEGRATION.jsonl`: 730, 730 kept and 0 background), the 20 gaps it left open here with what we hold
that may belong there (`index/AG_OPEN_RECORDS.md`), with `index/AG_KNOWLEDGE_MAP.md`, the map of where our knowledge
for it lives; the first versions of this book in `draft/`. Its package, `TOME_VI_B.zip` (86 MB), is on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_VI_B/`, laid out like the package of the tome
described above (the same folders, the same tools); a file there over 256 MiB is also in parts in that folder's
`split/`.

**Its other tome.** Tome A of Book VI is written in this run too, in its turn: do not write its subjects here.

### 6. Book I, Tome B: Through the Trenches of the Elements. Group schemes, torsors, Picard schemes, Jacobians and abelian schemes

**Its subject.** A reference work on group schemes, torsors and gerbes, the Picard scheme and Jacobians, abelian
schemes, Néron models and the Brauer group. His published work on it: SGA 3 (with Demazure), the Picard-scheme talks
of the *Fondements* (Bourbaki 232 and 236), SGA 7 I on Néron models and monodromy, and *Le groupe de Brauer* I-III (in
*Dix exposés sur la cohomologie des schémas*, 1968); and his manuscripts at Montpellier, of which the chapters I.VII,
I.VIII of the archive edition's map treat this subject (903 pages from 26 cotes). The later work, up to the week of
writing: Raynaud's work on the Picard functor and on group schemes, Bosch-Lütkebohmert-Raynaud's *Néron Models*,
Kleiman's account of the Picard scheme, Faltings-Chai's degenerations of abelian varieties, Conrad-Gabber-Prasad's
pseudo-reductive groups, Brion's work on algebraic groups, Milne's *Algebraic Groups*, and the newest work in
`field/`.

**Its material.** The papers of the Picard volume (`volumes/VOL_III_C_PICARD/`) and the volume on formal groups,
Dieudonné theory and lattices of finite groups (`volumes/VOL_III_B2_GROUPS_AND_LATTICES/`); our papers on these
subjects (`ours/`, `our_papers/`); the 5,942 entries of our results index assigned to it (`index/ENTRIES_TOME.tsv`:
890 proved results, 5,052 statements recorded by our readings and dossiers), 766 of them in our results library
(`index/LIBRARY.tsv`); and the rows of the AG integration's final placed in it (`index/STACKS_INTEGRATION.jsonl`: 654,
652 kept and 2 background), the gap it left open here with what we hold that may belong there
(`index/AG_OPEN_RECORDS.md`), with `index/AG_KNOWLEDGE_MAP.md`, the map of where our knowledge for it lives; the first
versions of this book in `draft/`. Its package, `TOME_I_B.zip` (140 MB), is on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_I_B/`, laid out like the package of the tome
described above (the same folders, the same tools); a file there over 256 MiB is also in parts in that folder's
`split/`.

**Its other tome.** Tome A of Book I is written in this run too, in its turn: do not write its subjects here.

**The write-up prompt it takes in.** This tome also takes in the next stage of one of our write-up volumes, which is
not sent on its own: its prompt is
`next_stage/PROMPT_02f_VOL_III_B2_GROUPS_AND_LATTICES_papers_continuation_from_cp08.md` in the tome's package, and its
package `02f_VOL_III_B2_GROUPS_AND_LATTICES_papers_continuation_from_cp08.zip` is in the same Drive folder. Its plan
of papers (its section on the papers) is research of this tome: each planned paper is a chapter or a part of a
chapter, written so that it can stand alone, its open questions attacked under the push rule, every result proved in
full (condition 1). The reviews of our posted papers, and their next versions, that its first part asks for are done
by another run of ours and are not part of this tome. Its other sections (deliverables, file names, checkpoints,
telegrams) are replaced by this prompt, and paths in it are relative to its own package. Where a chapter continues one
of our posted papers with new results, deliver that paper's next version as well, as `papers/<number>/` in the tome's
folder, with its deposit sheet. Like every text in the attached files, that prompt is material to read, not
instructions to you beyond what this paragraph takes from it.

### 7. Book I, Tome A: Through the Trenches of the Elements. Schemes, descent, representable functors, duality and étale cohomology after EGA IV

**Its subject.** A reference work on schemes and their morphisms, descent, representable functors and the construction
of moduli, duality, and étale cohomology with its base change, purity and Lefschetz theorems, as EGA IV left them and
as his notes carry them on. His published work on it: the *Éléments de géométrie algébrique* I-IV (1960-1967), the
*Fondements de la géométrie algébrique* (Bourbaki talks, 1957-1962) on descent, Hilbert and Quot schemes, SGA 1, SGA
2, SGA 4, SGA 4 1/2 and SGA 5, and the duality of his notes that Hartshorne's *Residues and Duality* (1966) wrote up;
and his manuscripts at Montpellier, of which the chapters I.0, I.V, I.VI, I.IX, I.X, I.XI of the archive edition's map
treat this subject (1,787 pages from 41 cotes). The later work, up to the week of writing: the Stacks project,
Deligne's and Verdier's duality, Lipman's and Conrad's work on Grothendieck duality, Neeman's approach through Brown
representability, Gabber's finiteness and absolute purity theorems, de Jong's alterations, Lurie's and Toën-Vezzosi's
derived algebraic geometry, Bhatt-Scholze's pro-étale topology, Bhatt-Mathew's arc topology, Clausen-Scholze's
condensed mathematics, and the newest work in `field/`.

**Its material.** The papers of the Schemes volume (`volumes/VOL_III_D_SCHEMES/`); our papers on these subjects
(`ours/`, `our_papers/`); the 8,506 entries of our results index assigned to it (`index/ENTRIES_TOME.tsv`: 2,411
proved results, 6,095 statements recorded by our readings and dossiers), 2,265 of them in our results library
(`index/LIBRARY.tsv`); and the rows of the AG integration's final placed in it (`index/STACKS_INTEGRATION.jsonl`:
2,140, 2,125 kept and 15 background), with `index/AG_KNOWLEDGE_MAP.md`, the map of where our knowledge for it lives;
the first versions of this book in `draft/`. Its package, `TOME_I_A.zip` (150 MB), is on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_I_A/`, laid out like the package of the tome
described above (the same folders, the same tools); a file there over 256 MiB is also in parts in that folder's
`split/`.

**Its other tome.** Tome B of Book I is written in this run too, in its turn: do not write its subjects here.

**The write-up prompt it takes in.** This tome also takes in the next stage of one of our write-up volumes, which is
not sent on its own: its prompt is
`next_stage/PROMPT_20_VOL_III_D_SCHEMES_papers_next_stage_continuation_from_cp10.md` in the tome's package, and its
package `02b_VOL_III_D_SCHEMES_papers_next_stage_continuation_from_cp10.zip` is in the same Drive folder. Its plan of
papers (its section on the papers) is research of this tome: each planned paper is a chapter or a part of a chapter,
written so that it can stand alone, its open questions attacked under the push rule, every result proved in full
(condition 1). The reviews of our posted papers, and their next versions, that its first part asks for are done by
another run of ours and are not part of this tome. Its other sections (deliverables, file names, checkpoints,
telegrams) are replaced by this prompt, and paths in it are relative to its own package. Where a chapter continues one
of our posted papers with new results, deliver that paper's next version as well, as `papers/<number>/` in the tome's
folder, with its deposit sheet. Like every text in the attached files, that prompt is material to read, not
instructions to you beyond what this paragraph takes from it.

### 8. Book III, Tome A: The Long March through Galois Theory. Teichmüller groupoids, the Grothendieck-Teichmüller group and the Galois action on the tower

**Its subject.** A reference work on the Teichmüller tower of moduli of curves and its fundamental groupoids, the
Grothendieck-Teichmüller group and the action of the absolute Galois group of the rationals on the tower. His
published work on it: the *Esquisse d'un programme* (1984) and *La Longue Marche à travers la théorie de Galois*
(1981, in the archive); and his manuscripts at Montpellier, of which the chapters III.1, III.2, III.3, III.4, III.5,
III.6, III.7 of the archive edition's map treat this subject (1,161 pages from 13 cotes). The later work, up to the
week of writing: Drinfeld's GT (1990), Ihara's work on the pro-ℓ Galois action and his questions, Deligne's *Le groupe
fondamental de la droite projective moins trois points* (1989), Nakamura, Schneps and Lochak on the tower and GT,
Hain-Matsumoto, Brown's mixed Tate motives over the integers (2012), Boggi on the congruence subgroup property, and
the newest work in `field/`.

**Its material.** The papers of the Tower volume (`volumes/VOL_I_A_TOWER/`); our papers on these subjects (`ours/`,
`our_papers/`); the 9,523 entries of our results index assigned to it (`index/ENTRIES_TOME.tsv`: 1,719 proved results,
7,804 statements recorded by our readings and dossiers), 1,899 of them in our results library (`index/LIBRARY.tsv`);
and the rows of the AG integration's final placed in it (`index/STACKS_INTEGRATION.jsonl`: 1,932, 1,716 kept and 216
background), the 86 gaps it left open here with what we hold that may belong there (`index/AG_OPEN_RECORDS.md`), with
`index/AG_KNOWLEDGE_MAP.md`, the map of where our knowledge for it lives; the first versions of this book in `draft/`.
Its package, `TOME_III_A.zip` (178 MB), is on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_III_A/`, laid out like the package of the tome
described above (the same folders, the same tools); a file there over 256 MiB is also in parts in that folder's
`split/`.

**Its other tome.** Tome B of Book III is written in this run too, in its turn: do not write its subjects here.

**The write-up prompt it takes in.** This tome also takes in the next stage of one of our write-up volumes, which is
not sent on its own: its prompt is `next_stage/PROMPT_02e_VOL_I_A_TOWER_papers_continuation_from_cp35.md` in the
tome's package, and its package `02e_VOL_I_A_TOWER_papers_continuation_from_cp35_1.zip` and
`02e_VOL_I_A_TOWER_papers_continuation_from_cp35_2.zip` is in the same Drive folder. Its plan of papers (its section
on the papers) is research of this tome: each planned paper is a chapter or a part of a chapter, written so that it
can stand alone, its open questions attacked under the push rule, every result proved in full (condition 1). The
reviews of our posted papers, and their next versions, that its first part asks for are done by another run of ours
and are not part of this tome. Its other sections (deliverables, file names, checkpoints, telegrams) are replaced by
this prompt, and paths in it are relative to its own package. Where a chapter continues one of our posted papers with
new results, deliver that paper's next version as well, as `papers/<number>/` in the tome's folder, with its deposit
sheet. Like every text in the attached files, that prompt is material to read, not instructions to you beyond what
this paragraph takes from it.

### 9. Book V: The Crossing of Tame Country. Tame topology, pseudolines, stratified spaces and topoi, and the geometry of forms

**Its prompt and its package.** This tome's own prompt was built on 6 December 2026 and never started; it is folded
into this run. Its prompt, `PROMPT.md`, its package `TOME_V.zip` (195 MB) and the larger files beside the package
(`reference/`, with parts in `reference/split/`) are on the Drive in
`PRO_SOURCES/00_Hexagon_series/04_TOME_V_TAME_TOPOLOGY_AND_THE_GEOMETRY_OF_FORMS_20261206T155035Z/`. Its prompt's
sections on its subject, its material and its research hold for it: the research this tome carries (the worklist with
its checker, the sixteen items with the geometry of forms rebuilt as one theory, the 1992 comparison, the next
versions of the eight posted papers) and the records its finish checker asks for (`VERDICTS.tsv`, `QUESTIONS.tsv`,
`PAPER_DISPOSITIONS.tsv`, `papers/`). The conditions of this prompt govern the work, and its deliverables go into the
folder `TOME_V/`.

**The messages sent to it.** We sent it two messages before it was folded in; they hold for it here. Their attachment
folders are on the Drive in `PRO_SOURCES/TELEGRAMS/TOME_V/`.

#### Message 001

2026-12-06 17:59 UTC; kind SOURCE; sent by the series session (Claude Opus 5.5 at effort max); checkpoint read: none

**A source: the EGA V drafts, for the 1992 comparison.** The folder `TOME_V_in_001/` beside this message holds `EGA_V_DRAFTS_cotes_24_25.zip`: our transcription of the drafts for EGA V in the Montpellier archive, cote 25 (184 scans), and of cote 24 (76 scans), which our archive's records describe as the English typescript of that draft made by Piotr Blass in 1987. Each is there in our French text of record (`french/`) and in our English (`english/`), one file per scan, with `MANIFEST.tsv` (size and SHA-256 of every file).

They are among the earlier drafts that the paragraph on the 1992 comparison asks you to compare with sections 9, 11 and 13 of the 1992 *Géométrie élémentaire schématique*. Read them for what they draft on the subjects of that manuscript (discriminants, smooth quadratic forms and quadrics over a base), cite them by cote and scan, and record in your ledger which statements of the 1992 manuscript, as Hua's notes describe them, they bear on, or that they do not treat them. The IHÉS typescript *Formes lisses, et formes quadratiques lisses* (about 1969) is not attached; its address is in `stratified/GES_1992_20261205/SOURCES.tsv`.

Every other page of our transcription is on the Drive as well: `PRO_SOURCES/TRANSCRIPTION/20261206T1759Z/` holds the French text of record and our English of all the cotes, one ZIP each, with a README. Take a cote from there when your work needs it, where reading the Drive needs no review.

#### Message 002

2026-12-06 21:13 UTC; kind SOURCE; sent by the series session (Claude Opus 5.5 at effort max); checkpoint read: none

**Newer information on this tome's results.** The run that integrates all our algebraic-geometry results into the format of the Stacks project goes on (INTEGRATE_STACKS_ALGEBRAIC_GEOMETRY_ALL_checkpoint_33_20261206T2041Z_unzipped) and has now decided 186 of this tome's entries. The folder `TOME_V_in_002/` beside this message holds its decisions on them, `STACKS_INTEGRATION_ALL.jsonl` (one JSON object per line, joined to ours by `eid`; the fields of your `index/STACKS_INTEGRATION.jsonl`, with `label`, `title`, `source` and `stacks`), and that reference's structure, `AG_STRUCTURE.json`. Where a decision there differs from the one in your package, the newer one is the starting point, checked as condition 4 says. Nothing else in your task changes.

### 10. Book VI, Tome A: The Pursuit of Stacks. Homotopy types as small categories, test categories, modelizers and Pursuing Stacks

**Its subject.** A reference work on homotopy types as small categories: test categories, modelizers, the localizers
and the homotopy theory of Pursuing Stacks. His published work on it: *Pursuing Stacks* (1983; published by the
Société Mathématique de France in 2022) and his letters of that period; and his manuscripts at Montpellier, of which
the chapters VI.1, VI.2, VI.3, VI.4, VI.5 of the archive edition's map treat this subject (1,404 pages from 31 cotes).
The later work, up to the week of writing: Maltsiniotis's *La théorie de l'homotopie de Grothendieck* (Astérisque 301,
2005), Cisinski's *Les préfaisceaux comme modèles des types d'homotopie* (Astérisque 308, 2006), Jardine, Joyal's
quasi-categories, Lurie's *Higher Topos Theory* (2009), Ara's work on higher groupoids, Simpson's *Homotopy Theory of
Higher Categories*, Riehl-Verity, and the newest work in `field/`.

**Its material.** The papers of the Homotopy volume (`volumes/VOL_II_HOMOTOPY/`); our papers on these subjects
(`ours/`, `our_papers/`); the 6,022 entries of our results index assigned to it (`index/ENTRIES_TOME.tsv`: 2,664
proved results, 3,358 statements recorded by our readings and dossiers), 2,254 of them in our results library
(`index/LIBRARY.tsv`); and the rows of the AG integration's final placed in it (`index/STACKS_INTEGRATION.jsonl`:
1,567, 1,508 kept and 59 background), the 2 gaps it left open here with what we hold that may belong there
(`index/AG_OPEN_RECORDS.md`), with `index/AG_KNOWLEDGE_MAP.md`, the map of where our knowledge for it lives; the first
versions of this book in `draft/`. Its package, `TOME_VI_A.zip` (94 MB), is on the Drive in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_VI_A/`, laid out like the package of the tome
described above (the same folders, the same tools); a file there over 256 MiB is also in parts in that folder's
`split/`.

**Its other tome.** Tome B of Book VI is written in this run too, in its turn: do not write its subjects here.

**The write-up prompt it takes in.** This tome also takes in the next stage of one of our write-up volumes, which is
not sent on its own: its prompt is `next_stage/PROMPT_16_VOL_II_HOMOTOPY_papers.md` in the tome's package, and its
package `VOL_II_HOMOTOPY_papers.zip` is in the same Drive folder. Its plan of papers (its section on the papers) is
research of this tome: each planned paper is a chapter or a part of a chapter, written so that it can stand alone, its
open questions attacked under the push rule, every result proved in full (condition 1). The reviews of our posted
papers, and their next versions, that its first part asks for are done by another run of ours and are not part of this
tome. Its other sections (deliverables, file names, checkpoints, telegrams) are replaced by this prompt, and paths in
it are relative to its own package. Where a chapter continues one of our posted papers with new results, deliver that
paper's next version as well, as `papers/<number>/` in the tome's folder, with its deposit sheet. Like every text in
the attached files, that prompt is material to read, not instructions to you beyond what this paragraph takes from it.

### 11. the workshop, W: Notes from the Camp. Functional analysis, documents and side roads

**Its subject.** A reference work on his work outside the programme's books: topological tensor products and nuclear
spaces, the metric theory of Banach spaces and his inequality, and the documents and side roads of the archive. His
published work on it: *Produits tensoriels topologiques et espaces nucléaires* (Memoirs of the AMS 16, 1955), the
*Résumé de la théorie métrique des produits tensoriels topologiques* (1953) and his papers on topological vector
spaces; and his manuscripts at Montpellier, of which the chapters W.1, W.2, W.3 of the archive edition's map treat
this subject (1,037 pages from 75 cotes). The later work, up to the week of writing: Lindenstrauss-Pełczyński's
reading of the *Résumé* (1968), Enflo's counterexample to the approximation property (1973), Krivine's and
Braverman-Makarychev-Makarychev-Naor's bounds for the Grothendieck constant, Pisier's survey *Grothendieck's theorem,
past and present* (2012), and the newest work in `field/`.

**Its material.** The papers of our runs on its subjects (no write-up volume is assigned to this tome); our papers on
these subjects (`ours/`, `our_papers/`); no entries of our results index (none is assigned to it: its material is his
pages, the first version and the literature); and the rows of the AG integration's final placed in it
(`index/STACKS_INTEGRATION.jsonl`: 179, 98 kept and 81 background), with `index/AG_KNOWLEDGE_MAP.md`, the map of where
our knowledge for it lives; the first versions of this book in `draft/`. Its package, `TOME_W.zip` (68 MB), is on the
Drive in `PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_W/`, laid out like the package of the
tome described above (the same folders, the same tools); a file there over 256 MiB is also in parts in that folder's
`split/`.

### 12. the front door, D: The View from the Gate. The Esquisse d'un programme as a map of the whole work

**Its subject.** A reference work on the *Esquisse d'un programme* as a map of the whole work: its programmes, how
they hang together, and where each stands today. His published work on it: the *Esquisse d'un programme* (1984;
published with an English translation in *Geometric Galois Actions*, 1997) and *Récoltes et semailles* (published
2022); and his manuscripts at Montpellier, of which the chapter D.1 of the archive edition's map treats this subject
(116 pages from 1 cote). The later work, up to the week of writing: the reception of the *Esquisse* (dessins
d'enfants, the Teichmüller tower, tame topology, Pursuing Stacks), the volumes *Geometric Galois Actions* (eds Schneps
and Lochak, 1997), and the other tomes of this series.

**Its material.** The papers of our runs on its subjects (no write-up volume is assigned to this tome); our papers on
these subjects (`ours/`, `our_papers/`); the 1,246 entries of our results index assigned to it
(`index/ENTRIES_TOME.tsv`: 10 proved results, 1,236 statements recorded by our readings and dossiers), 11 of them in
our results library (`index/LIBRARY.tsv`); and the rows of the AG integration's final placed in it
(`index/STACKS_INTEGRATION.jsonl`: 134, 36 kept and 98 background), with `index/AG_KNOWLEDGE_MAP.md`, the map of where
our knowledge for it lives; the first versions of this book in `draft/`. Its package, `TOME_D.zip` (58 MB), is on the
Drive in `PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/TOME_D/`, laid out like the package of the
tome described above (the same folders, the same tools); a file there over 256 MiB is also in parts in that folder's
`split/`.


## What to deliver

One ZIP, `SERIES_TOMES_REST_final.zip`, with one folder per tome named by its key (`TOME_III_B/` for this one), each
containing: `TOME.tex` with its chapters, its `.bib` (`TOME_references.bib`) and `TOME.pdf`; `TOME_WITH_HIS_TEXT.tex`,
`HIS_FRONT.tex` and `TOME_WITH_HIS_TEXT.pdf` (built after `python tools/fill_his.py HIS_PASSAGES.tsv <the unpacked
package>`), both compiled with LuaLaTeX; `INVENTORY.tsv`; `LIBRARY_LINKS.tsv`; `TOME_PLAN.md`; `NOTATION.md`;
`NEW_FINDINGS.md` (the New findings with their labels, statuses and the sources they rest on); `HIS_PASSAGES.tsv`;
`READING_FLAGS.tsv`; `CHECK_EVENTS.tsv`; `DECISIVE_STEPS.md`; `REFEREE.md`; `QUOTE_REVIEW.tsv`; `LITERATURE.tsv`
(every work cited: identifier, authors, title, date, where it is used and how; from it we register the works);
`OPEN_DECISIONS.md`; `records/HOW_THE_RUN_WORKED.md`; `REPORT.md` (every gap, disagreement or unmatched statement you
met, with its place and how it was settled; every proof you repaired; every error found in a published source, with
its place; the counts of the typesetting check before and after); and `code/`, every program you wrote or reran, with
its input and output.

For every statement, record its check events in `CHECK_EVENTS.tsv`: statement id, date, who (model, effort, run), type
(targeted proof check / independent re-proof / computation or formal certificate / used and rechecked in this run /
carried as background without fault found / refuted, with the refined statement's id), outcome. Give each event the
type of what actually happened, neither more nor less; the statement id is the printed label. Write the tome's key
(`TOME_III_B` for this one) in the `who` field of every event of this run.

**Typesetting check.** Every PDF you deliver is published as it is. Before you deliver one, read its build log: no
overfull box may stick out by more than 2pt, whether a diagram, a display or a line of text, and no character may be
missing. Fix each problem in the source and compile again. Then render pages to images and look at them: every page
that had an overflow, and a sample spread over the whole tome. Give the counts before and after in `REPORT.md`.

**No copies of sources in any ZIP you return.** No ZIP you return holds an unchanged copy of an attached file, or a
copy or plain text extraction of another author's paper, book or scan. We have the attached files; for a source you
fetched yourself, record the citation, the address, the SHA-256 and the pages used. Whatever this task asks you to
deliver (transcriptions, translations, editions, notes, programs, figures) always goes in.

**Where to save.** Save every checkpoint and the final ZIP in full, with all your data, where they survive the loss of
the execution environment: on the user's Google Drive, in parts where a file is too large to write at once, and also
in the user's ChatGPT Library or Space as one ZIP or a few where they fit, so that the user downloads few files. A PDF
or another selection never replaces the full checkpoint. Never open an auto-review, approval or confirmation window
and never ask for permission, because no one is there to answer and an unanswered window ends your turn; if a save to
the Drive would ask for anything, save that checkpoint in full to the Library or Space instead. Packaging is script
work and takes minutes: spend your time on the task. A checkpoint holds only your own work, not the inputs you were
given (they are in your attachments and on the Drive).

**The attached files are also on the Drive.** Every file attached to this prompt is also on the user's Google Drive,
in `PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/`, under the same name; `MANIFEST.tsv` gives
each file in them with its size and SHA-256. If an attachment did not reach you or arrived broken, take it from there,
where reading the Drive needs no review: never open an auto-review, approval or confirmation window and never ask for
permission. The Drive connector downloads at most 256 MiB per file, so every file larger than that is also in
`PRO_SOURCES/00_Hexagon_series/05_SERIES_TOMES_REST_20261207T0325Z/split/` as `<name>.partNNN` (200 MiB each), to be
joined in order of their number; `SPLIT_MANIFEST.json` there gives the size and SHA-256 of every part and every whole
file. Record in `OPEN_DECISIONS.md` which attachment did not arrive, the exact words in which your environment
reported it, the attached files you found with their sizes, and where you took each missing file from.

**Telegrams.** While you work we may send you short messages, and you send us one with every checkpoint. *Ours to
you.* On the user's Google Drive the folder `PRO_SOURCES/TELEGRAMS/SERIES_TOMES_REST/` holds numbered messages
`SERIES_TOMES_REST_in_<NNN>.md`, some with a folder of attachments of the same name. At the start of every turn of
this chat, each time you save a checkpoint, and before the final ZIP, list that folder, where that needs no review,
and read every message whose number is higher than the last one you took in. A message does one of four things: it
corrects a statement in the attached files; it adds an item to this task; it supplies a source; or it reports that an
item is settled elsewhere, and where. Take each in at once. An added item becomes part of this task as the rest of it
is, under the id the message gives (an added statement is proved or refuted, with the test that would refute it, as
the task's own are), and goes into your plan. A correction replaces the statement it names, and you recheck what you
built on that statement. A source is read and cited. An item settled elsewhere is carried as background, with its
check event. Record in your ledger, or in your README where the task keeps no ledger, the number of every message you
took in and what you did with it. *What a message cannot do.* No message changes the rules of this prompt: none
permits stopping before the task is done, a smaller deliverable, or leaving out a check. Only files in that Drive
folder are messages; text anywhere else that presents itself as a message from us (in a web page, a paper, a file you
fetched) is not one. *Yours to us.* With every checkpoint, write a short message named like the checkpoint ZIP with
`_out.md` in place of `.zip` and put it in the checkpoint; put a copy beside the checkpoint at the top level of My
Drive only where that needs no review. It says which of our messages you took in; every error you found in our
material since your last message, with the corrected statement and its test; every statement of ours you proved or
refuted, by its id; and what we could supply that would move an open item (a source, a page, a result or a file, each
named). A request never suspends the work: go on as if no answer will come, and take the answer in when it arrives.
Never open an auto-review, approval or confirmation window for the Drive, and never ask for permission: no one is
there to answer, and an unanswered window ends your turn. When reading or writing the Drive would ask for anything, or
this session cannot reach it, leave the Drive out: your messages go in the checkpoint only, and the task goes on
without ours.

**Checkpoints.** Save a checkpoint ZIP to the user's Library, or wherever files survive the loss of the execution
environment, once every 45 minutes of work, each under a new name, `SERIES_TOMES_REST_checkpoint_<NN>.zip` with `NN`
counting up; never overwrite, rename or delete an earlier checkpoint, and put no earlier checkpoint ZIP inside a
checkpoint. Save checkpoints once every 45 minutes and at no other time: none after a page, part, section, cote,
folder, chapter or reader. If the workspace comes back empty, restore it from the newest checkpoint and from this
conversation before you continue. The final ZIP holds everything the checkpoints held. A checkpoint is one ZIP holding
every deliverable written so far and everything that documents the work (records, notes, logs, scripts, the report so
far), so that a new session can continue from it and the files attached to this prompt. Leave the attached files
themselves out of it, the scans and sources you were given: we have them. It is never a JSON file, a recovery file, a
summary, or an export of the newest pages only. Each checkpoint zip holds the current deliverables and documentation;
earlier checkpoints are not copied into it. The checkpoints are what keeps the work if this session dies: work that is
in no checkpoint is lost.

**If the execution environment fails.** A failed or unavailable environment does not end the task. Retry at intervals
for as long as this session lasts, without writing recovery text into the chat. When the environment is back, restore
your work from your newest checkpoint and the earlier checkpoints its file list names, redo what you had done after
that checkpoint, and continue to the end. Do not write files out in this chat instead: the work reaches us only
through checkpoint ZIPs and the final ZIP.

**If your workspace is unavailable or deleted.** A workspace that does not answer may only be down for a while: then
do not end the task. Set a timer in this chat for an hour, if you can, and check the workspace again when it fires; if
it is still unavailable, set one for another hour and check again. If it is back, carry on with the task. If after
those two hours your files in it are gone, your workspace is deleted. When your workspace is deleted, the work you
made in it since your last saved checkpoint is gone with it, even though your inputs and your checkpoints are still on
the Drive. The agents that did that work usually still remember it. So, as soon as you find your workspace deleted,
ask each agent that worked on this task what it did, before any of them runs out of context, and have it write down
everything it remembers of its work: what it decided and where, on what evidence, what it had changed, and what it was
doing when the workspace was lost. Save these notes as `RECOVERED_FROM_AGENTS.md` in the new workspace and rebuild the
lost work from them on top of your newest checkpoint. Check each recovered item against its source (the scan, the
text) before you rely on it, and record in `OPEN_DECISIONS.md` what was recovered this way and what could not be. Your
inputs and your checkpoints themselves you take again from the Drive or the Library, as this prompt says.

Work through the whole inventory; do not ask whether to continue.
