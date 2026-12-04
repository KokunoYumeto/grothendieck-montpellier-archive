# Independent audit of unit 007: geometry without a preferred frame

Auditor: `/root/read_rings`, GPT-6 Astra Pro, independent of writer `/root`.
Date: 2026-12-04 UTC; book edition date remains 2026-12-03.
File: `chapters/007_homogeneous_realizations.tex`.
Frozen SHA256: `8e781cfdca49350a79d0b30d6604d3afa1d89c9c67a76c773e4bcd6502351ceb`.

## Decision

**Mathematics and record coverage: PASS. Expert reading: PASS. Newcomer reading: PASS.** No change to the frozen chapter is requested.

This is an independent unit audit. Future combined cross references, actual bibliography entries and passage modules remain assembly obligations. The standalone build's temporary bibliography and its one forward question-mark reference are not the final book apparatus.

## Actual reading and visual review

All 445 lines of the chapter were read in full. The auditor personally reopened the complete French and corresponding English of all ten allocated primary pages: 161-6/017 and020, 119/161, and75/003,014,016–020. All ten English-status records are current. The primary reread included every uncertain reading, deletion, margin calculation and literal diagram command.

The complete rendered leaves were viewed for161-6/017,020 and75/014,016–020, using the writer's retained source renders. Cote75/003 was additionally rendered by the auditor and viewed. That one reading copy uses a temporary alignment-only adapter, changing nested `aligned` displays to `gathered` to avoid an incompatibility in the supplied fitted-diagram wrapper; every mathematical token, source mark and diagram incidence is preserved, and the original source remains untouched. The source reproductions are outside deliverables.

All seven pages of the current standalone PDF were visually read: six mathematical pages and one temporary bibliography page. The reported build has no overfull box or missing character. The relevant primary later source was also independently read: every mathematical paragraph of Stacks Project Tag03AG, Section21.4, and Tag02FQ, Lemma20.4.3, including both cohomological constructions. These are the exact retained primary pages, not a search summary.

All seventeen assigned records were audited manually in `007_independent_rows.tsv`: ten primary pages, two ideas, one literature item and four excluded FIELD leads. The two source-passage hooks follow fresh explanations of their mathematics. There is no own-paper main theorem allocated to this unit and none is silently introduced.

## Independent mathematical verification

The independently authored `checks/audit_007_torsors.py` imports no writer checking code. Its successful output is in `checks/audit_007_torsors.json`. The checks support, rather than replace, the following complete conceptual review.

### Homogeneous spaces and opposite conventions

For a transitive left action, the map `gH -> gx` is bijective because equality is exactly right multiplication by an element of the stabilizer. Evaluation at the distinguished coset gives the stated fixed-point condition, proving the formula for equivariant maps without a finiteness assumption. The sphere example uses the actual fixed axis of the north-pole rotation group and consequently has exactly the scalar multiples described.

The formula `gH -> gaH` is well-defined precisely when `a^{-1}Ha` is contained inH. It is automatically surjective, while injectivity requires the reverse containment and hence equality. Using `a^{-1}` makes the normalizer quotient act by a homomorphism rather than an antihomomorphism. The kernel of the original left action is the intersection of conjugates ofH, a different subgroup. The final unsupported normalizer-intersection array on161-6/020 is not a premise of the chapter.

The finite certificate constructs all six subgroups ofS3, all their coset actions, and all commuting permutations. It verifies the core and normalizer quotient directly, including the faithful three-point action with trivial commuting automorphism group. For all36 ordered subgroup pairs, the fixed target cosets give actual well-defined equivariant maps. It also checks every S3 triple in the opposite-product and origin-conjugation formulas. Thus the nonabelian order conventions have been independently tested as well as proved.

### Associated objects and lost frame information

The balanced relation `(pg,m)~(p,gm)` is consistent with a right torsor and a left model action. A chosen frame gives a bijection because every other frame has a unique displacement. The identity `i_(pg)=i_p composed with g` shows that the stabilizer of a marking is exactly the kernel of the action on the model. The resulting markings form `P/K`; they recoverP itself precisely when that action is faithful. The complete C4/C2 example has exactly the two displayed four-element equivalence classes, independently reconstructed by orbit enumeration.

Transport of invariant operations uses a common frame for all inputs; simultaneous application of the inverse frame change preserves the output. The mixed field/module example is correct because Frobenius is applied to both scalars and vectors. The independent certificate constructsF4 as `F2[z]/(z^2+z+1)` and verifies all field and module identities used by the example. The full automorphism group hypothesis is retained when recovering a structure's entire identification torsor.

The affine translation-subgroup recognition gives exactly an affine space once the free transitive action and vector-space structure on translations are specified. The projective quotient removes zero and uses the correct dimension. The block matrix for an affine transformation has the correct projective action and fixes infinity. The semilinear qualification avoids identifying projective-linear structures with their larger field-automorphism variants.

### Groupoid evaluation and the polygon plane

The proof of full faithfulness extends one equivariant map by conjugation through a coordinate isomorphism. Replacing that coordinate by its composite with an automorphism cancels exactly by equivariance. Naturality follows using the composite coordinate for a new object. Essential surjectivity is proved separately by choosing coordinates and applying the given representation to their transition arrow. This works for an arbitrary target category; associated-object quotients are an optional intrinsic realization, not an unstated existence assumption. The qualification on uniqueness is correct, as the natural C2 translation example demonstrates.

The standard polygon representation consists of real-linear isometries, so its associated plane carries a transported inner product and a canonical zero. Its vertex inclusion is equivariant and remains injective after twisting. The roots of unity have norm one and the stated consecutive chord length. A change of labeling has exactly the balanced-product transformation shown. For the triangle, the real coordinate matrix of the permutation-to-plane map has rank two and constants as kernel; the certificate verifies its restriction to the zero-sum plane is invertible. The text correctly makes later integral splitting conditional.

### Extension, families and cohomology

For any homomorphismG toG', even a noninjective one, a chosen torsor frame identifies the extended object withG'. The association map `[[p,h],x] -> [p,hx]` and its displayed inverse respect both balanced relations. The finite C4/C2 certificate checks this by independently enumerating the quotient of triples.

The right-frame transition formulas have the correct multiplication order and change-of-frame conjugation. A global frame trivializes a torsor; conversely a trivialization supplies one. The abelianH1 assertion is accurately attributed to the precise Stacks results. The chapter describes both actual proof mechanisms: fibers of an injective-sheaf quotient, and pushout of the augmentation kernel of the free abelian sheaf on a torsor. It does not claim those sources include a further written verification of mutual inverseness; they explicitly omit that final verification. The unique-displacement map is additive only in the stated abelian setting.

The square-root example is finite free of degree two and etale because2t is invertible. Its two signs form the simply transitive geometric action. A section would send the invertible coordinate to a Laurent unit `c s^m`; squaring would force the impossible equation2m=1. Thus the example proves a failure of global algebraic framing without confusing it with the existence of local frames.

## Exposition assessment

An expert can verify each convention locally: left actions are used for coset spaces, right actions for the torsors entering balanced products, and an inverse is inserted exactly where normalizer multiplication would otherwise reverse. The chapter separates faithful action, full automorphism group and existence of associated objects. Its treatment of arbitrary categories avoids relying on concrete quotient constructions where they need not exist. The sheaf extension is a scoped bridge with exact proof ideas, not an unsupported replacement for later descent theory.

For a newcomer with the book's group-theoretic background, the chapter starts from a concrete question about labels on a polygon and introduces the necessary object only when needed. The sphere andS3 examples distinguish stabilizers, kernels and commuting automorphisms. The complete eight-pair C4/C2 calculation shows the effect of a nonfaithful action. The semilinear example shows why several underlying sets sometimes have to be transported together. The triangle then connects the category argument to an actual geometric plane, and the square-root family explains why local choices matter. Each general construction has both a formula and a worked interpretation. No missing step requiring a revision was found.

The four recent FIELD items are deliberately excluded. None supplies an unacknowledged theorem or proof in this chapter. Their abstract or retrieval limitations therefore remain honest dispositions, while the mathematics used here is proved directly or checked against the stated primary Stacks source.
