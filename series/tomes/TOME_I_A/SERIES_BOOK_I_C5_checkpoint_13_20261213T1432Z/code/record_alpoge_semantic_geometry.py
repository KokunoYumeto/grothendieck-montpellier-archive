#!/usr/bin/env python3
"""Record the completed semantic reading of eight named theorem inputs.

This program hashes the inspected bytes and serializes human-readable notes; it
does not purport to infer the mathematics or verify the source Lean proofs.
"""
import csv
import hashlib
from datetime import datetime, timezone
from pathlib import Path

base = Path("inputs/alpoge/PACK_20261208/statements_only")
dest = Path("SERIES_BOOK_I/TOME_I_A/records/ALPOGE_SEMANTIC_GEOMETRY.tsv")
who = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources"
now = datetime.now(timezone.utc).isoformat()
notes = [
    dict(file="BogomolovMiyaokaYau.lean", definitions_inspected="15–251: curves, forms, norms, models, nodes; 265–301: base change, rank, fibers and stable existence; 313–314: computable bounds", final_statement_locator="320–329",
         exact_scope=r"A computable \(A(g,d,n)\), for \(g\ge2\) and \(\epsilon\ge1/(n+1)\), gives four bounds on the normalized pluriform determinant-degree difference \(\kappa\) and thick-node sum \(\delta\), in terms of \(\log|\mathrm{disc}F|\), local node invariants \(\nu,\tau\), and finite bad-prime support. Also asserts local/global section, determinant, node, rank and geometric-fiber identities and existence of one stable curve over \(\mathbb Q\).",
         quantifier_order=r"\(\exists A\) computable; then all \(g,d,n,\epsilon,F,C,E/F,C',\mathcal X\) with degree/genus/base-change/stable-model hypotheses. The constant is independent of the extension \(E\) and chosen stable model. Section/rank packages have their separate all-model quantifiers.",
         tome_A_landing="Proper flat curve models; local dualizing equations; geometric fibers; pluricanonical modules; arithmetic duality invariants",
         proved_immediate_consequence="G1: if all local node infima vanish, the two discriminant-only bounds follow by empty sums, uniformly in E and the stable model",
         scope_pitfalls="Not the complex-surface Chern inequality. GlobalModel supplies one curve, not universal stable reduction. Determinant norms and normalization a=2 must be matched before claiming a conventional Arakelov intersection formula."),
    dict(file="BombieriLangConjecture.lean", definitions_inspected="13–97: size, projective ideals, general type; 105–147: nondensity and effective form; 161–211: hyperbolic and logarithmic branches", final_statement_locator="217–226",
         exact_scope=r"Positive-dimensional projective general-type varieties over number fields have nondense points over each number-field extension. Under sized chart/pluriform data, the alternative is a bounded integral polynomial relation or \(h_F(x)/[F:\mathbb Q]\le\operatorname{ack}(17,g+[F:\mathbb Q]+5)(1+\log|\mathrm{disc}F|)\). Also asserts projective hyperbolic finiteness and off-exception logarithmic finiteness over finitely generated extensions.",
         quantifier_order="The nondensity polynomial may depend on the extension F. In the effective branch the relation-size cutoff depends only on g. In LangVojtaGenerated the exceptional homogeneous polynomial is chosen before F and the finite valuation-integrality parameter set T.",
         tome_A_landing="General type from differential forms; projective closed loci; specializations and arithmetic moduli",
         proved_immediate_consequence="G2: a product of the finitely many bounded exceptional relations and the chart equation gives one proper exceptional hypersurface valid for the height alternative over every number-field extension; explicit degree bound proved",
         scope_pitfalls="Nondensity is not finiteness in higher dimension. Sized coordinate and pluriform hypotheses must be retained. The height is explicitly divided by the field degree. The logarithmic valuation condition is model-specific."),
    dict(file="BombieriLangHeights.lean", definitions_inspected="13–267: sizes, pairs, forms, sites, boundary count and hyperbolic disk chains; 281–408: equation, log and algorithm packages", final_statement_locator="412–426",
         exact_scope=r"With-forms Lang–Vojta bounds use \(\operatorname{ack}(17,g+5)\). Equation-based projective/log level and general-type bounds use level 19; special alternatives and hyperbolicity use level 21 with the printed shifts. Excess height yields a positive-dimensional nongeneral-type site preserving all bounded equations. A partial recursive height-bound procedure terminates on finite codes satisfying the given hyperbolic-modulo hypotheses.",
         quantifier_order="In the special alternatives the site witness is chosen after the point. In the algorithm branch one partial recursive procedure works for all valid finite input codes and degrees; termination is guaranteed only under the geometric hypotheses. Projective and logarithmic hyperbolic branches have different parameter-integrality hypotheses.",
         tome_A_landing="Specialization of bounded equations; logarithmic differentials; open/projective models; effective exceptional loci",
         proved_immediate_consequence="G3: strict violation of the projective special-alternative height bound forces the exact positive-dimensional nongeneral-type site with preservation of every size-g relation",
         scope_pitfalls="Do not equate the normalized with-forms count with the unnormalized equation-based count. The algorithm does not decide hyperbolicity. A pointwise nongeneral-type witness is not automatically one fixed exceptional subvariety."),
    dict(file="BombieriLangHypersurface.lean", definitions_inspected="13–114: size, projective and divisorial data; 124–165: simultaneous hypersurfaces; 173–180: existence of sized witnesses", final_statement_locator="184–192",
         exact_scope=r"For sized positive-dimensional general-type data and bounds \(d,D\), one homogeneous integral polynomial, nonzero on the variety, contains every point over every extension with \([F:\mathbb Q]\le d\), \(|\mathrm{disc}F|\le D\). The explicit formula uses Ackermann level 17 with forms and level 19 from coordinate/general-type data. The file also provides the pointwise height alternative and eventual sized-data existence.",
         quantifier_order="Fix geometry, sized data, d and D; then choose one polynomial; then quantify over all eligible F and their points. SizedDataExist chooses its witnesses and g0 before every g at least g0, but does not state an algorithm computing g0.",
         tome_A_landing="Bounded projective equations; proper exceptional closed subschemes; arithmetic points in moduli presentations",
         proved_immediate_consequence="G4: the theorem's polynomial cuts out one proper closed subscheme of degree at most its bound, simultaneously containing all eligible points",
         scope_pitfalls="The bound controls degree and coefficient sum by B and 2^B respectively. The forms formula has an extra factor d inside its second exponent. Degree/discriminant cutoffs cannot be dropped."),
    dict(file="UniformBombieriLang.lean", definitions_inspected="19–23: affine closed/irreducible; 42–48: general-type predicate; 66–74: bounded equations and dominant quotient; 86–95: all three conclusions", final_statement_locator="99–102",
         exact_scope=r"Over algebraically closed characteristic-zero \(k\), for \(N\le\sigma\), an algebraically independent set \(t\), and \(K/\mathbb Q(t)\) of rank at most \(\sigma\), degree-\(\sigma\) affine sets have the three conditional outputs with \(B=\operatorname{ack}(23,\sigma+1)\): a nondensity polynomial when a general-type quotient exists; a cover by at most B irreducible loci with no such quotient; at most B points when every field-valued generic subvariety has a general-type generated field.",
         quantifier_order="The constant depends only on sigma, not the coefficients, field, or transcendence set. The algebraically independent set t need not be finite. Count quantifies over every extension field L and tuple annihilating the ideal of X.",
         tome_A_landing="Uniform closed equations; irreducible decomposition; field-valued points; arithmetic specialization",
         proved_immediate_consequence="G5: taking k equal to the algebraic closure of Q and t empty gives the stated uniform number-field specialization, retaining each geometric hypothesis",
         scope_pitfalls="Count requires all generated fields of all field-valued points/generalized generic points to be general type, not just X itself. No coefficient bound is supplied for the nondensity polynomial."),
    dict(file="VojtaConjecture.lean", definitions_inspected="54–186: smooth proper variety, Cartier equations, canonical/big/normal-crossings divisors and Weil functions; 218–320: sized data and modulus; 322–359: inequalities and quantifiers", final_statement_locator="375–388",
         exact_scope=r"For smooth proper integral \(V/k\), canonical \(K\), normal-crossings \(D\), big \(A\), and \(\epsilon>0\), gives \(h_K+h_D\le N^{(1)}_{D,S}+\epsilon h_A+\mathrm{error}\). For bounded relative degree the error is logarithmic root discriminant plus a constant. For all degrees it is a constant times \(\log(2[F:\mathbb Q])^B(1+d(F))\). Also supplies explicit atlas data, proper exceptional sets, Weil moduli and five-/three-tower constants.",
         quantifier_order="Bounded branch: for each r choose Z, then S and Weil functions, then C, then all F/k of relative degree at most r and points off Z. All-degree branch: choose Z and B before S/heights/C/F, with the larger error. Explicit moduli include a lower height bound when epsilon exceeds one.",
         tome_A_landing="Smooth proper schemes; Cartier divisors; canonical forms; normal crossings; affine atlases; arithmetic heights",
         proved_immediate_consequence="G6: r=1 and F=k give the fixed-field Vojta inequality with Z independent of S and the chosen Weil functions, absorbing the fixed root discriminant into C",
         scope_pitfalls="The sharp root-discriminant error is only in the bounded-degree branch. Height normalization combines [F:k] and [k:Q]. Arbitrary singular boundary divisors do not satisfy the printed normal-crossings hypothesis automatically."),
    dict(file="ZilberPinkConjecture.lean", definitions_inspected="15–106: pure Lie/automorphic setting; 118–151: defect/optimal/atypical packages; 168–243: mixed setting; 253–306: effective bounds", final_statement_locator="310–313",
         exact_scope=r"All encoded pure and mixed data satisfying the period/arithmetic conditions have well-defined finite-dimensional orbit geometry, least special closures, finitely many optimal subvarieties, and a finite atypical covering family. With datum/index size s and equation weight delta, counts and component-cutout weights are at most \(\operatorname{ack}(22,\delta+s+1)\) in the pure case and \(\operatorname{ack}(26,\delta+s+1)\) in the mixed case.",
         quantifier_order="First choose the Lie lattice/datum, component and arithmetic group; the well-definedness and finiteness assertions then quantify over all subvarieties. Effective versions require the explicit size and index bounds, and apply to every supplied bounded-weight presentation of a closed locus.",
         tome_A_landing="Finite special/atypical decompositions in represented arithmetic moduli; equations and dimensions of closed loci",
         proved_immediate_consequence="G7: the union of all atypical subvarieties equals a finite union of atypical subvarieties, and every maximal atypical one belongs to the supplied finite family",
         scope_pitfalls="Conventional Shimura/period-image applications require the precise encoded-data dictionary. Finiteness of optimal loci alone does not supply Hodge/Tate algebraic cycles or a section-conjecture implication. Abelian/Picard applications route to later Tome B subject only."),
    dict(file="ZilberPinkHeights.lean", definitions_inspected="15–200: pure/mixed encoded data; 208–323: pure models, fields, complexity, towers and heights; 333–388: mixed bounded models/equations", final_statement_locator="392–395",
         exact_scope=r"Pure data admit bounded automorphic coordinates on a congruence refinement, bounds \(C(\delta,e)D^{1/e}\) for optimal counts/components over finitely generated fields, bounded special hulls, and integral equation/zero-dimensional ratio bounds \(A^{\circ12}(b+s)\), \(A(s)=\operatorname{ack}(20,s+9)\). Mixed data admit an arithmetic congruence subgroup/model, bounded equations for Lie-subalgebra loci and optimal subvarieties with \(A_m(s)=\operatorname{ack}(26,s+1)\).",
         quantifier_order="Pure: positive level divisible by 3, size/index bounds, then one model; all bounded presentations get the stated bounds for every positive e. AnyModelBounds preserves a supplied bounded coordinate system. Mixed: choose subgroup/model for each positive N at most s, then all arithmetic supergroups and bounded closed loci.",
         tome_A_landing="Explicit algebraic models; projective coordinates; equations and fields of arithmetic moduli points",
         proved_immediate_consequence="G8: a pure zero-dimensional optimal point has ratio degrees at most B, all conjugates bounded by B+1, and its coordinate field degree at most B^(r-1), with a complete polynomial/tower-law proof",
         scope_pitfalls="Twelvefold function iteration is not exponentiation. The named ProjectiveModel includes an open condition and does not mean proper. Pure explicit ratio-polynomial output is not separately asserted in the mixed branch. SizeAtMost uses individual coefficient bounds, unlike the Bombieri–Lang convention."),
]

rows = []
for note in notes:
    path = base / note["file"]
    data = path.read_bytes()
    rows.append({"file": note.pop("file"), "path": str(path),
                 "sha256": hashlib.sha256(data).hexdigest(),
                 "lines": len(data.decode().splitlines()), "read_full": "yes: every definition and final conjunction",
                 **note, "source_status": "External theorem input as instructed; no Lean execution or source-proof reconstruction claimed", "who": who, "checked_at": now})
with dest.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=rows[0].keys(), delimiter="\t")
    writer.writeheader()
    writer.writerows(rows)
print({"files": len(rows), "lines_inspected": sum(r["lines"] for r in rows), "record": str(dest)})
