#!/usr/bin/env python3
"""Build a new, non-applying Chapter 3 consolidation.

Only CH03_CONSOLIDATED_* records are written.  The original proposal,
supplement, masters, source statements, and actual check records are inputs.
This program is an exact documentary join, not a mathematical checker.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import os
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
WORK = BASE.parent
REC = BASE / "records"
PREFIX = "CH03_CONSOLIDATED_"
SETTINGS = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override"
BASE_RECEIPT_SHA = "980281d335c5652e3ed0f5cfda9532db6d6bcc0e9dabfcf87d9ffc962436d10e"
TAIL_RECEIPT_SHA = "49e0c4a0922376bab11306b4353467639777dc946af1adc35429dfd56bca5ffc"
FORMAL = "theorem|mainthm|proposition|lemma|corollary|definition|remark|example|correction"
INPUT_HASHES: dict[str, str] = {}
OUTPUT_HASHES: dict[str, str] = {}


def sha(data: bytes | str) -> str:
    return hashlib.sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def load(path: str) -> str:
    p = BASE / path
    s = p.read_bytes()
    INPUT_HASHES[path] = sha(s)
    return s.decode()


def table(path: str) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(load(path)), delimiter="\t"))


def js(path: str):
    return json.loads(load(path))


def unique(values):
    return list(dict.fromkeys(x for x in values if x))


def split(value: str):
    return [x.strip() for x in value.split(";") if x.strip()]


def dump(value) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def write(name: str, data: str):
    assert name.startswith(PREFIX), name
    p = REC / name
    tmp = REC / (name + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        f.write(data)
    os.replace(tmp, p)
    OUTPUT_HASHES[name] = sha(p.read_bytes())


def tsv(name: str, rows: list[dict], fields=None):
    if fields is None:
        fields = unique(k for row in rows for k in row)
    s = io.StringIO(newline="")
    w = csv.DictWriter(s, fieldnames=fields, delimiter="\t", lineterminator="\n", extrasaction="raise")
    w.writeheader()
    w.writerows(rows)
    write(name, s.getvalue())


def pin_existing(paths):
    result = []
    for path in unique(paths):
        p = BASE / path
        if p.exists():
            load(path)
            result.append({"path": path, "sha256": INPUT_HASHES[path]})
        else:
            result.append({"path": path, "missing": True})
    return result


def strip_comments(s):
    # Keep offsets and line numbers identical to the source file.
    return re.sub(r"(?m)(?<!\\)%[^\n]*", lambda m: " " * len(m.group()), s)


def input_graph(start: str):
    seen = []
    def rec(path):
        if path in seen:
            return
        seen.append(path)
        s = strip_comments(load(path))
        for n in re.findall(r"\\(?:input|include)\{([^}]+)\}", s):
            p = n if n.endswith(".tex") else n + ".tex"
            if (BASE / p).exists():
                rec(p)
    rec(start)
    return seen


def environments(path):
    s = load(path)
    result = []
    for m in re.finditer(r"\\begin\{(" + FORMAL + r")\}", s):
        if re.search(r"(?<!\\)%", s[s.rfind("\n", 0, m.start()) + 1:m.start()]):
            continue
        kind = m.group(1)
        token = re.compile(r"\\(begin|end)\{" + re.escape(kind) + r"\}")
        depth, end = 1, None
        for z in token.finditer(s, m.end()):
            depth += 1 if z.group(1) == "begin" else -1
            if depth == 0:
                end = z
                break
        assert end is not None, (path, m.start())
        body = s[m.end():end.start()].strip()
        labels = re.findall(r"\\label\{([^}]+)\}", body)
        top = [x for x in labels if not x.startswith("eq:")]
        label = top[0] if top else ""
        result.append({
            "label": label, "aliases": ";".join(top[1:]),
            "internal_equation_labels": ";".join(x for x in labels if x not in top),
            "kind": kind, "current_body": body, "source_file": path,
            "lines": f"{s.count(chr(10), 0, m.start())+1}-{s.count(chr(10), 0, end.end())+1}",
            "body_sha256": sha(body), "source_sha256": INPUT_HASHES[path],
        })
    return result


# These are explicit scope decisions, not keyword-derived proof judgments.
UPDATES = {
    "CH03-F046": ("known, cited: Moretti A on projective complex Picard-rank-one K3 surfaces, for arbitrarily many general points and hyperelliptic normalizations.", ["known:ch03-moretti-hyperelliptic-connection"], "No arbitrary prescribed-point, fixed-genus, or primitive-system strengthening."),
    "CH03-F047": ("known exact-degree-two statement, with the current post-source Hilbert-irreducibility completion proved: after a finite number-field extension, closed points of degree exactly two are Zariski dense for geometric Picard rank one.", ["known:ch03-moretti-quadratic-points"], "The extension and geometric Picard-rank-one assumptions remain; no rational-point density or bound on extension degree."),
    "CH03-F048": ("known, cited: Moretti C gives the rational Hilbert-square incidence surface. The normalized evaluation-degree functional, stipulated no-flop Pell formula and square/isotropic formula are printed at their exact geometric scope.", ["known:ch03-moretti-rational-incidence", "known:ch03-incidence-degree-functional", "known:ch03-moretti-explicit-degrees"], "Keep the positive factor w, half-exceptional normalization, and model/flop restriction. Additional assertions elsewhere in the external paper are not automatically imported."),
    "CH03-F049": ("proved integrally under the stated rational-parameter, dominant evaluation, rank-one Picard, and canonical nonreduced-member hypotheses: 2N annihilates Gamma3, and 2gcd(N_i) for several families. Both the normalized-sheet quadratic argument and the second/third-incidence argument are retained; the unconditional rational K3 small-diagonal theorem is separately known and cited.", ["lem:ch03-incidence-divisor-diagonal", "prop:ch03-incidence-integral-annihilator", "known:ch03-incidence-degree-functional", "known:ch03-moretti-explicit-degrees"], "N is evaluation degree over S, not family degree two over P; no Kimura-finiteness consequence follows from this integral annihilator."),
    "CH03-F050": ("known, cited with the printed local deduction: curve components of the nonreduced-incidence image are constant-cycle curves with canonical class; the construction-specific positivity supplies a curve for Moretti's surfaces.", ["known:ch03-moretti-constant-cycle"], "A nonempty curve image is not assumed for an arbitrary rational surface in the Hilbert square."),
    "CH03-F051": ("known, cited: Moretti Proposition F gives the two very-general primitive systems of genera r(r+1) and (r+1)^2, with rational covering families of nodal hyperelliptic curves of geometric genera 2r and 2r+1.", ["known:ch03-moretti-primitive-families"], "Very general, primitive, and r>=1 remain explicit; not every rank-one surface."),
    "CH03-F053": ("known Floccari-Fu 9.7 conclusion, with the current corrected full proof recorded: every projective super-Kummer K3 has rational Chow motive generated by its single Weil-type abelian fourfold of discriminant one. Fixed exterior-relation specialization, pointwise polarized splitting and nilpotent correction are separately retained. The distinct direct-spreading route is also retained under its explicit relative abelian-scheme/good-reduction premises.", ["sec:ch03-super-kummer-extension", "lem:ch03-k3-fixed-exterior-specialization", "lem:ch03-pointwise-fourfold-retraction", "thm:ch03-super-kummer-rational-extension"], "Projective super-Kummer characterization is stated in the subsection opening; it is not a nonexistent numbered definition. Neither every K3 nor a Picard-rank inequality alone is asserted."),
    "CH03-F054": ("known Floccari-Fu 9.8 conclusion, with the current rational-lattice/period/isogeny proof recorded: the exact rational quadratic embedding into U^2 plus <-1> plus <-b>, b>0 and b=3 mod4, implies the stated single-fourfold motive conclusion.", ["thm:ch03-super-kummer-rational-extension"], "Rational quadratic embedding is retained; not a rank-only criterion or an arbitrary Hodge isomorphism."),
    "CH03-F056": ("proved at the exact six-operation and generic End_Hdg(T)=Q hypotheses, with the finite Chow scalar repair retained. The separate projective-family and rational-quadratic extensions now have their own recorded proofs and primary inputs.", ["prop:ch03-six-operation-nonvanishing", "thm:ch03-super-kummer-rational-extension"], "Exact exceptional-component restriction before G_i remains; correcting the scalar alone is not the full extension proof."),
    "CH03-F057": ("proved conditionally in the full current project-owned reconstruction: under Hg(V)=SO21, an actual nonzero algebraic input, a surface cover with the stated nonzero two-form trace, and realization of every stipulated full Clifford target are equivalent. Definition, all rational normalizations, independent target slots, both cover-to-cycle constructions, and both form-change descent methods are retained.", ["def:ch03-prescribed-kuga-satake-target", "conditional:ch03-kuga-satake-recovery", "prop:ch03-ks-surface-input", "rem:ch03-ks-poincare-degree-adjustment", "prop:ch03-full-clifford-generation", "prop:ch03-ks-quadratic-data", "rem:ch03-ks-trace-dual-descent"], "Actual initial-cycle/cover existence remains a hypothesis. This is own-project mathematics, not other-author known-cited. Actual exposed/partial-first-save chronology is retained; no unconditional KS or Chow-retraction conclusion."),
    "CH03-F058": ("proved conditionally in the current project-owned reconstruction: the very-general existence premise on full polarized period charts yields exact prescribed full-target algebraicity on every member of that component, including Picard jumps, signed forms and all stipulated rational normalizations.", ["lem:ch03-ks-analytic-hilbert", "lem:ch03-ks-flat-cycle-class", "prop:ch03-ks-analytic-specialization", "prop:ch03-ks-primitive-specialization", "prop:ch03-ks-quadratic-data", "rem:ch03-ks-trace-dual-descent", "conditional:ch03-kuga-satake-specialization"], "The full flat cycle class, scheme multiplicities, proper Hilbert argument and countable closed-analytic exceptional sets are retained; mere density is insufficient."),
    "CH03-F059": ("proved conditional consequence: if the specified very-general actual-input premise holds in every required component and primitive ample degree, every projective complex K3 has every stipulated full KS cycle.", ["conditional:ch03-kuga-satake-all-degrees"], "One component does not imply all degrees; actual existence remains a premise, and no Chow retraction is supplied."),
    "CH03-F060": ("pending global validation and admission: the project-owned integral degree theorem for every smooth projective complex surface with pg=q=0 has a complete exposed reconstruction in an unintegrated draft. Root's full reading found no surviving internal contradiction but did not constitute a strict statement-only global reproof.", [], "Actual determinant-fixed obstruction theory, fixed morphisms, virtual localization, marked Chow recursion and nonzero diagonal coefficient remain distinct global proof gates; no inherited PASS promotion."),
    "CH03-F061": ("pending as a global consequence: the unintegrated pg=0 integral Albanese conclusion depends on the still-unadmitted regular-surface theorem. The exact classical Bloch-Kas-Lieberman, Albanese-surjectivity, and birational inputs are separately matched.", [], "The regular general-type dependency is not removed by the known non-general-type theorem."),
    "CH03-F062": ("pending conditional motivic consequences of the unadmitted global zero-cycle theorem: t2 vanishing and Kimura finiteness for pg=0; pure Tate powers/Hilbert schemes and cycle-class isomorphisms only with the additional q=0 assumption. Exact Kahn-Murre-Pedrini and de Cataldo-Migliorini inputs are separately recorded.", [], "No pure-Tate assertion for pg=0,q>0; no inference of all-power cycle injectivity from finite-dimensionality alone; draft is not printed."),
    "CH03-F063": ("proved at the explicitly conditional local coefficient scope: the extracted length-two terms are 6 per ordered weight pair and 12 in total. The exact low-K^2 choices and survivors are now present in the unintegrated global draft, but their use in global localization/universality and a nonzero Chow diagonal relation remains pending global validation.", ["prop:ch03-quot-middle-six-twelve", "eq:ch03-quot-six"], "The local fixed formula remains a premise of the printed local section. Finite coefficient controls do not certify its global geometric construction, the low-K^2 effective-pair argument, or Bloch's theorem."),
}

EXT_RECEIPTS = [
    "records/CH03_SUPER_KUMMER_EXTENSION_BIVARIANT_FIRST_SAVE.json",
    "records/derivations/ch03_super_kummer_extension_bivariant_before_new_source.md",
    "records/derivations/ch03_super_kummer_extension_bivariant_comparison.md",
    "records/CH03_SUPER_KUMMER_EXTENSION_BIVARIANT_PRIMARY.json",
    "records/CH03_SUPER_KUMMER_EXTENSION_BIVARIANT_CHECKS.json",
    "records/ROOT_RERUN_POST09_CH03_SUPER_KUMMER_EXTENSION_CHECKS.json",
    "records/CH03_POST09_FRAGMENT_INTEGRATION.json",
]
GLOBAL_RECEIPTS = [
    "records/CH03_BLOCH_GLOBAL_ROOT_FIRST_SAVE.json",
    "records/CH03_BLOCH_ROOT_FRESH_RECONSTRUCTION_READ.json",
    "records/CH03_BLOCH_GLOBAL_ROOT_FULL_DRAFT_READ.json",
    "records/CH03_BLOCH_CLASSICAL_PRIMARY_ROOT_CONTINUATION.json",
    "records/CH03_BLOCH_BASIC_PRIMARY_BIVARIANT_RECEIPTS.json",
    "records/CH03_BLOCH_BASIC_AUDIT_TYPOGRAPHICAL_CORRECTION.json",
    "records/derivations/ch03_surface_foundations_bounded_patch.tex",
    "records/CH03_BLOCH_RESIDUAL_PRIMARY_ROOT_CONTINUATION.json",
    "records/CH03_SURFACE_FOUNDATION_ROOT_INTEGRATION.json",
    "records/CH03_BLIND_SURFACE_FINAL_ROOT_READ.json",
    "records/derivations/ch03_blind_surface_final_exposure_receipt_2026-12-05.json",
    "records/CH03_CONSOLIDATED_PRIMARY_READINGS.json",
]

# These five environments are actual current deductions.  The old destinations
# named only their prerequisites and therefore did not identify their full scope.
CURRENT_DESTINATION_REPAIRS = {
    "prop:ch03-picard-norm-invariants": "proved in the finite-quotient setup: Picard pullback identifies the reduced Picard variety with the averaged invariant summand in the isogeny category, and the dual restriction to B is an isogeny",
    "lem:ch03-even-dimension-threshold": "proved for a Kimura finite-dimensional motive with purely even realization of dimension beta: its (beta+1)-st exterior power vanishes",
    "prop:ch03-incidence-normalization": "proved at the multiplicity-one incidence conventions: Z^t Z=-2 Delta and F^t F=3 Delta; the proposed raw simple-and-double support morphism is false near the specified curvilinear triple point, with the printed normalization repair retained",
    "thm:ch03-incidence-nonvanishing": "proved in the stated geometric setup with rho(S)=16 and End_Hdg(T(S))=Q: one of the six specified operator types has nonzero scalar, yielding the stated actual Chow retraction and single-fourfold motive conclusion",
    "prop:ch03-chow-retraction-criterion": "proved for vu=lambda id+R with lambda nonzero rational and R nilpotent: M is a Chow retract of N; the abelian-type and K3 exterior-power consequences hold under their additional stated hypotheses",
}

# Exact statement identities, not every known prerequisite mentioned nearby.
EXACT_KNOWN_ENVIRONMENTS = {
    "known:ch03-moretti-rational-incidence": ["SUP-CH03-TAIL-KNOWN:moretti-A", "SUP-CH03-TAIL-KNOWN:moretti-C"],
    "known:ch03-moretti-primitive-families": ["SUP-CH03-TAIL-KNOWN:moretti-F"],
    "known:ch03-moretti-quadratic-points": ["SUP-CH03-TAIL-KNOWN:moretti-B-statement"],
    "known:ch03-moretti-constant-cycle": ["SUP-CH03-TAIL-KNOWN:moretti-E-geometric-premise"],
    "known:ch03-incidence-degree-functional": ["SUP-CH03-TAIL-KNOWN:moretti-incidence-functional"],
    "known:ch03-moretti-explicit-degrees": ["SUP-CH03-TAIL-KNOWN:moretti-Pell-degree", "SUP-CH03-TAIL-KNOWN:moretti-square-degree"],
    "thm:ch03-super-kummer-rational-extension": ["CONSOL-CH03-KNOWN:ff-super-kummer-97", "CONSOL-CH03-KNOWN:ff-rational-criterion-98"],
    "known:ch03-heisenberg-abelian-motives": ["CH03-KNOWN:gu-heisenberg-family", "CH03-KNOWN:gu-hodge-isometry-corollary"],
}

# Six frozen current-statement rows intentionally awaited an exact decision.
# The receipts below contain the actual local reviews, not inferred file status.
AUXILIARY_COMPLETIONS = {
    "ex:ch03-mixed-supertrace": ([10], ["records/CH03_AB_ROOT_EXPOSED_REFEREE.md", "records/derivations/ch03_theorem_a_statement_first.md", "records/derivations/ch03_theorems_ab_comparison.md"], "proved counterexample: the supertrace surjection End(Q^(1|1))→Q has no equivariant section, so arbitrary mixed supergroup representations are not covered by the pure covariant semisimplicity input", "Root's exposed complete A/B review explicitly checks the supertrace counterexample; no additional blind check is asserted."),
    "lem:ch03-rational-orbit-generation": ([11,12], ["records/CH03_AB_ROOT_EXPOSED_REFEREE.md", "records/derivations/ch03_theorem_a_statement_first.md", "records/derivations/ch03_theorems_ab_comparison.md", "records/CH03_AB_PRIMARY_RECEIPTS.json"], "proved for an arbitrary field extension K/Q and the specified even tensor point: finitely many homogeneous rational pure identities plus the rectangular tensor relation generate every rational pure identity; effectivity requires the stipulated exact finitely generated coefficient presentation", "The rational kernel, full coordinate superalgebra and fixed covariant lifting were individually reviewed; no arbitrary-coefficient elimination oracle is assumed."),
    "ex:ch03-rational-contraction": ([16,67], ["records/CH03_AB_ROOT_EXPOSED_REFEREE.md", "records/derivations/ch03_theorems_ab_comparison.md"], "proved coefficient-field counterexample: the displayed transcendental torus orbit has no rational polynomial relation but has a nonzero relation over Q(alpha); rational contraction cannot be replaced by all coefficient-field relations", "This is the stated formal coefficient example, not a purported geometric cohomology algebra."),
    "ex:parity-trace-zero-control": ([66,69], ["records/CH03_PARITY_MIXED_BIVARIANT_FIRST_SAVE.json", "records/CH03_PARITY_MIXED_BIVARIANT_COMPARISON_PRIMARY.json", "records/CH03_PARITY_MIXED_FINAL_SECTION.json", "records/CH03_PARITY_MIXED_BIVARIANT_CHECKS.json"], "proved for the chosen induced GL(1|1) object: supertrace of identity is0 whereas supertrace of parity is4; parity anticommutes with odd action, so its geometric availability remains an extra hypothesis", "The first-save/comparison chronology and18positive/5negative finite controls are recorded; no generic mixed-supergroup semisimplicity is inferred."),
    "corr:ch03-nonisogenous-automorphisms": ([41], ["records/CH03_KUMMER_ROOT_FIRST_SAVE.json", "records/CH03_ROOT_POST08_PRIMARY_RECEIPTS.json", "records/CH03_KUMMER_EXACT_CONTROLS.json", "records/CH03_KUMMER_EXAMPLES_BIVARIANT_REFEREE.json"], "false source claim corrected: nonisogenous elliptic factors need not have product automorphism group C2 squared; the order-four CM example disproves it, while the needed trivial action on the two factor NS classes remains proved", "Rosen–Shnidman v2 p8 proof ofTheorem3.2 at its exact local assertion; the correction does not change the stated NS input or counting result. Exposed full Kummer review and17positive/2negative controls retained."),
    "known:ch03-heisenberg-abelian-motives": ([41], ["records/CH03_ROOT_POST08_PRIMARY_RECEIPTS.json", "records/derivations/ch03_kummer_examples_bivariant_referee.md", "records/CH03_KUMMER_EXAMPLES_BIVARIANT_REFEREE.json"], "known, cited: Gu2611.27800v1 Theorem1.1 and Corollary1.2 for smooth members of the exact Heisenberg quartic family and projective K3 surfaces with the specified full-H2 rational Hodge isometry", "Bounded primary pp1–6 and exposed current-prose review; not a full audit of every external antecedent and no rank inequality substituted for the Hodge isometry."),
}

CURRENT_STATUS = {
    "known:ch03-moretti-rational-incidence": "known, cited: Moretti A/C for complex projective K3 surfaces with Pic(S)=Z L and L ample; the exact general-point and dominant rational-incidence statements are retained",
    "known:ch03-moretti-primitive-families": "known, cited: Moretti F for the two specified very-general primitive systems and their exact nodal genera",
    "known:ch03-moretti-quadratic-points": "known, cited: Moretti B after a finite number-field extension; the current exact-degree-two Hilbert-irreducibility completion is proved and separately recorded",
    "lem:ch03-incidence-divisor-diagonal": "proved integrally for the stipulated rational incidence family and common-point divisor data: the displayed divisor-diagonal identity holds",
    "prop:ch03-incidence-integral-annihilator": "proved integrally under the exact incidence hypotheses: 2N annihilates Gamma3, and 2gcd(N_i) for several families; both distinct printed incidence methods retained",
    "known:ch03-moretti-constant-cycle": "known, cited: Moretti E at its construction-specific positivity hypotheses; the printed local deduction gives canonical constant-cycle curve components and does not assert a curve for every rational Hilbert-square surface",
    "known:ch03-incidence-degree-functional": "known, cited: Moretti Lemma1.1 and equation(1.9), with the printed normalization and positive factor w retained",
    "known:ch03-moretti-explicit-degrees": "known, cited: the exact Pell/no-flop and square/isotropic evaluation-degree formulas for complex projective Picard-rank-one K3 surfaces; model and w restrictions retained",
    "prop:ch03-quot-middle-six-twelve": "proved conditional local coefficient calculation from the explicitly stipulated fixed formula: coefficient 6 for each ordered weight pair and 12 in total; no global surface theorem asserted",
    "def:ch03-prescribed-kuga-satake-target": "definition placed: both full Clifford parity spaces, admissible signed form, odd multiplier, rational duality, normalization and actual-cycle realization are specified",
    "conditional:ch03-kuga-satake-recovery": "proved conditional equivalence under Hg(V)=SO(V,q): actual nonzero algebraic input, the specified two-form-generating surface cover, and realization of every stipulated full KS target; existence of an initial input is not asserted",
    "prop:ch03-ks-surface-input": "proved: the actual-cycle and stated generically finite surface-cover inputs are equivalent; the cover-to-cycle implication does not require the full Hodge-group hypothesis",
    "rem:ch03-ks-poincare-degree-adjustment": "proved distinct cover-to-cycle construction using the normalized Poincare class squared divided by two, with the stated negative exterior-square action and exact codimension",
    "lem:ch03-ks-full-multiplication": "proved for each stipulated admissible signed rational form: full Clifford multiplication is a rational Hodge embedding, both parity spaces are polarizable, and the stated local variation and odd right-multiplier isomorphism hold",
    "lem:ch03-ks-generic-group": "proved on a full-dimensional polarized period chart outside countably many proper closed analytic subsets: Hg(V)=SO(V,q), absolute irreducibility and T=V",
    "lem:ch03-ks-spin-width": "proved in the stated joint Hodge-group setup: the commuting Lie-ideal decomposition, spin multiplicities and full rational-slot Hom equality hold",
    "lem:ch03-ks-vector-multiplicity": "proved for the standard vector and spin representations of so21: Hom(V,Delta tensor Delta) has dimension one",
    "prop:ch03-full-clifford-generation": "proved under the actual nonzero algebraic-input and full-Hodge-group setup: every rational Hodge map into either pair of full parity slots is realized by an actual codimension-two cycle",
    "lem:ch03-ks-analytic-hilbert": "proved for the given relatively projectively embedded smooth proper holomorphic family over a connected polydisc: an algebraic smooth-projective family and analytic classifying map exist",
    "lem:ch03-ks-flat-cycle-class": "proved for the stated smooth-projective algebraic family and flat closed subscheme: top fibre fundamental cycles, including scheme multiplicities, form a flat rational section",
    "prop:ch03-ks-analytic-specialization": "proved under the relatively projectively embedded family and flat rational R4-section hypotheses: algebraicity outside countably many proper closed analytic subsets implies algebraicity at every fibre",
    "lem:ch03-ks-local-families": "proved locally around every primitively polarized K3: the stipulated full period chart, relatively projective K3 and full even-Clifford abelian families, and flat rational multiplication tensor exist",
    "prop:ch03-ks-primitive-specialization": "proved conditional on the very-general actual-input premise on a full period chart: full primitive cup-form multiplication is algebraically realized at every fibre; no family of witnessing cycles is assumed",
    "lem:ch03-ks-transcendental-restriction": "proved conditional on algebraic realization of full primitive multiplication: its exact transcendental full-parity restriction is algebraically realized",
    "prop:ch03-ks-quadratic-data": "proved conditional on one admissible-form realization: every stipulated signed rational form and exact target normalization is realized, including rank two and both period-plane signs",
    "rem:ch03-ks-trace-dual-descent": "proved distinct trace-dual/Galois descent for the quadratic-form change: all conjugates intertwine the weight-one structures, independent slot correspondences and coefficient trace give the exact rational target",
    "rem:ch03-ks-domain-normalization": "proved conditional exact-data consequence: a prescribed rational Hodge automorphism of T can be included in the target without assuming that it is itself a K3 correspondence",
    "conditional:ch03-kuga-satake-specialization": "proved conditional componentwise theorem: the specified very-general actual-input premise on full polarized period charts implies every stipulated full target and primitive multiplication at every member of that component",
    "conditional:ch03-kuga-satake-all-degrees": "proved conditional consequence with the premise on every required component and primitive ample degree: every projective complex K3 has every stipulated full KS cycle",
    "lem:ch03-k3-fixed-exterior-specialization": "proved for a smooth projective K3 family over a smooth irreducible complex algebraic base: very-general finite dimensionality implies the fixed exterior relation wedge25 h(S_t)=0 for every fibre",
    "lem:ch03-pointwise-fourfold-retraction": "proved for a finite-dimensional projective K3 with the stated actual incidence geometry: t2(S) is a Chow direct summand of that point's Weil-type abelian fourfold motive",
    "thm:ch03-super-kummer-rational-extension": "known, cited: Floccari-Fu Theorem9.7 and Corollary9.8 at their exact projective super-Kummer and rational quadratic-embedding hypotheses; the current corrected full proof and its distinct specialization/retraction/isogeny methods are retained",
    **CURRENT_DESTINATION_REPAIRS,
}

# Manual exact statement-family joins for every original formal/boundary item.
CANONICAL = {
    "thm-chow-finite-unconditional-criterion": [12], "cor-chow-finite-power-cutoff": [13],
    "thm-chow-uniform-arity-bound": [15], "def-chow-def-pointed": [3],
    "prop-chow-graph-rule": [4], "prop-chow-matrix-presentation": [6],
    "prop-chow-modified-diagonal": [7], "lem-chow-covariant-polynomial-lifting": [11],
    "lem-chow-recursive-elimination-bound": [14], "prop-chow-pair-ranks": [19,20],
    "prop-chow-other-dimensions": [8], "prop-chow-chow-positive": [23],
    "prop-chow-abelian-point-classification": [24], "prop-chow-curve-chow-criterion": [25],
    "prop-chow-surface-chow-criterion": [34], "prop-chow-product-parity": [27,28],
    "thm-chow-quotient-albanese": [64], "prop-chow-k3-gate": [37],
    "cor-chow-k3-transcendental-gate": [38], "cor-chow-k3-stable-range": [39],
    "def-chow-bivariant-def": [74], "thm-chow-bivariant-equivalence": [74],
    "lem-chow-super-projective-tensors": [69], "prop:b-chow-graph-rule": [4],
    "prop:b-chow-matrix": [6], "lem:b-chow-polynomial-lift": [11],
    "thm:b-chow-finite-tests": [12], "cor:b-chow-finite-power": [13],
    "lem:b-chow-elimination-bound": [14], "thm:b-chow-uniform-bound": [15],
    "lem:b-geom-local": [19], "thm:b-geom-pairing": [20],
    "prop:b-geom-abelian-origin": [22,23], "thm:b-geom-abelian-mark": [24],
    "thm:b-geom-curve": [25], "prop:b-geom-product-parity": [27,28],
    "prop:b-geom-fermat": [29,30,31], "lem:bsk-contractions": [32],
    "lem:bsk-pure-even": [33], "thm:bsk-regular-criterion": [34],
    "thm:bsk-k3-gate": [37,39], "rem-chow-uniform-arity-scope": [16],
    "ex-chow-fermat-counterexample": [29,31], "ex:b-chow-projective-line": [2],
    "ex:b-chow-bound-size": [18], "rem:b-chow-coefficients": [16],
    "ex:b-geom-four-slots": [21], "ex:b-geom-hyperelliptic": [26],
    "CH03-TEX-bcac8fec2c365a": [32,34], "CH03-TEX-0cefa16ad7e4e9": [39,40,41],
}


def main():
    now = datetime.now(timezone.utc).isoformat()
    assert sha((REC / "CH03_COMPLETE_PROPOSAL_RECEIPT.json").read_bytes()) == BASE_RECEIPT_SHA
    assert sha((REC / "CH03_TAILS_SUPPLEMENT_RECEIPT.json").read_bytes()) == TAIL_RECEIPT_SHA
    frozen = js("records/CH03_COMPLETE_PROPOSAL_RECEIPT.json")
    tail = js("records/CH03_TAILS_SUPPLEMENT_RECEIPT.json")
    protected = {"records/CH03_COMPLETE_PROPOSAL_RECEIPT.json": BASE_RECEIPT_SHA,
                 "records/CH03_TAILS_SUPPLEMENT_RECEIPT.json": TAIL_RECEIPT_SHA}
    for receipt in [frozen, tail]:
        for name, digest in receipt["output_hashes"].items():
            path = "records/" + name
            assert sha((BASE / path).read_bytes()) == digest, path
            protected[path] = digest
    load("records/CH03_TAILS_SUPPLEMENT_REPORT.md")
    master = table("INVENTORY.tsv")
    master_by = {x["row_id"]: x for x in master}
    master_events = table("CHECK_EVENTS.tsv")
    load("records/INVENTORY_AMENDMENTS.jsonl")
    table("LIBRARY_LINKS.tsv")
    master_hashes = {k: INPUT_HASHES[k] for k in ["INVENTORY.tsv", "CHECK_EVENTS.tsv", "records/INVENTORY_AMENDMENTS.jsonl", "LIBRARY_LINKS.tsv"]}

    chapters = input_graph("chapters/03_chow_relations.tex")
    active_all = input_graph("TOME.tex")
    all_label_locations = defaultdict(list)
    for path in active_all:
        s = load(path)
        for m in re.finditer(r"\\label\{([^}]+)\}", strip_comments(s)):
            all_label_locations[m.group(1)].append(f"{path}:{s.count(chr(10),0,m.start())+1}")
    draft_path = "chapters/03_surface_zero_cycles.tex"
    assert draft_path not in active_all, "Global surface integration changed: requires a new explicit scope decision."
    draft_s = load(draft_path)
    draft_labels = {m.group(1): f"{draft_path}:{draft_s.count(chr(10),0,m.start())+1}"
                    for m in re.finditer(r"\\label\{([^}]+)\}", draft_s)}

    fam = {x["family_id"]: x for x in table("records/CH03_SCOPE_PART_DECISIONS.tsv")}
    supplement = table("records/CH03_TAILS_SUPPLEMENT_STATEMENTS.tsv")
    sup_by_label = {k: x for x in supplement for k in [x["label"]]+split(x["aliases"])}
    sup_joins = table("records/CH03_TAILS_SUPPLEMENT_OCCURRENCE_JOINS.tsv")
    sup_packets = table("records/CH03_TAILS_SUPPLEMENT_PACKET_JOINS.tsv")
    sup_methods = table("records/CH03_TAILS_SUPPLEMENT_METHODS.tsv")
    sup_corrections = table("records/CH03_TAILS_SUPPLEMENT_CORRECTIONS.tsv")
    sup_evidence = table("records/CH03_TAILS_SUPPLEMENT_EVIDENCE.tsv")
    sup_receipts = defaultdict(list)
    for x in supplement:
        for f in split(x["family_ids"]):
            sup_receipts[f].extend(split(x["evidence"]))
    pin_existing(EXT_RECEIPTS + GLOBAL_RECEIPTS)
    for f, (status, labels, boundary) in UPDATES.items():
        old = fam[f]
        old["frozen_mathematical_status"] = old["mathematical_status"]
        old["mathematical_status"] = status
        old["actual_labels"] = ";".join(x for x in labels if x in all_label_locations)
        old["actual_locators"] = ";".join(unique(y for x in labels for y in all_label_locations.get(x, [])))
        old["missing_intended_labels"] = ";".join(x for x in labels if x not in all_label_locations)
        old["remaining_boundary"] = boundary
        extra = EXT_RECEIPTS if f in {"CH03-F053", "CH03-F054", "CH03-F056"} else sup_receipts[f]
        if f in {"CH03-F060", "CH03-F061", "CH03-F062", "CH03-F063"}:
            extra += GLOBAL_RECEIPTS
        old["proof_or_primary_receipts"] = ";".join(unique(split(old["proof_or_primary_receipts"]) + extra))
        old["chapter_admission"] = "consolidated proposal only; root per-clause approval and final proof/layout gates remain"
    # Resolve the actual label of the finite six-operation result, without inventing an alias.
    f56 = fam["CH03-F056"]
    if f56["missing_intended_labels"]:
        previous = next(x for x in table("records/CH03_SCOPE_PART_DECISIONS.tsv") if x["family_id"] == "CH03-F056")
        exact = [x for x in split(previous["actual_labels"]) if x in all_label_locations]
        f56["actual_labels"] = ";".join(unique(exact + split(f56["actual_labels"])))
        f56["missing_intended_labels"] = ""
    family_rows = list(fam.values())
    tsv(PREFIX + "FAMILY_DECISIONS.tsv", family_rows)

    def joined_parts(families):
        return " | ".join(f + ": " + fam[f]["mathematical_status"] for f in families)

    def labels_for(families):
        return unique(x for f in families for x in split(fam[f]["actual_labels"]) if x in all_label_locations)

    def evidence_for(families):
        return unique(p for f in families for p in split(fam[f]["proof_or_primary_receipts"]))

    # Preserve all old occurrences verbatim in an immutable JSON field and add the
    # new decision separately.  Tail joins are linked by exact occurrence IDs.
    source_tables = [
        ("INDEX", "CH03_INDEX_ADMISSION_PROPOSAL.tsv", "row_id", "scope_parts"),
        ("IDEA", "CH03_IDEA_ADMISSION_PROPOSAL.tsv", "occurrence_id", "scope_families"),
        ("RESULT", "CH03_RESULT_ADMISSION_PROPOSAL.tsv", "occurrence_id", "scope_families"),
        ("LEAF", "CH03_LEAF_ADMISSION_PROPOSAL.tsv", "clause_id", None),
        ("TRANSFER", "CH03_TRANSFER_ADMISSION_PROPOSAL.tsv", "decision_id", "scope_families"),
    ]
    leaf_families = {x["clause_id"]: x["scope_families"] for x in table("records/research/CH03_MANUSCRIPT_SCOPE_JOINS.tsv")}
    occurrence_tables = {}
    all_occurrences = []
    for kind, name, key, family_key in source_tables:
        originals = table("records/" + name)
        rows = []
        for x in originals:
            families = split(x[family_key] if family_key else leaf_families[x[key]])
            changed = [f for f in families if f in UPDATES]
            labs = labels_for(families)
            original_primary = x.get("primary_printed_label", "")
            primary = original_primary if original_primary in all_label_locations and not changed else (labs[0] if labs else "not printed")
            # Individual manuscript decisions are stronger than a family summary.
            exact_decision = x.get("proposed_status", x.get("proposed_mathematical_status", x.get("current_clause_disposition", "")))
            decision = joined_parts(families) if changed else exact_decision
            if kind == "LEAF":
                decision = x["proposed_status"]
            tail_matches = [y for y in sup_joins if y["occurrence_id"] == x[key]]
            row = {
                "occurrence_type": kind, "occurrence_id": x[key],
                "source_id": x.get("source_id", ""),
                "source_record_sha256": x.get("source_record_sha256", x.get("original_statement_sha256", sha(dump(x)))),
                "exact_source_statement": x.get("exact_statement", x.get("statement", x.get("source_clause", ""))),
                "exact_source_example": x.get("example", ""),
                "original_record_json": dump(x),
                "frozen_proposal_file": "records/" + name,
                "scope_families": ";".join(families),
                "revised_parts": ";".join(changed),
                "proposed_mathematical_status": decision,
                "primary_printed_label": primary,
                "all_actual_labels": ";".join(labs),
                "actual_locators": ";".join(unique(y for l in labs for y in all_label_locations[l])),
                "exact_tail_join_records": dump(tail_matches),
                "recorded_evidence": ";".join(evidence_for(families)),
                "remaining_scope": " | ".join(f+": "+fam[f].get("remaining_boundary", "") for f in families if fam[f].get("remaining_boundary")) if changed else x.get("remaining_scope", ""),
                "individual_reason": x.get("row_specific_reason", x.get("individual_reason", x.get("exact_example_disposition", x.get("join_limit", "")))),
                "source_and_proof_limit": x.get("source_witness_limit", x.get("original_limit_preserved", "Original source occurrence and inherited status/checks remain exact; no proof pass inferred from this join.")),
                "admission": "proposal only; no master mutation; all original historical checks preserved",
            }
            rows.append(row)
        occurrence_tables[kind] = rows
        all_occurrences.extend(rows)
        tsv(PREFIX + kind + "_PROPOSAL.tsv", rows)

    # Exact canonical formal statements and the previously withheld argument
    # boundaries now have individual destinations.  This is not a new blind read.
    canonical = []
    for filename in ["CH03_FORMAL_STATEMENTS_ONLY.tsv", "CH03_ARGUMENT_BOUNDARIES.tsv"]:
        for x in table("records/research/" + filename):
            key = x["label"] or x["occurrence_id"]
            assert key in CANONICAL, key
            families = [f"CH03-F{n:03}" for n in CANONICAL[key]]
            src = WORK / x["source_file"]
            assert sha(src.read_bytes()) == x["source_sha256"], str(src)
            lines = src.read_text().splitlines()
            body = "\n".join(lines[int(x["start_line"])-1:int(x["end_line"])])
            canonical.append({
                **x, "exact_source_scope_body": body,
                "scope_families": ";".join(families),
                "current_labels": ";".join(labels_for(families)),
                "current_clause_disposition": joined_parts(families),
                "source_witness_limit": "Original canonical/body ranges pinned; source exposure retained. The C setup is recovered from the complete canonical source, not a truncated library field.",
                "not_omitted_but_open": " | ".join(fam[f]["mathematical_status"] for f in families if f in {"CH03-F037", "CH03-F038", "CH03-F071", "CH03-F072"}),
                "admission": "proposal only",
            })
    tsv(PREFIX + "CANONICAL_CLAUSES.tsv", canonical)

    # Known input occurrences: base atoms are preserved; semantic reuse is explicit.
    known = []
    base_known = table("records/CH03_KNOWN_ATOM_ADMISSION_PROPOSAL.tsv")
    for x in base_known:
        known.append({
            "atom_id": x["atom_id"], "origin_packet": "frozen core",
            "bibliography_keys": x["bibliography_keys"], "statement": x["statement"],
            "exact_primary_locator": x["exact_primary_locator"],
            "targets": x["printed_label"], "primary_receipts": x["primary_receipts"],
            "reading_limit": x["scope_limit"], "reuse_atom_id": "",
            "reuse_inventory_row": x["reused_inventory_row"],
            "source_ownership": x["source_ownership"],
            "status": x["proposed_status"], "input_integration": "core integrated use",
            "original_record_json": dump(x), "admission": "proposal only",
        })
    for x in table("records/CH03_TAILS_SUPPLEMENT_KNOWN_INPUTS.tsv"):
        known.append({
            "atom_id": x["supplement_atom_id"], "origin_packet": "frozen tails supplement",
            "bibliography_keys": x["bibliography_keys"], "statement": x["exact_statement"],
            "exact_primary_locator": x["exact_primary_locator"], "targets": x["printed_targets"],
            "primary_receipts": x["primary_receipts"], "reading_limit": x["proof_reading_limit"],
            "reuse_atom_id": x["reuse_frozen_known_atom"],
            "reuse_inventory_row": x["reuse_admitted_prior_row"] or x["reuse_frozen_proposed_row"],
            "source_ownership": x["source_ownership"], "status": "known, cited at the exact opened scope; no new full-proof audit inferred",
            "input_integration": "integrated Moretti/KS/local-Quot use", "original_record_json": dump(x), "admission": "proposal only",
        })

    def add_known(suffix, keys, statement, locator, targets, receipts, limit, reuse="", reuse_row="", integration="unintegrated global draft prerequisite", status="known at exact opened-primary scope; unintegrated use is not a printed admission"):
        known.append({"atom_id": "CONSOL-CH03-KNOWN:"+suffix, "origin_packet": "new consolidation",
                      "bibliography_keys": keys, "statement": statement, "exact_primary_locator": locator,
                      "targets": targets, "primary_receipts": receipts, "reading_limit": limit,
                      "reuse_atom_id": reuse, "reuse_inventory_row": reuse_row,
                      "source_ownership": "named other-author primary; actual opening attributed to the recorded reader",
                      "status": status, "input_integration": integration, "original_record_json": "", "admission": "proposal only"})

    extrec = "records/CH03_SUPER_KUMMER_EXTENSION_BIVARIANT_PRIMARY.json;records/CH03_POST09_FRAGMENT_INTEGRATION.json"
    ext_inputs = [
        ("nikulin-embedding", "CH03-Nikulin1980", "The stated even rank-six lattice embeds primitively into the K3 lattice when the complementary signature and discriminant-length inequalities hold.", "Theorem1.12.2 and Corollary1.12.3, original English p122, cached PDF", "No full earlier discriminant-form proof audit; direct download403, no local hash."),
        ("k3-period-and-polarized-family", "CH03-HuybrechtsK3Lectures2016", "K3 periods are realized and the specified polarized deformations preserve the prescribed line classes.", "Author PDF §6.2.4/Proposition6.2.8 pp107–108; §6.4.2 pp116–117; Theorem7.4.1 p134", "Author prepublication pagination; local statements and surrounding proofs only, not a whole-book audit."),
        ("hodge-isometry-chow-motive", "CH03-Huybrechts2019Isogenous", "A full-H2 rational Hodge isometry of projective K3 surfaces induces an isomorphism of rational Chow motives.", "arXiv1705.04063v4 Theorem0.2 p2; §§1–2 pp4–10 and Corollary1.4", "Quadratic isometry, not arbitrary Hodge isomorphism; full bounded local proof read by the named worker."),
        ("frobenius-motivic-torelli", "CH03-FuVial2021Torelli", "The stated K3 Hodge-isometry criterion gives the Frobenius Chow-motive isomorphism.", "Author15March2021 Corollary2 p3; complete proof §3.3 p17", "Exact rational quadratic scope; original paper version pinned in receipt."),
        ("ff-weil-fourfold-geometry", "CH03-FloccariFu2026Weil", "The pointwise and relative generalized-Kummer/Weil-fourfold construction supplies the single-fourfold geometric target, including the nonzero two-form argument.", "Published Theorem3.4 pp7–8; Theorem4.1 p9; Theorem4.5 pp10–11", "Exact geometry imported; this does not by itself prove the corrected incidence scalars or all-K3 assertions."),
        ("mrs-og6-double-cover", "CH03-MongardiRapagnettaSacca2018", "The stated K3[3] double-cover resolution and locally trivial deformation construction holds at its projective OG6 hypotheses.", "Proposition5.3 pp1002–1003, full local proof", "The all-singular-OG6 formulation is separately credited to FF Theorem4.1."),
    ]
    for suffix, key, statement, locator, limit in ext_inputs:
        add_known(suffix, key, statement, locator, "thm:ch03-super-kummer-rational-extension", extrec, limit, integration="integrated super-Kummer extension", status="known, cited at exact opened-primary scope")
    ff_source = WORK / "source/library/arXiv_2607.07528/main.tex"
    ff_source_sha = sha(ff_source.read_bytes())
    for suffix, statement, locator in [
        ("ff-super-kummer-97", "Every projective super-Kummer K3 has rational Chow motive in the thick tensor subcategory generated by one abelian fourfold of Weil type and discriminant one.", "Theorem9.7, supplied author TeX label thm:SuperKummerAbelianMotive, lines3079–3081; pinned arXiv2607.07528v1 p69 in the exact extension comparison"),
        ("ff-rational-criterion-98", "For a projective K3, an isometric rational quadratic embedding of its transcendental lattice into U_Q^2 plus <-1> plus <-b>, b a positive integer congruent to3 modulo4, implies the same single-fourfold motive conclusion.", "Corollary9.8, supplied author TeX label cor:K3withAbelianMotive, lines3088–3090; pinned v1 pp69–70 statement and proof in the extension comparison"),
    ]:
        add_known(suffix, "CH03-FloccariFu2026", statement, locator,
                  "thm:ch03-super-kummer-rational-extension", extrec+";records/CH03_INCIDENCE_COMPARISON_PRIMARY.json",
                  "Exact external statement, not a new project-owned theorem. Supplied primary SHA256 "+ff_source_sha+". Current proof repairs the documented local normalization and keeps the separate family/rational-embedding steps; no assertion that the external main conclusion is false.",
                  integration="integrated super-Kummer extension", status="known, cited; exact statement matched and current corrected proof separately recorded")
    add_known("ff-integral-super-kummer-characterization", "CH03-FloccariFu2026",
              "Projective super-Kummer K3 surfaces are characterized by the stated primitive integral transcendental embedding into U(2)^2 plus the displayed negative binary lattice; the numbered minimal-rank theorem separately identifies the non-split rank16 case and MRS double cover.",
              "Theorem9.4, supplied TeX3017–3021 (rank16 scope); unnumbered all-rank primitive-embedding paragraph between Theorem9.7 and Corollary9.8, TeX3083–3086, pinned v1 p69",
              "sec:ch03-super-kummer-extension", extrec,
              "Do not attribute the all-rank paragraph to the narrower numbered9.4 theorem. Supplied primary SHA256 "+ff_source_sha+"; exact statement and geometric antecedents read in the recorded extension comparison.",
              integration="integrated super-Kummer extension", status="known, cited at the exact numbered and unnumbered source scopes")
    add_known("witt-extension", "CH03-Huybrechts2019Isogenous",
              "An isometry of nondegenerate rational transcendental subspaces in the same full K3 quadratic space extends to an ambient rational isometry; algebraic orthogonal complements are of type(1,1), so the extension is Hodge.",
              "Motives of isogenous K3 surfaces, arXiv1705.04063v4 introduction p2, Witt equivalence; current elementary reflection proof in the extension comparison SectionD",
              "thm:ch03-super-kummer-rational-extension", extrec,
              "The opened primary states the equivalence; an explicit local reflection argument is also retained in the current proof. No unrecorded opening of Witt's original paper, and no arbitrary non-isometric Hodge-map extension claim.",
              integration="integrated super-Kummer extension", status="known, cited via the exact opened primary restatement; current elementary proof retained")

    root_receipt = "records/CH03_BLOCH_CLASSICAL_PRIMARY_ROOT_CONTINUATION.json"
    basic_receipt = "records/CH03_BLOCH_BASIC_PRIMARY_BIVARIANT_RECEIPTS.json"
    root_primary = js(root_receipt)
    basic_primary = js(basic_receipt)
    source_by_key = {x["key"]: x for x in root_primary["sources"]}
    global_inputs = [
        ("perfect-object-moduli", "CH03-BlochTV2007", "Geometricity and the specified tangent/perfect-complex moduli constructions at the recorded hypotheses.", "Theorem3.6 p422; Corollary3.17 pp431–432; Definition3.18/Corollary3.19 pp432–433; Corollary3.29 p440", "lem:ch03-surface-arrow"),
        ("derived-truncation-pot", "CH03-BlochSTV2011", "A quasi-smooth derived enhancement yields the stated perfect obstruction theory on its truncation.", "arXiv1102.1150v4 Proposition1.2 and Corollary1.3 p7, complete local proof", "lem:ch03-surface-arrow;prop:ch03-surface-quot-theory"),
        ("determinant-differential", "CH03-BlochSTV2011", "The differential of the determinant morphism is the trace map at the stated perfect-complex setup.", "Determinant construction and Proposition3.2 pp14–15, v4", "lem:ch03-surface-trace-surjectivity;prop:ch03-surface-quot-theory"),
        ("virtual-class-construction", "CH03-BlochBF1996", "A perfect obstruction theory with the stipulated resolution defines its intrinsic-cone virtual fundamental class.", "alg-geom/9601010v1 Definition4.4 p34; Definitions5.1–5.2 and Proposition5.3 pp37–38", "prop:ch03-surface-quot-theory"),
        ("fixed-pot-morphism", "CH03-BlochGP1997", "The fixed part of the equivariant perfect obstruction theory carries the compatible fixed-locus obstruction morphism.", "alg-geom/9708001v2 §1 Proposition1 and full fixed-morphism proof pp4–7, equation(8)", "lem:ch03-surface-fixed-map"),
        ("virtual-localization", "CH03-BlochGP1997", "Virtual localization holds under the global equivariant-embedding and two-term-presentation hypotheses.", "alg-geom/9708001v2 §3 complete localization proof pp9–13", "eq:ch03-surface-localization;thm:ch03-surface-chow-relation"),
        ("compatible-virtual-pullbacks", "CH03-BlochManolache2008", "Actual compatible triples of obstruction theories give the stated virtual-pullback compatibility and composition.", "0805.2065v2 Definition4.5 p28; Lemma4.7; Theorem4.8 pp29–32; Corollary4.9 p32", "lem:ch03-surface-relative-pullback;lem:ch03-surface-low-excess"),
        ("cosection-localization", "CH03-BlochKiemLi2010", "The virtual class localizes to the degeneracy locus of an obstruction-sheaf cosection under the stated construction.", "1007.3085v2 Theorem1.1/Proposition1.3 pp1–3; Definition2.3 and equation(2.1)", "lem:ch03-surface-canonical-sign"),
        ("cosection-negative-divisor", "CH03-BlochKiemLi2010", "In the opened rank-one local case the image line is O(-Z), giving the negative divisor multiplicity.", "1007.3085v2 Lemmas2.4–2.5 with local proofs pp4–5", "lem:ch03-surface-canonical-sign"),
        ("divisor-virtual-cosection", "CH03-BlochChangKiem2013", "The divisor obstruction theory and canonical-form cosection give the stipulated support/virtual-class formulas.", "Published §3.1 Theorem3.1 p1155; §3.2 pp1156–1157; Lemma3.2 p1157; Proposition3.3/Corollary3.4 p1158", "lem:ch03-surface-canonical-sign"),
        ("nested-hilbert-geometry", "CH03-BlochEGL1999", "The consecutive nested Hilbert scheme and residual-point projectivized-ideal description have the displayed dimensions and projection properties.", "math/9904095v1 Lemma1.1 p5, Lemma2.1 p6 and Proposition2.2 pp6–7", "lem:ch03-surface-nested"),
        ("nested-ideal-recurrence", "CH03-BlochEGL1999", "The nested universal ideal satisfies the exact residual-graph sequence; the associated ideal-class recurrence has a minus graph term.", "v1 exact sequences(3)–(6) pp4–5; Proposition3.1 p8 and displayed induction", "lem:ch03-surface-nested;lem:ch03-surface-marked-recursion"),
        ("numerical-egl-universality", "CH03-BlochEGL1999", "EGL's numerical integral recursion is a classical antecedent, not the two-output Chow-valued identity itself.", "v1 Proposition3.1 p8", "prop:ch03-surface-chow-universality"),
        ("cartwright-steger-invariants", "CH03-BlochCKY2014", "The specified Cartwright-Steger surface has K²=9,c2=3,chi(O)=1,pg=q=1.", "1412.4137v1 delivered PDF Theorem2 p6 and Lemma2 p7", "subsec:ch03-surface-rank-one"),
        ("bkl-low-kodaira", "CH03-BlochBKL1976", "For a smooth projective complex surface with pg=0 and Kodaira dimension below2, the integral Albanese kernel vanishes.", "Published p135 unnumbered main theorem; Proposition1/local proof pp135–138", "subsec:ch03-surface-reduction;cor:ch03-surface-pg-zero-albanese"),
        ("pgzero-general-type-reduction", "CH03-BlochPedriniWeibel2013", "The stated pg=0 general-type reduction has q=0 and 1<=K²<=9 at the minimal smooth projective complex surface hypotheses.", "Delivered author PDF Lemma1.3/proof and Remark1.3.1 p2; Lemma1.5 p3", "eq:ch03-surface-minimal-numbers;cor:ch03-surface-pg-zero-albanese"),
        ("surface-chow-kunneth", "CH03-BlochKMP2005", "The rational surface Chow-Kunneth decomposition separates the Picard, algebraic middle, transcendental and Albanese motives.", "July2005 author manuscript Propositions7.2.1 and7.2.3 pp12–15", "cor:ch03-surface-tate-consequences"),
        ("surface-albanese-t2-criterion", "CH03-BlochKMP2005", "The stated vanishing criterion identifies rational Albanese-kernel vanishing and the transcendental surface motive at the universal-domain hypotheses.", "Corollary7.4.9 pp26–27 with proof", "cor:ch03-surface-tate-consequences"),
        ("surface-kimura-criterion", "CH03-BlochKMP2005", "The exact pg=0 surface criterion gives Kimura finite-dimensionality from the vanishing transcendental motive under the stated field hypotheses.", "Theorem7.6.10 and Corollary7.6.11 pp39–40 with local proofs", "cor:ch03-surface-tate-consequences"),
        ("cs-bicanonical-embedding", "CH03-BlochBorisovYeung2018", "The explicit Cartwright-Steger surface has the stated2K embedding; hence K is ample.", "Author16-page version §6 pp14–15, Remark6.1", "subsec:ch03-surface-rank-one"),
    ]
    for suffix, key, statement, locator, targets in global_inputs:
        add_known(suffix, key, statement, locator, targets, root_receipt, source_by_key[key]["opened_scope"])

    bounded = [
        ("surface-family-perfection", "CH03-BlochSGA6Core1971", "A finitely presented base-flat sheaf on the smooth relative surface is relatively perfect and has the stated absolute amplitude; the quotient kernel has amplitude[-1,0].", "SGA6 III Corollary4.3.1 p252, Proposition4.4 p253; III4.6 pp254–256", "lem:ch03-surface-arrow"),
        ("perfect-pushforward-base-change", "CH03-BlochSGA6Core1971", "Perfect pushforward and derived base change apply at the proper/perfect and Tor-independent flat-product hypotheses actually used.", "SGA6 III4.8.1 p258; IV Proposition3.1.0 pp290–291", "prop:ch03-surface-auxiliary-fiber"),
        ("family-injection-flatness", "CH03-BlochEGAIV31966", "Fibrewise injections between the specified finite-presentation base-flat modules lift to injections with base-flat cokernel; the stated fibrewise flatness criterion applies.", "EGA IV.3 Proposition11.3.7 p135; Theorem11.3.10 pp138–139; Theorem11.3.1 p132", "lem:ch03-surface-rank-one-family;lem:ch03-surface-arrow"),
        ("perfect-finite-type-descent", "CH03-BlochStacksPerfectFamilies", "The exact relative-perfection and finite-presentation descent statements support the arbitrary classical-base family argument.", "Tags0DHV Lemma15.85.4;068X Lemma15.79.5;02JO Lemma10.168.1", "lem:ch03-surface-arrow"),
    ]
    for suffix, key, statement, locator, targets in bounded:
        add_known(suffix, key, statement, locator, targets, basic_receipt, "Bounded exact primary statement/local-proof opening by bivariant worker; no global surface or virtual-class proof certification.")

    # Exact reusable inputs, including implicit uses in the unintegrated draft.
    reuse_specs = [
        ("surface-roi-torsion", "BCE-Bloch1979", "Over C the torsion Albanese theorem removes residual integral degree-zero torsion when Alb=0.", "Theorem4.2 p119", "thm:ch03-surface-integral-degree", "records/CH02_CLASSICAL_SOURCES.tsv", "Known theorem already admitted; no new full-paper audit.", "", "LIT-CH02-32141f2d1d0c9994"),
        ("surface-chow-localization", "BCE-Stacks02RV", "The closed/open Chow localization sequence is right-exact, as used in the point-blowup CH0 argument.", "Tag02RV Lemma42.19.3", "subsec:ch03-surface-reduction", "records/CH02_CLASSICAL_SOURCES.tsv;records/CH02_PRIMARY_INPUT_FOLLOWUP.md", "No left-injectivity claim for the localization sequence.", "", "LIT-CH02-9fb1d8475f770480"),
        ("surface-integral-blowup", "BCE-Jiang2023", "Smooth-center integral Chow blowup decomposition supplies the CH0 invariance alternative.", "Theorem2.8 p1472; Theorem2.4(3) pp1470–1471", "subsec:ch03-surface-reduction", "records/CH02_EXTRA_PRIMARY_RECEIPTS.json", "Integral Chow statement; no unrecorded new original Fulton opening.", "SUP-CH03-TAIL-KNOWN:integral-blowup-reuse", "LIT-CH02-80b9776431714ac6"),
        ("surface-birational-factorization", "BCE-AKMW2002", "Characteristic-zero smooth projective birational maps factor through smooth-center blowups/blowdowns with projective intermediates.", "Theorem0.1.1 pp531–532; root opened531–533", "subsec:ch03-surface-reduction", "records/CH02_EXTRA_PRIMARY_RECEIPTS.json", "Prior exact theorem opening; full factorization proof not independently audited.", "", "LIT-CH02-af522278c381d054"),
        ("surface-weak-lefschetz", "BCE-Milnor1963", "A smooth sufficiently ample curve in a smooth projective complex surface induces the required H1 surjection in homology, hence cohomology injection.", "Section7 Corollary7.3 and proof pp40–41", "cor:ch03-surface-pg-zero-albanese", "records/CH02_EFFECTIVE_AND_POINTGROUP_PRIMARY_INPUTS.json", "Exact earlier integral weak-Lefschetz reading reused; not a fresh full-book audit.", "", "LIT-CH02-a36ecfd3cc3a606d"),
        ("surface-jacobian-albanese", "MilneAV", "The pointed Jacobian universal property and ample-curve H1 map give the surjection to Alb used to represent every Albanese point by a degree-zero curve divisor.", "Milne2008 I Proposition10.1 p42; I Theorem12.1 pp54–55; I18.2–18.5 pp72–73; III Corollary9.6 pp114–115", "cor:ch03-surface-pg-zero-albanese", "records/CH02_H1_INTEGRATION.json;records/CH02_H1_EXPOSED_REFEREE.json", "Known inputs plus short deduction; generation is obtained from the separate weak-Lefschetz input.", "", "LIT-CH02-c4cd588d2a46e150"),
        ("surface-exponential-pic", "BCE-Murre2010Lectures", "The exponential exact sequence and GAGA give Pic(X)=H2(X,Z) when H1(O)=H2(O)=0; the general integral(1,1) theorem is the recorded known antecedent.", "Theorem3.7 p18, full proof outline through exponential sequence and GAGA", "subsec:ch03-surface-nonrank;subsec:ch03-surface-rank-one", "records/CH02_LAST_CLASSICAL_OPENINGS.md", "Pic-isomorphism is the stated pg=q=0 exact-sequence consequence, not a general Picard isomorphism.", "", "LIT-CH02-4ae4e132c9681cad"),
        ("surface-grr", "BCE-BorelSerre1958", "Chow GRR is used only for the actual smooth source and target projections/graphs and for surface line-bundle RR.", "§1p97 and §7p113", "prop:ch03-surface-chow-universality;lem:ch03-surface-characteristic-vector", basic_receipt, "No singular-Quot-space GRR inferred; derived duals retained.", "CH03-KNOWN:grothendieck-riemann-roch", ""),
        ("surface-point-hilbert", "CH03-BlochFogarty1968", "Point Hilbert schemes of a nonsingular surface are smooth of dimension2n and connected at the stated hypothesis.", "Theorem2.4 p517; Lemma2.5 pp517–518", "lem:ch03-surface-point-obstruction", basic_receipt, "Projectivity is supplied separately by FGA.", "SUP-CH03-TAIL-KNOWN:point-Hilbert-smoothness", ""),
        ("surface-relative-duality", "CH03-BlochStacksRelativeDuality", "Relative smooth-proper surface duality gives the precise dual shift[-2] and base-change-compatible pairing.", "Tags0B6S,0G81,0BRT,0FVV; exact locators in bounded receipt", "lem:ch03-surface-point-obstruction;lem:ch03-surface-trace-surjectivity", basic_receipt, "Noetherian hypothesis in0BRT respected by base change from C via0B6S.", "SUP-CH03-TAIL-KNOWN:relative-Serre-duality", ""),
        ("surface-tautological-bundles", "CH03-BlochStacksFiniteFlatFamilies", "The universal finite-flat length family has finite locally free pushforward of a line bundle of the expected rank.", "Tags02LS Lemma37.44.1 and00NX Lemma10.78.2", "lem:ch03-surface-point-obstruction", basic_receipt, "Local algebra input only.", "SUP-CH03-TAIL-KNOWN:finite-flat-tautological-bundles", ""),
        ("surface-hilbert-projectivity", "BCE-FGA221;BCE-FGA221Erratum", "The fixed-polynomial projective Quot/Hilbert construction supplies the projective parameter spaces used.", "Theorems3.1–3.2 pp259–260 and exact erratum", "prop:ch03-surface-quot-theory;lem:ch03-surface-point-obstruction", basic_receipt, "Statement reread by bivariant worker, earlier longer proof/erratum reading separately attributed.", "SUP-CH03-TAIL-KNOWN:Hilbert-projectivity-reuse", "LIT-CH02-9be396ca527bbe62"),
        ("surface-hilbert-motive", "CH03-DeCataldoMigliorini2000", "The rational Hilbert-scheme motive decomposes into the stated partition quotient motives with Tate shifts and averaging projectors.", "Theorem6.2.1 and Remark6.2.2, author p18", "cor:ch03-surface-tate-consequences", "records/CH03_INCIDENCE_CLASSICAL_PRIMARY_RECEIPT.json", "Actual rational Chow-motive decomposition, not cohomological evidence alone.", "CH03-KNOWN:dcm-hilbert-motive", ""),
    ]
    for args in reuse_specs:
        add_known(*args)

    # Exact manual matches to the opened continuation, not a keyword classifier.
    residual_receipt = "records/CH03_BLOCH_RESIDUAL_PRIMARY_ROOT_CONTINUATION.json"
    js(residual_receipt)
    pd_receipt = "records/CH03_CONSOLIDATED_PRIMARY_READINGS.json"
    js(pd_receipt)
    add_known("surface-integral-poincare-duality", "CH03-Demailly2012",
              "For a closed orientable real four-manifold, the integral cup-product pairing on H2 modulo torsion is unimodular: the integral duality/UCT exact sequence has torsion kernel and surjects onto the integral dual.",
              "Demailly, Complex Analytic and Differential Geometry, author2012, IV Section16 Lemma16.5 and constructions16.6–16.12 pp248–250; Theorem16.13 p250; Corollary16.14 and Proposition16.17 p251",
              "lem:ch03-surface-characteristic-vector;subsec:ch03-surface-nonrank", pd_receipt,
              "Full displayed local statements/proofs pp248–251 opened by inventory19:54:36UTC after global exposure; prior general antecedents and the next-page continuation of Remark16.19 were not audited. This is integral unimodularity, not a new Hodge-index, characteristic-vector or global-surface proof.")
    implicit = [
        ("hodge-index-signature", "General-surface Hodge index/signature and negative-definite primitive space", "subsec:ch03-surface-nonrank;lem:ch03-surface-positive-pairing", "Huybrechts author K3Global Chapter1 Section2.1–2.2 pp9–11", "General smooth complete surface scope explicitly verified; author-PDF pagination, not inferred published pagination.", residual_receipt),
        ("kodaira-vanishing", "Kodaira vanishing for the ample line twists on smooth projective characteristic-zero surfaces", "subsec:ch03-surface-rank-one", "Huybrechts author K3Global Chapter2 Theorem1.8 p25", "The stated Kodaira–Ramanujam theorem is for general characteristic-zero surfaces; only its ample special case is used. Demailly's separately opened proof pp333–334 is optional and is not silently made a further required atom.", residual_receipt),
        ("nakai-moishezon", "Surface Nakai–Moishezon criterion at K²>0 and positive intersection with every curve", "subsec:ch03-surface-rank-one", "Huybrechts author K3Global Chapter8 Theorem1.2 p144, setup p143", "The printed statement explicitly covers any smooth projective surface; positivity hypotheses are still required.", residual_receipt),
        ("trivial-torus-equivariant-chow", "For the trivial Gm action, equivariant Chow is CH*(X²)[t], before inverting t", "eq:ch03-surface-equivariant-push;eq:ch03-surface-weight-exponent", "Edidin–Graham alg-geom/9508001v2, 3December1996, Section2 Definition1 p3 and Section3 Propositions1–2 p5; complete pp1–5 opened", "Rational, nonlocalized polynomial assertion; the adjacent character-ring arrow typo is separately recorded and is not a defect in Proposition2.", residual_receipt),
        ("unimodular-lattice-classification", "The indefinite unimodular lattice classification and even-signature divisibility at the displayed surface lattice", "lem:ch03-surface-characteristic-vector", "Huybrechts author Chapter14 Theorem1.1 p284 and Corollary1.3 p285", "Already opened by root in the13-input continuation; characteristicity is separately derived by surface RR, and integral unimodularity has its own exact Demailly input.", root_receipt),
    ]
    implicit_rows = []
    for suffix, statement, targets, locator, limit, exact_receipt in implicit:
        matches = [exact_receipt]
        row = {"input_id": suffix, "statement": statement, "targets": targets, "reported_exact_locator": locator,
               "matched_receipts": ";".join(matches), "status": "known, exact primary statement/source scope manually matched; bounded reading retained",
               "scope_limit": limit, "admission": "none"}
        implicit_rows.append(row)
        add_known("implicit-"+suffix,
                  "CH03-EdidinGraham1996" if suffix == "trivial-torus-equivariant-chow" else "CH03-HuybrechtsK3Lectures2016",
                  statement, locator, targets, ";".join(matches), limit,
                  status="known, exact opened primary matched; use remains within the unintegrated global draft")
    tsv(PREFIX + "IMPLICIT_INPUT_GATES.tsv", implicit_rows)

    # Exact actual locations and final atom identities; semantic reuses do not
    # create new master obligations.  Proof receipts, not an origin flag, are used.
    base_additions = table("records/CH03_ALL_ADDITIONS_PROPOSED.tsv")
    additions = [dict(x) for x in base_additions]
    base_addition_ids = {x["row_id"] for x in base_additions}
    existing_ids = set(master_by) | {x["row_id"] for x in additions}
    base_known_rows = {x["source_id"]: x["row_id"] for x in additions if x["source"] == "literature" or x["source_id"].startswith("CH03-KNOWN:")}
    atom_dest = {x["atom_id"]: x["reused_inventory_row"] or base_known_rows.get(x["atom_id"], "") for x in base_known}
    for x in known:
        labs = [a for a in split(x["targets"]) if a in all_label_locations]
        drafts = [a for a in split(x["targets"]) if a in draft_labels]
        x["actual_integrated_labels"] = ";".join(labs)
        x["actual_draft_labels"] = ";".join(drafts)
        x["primary_printed_label"] = labs[0] if labs else "not printed"
        x["actual_locators"] = ";".join(unique(v for k in labs for v in all_label_locations[k]) + [draft_labels[k] for k in drafts])
        x["receipt_hashes"] = dump(pin_existing(split(x["primary_receipts"])))
        x["missing_receipt_paths"] = ";".join(p for p in split(x["primary_receipts"]) if not (BASE/p).exists())
        reuse = x["reuse_inventory_row"] or atom_dest.get(x["reuse_atom_id"], "")
        if x["atom_id"] in atom_dest and atom_dest[x["atom_id"]]: reuse = atom_dest[x["atom_id"]]
        if reuse:
            x["proposed_inventory_destination"] = reuse
            x["new_master_obligation"] = "no; explicit exact reuse"
            atom_dest[x["atom_id"]] = reuse
            continue
        rid = "LIT-CH03-" + sha(x["atom_id"])[:16]
        assert rid not in existing_ids, rid
        existing_ids.add(rid)
        atom_dest[x["atom_id"]] = rid
        x["proposed_inventory_destination"] = rid
        x["new_master_obligation"] = "yes; bounded known-input atom proposed"
        additions.append({"row_id": rid, "source": "literature", "source_id": x["atom_id"], "kind": "known input",
                          "statement": x["statement"], "place": "Chapter3" if labs else "Chapter3 unintegrated global-draft prerequisite",
                          "printed_label": x["primary_printed_label"], "status": x["status"],
                          "checks": dump({"current_run_events": [], "recorded_primary_receipts": split(x["primary_receipts"]), "scope": x["reading_limit"], "admission": "proposed only"}),
                          "credited_to": x["bibliography_keys"]+"; "+x["exact_primary_locator"],
                          "reason": "Exact bounded external input, separate from the own-project deduction. "+x["reading_limit"]+" All target labels: "+x["targets"]})
    bibliography = load("TOME_references.bib")
    actual_bibkeys = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)", bibliography))
    for x in known:
        x["missing_bibliography_keys"] = ";".join(k for k in split(x["bibliography_keys"]) if k not in actual_bibkeys)
    tsv(PREFIX + "KNOWN_INPUTS.tsv", known)

    # Formal environments, with every integrated/draft body retained individually.
    core_env = table("records/CH03_CURRENT_STATEMENT_DESTINATIONS.tsv")
    core_by = {x["label"]: x for x in core_env}
    cur = [x for p in chapters for x in environments(p)]
    draft_env = environments(draft_path)
    formal_rows = []
    for x in cur + draft_env:
        integrated = x["source_file"] != draft_path
        core = core_by.get(x["label"])
        sup = sup_by_label.get(x["label"])
        matching_known = [k for k in known if x["label"] in split(k["targets"]) or any(a in split(k["targets"]) for a in split(x["aliases"]))]
        if not integrated:
            families = ["CH03-F062"] if x["label"] == "cor:ch03-surface-tate-consequences" else (["CH03-F061"] if x["label"] == "cor:ch03-surface-pg-zero-albanese" else ["CH03-F060", "CH03-F063"])
            status = "pending validation: complete exposed draft reconstruction only; not integrated, not admitted, no strict statement-only global reproof is asserted"
            ev = GLOBAL_RECEIPTS
            boundary = "This auxiliary is part of the unadmitted global chain; a full-source reading finding no defect is not an independent proof pass."
        elif sup:
            families = split(sup["family_ids"])
            status = sup["mathematical_classification"] + "; exact body and hypotheses retained; proposed admission only"
            ev = split(sup["evidence"])
            boundary = sup["exact_boundary"]
        elif x["source_file"] == "chapters/03_super_kummer_extension.tex":
            families = ["CH03-F053", "CH03-F054"]
            status = "proved at the exact printed hypotheses using the separately recorded known inputs; proposed admission only"
            ev = EXT_RECEIPTS
            boundary = "Projectivity, exact super-Kummer geometry and rational quadratic-embedding hypotheses remain; actual exposure recorded."
        elif core:
            families = split(core["scope_parts"])
            status = core["proposed_status"]
            ev = split(core["proof_primary_receipts"])
            boundary = core["source_exposure"]
        else:
            raise RuntimeError("Unmatched new formal environment: " + x["label"])
        if integrated and x["label"] in AUXILIARY_COMPLETIONS:
            ns, ev, status, boundary = AUXILIARY_COMPLETIONS[x["label"]]
            families = [f"CH03-F{n:03}" for n in ns]
            status += "; proposal only, not admitted"
            pin_existing(ev)
        if integrated and x["label"] in CURRENT_STATUS:
            status = CURRENT_STATUS[x["label"]]+"; proposal only, not admitted"
        if x["label"] == "thm:ch03-incidence-nonvanishing":
            boundary += " The separate projective-family and rational-quadratic extensions are now recorded at thm:ch03-super-kummer-rational-extension; they are not silently part of this finite six-operation theorem."
        dest = split(core["exact_inventory_destinations"]) if core else []
        # Early Moretti placeholders are not silently treated as destinations.
        dest = [d for d in dest if d in existing_ids]
        frozen_dest = list(dest)
        if x["label"] in CURRENT_DESTINATION_REPAIRS:
            dest = []
        if integrated and x["label"] in EXACT_KNOWN_ENVIRONMENTS:
            dest = [atom_dest[a] for a in EXACT_KNOWN_ENVIRONMENTS[x["label"]]]
        external = integrated and (x["label"].startswith("known:") and matching_known)
        if not dest and external:
            dest = unique(k["proposed_inventory_destination"] for k in matching_known)
        if not dest:
            rid = ("CUR-CH03-" if integrated else "DRAFT-CAND-CH03-") + sha("CONSOL:"+x["label"])[:16]
            assert rid not in existing_ids, rid
            existing_ids.add(rid)
            dest = [rid]
            additions.append({"row_id": rid, "source": x["source_file"]+":"+x["lines"],
                              "source_id": "CH03-CONSOLIDATED-CURRENT:"+x["label"], "kind": x["kind"],
                              "statement": x["current_body"], "place": "Chapter3" if integrated else "Chapter3 global surface draft, not input",
                              "printed_label": x["label"] if integrated else "not printed", "status": status,
                              "checks": dump({"current_run_events": [], "recorded_evidence": ev, "actual_exposure_limit": boundary, "admission": "proposed only"}),
                              "credited_to": "Actual named authors/workers and settings in the pinned records; own-project result where indicated, not a known-literature reclassification",
                              "reason": "Exact current environment at body SHA"+x["body_sha256"]+". "+boundary+" Other labels: "+x["aliases"]})
        if x["label"] in AUXILIARY_COMPLETIONS and not x["label"].startswith("known:"):
            for a in additions:
                if a["row_id"] in dest:
                    a["status"] = status
                    c = json.loads(a["checks"])
                    c["recorded_evidence"] = ev
                    c["actual_exposure_limit"] = boundary
                    c["consolidated_decision"] = "Frozen undecided current auxiliary now joined to its exact existing proof/review receipts; no new proof event."
                    a["checks"] = dump(c)
                    a["reason"] += " Exact current auxiliary disposition: "+status+" "+boundary
        formal_rows.append({**x, "integration_state": "input by TOME.tex; not yet admitted" if integrated else "draft only; absent from TOME input graph",
                            "scope_families": ";".join(families), "mathematical_status": status,
                            "evidence": ";".join(ev), "actual_exposure_and_boundary": boundary,
                            "frozen_body_sha256": core["body_sha256"] if core else "",
                            "body_changed_since_frozen": str(bool(core and core["body_sha256"] != x["body_sha256"])).lower(),
                            "exact_inventory_destinations": ";".join(dest),
                            "frozen_inventory_destinations_preserved": ";".join(frozen_dest),
                            "prerequisite_inventory_destinations": ";".join(unique(k["proposed_inventory_destination"] for k in matching_known if k["proposed_inventory_destination"] not in dest)),
                            "destination_correction": "New exact current-statement row; prior literature destinations retained as prerequisites, not asserted to be the full statement" if x["label"] in CURRENT_DESTINATION_REPAIRS else ("Exact external statement atoms selected; nearby prerequisites remain separate" if x["label"] in EXACT_KNOWN_ENVIRONMENTS else ("Frozen undecided auxiliary now has an exact existing-receipt decision" if x["label"] in AUXILIARY_COMPLETIONS else "")),
                            "primary_printed_label": x["label"] if integrated else "not printed",
                            "admission": "proposal only"})
    tsv(PREFIX + "FORMAL_ENVIRONMENTS.tsv", formal_rows)

    # Clause-specific global gates include material not packaged in environments.
    global_clauses = [
        ("GLOBAL-DEGREE", "CH03-F060", "thm:ch03-surface-integral-degree", "Integral degree isomorphism for all smooth projective complex pg=q=0 surfaces", "Global theorem pending strict proof/approval gate; no exposed-no-defect promotion."),
        ("GLOBAL-ALB", "CH03-F061", "cor:ch03-surface-pg-zero-albanese", "Integral Albanese isomorphism for pg=0, including irregular/non-general-type branch", "Known BKL case separated; regular general-type theorem remains a dependency."),
        ("GLOBAL-ARROW", "CH03-F060", "lem:ch03-surface-arrow", "Arbitrary-classical-base derived perfect-arrow enhancement, Quot truncation and actual tangent maps", "Exact primary prerequisites closed at their bounded scope; global map construction is own mathematics awaiting validation."),
        ("GLOBAL-TRACE", "CH03-F060", "lem:ch03-surface-trace-surjectivity", "Trace surjectivity for pg=0 and the stated ample auxiliary inequality", "Two separate surface settings; q=1 auxiliary is not substituted into the regular theory."),
        ("GLOBAL-DET", "CH03-F060", "prop:ch03-surface-quot-theory", "Actual determinant-fixed enhancement, virtual dimension and equivariant resolution/embedding", "K-class equality alone does not establish a map of obstruction theories."),
        ("GLOBAL-FIXED", "CH03-F060", "lem:ch03-surface-fixed-map", "Compatible fixed-part morphism and moving Ext complexes", "Virtual-localization theorem is known; compatibility in this own construction remains part of its proof gate."),
        ("GLOBAL-RANKONE-FAMILY", "CH03-F060", "lem:ch03-surface-rank-one-family", "Rank-one kernel L(-C)I_Z, finite flat Z and arbitrary-base functoriality", "Finite-presentation and flatness hypotheses explicit; no regularity of arbitrary parameter base."),
        ("GLOBAL-OBSTRUCTION", "CH03-F060", "lem:ch03-surface-point-obstruction", "Point-Hilbert obstruction decomposition and actual smooth Euler operation", "Derived shift and ideal minus sign separated; Fogarty/FGA/duality are bounded known inputs."),
        ("GLOBAL-PULLBACK", "CH03-F060", "lem:ch03-surface-relative-pullback", "Compatible relative determinant pullback", "Actual compatible morphisms, not just virtual rank or K-class comparison."),
        ("GLOBAL-LOW-EXCESS", "CH03-F060", "lem:ch03-surface-low-excess", "Low point-excess Euler factor as a map of theories", "Depends on the actual divisor/point theory comparison."),
        ("GLOBAL-COSECTION", "CH03-F060", "lem:ch03-surface-canonical-sign", "Canonical divisor localized support and coefficient -s with s>0", "Do not replace unknown positive order s by1; source negative divisor sign retained."),
        ("GLOBAL-FIBERS", "CH03-F060", "prop:ch03-surface-auxiliary-fiber", "Actual auxiliary high-fibre restriction with outer1 and middle-s multipliers", "No replacement of Picard-family integral by numerical substitution."),
        ("GLOBAL-EQUIVARIANT", "CH03-F060", "eq:ch03-surface-equivariant-push", "Nonlocalized two-output equivariant push and absent negative power", "Trivial-action polynomial formula and virtual localization need separate known-input matches."),
        ("GLOBAL-EULER", "CH03-F060;CH03-F063", "eq:ch03-surface-moving-ratio", "Complete fixed/moving Euler ratio and the unnormalized determinant hyperplane h", "Ext denominator, all weights and correct ideal/Serre signs retained."),
        ("GLOBAL-INSERTION", "CH03-F060;CH03-F063", "eq:ch03-surface-insertion", "Full two-output J insertion and coefficient extraction rule", "Orthogonality may simplify a later pairing; it does not erase divisor terms from the original J."),
        ("GLOBAL-NESTED", "CH03-F060", "lem:ch03-surface-nested", "Residual-graph exact sequence and consecutive nested pushdown", "EGL v1 plus-sign error corrected; published2001 version not claimed opened."),
        ("GLOBAL-MARKED", "CH03-F060", "lem:ch03-surface-marked-recursion", "Recursion retaining both output factors in rational Chow", "Numerical EGL universality alone does not establish this own Chow-valued extension."),
        ("GLOBAL-UNIVERSAL", "CH03-F060", "prop:ch03-surface-chow-universality", "Specified formal diagonal coefficient and external-product remainder, with numerical invariance", "Coefficient is defined by the fixed recursion, not a nonunique decomposition on a single surface."),
        ("GLOBAL-RELATION", "CH03-F060", "thm:ch03-surface-chow-relation", "Actual two-output Chow relation 0=c Delta+external products", "Cohomological or degree-only identities do not suffice; global construction gate retained."),
        ("GLOBAL-LATTICE", "CH03-F060;CH03-F063", "lem:ch03-surface-characteristic-vector", "Characteristic unimodular lattice, explicit negative-unit/isotropic line and blowup normalization", "Lattice classification is a known input; descent/reflection and actual line lifting are own deductions."),
        ("GLOBAL-EFFECTIVITY", "CH03-F060;CH03-F063", "lem:ch03-surface-positive-pairing", "Canonical pairing bound on actual effective pairs after blowups", "No false nefness assumption on the blown-up canonical class."),
        ("LOWK-DATA", "CH03-F063", "eq:ch03-surface-nonrank-data", "For1<=k<=5, (d,p)=(4,0) at1 and(3,k-2) otherwise; v=2d>p+2", "Exact inherited draft1081–1085 clause is present in global draft, not printed local Quot section."),
        ("LOWK-SURVIVORS", "CH03-F063", "eq:ch03-surface-nonrank-survivors", "Detected pairs satisfy KH=H²=k+1,N=0,m_H=0,m_T=p", "Inequalities and parity proof are in the unintegrated draft; no promotion from finite table checks."),
        ("LOWK-POSITIVITY", "CH03-F060;CH03-F063", "eq:ch03-surface-nonrank-positive", "Actual effective pair exists and yields strictly positive selected diagonal coefficient", "Retain effectivity and nonempty sum; arithmetic choices alone do not close this gate."),
        ("RANKONE-TABLE", "CH03-F063", "subsec:ch03-surface-rank-one", "Full k9 table a0–9, excluded virtual dimensions and zero-length connected terms", "Present in the unintegrated body; c_mid local6/12 is separately reviewed and integrated."),
        ("RANKONE-TORSION", "CH03-F060", "eq:ch03-surface-target-coefficient", "Finite torsion twists yield c=c_out+tau_X c_mid", "Kodaira/Nakai/Pic inputs and actual effective torsion twists retained."),
        ("AUXILIARY-TRANSFER", "CH03-F060", "eq:ch03-surface-auxiliary-coefficient", "Cartwright-Steger auxiliary gives c_out=s c_mid, s>0", "Uses actual fixed-fibre restriction before universal numerical coefficient transfer."),
        ("RANKONE-POSITIVE", "CH03-F060;CH03-F063", "eq:ch03-surface-rank-one-positive", "c_mid=12 and c=12(s+tau_X)>0", "Integrated conditional local calculation does not by itself certify its global identification here."),
        ("INTEGRAL-CLOSURE", "CH03-F060;CH03-F061", "subsec:ch03-surface-integral-closure", "Rational degree-zero vanishing plus exact torsion Albanese theorem gives integral conclusions", "Conditional on the global Chow relation/nonzero coefficient, not cohomological vanishing."),
        ("MOTIVIC-T2", "CH03-F062", "cor:ch03-surface-tate-consequences", "pg0: t2=0 and Kimura finite-dimensionality", "KMP universal-domain hypothesis retained; global zero-cycle theorem remains pending."),
        ("MOTIVIC-TATE", "CH03-F062", "cor:ch03-surface-tate-consequences", "Additionalq0: pure-Tate h(S), powers and Hilbert schemes; all rational cycle maps and odd-cohomology consequence", "Explicit q0 qualifier required; averaging projector and DCM motive formula are actual Chow inputs."),
    ]
    gate_rows = []
    for gid, fs, label, scope, limit in global_clauses:
        gate_rows.append({"gate_id": gid, "scope_families": fs, "exact_clause": scope, "draft_label": label,
                          "actual_draft_locator": draft_labels.get(label, "MISSING"),
                          "integration": "not printed: global draft is not input", "mathematical_disposition": "pending global proof validation/admission; complete exposed reconstruction exists",
                          "exact_limit": limit, "evidence": ";".join(GLOBAL_RECEIPTS), "admission": "none"})
    for gid, fs, label, scope, limit in [
        ("K3-ALL-MOTIVE", "CH03-F037;CH03-F038", "thm:ch03-k3-determinant", "Universal K3 finite-dimensionality/all-power vanishing", "Equivalence and stable ranges are proved; general assertion remains an open question, not omitted prose."),
        ("PAIR-CLASSIFICATION", "CH03-F071;CH03-F072", "sec:ch03-unresolved", "Classify arbitrary pairs(X,o) and decide arbitrary Chow equalities from finite tests", "Finite criteria are proved with their exact coefficient/parity scope; unrestricted classification and effective Chow evaluation remain open."),
        ("KS-EXISTENCE", "CH03-F057;CH03-F058;CH03-F059", "conditional:ch03-kuga-satake-all-degrees", "Initial actual input/cover in every required polarized component", "A premise of the proved conditional statements, not an omitted theorem asserted unconditionally."),
        ("MANUSCRIPT-BLANK", "CH03-F076", "sec:ch03-diagonal-graphs", "11/053 empty Relations heading,11/057 cancellation/deleted symbol/final fragment", "Documentary limits preserved in30 exact paired clauses; no absent identity or continuation reconstructed."),
        ("MORETTI-EXTERNAL-BOUNDARY", "CH03-F048;CH03-F049;CH03-F051", "known:ch03-moretti-explicit-degrees", "External-source extra coprime-degree series and model changes", "Not imported solely by opening the paper; the exact IDEA Pell/square formulas and two primitive nodal series are separately placed. This is a scope boundary, not an invented new canonical obligation."),
        ("FINAL-ADMISSION", "", "ch:chow-relations", "Root exact occurrence approval, latest blind/exposed reviews, final dual layout and library backlink insertion", "No mathematical or documentary census performs this gate automatically."),
    ]:
        gate_rows.append({"gate_id": gid, "scope_families": fs, "exact_clause": scope, "draft_label": label,
                          "actual_draft_locator": ";".join(all_label_locations.get(label, [])),
                          "integration": "integrated scope boundary" if label in all_label_locations else "documentary boundary",
                          "mathematical_disposition": "open/conditional/documentary as explicitly stated", "exact_limit": limit,
                          "evidence": "records/CH03_CONSOLIDATED_CANONICAL_CLAUSES.tsv;records/CH03_CONSOLIDATED_LEAF_PROPOSAL.tsv", "admission": "none"})
    tsv(PREFIX + "REMAINING_GATES.tsv", gate_rows)

    # All actual historical/current events and original118 proposed events are
    # preserved. New entries import actual saved evidence at its stated scope.
    events = table("records/CH03_CHECK_EVENTS_PROPOSED.tsv")
    event_fields = list(events[0])
    initial_event_ids = {x["event_id"] for x in events}
    master_event_ids = {x["event_id"] for x in master_events}
    new_event_by_record = {}
    event_specs = [
        ("extension-primary-comparison", EXT_RECEIPTS, "current full extension derivation and exposed primary comparison", "Recorded fixed-exterior specialization, pointwise fourfold retraction and exact rational-embedding proof;14positive/8negative controls are finite controls, not a separate geometry proof."),
        ("tail-methods", ["records/CH03_TAILS_SUPPLEMENT_METHODS.tsv", "records/CH03_TAILS_SUPPLEMENT_EVIDENCE.tsv"], "documentary import of exact existing method receipts", "Fourteen distinct Moretti, local Quot and conditional KS methods retained, with their actual first-save/exposed chronology; no new proof performed by this import."),
        ("surface-exposed-draft", ["records/CH03_BLOCH_GLOBAL_ROOT_FULL_DRAFT_READ.json", "records/CH03_BLOCH_ROOT_FRESH_RECONSTRUCTION_READ.json"], "exposed full-draft reading receipt", "Root reports no surviving internal contradiction in the complete reconstruction; strict statement-only global reproof is absent and global theorem remains unadmitted/unintegrated."),
        ("surface-classical-inputs", [root_receipt, basic_receipt], "bounded primary-source opening receipt import", "Thirteen root sources and six-key bounded foundation audit are retained at exact statement/local-proof scopes; this does not establish the own-project global theorem."),
        ("surface-residual-inputs", [residual_receipt, pd_receipt], "bounded residual-primary reading receipt import", "Exact general-surface Hodge index, Kodaira, Nakai, trivial-torus polynomial equivariant Chow and integral Poincare duality inputs are matched; each opening's actual reader, date and proof limit remains in the receipts, with no global-proof promotion."),
        ("surface-foundation-integration", ["records/CH03_SURFACE_FOUNDATION_ROOT_INTEGRATION.json"], "bounded source/precision integration receipt import", "Root's19:54 foundation citations, explicit q=0 qualifier, Moretti rank-one/ample hypotheses and proof-mechanism outlines are recorded against exact before/after hashes; global draft remains unintegrated and unadmitted."),
        ("surface-blind-attempt-unsuccessful", ["records/derivations/ch03_blind_surface_final_exposure_receipt_2026-12-05.json", "records/CH03_BLIND_SURFACE_FINAL_ROOT_READ.json"], "unsuccessful strict statement-only attempt receipt import", "The19:41:20 independent first attempt did not re-prove the global degree/Albanese theorems. Its conditional reductions and negative controls are retained without converting them into a theorem pass; the root subsequently read the full725-line attempt."),
    ]
    for suffix, paths, typ, outcome in event_specs:
        existing_paths = [p for p in paths if (BASE/p).exists()]
        eid = "TOME-II-B-CH03-CONSOL-"+suffix
        assert eid not in initial_event_ids | master_event_ids
        event = {k: "" for k in event_fields}
        event.update(event_id=eid, statement_id="CH03-CONSOLIDATED:"+suffix, date=now,
                     who=SETTINGS+"; documentary importer /root/inventory; original actors remain in the pinned receipts",
                     type=typ, outcome=outcome, record=";".join(existing_paths),
                     provenance="Receipt import at consolidation time, not the original proof date or a new proof check. Exact original dates, actors, settings, exposure and source limits remain in the linked records.",
                     source_ids=";".join(f for f in UPDATES if (suffix.startswith("surface") and f in {"CH03-F060","CH03-F061","CH03-F062","CH03-F063"}) or (suffix.startswith("extension") and f in {"CH03-F053","CH03-F054"})))
        events.append(event)
        for p in existing_paths: new_event_by_record[p] = eid
    tsv(PREFIX + "CHECK_EVENTS_PROPOSED.tsv", events, event_fields)

    # Attach only actual existing/proposed events whose exact record paths are
    # already evidence for this new row.  This does not invent a check by label.
    record_events = defaultdict(list)
    for e in master_events + events:
        for p in split(e.get("record", "")):
            record_events[p].append(e["event_id"])
    for a in additions:
        c = json.loads(a["checks"])
        if a["row_id"] in base_addition_ids and not c.get("consolidated_decision"):
            continue
        paths = c.get("recorded_evidence", c.get("recorded_primary_receipts", []))
        c["current_run_events"] = unique(c.get("current_run_events", [])+[e for p in paths for e in record_events.get(p, [])])
        c["event_link_limit"] = "Exact receipt-path links only; a documentary import is not a new proof check. First-save, exposed, bounded-primary and unsuccessful outcomes remain distinct in the linked events."
        a["checks"] = dump(c)

    amendments = [json.loads(x) for x in load("records/CH03_COMPLETE_AMENDMENTS_PROPOSED.jsonl").splitlines() if x.strip()]
    occurrence_by = {x["occurrence_id"]: x for x in occurrence_tables["INDEX"]}
    for a in amendments:
        old = master_by[a["row_id"]]
        assert sha(dump(old)) == a["expected_before_record_sha256"], a["row_id"]
        decision = occurrence_by[a["row_id"]]
        if decision["revised_parts"]:
            a["set"]["status"] = decision["proposed_mathematical_status"]
            a["set"]["printed_label"] = decision["primary_printed_label"]
            a["set"]["reason"] += " Consolidated exact tail clauses: "+decision["proposed_mathematical_status"]+" Remaining boundaries: "+decision["remaining_scope"]+" All actual labels: "+decision["all_actual_labels"]
            a["all_labels_annex"] = decision["all_actual_labels"]
            checks = json.loads(a["set"]["checks"])
            checks["consolidated_receipt_paths"] = split(decision["recorded_evidence"])
            checks["consolidated_exposure_limit"] = "No inherited event promoted; global surface draft is unintegrated and unadmitted. These are exact documentary joins to actual saved current records."
            checks["current_run_events"] = unique(checks.get("current_run_events", []) + [new_event_by_record[p] for p in split(decision["recorded_evidence"]) if p in new_event_by_record])
            a["set"]["checks"] = dump(checks)
        a["consolidated_proposal"] = "records/CH03_CONSOLIDATED_RECEIPT.json"
        a["mathematical_approval"] = "not applied; requires root exact approval of this consolidation"
    write(PREFIX + "AMENDMENTS_PROPOSED.jsonl", "".join(dump(x)+"\n" for x in amendments))
    tsv(PREFIX + "ADDITIONS_PROPOSED.tsv", additions, list(master[0]))

    library = table("records/CH03_LIBRARY_BACKLINKS_PROPOSED.tsv")
    aux = load("TOME.aux")
    observed_aux = {m.group(1):(m.group(2),m.group(3)) for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}", aux)}
    for x in library:
        families = split(x["scope_families"])
        labs = labels_for(families)
        original_primary = x["primary_proposed_label"]
        label = original_primary if original_primary in all_label_locations else (labs[0] if labs else "not printed")
        x["frozen_record_json"] = dump(x)
        x["primary_proposed_label"] = label
        x["all_scope_labels"] = ";".join(unique(split(x["all_scope_labels"]) + labs))
        x["current_label_locator"] = ";".join(all_label_locations.get(label, []))
        x["observed_aux_theorem_number"], x["observed_aux_page"] = observed_aux.get(label, ("", ""))
        x["aux_snapshot_sha256"] = INPUT_HASHES["TOME.aux"]
        x["final_aux_gate"] = "Observed snapshot only; final root-approved build/link insertion remains required."
        x["admission"] = "proposal only; exact original source/survivor chain unchanged"
    tsv(PREFIX + "LIBRARY_BACKLINKS_PROPOSED.tsv", library)

    methods = table("records/CH03_METHODS_AND_EVIDENCE.tsv")
    method_rows = [{"origin_packet":"frozen core", "method_id":x["evidence_group"], "exact_original_record_json":dump(x), "status":"actual recorded method/exposure unchanged"} for x in methods]
    method_rows += [{"origin_packet":"frozen tail supplement", "method_id":x["method_id"], "exact_original_record_json":dump(x), "status":"actual recorded method/exposure unchanged"} for x in sup_methods]
    method_rows += [{"origin_packet":"new consolidation", "method_id":"EXTENSION-EXTERIOR-AND-POINTWISE", "exact_original_record_json":dump(pin_existing(EXT_RECEIPTS)), "status":"Fixed exterior-specialization and pointwise polarized/nilpotent retraction retained before rational-lattice/period/Witt/isogeny passage; actual prior exposures explicit."},
                    {"origin_packet":"new consolidation", "method_id":"GLOBAL-EXPOSED-NOT-BLIND", "exact_original_record_json":dump(pin_existing(GLOBAL_RECEIPTS)), "status":"Complete post-exposure reconstruction exists; both earlier partial first attempts and the final19:41:20 strict statement-only attempt did not prove the global main theorem. Bibliographic/foundation closure is separate. No validation promotion."}]
    tsv(PREFIX + "METHODS_AND_EXPOSURE.tsv", method_rows)
    tsv(PREFIX + "TAIL_CORRECTIONS_RETAINED.tsv", sup_corrections)
    tsv(PREFIX + "TAIL_PACKET_JOINS_RETAINED.tsv", sup_packets)
    corrections = []
    for label, scope in CURRENT_DESTINATION_REPAIRS.items():
        x = next(x for x in formal_rows if x["label"] == label)
        corrections.append({"correction_id":"DESTINATION:"+label, "type":"documentary exact-statement destination", "previous_scope":x["frozen_inventory_destinations_preserved"], "corrected_scope":x["exact_inventory_destinations"]+"; "+scope, "evidence":x["evidence"], "limit":"No mathematical change, no old packet mutation; the prerequisite rows remain valid at their own scope."})
    for label, (_, ev, status, boundary) in AUXILIARY_COMPLETIONS.items():
        corrections.append({"correction_id":"AUXILIARY:"+label, "type":"exact existing-receipt decision of frozen undecided auxiliary", "previous_scope":"Frozen current-statement census required a separate exact decision", "corrected_scope":status, "evidence":";".join(ev), "limit":boundary+" No new proof or old packet mutation."})
    corrections += [
        {"correction_id":"EGL-V1-IDEAL-SIGN", "type":"external source sign", "previous_scope":"Opened EGLv1 ideal-class recurrence has a plus residual-graph term", "corrected_scope":"The actual exact ideal sequence gives a minus graph term; retain the distinct two-output Chow extension as own work", "evidence":root_receipt, "limit":"Specified arXivv1 only; no unrecorded claim about the final2001 publication."},
        {"correction_id":"CHANG-KIEM-DIVISOR-VDIM", "type":"external printed factor", "previous_scope":"Opened divisor virtual-dimension display omits the factor1/2", "corrected_scope":"Use the Riemann–Roch virtual dimension with factor1/2", "evidence":root_receipt, "limit":"Local displayed formula correction; not a claim that the source's main theorem fails."},
        {"correction_id":"EDIDIN-GRAHAM-CHARACTER-ARROW", "type":"external adjacent typographical arrow", "previous_scope":"Section3p5 adjacent symmetric-character-ring arrow is reversed", "corrected_scope":"For f:T→S, character pullback induces Sym(S-hat)→Sym(T-hat); t↦(t,1) sends x↦t,y↦0", "evidence":residual_receipt, "limit":"The preceding character pullback and following R_S→R_T are correct; Proposition2 polynomial formula is unaffected. No claim about another edition."},
        {"correction_id":"GLOBAL-TATE-Q0", "type":"draft scope precision applied", "previous_scope":"Power/Hilbert pure-Tate sentence did not repeat q=0 locally", "corrected_scope":"The current unintegrated draft explicitly imposes q=0 for pure-Tate powers/Hilbert motives", "evidence":"records/CH03_SURFACE_FOUNDATION_ROOT_INTEGRATION.json", "limit":"The global antecedent remains unadmitted; this precision does not establish it."},
        {"correction_id":"MORETTI-RANK-ONE-AMPLE", "type":"integrated scope repetition applied", "previous_scope":"Frozen supplement requested the rank-one and ample hypotheses repeated by the degree formulas", "corrected_scope":"Current Moretti text repeats complex projective K3, Pic(S)=Z L and L ample at the explicit-degree subsection", "evidence":"records/CH03_SURFACE_FOUNDATION_ROOT_INTEGRATION.json", "limit":"No formula or proof-method change; the old supplement remains an immutable historical snapshot."},
    ]
    tsv(PREFIX + "CORRECTIONS.tsv", corrections)

    # Mechanical invariants are not mathematical certification.
    assert len({x["row_id"] for x in additions}) == len(additions)
    assert not (set(master_by) & {x["row_id"] for x in additions})
    assert len({x["event_id"] for x in events}) == len(events)
    assert not (master_event_ids & {x["event_id"] for x in events})
    assert {x["event_id"] for x in events[:len(initial_event_ids)]} == initial_event_ids
    assert events[:len(initial_event_ids)] == table("records/CH03_CHECK_EVENTS_PROPOSED.tsv")
    assert all(x["primary_printed_label"] == "not printed" for x in formal_rows if x["integration_state"].startswith("draft"))
    assert all(x["evidence"] for x in formal_rows if x["integration_state"].startswith("input"))
    assert all("requires separate exact" not in x["mathematical_status"] for x in formal_rows if x["integration_state"].startswith("input"))
    assert all(d in existing_ids for x in formal_rows for d in split(x["exact_inventory_destinations"]))
    assert all(x["actual_draft_locator"] not in {"", "MISSING"} for x in gate_rows[:len(global_clauses)])
    assert all(not x["missing_receipt_paths"] and not x["missing_bibliography_keys"] for x in known)
    assert all(";" not in x["printed_label"] for x in additions)
    assert all(x["printed_label"] == "not printed" or x["printed_label"] in all_label_locations for x in additions)
    assert len(canonical) == 50 and len(occurrence_tables["LEAF"]) == 30
    assert len(occurrence_tables["IDEA"]) == 51 and len(occurrence_tables["RESULT"]) == 184
    for path, digest in protected.items():
        assert sha((BASE/path).read_bytes()) == digest, "Protected packet changed: "+path
    for path, digest in master_hashes.items():
        assert sha((BASE/path).read_bytes()) == digest, "Master changed while consolidating: "+path
    for path in unique(chapters + ["TOME.tex", draft_path, "TOME_references.bib", "TOME.aux"]):
        assert sha((BASE/path).read_bytes()) == INPUT_HASHES[path], "Current snapshot changed during generation: "+path
    verification = {
        "saved_utc":now,
        "scope":"Documentary integrity and exact reviewed joins only; these tests do not certify mathematical truth",
        "protected_original_proposals_unchanged":True,
        "masters_and_event_bytes_unchanged":True,
        "original_118_proposed_event_records_equal":True,
        "unique_noncolliding_new_row_and_event_ids":True,
        "every_current_environment_has_exact_destination_and_evidence":True,
        "all_19_global_environments_not_printed":True,
        "all_31_global_clause_locators_exist":True,
        "all_known_receipt_paths_and_bibliography_keys_exist":True,
        "one_actual_primary_label_per_proposed_row":True,
        "snapshot_hashes_stable_during_generation":True,
        "original_primary_reading_receipt_preserved":INPUT_HASHES[pd_receipt],
        "master_mutation":False,
        "mathematical_admission":False,
    }
    write(PREFIX + "VERIFICATION.json", json.dumps(verification, ensure_ascii=False, indent=2)+"\n")

    counts = {
        "master_inventory_rows_unchanged":len(master), "master_events_unchanged":len(master_events),
        "scope_families":len(fam), "index_occurrences":len(occurrence_tables["INDEX"]),
        "idea_occurrences":len(occurrence_tables["IDEA"]), "result_occurrences":len(occurrence_tables["RESULT"]),
        "paired_manuscript_clauses":len(occurrence_tables["LEAF"]), "chapter1_transfer_rows":len(occurrence_tables["TRANSFER"]),
        "canonical_and_draft_formal_source_occurrences":len(canonical),
        "canonical_formal_source_occurrences":sum("source/volumes/" in x["source_file"] for x in canonical),
        "integrated_formal_environments":len(cur), "unintegrated_global_formal_environments":len(draft_env),
        "known_input_occurrence_rows":len(known), "known_explicit_reuse_rows":sum(x["new_master_obligation"].startswith("no") for x in known),
        "known_pending_receipt_rows":sum("pending" in x["status"] for x in known),
        "known_rows_with_missing_receipt_paths":sum(bool(x["missing_receipt_paths"]) for x in known),
        "known_rows_with_missing_bibliography_keys":sum(bool(x["missing_bibliography_keys"]) for x in known),
        "current_statement_destination_repairs":len(CURRENT_DESTINATION_REPAIRS),
        "frozen_undecided_auxiliaries_matched":len(AUXILIARY_COMPLETIONS),
        "library_alias_rows":len(library), "amendment_proposals":len(amendments),
        "all_addition_proposals":len(additions), "draft_candidate_additions":sum(x["row_id"].startswith("DRAFT-CAND") for x in additions),
        "proposed_events_total":len(events), "prior_proposed_events_preserved":len(initial_event_ids),
        "new_receipt_import_events":len(events)-len(initial_event_ids), "global_gate_clauses":len(global_clauses),
        "remaining_gate_rows":len(gate_rows), "new_mathematical_admissions":0,
    }
    report = f"""# Chapter 3 — new consolidated proposal

Saved {now}. This is a new proposal, not an admission or an apply operation.
The immutable core receipt `{BASE_RECEIPT_SHA}` and tail receipt
`{TAIL_RECEIPT_SHA}` and all their protected output hashes were checked before
and after generation. No master, old proposal, chapter or source was written.

## Present scope

The actual TOME input graph contains {len(cur)} formal mathematical environments
for Chapter 3. The global surface draft contains another {len(draft_env)} formal
environments and is **not input**. Its labels are therefore `not printed` in
all proposed master metadata. A complete exposed reconstruction and root's
no-surviving-internal-contradiction reading are recorded; neither is promoted
to a strict statement-only global reproof or an admitted theorem.
The final strict statement-only attempt was frozen at19:41:20 and did not
re-prove the global degree or Albanese theorem; its full subsequent root reading
and exact unsuccessful outcome are explicitly retained.

The packet retains every one of the139 indexed occurrences,51 IDEA occurrences,
184 result-ledger occurrences,30 paired manuscript clauses,72 transfers, and62
exact catalogue alias chains. Counts are occurrences, not distinct results.
CANONICAL_CLAUSES gives a separate exact50-item formal/boundary crosswalk,
including the canonical-only quotient-Albanese theorem and mixed-projective
lemma. Old statement strings and original per-occurrence decisions are kept
verbatim in the annex JSON fields. SOURCE001's unchanged equal-ID statements
remain separate source occurrences.

## What changed since the frozen proposal

The super-Kummer specialization, pointwise fourfold retraction and rational
quadratic criterion have their exact source/derivation receipts and current
destinations. Moretti A–F, both integral incidence methods, the exact-degree-two
completion, Pell/square degrees and their model restrictions are separate.
The full conditional KS proof retains all20 environments, its two cover-to-cycle
constructions and both quadratic-data descent arguments. These remain
project-owned conditional mathematics. The local Quot6/12 result retains its
explicit fixed-formula premise and both calculations.

The old77-environment census already included six early Moretti environments;
the29-row tail supplement must not be added as29 wholly new formal results.
The present environment census is based on the actual input graph and explicit
body/version matches. A label's existence does not prove its statement.
Five current statements previously had only prerequisite-literature destinations:
Picard norm invariants, the purely even dimension threshold, incidence
normalization/raw-support failure, six-operation nonvanishing, and the nilpotent
Chow retraction criterion. This new packet gives each an exact current-statement
row and preserves its prior literature destinations separately as prerequisites.
The Moretti and Floccari–Fu known conclusions are joined to their exact external
statement atoms, separately from their imported prerequisites and current proofs.
Six formerly undecided current auxiliaries now have exact existing-receipt
decisions: the mixed-supertrace counterexample, rational schematic orbit lemma,
transcendental coefficient-field control, parity-trace control, nonisogenous
automorphism correction, and Gu's exact Heisenberg-family conclusions. Their
prior statuses remain visible in the immutable core; these new joins use the
actual bounded/exposed reviews and do not manufacture another proof check.

## Remaining mathematical and documentary gates

REMAINING_GATES enumerates {len(global_clauses)} global clauses, including every
formal environment and the crucial non-environment assertions: determinant
maps, actual fixed theories, negative cosection multiplicity, retained-output
Chow recursion, full Euler ratio, low-K² effective pairs, the rank-one torsion
table and auxiliary transfer, integral torsion closure and motivic consequences.
The inherited low-K² choices and survivor clauses are present in the global
draft; they have not been omitted and are not yet printed/admitted.

F060's integral degree theorem, F061's Albanese consequence, and F062's motivic
consequences remain pending global validation. The pure-Tate, Hilbert-power and
cycle-map claims require q=0; pg=0 alone only enters the separately conditional
t2/Kimura branch. The local coefficient result does not close these gates.

For the original canonical point-and-diagonal paper, the exact formal and
scope crosswalk identifies no further missing statement beyond the explicitly
retained universal K3/all-motive question and arbitrary-pair/classification or
effective Chow-evaluation questions. This assertion is limited to the exact
enumerated canonical/ledger/manuscript corpus, and does not erase the later
project-owned global-surface obligations. Conditional KS initial existence is
an explicit hypothesis, not an omitted unconditional theorem. Extra assertions
elsewhere in Moretti's external paper are not imported from a broad source read.

All former literal manuscript gaps have exact destinations. The empty relation
heading, cancelled extraordinary-pullback proposal, deleted symbol and unfinished
last expression remain documentary limits, not invented mathematical claims.

## Inputs, exposure and use

KNOWN_INPUTS contains {len(known)} source/input occurrence rows, including explicit
reuse pointers; this is not a count of distinct theorems. Global inputs include
implicit uses, not only cite keys. IMPLICIT_INPUT_GATES distinguishes pinned
earlier reuses and exact new bounded primary openings. Integral unimodularity,
general-surface Hodge index, Kodaira vanishing, Nakai–Moishezon, weak Lefschetz,
exponential Picard identification, birational CH0 and nonlocalized equivariant
Chow polynomial structure each have their own exact scope/receipt. Known external facts
and the own-project deduction are separate. No OpenAI-owned theorem is made
known-cited by an inherited origin flag.

The proposed event file preserves the original118 entries unchanged and adds
only {len(events)-len(initial_event_ids)} explicitly documentary imports of saved
evidence. Their consolidation timestamp is not presented as the original proof
date. All original models, settings, dates, source limits and first-save/exposed
histories remain in their exact receipts. No new proof or computation was
performed by this generation program.

The proposed amendments preserve original statement fields, unaffected rows,
historical event bytes and amendment chronology. Global draft candidates use
`not printed`. Library theorem/page observations come from a pinned current aux
snapshot only; final approved reflow/backlink insertion remains a root gate.
No apply script is run or authorized by this packet.
"""
    write(PREFIX + "REPORT.md", report)
    receipt = {"saved_utc":now, "actor":"/root/inventory", "settings":SETTINGS,
               "frozen_core_receipt_sha256":BASE_RECEIPT_SHA, "frozen_tail_receipt_sha256":TAIL_RECEIPT_SHA,
               "protected_inputs_verified_unchanged":protected, "master_hashes_unchanged":master_hashes,
               "input_hashes":INPUT_HASHES, "counts":counts, "output_hashes":dict(OUTPUT_HASHES),
               "current_input_graph":chapters, "global_draft_input":False,
               "global_draft_sha256":INPUT_HASHES[draft_path],
               "proof_scope":"Consolidation and source-clause matching only; no inherited PASS promotion or new mathematical proof event.",
               "global_proof_gate":"Complete exposed reconstruction exists; strict statement-only global proof/admission remains separate.",
               "script":"code/ch03_consolidate_proposal.py", "script_sha256":sha(Path(__file__).read_bytes()),
               "master_mutations":False, "prior_proposal_mutations":False, "mathematical_admissions":0}
    write(PREFIX + "RECEIPT.json", json.dumps(receipt, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"counts":counts,"receipt_sha256":sha((REC/(PREFIX+"RECEIPT.json")).read_bytes()),"report_sha256":sha((REC/(PREFIX+"REPORT.md")).read_bytes())}, indent=2))


if __name__ == "__main__":
    main()
