#!/usr/bin/env python3
"""Proposal-only Moretti/Quot/KS supplement to the immutable CH03 handoff.

No chapter, master table, frozen proposal, or original source is modified.
Exact occurrence statements and examples are retained, not deduplicated.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "records"
PREFIX = "CH03_TAILS_SUPPLEMENT"
NOW = datetime.now(timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def readtsv(name):
    with (R/name).open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def output(name, rows, columns=None):
    path = R/f"{PREFIX}_{name}.tsv"
    if columns is None:
        columns = list(rows[0]) if rows else []
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    return path


base = json.loads((R/"CH03_COMPLETE_PROPOSAL_RECEIPT.json").read_text())
master_readonly_hashes = {name:sha(ROOT/name) for name in ("INVENTORY.tsv","CHECK_EVENTS.tsv")}
for name, expected in base["output_hashes"].items():
    assert sha(R/name) == expected, f"Frozen proposal differs: {name}"
base_hashes = dict(base["output_hashes"])
base_hashes["CH03_COMPLETE_PROPOSAL_REPORT.md"] = sha(R/"CH03_COMPLETE_PROPOSAL_REPORT.md")
base_hashes["CH03_COMPLETE_PROPOSAL_RECEIPT.json"] = sha(R/"CH03_COMPLETE_PROPOSAL_RECEIPT.json")

M = ";".join([
    "records/research/CH03_MORETTI_TAIL_FIRST_SAVE.json",
    "records/derivations/ch03_moretti_incidence_statement_first.md",
    "records/derivations/ch03_moretti_incidence_source_comparison.md",
    "records/CH03_MORETTI_PRIMARY_RECEIPTS.json",
    "records/CH03_MORETTI_ROOT_FRAGMENT_READ_09.json",
    "records/CH03_POST09_FRAGMENT_INTEGRATION.json"])
MD = ";".join([
    "records/CH03_MORETTI_DEGREES_RECONSTRUCTION_FREEZE.json",
    "records/derivations/ch03_moretti_degrees_recomparison.md",
    "records/CH03_MORETTI_DEGREES_ROOT_INTEGRATION.json",
    "records/CH03_MORETTI_DEGREES_EXACT_CONTROLS.json"])
Q = ";".join([
    "records/research/CH03_QUOT_COEFFICIENT_FIRST_SAVE.json",
    "records/derivations/ch03_quot_coefficient_statement_first.md",
    "records/derivations/ch03_quot_coefficient_source_comparison.md",
    "records/CH03_QUOT_MIDDLE_EXACT_CONTROLS.json",
    "records/CH03_POST09_FRAGMENT_INTEGRATION.json"])
K = ";".join([
    "records/CH03_KS_EXPOSED_RECONSTRUCTION_RECEIPT.json",
    "records/derivations/ch03_conditional_ks_exposed_comparison.md",
    "records/CH03_KS_HYPOTHESIS_REVIEW.md",
    "records/CH03_KS_CLASSICAL_PRIMARY_RECEIPTS.json",
    "records/CH03_KS_ROOT_INTEGRATION.json",
    "records/CH03_CONDITIONAL_KS_BIVARIANT_FINAL_RECEIPT.json"])
KT = ";".join([
    "records/derivations/ch03_ks_trace_descent_alternative.tex",
    "records/CH03_KS_TRACE_ALTERNATIVE_ROOT_INTEGRATION.json",
    "records/CH03_CONDITIONAL_KS_POSTCOMPARISON_CONTROLS.json"])

families = {
 "CH03-F046": dict(label="known:ch03-moretti-hyperelliptic-connection",
   status="known Moretti A, exact projective/general-point scope reviewed",
   limits="General points; no arbitrary prescribed points, fixed genus, nodality or primitive-system strengthening.", evidence=M),
 "CH03-F047": dict(label="known:ch03-moretti-quadratic-points",
   status="known B statement with printed post-source completion to exact degree two",
   limits="Finite number-field extension and geometric Picard rank one remain; no rational-point density or extension-degree bound.", evidence=M),
 "CH03-F048": dict(label="known:ch03-moretti-rational-incidence",
   status="known Moretti C, with exact cited Pell/square degree mechanism now printed",
   limits="Incidence domination is not a motive retraction; no-flop formula retains w and model boundary; extra coprime series not certified.", evidence=M+";"+MD),
 "CH03-F049": dict(label="prop:ch03-incidence-integral-annihilator",
   status="complete integral 2N and 2gcd proof at explicit premises; rational all-K3 relation reuses known Beauville-Voisin atom",
   limits="Smooth rational parameter, dominant evaluation degree N, rank-one Picard and canonical nonreduced member; arbitrary rational P is not normalized automatically.", evidence=M+";"+MD),
 "CH03-F050": dict(label="known:ch03-moretti-constant-cycle",
   status="known Corollary E plus complete printed deduction under the curve-image premise",
   limits="The source's positivity applies to its constructed surfaces; no curve-image premise for arbitrary rational Hilbert-square surfaces.", evidence=M),
 "CH03-F051": dict(label="known:ch03-moretti-primitive-families",
   status="known Proposition F with distinct bundle method and exact two genus series",
   limits="Very general primitively polarized surface; r>=1; no all-rank-one promotion.", evidence=M),
 "CH03-F057": dict(label="conditional:ch03-kuga-satake-recovery",
   status="full project-owned conditional proof printed and exposed-reviewed; all exact prescribed data retained",
   limits="Hg(V)=SO21 and actual cycle/cover existence premise; no unconditional KS or Chow retraction; chronology remains separate.", evidence=K+";"+KT),
 "CH03-F058": dict(label="conditional:ch03-kuga-satake-specialization",
   status="full project-owned componentwise conditional specialization proof printed and exposed-reviewed",
   limits="Very-general full-chart existence outside countably many proper closed analytic sets; not mere density; witnesses need not vary.", evidence=K+";"+KT),
 "CH03-F059": dict(label="conditional:ch03-kuga-satake-all-degrees",
   status="complete conditional all-degree consequence printed",
   limits="Premise must hold in every needed component/degree; one component alone is insufficient.", evidence=K),
 "CH03-F063": dict(label="prop:ch03-quot-middle-six-twelve",
   status="partial source-occurrence coverage: complete conditional k9 middle coefficient, 6 per order and 12 total",
   limits="Low-K² table and full fixed/virtual/universality/global conclusions are outside this supplement's reviewed local result; coordinate separately with the not-yet-admitted global draft.", evidence=Q),
}

# Each formal printed environment receives an explicit mathematical decision.
metadata = {}


def st(label, family_ids, classification, limit="", evidence=""):
    metadata[label] = dict(families=family_ids, classification=classification,
                           limit=limit, evidence=evidence)


st("known:ch03-moretti-rational-incidence", "CH03-F046;CH03-F048", "known external A/C; two exact statement clauses", families["CH03-F046"]["limits"], M)
st("known:ch03-moretti-primitive-families", "CH03-F051", "known external Proposition F", families["CH03-F051"]["limits"], M)
st("known:ch03-moretti-quadratic-points", "CH03-F047", "known statement with fully printed exact-degree completion", families["CH03-F047"]["limits"], M)
st("lem:ch03-incidence-divisor-diagonal", "CH03-F049", "proved integral auxiliary from rational-curve/common-point inputs", "No circular use of the small diagonal.", M)
st("prop:ch03-incidence-integral-annihilator", "CH03-F049", "full current integral proof, two distinct methods", families["CH03-F049"]["limits"], M)
st("known:ch03-moretti-constant-cycle", "CH03-F050", "known external E with printed local deduction", families["CH03-F050"]["limits"], M)
st("known:ch03-incidence-degree-functional", "CH03-F048;CH03-F049", "known Moretti Lemma1.1; normalization explanation", "Only surface classes in the displayed span; evaluation degree differs from family degree.", MD)
st("known:ch03-moretti-explicit-degrees", "CH03-F048;CH03-F049", "known Moretti Pell/square formulas; mechanisms cited", "Retain w, half-exceptional normalization and no-flop restriction; extra coprime series separate.", MD)
st("prop:ch03-quot-middle-six-twelve", "CH03-F063", "complete conditional local coefficient proof", families["CH03-F063"]["limits"], Q)

for label, family, kind, limit in [
 ("def:ch03-prescribed-kuga-satake-target","CH03-F057","definition","Full rational parity modules and every stipulated normalization."),
 ("conditional:ch03-kuga-satake-recovery","CH03-F057","full own-project conditional theorem",families["CH03-F057"]["limits"]),
 ("prop:ch03-ks-surface-input","CH03-F057","complete actual-cycle/cover equivalence","Reverse-to-cover direction uses full Hg; cover-to-cycle direction does not."),
 ("rem:ch03-ks-poincare-degree-adjustment","CH03-F057","distinct printed alternative","Read fresh C only after full exposed reconstruction; no retroactive independence."),
 ("lem:ch03-ks-full-multiplication","CH03-F057;CH03-F058","full convention-sensitive auxiliary proof","Both overall signs; H(1); full parities; classic construction credited."),
 ("lem:ch03-ks-generic-group","CH03-F057;CH03-F058","full own genericity argument","Full period chart; actual SO, not merely End=Q."),
 ("lem:ch03-ks-spin-width","CH03-F057","full joint-group and width proof","Pure-piece reductivity; no mixed/super reductivity assertion."),
 ("lem:ch03-ks-vector-multiplicity","CH03-F057","full multiplicity calculation","Generic rank21 standard representation; not every special rank."),
 ("prop:ch03-full-clifford-generation","CH03-F057","full rational multiplicity recovery","Independent slots; rational bases before scalar extension; actual finite rational cycle."),
 ("lem:ch03-ks-analytic-hilbert","CH03-F058","full analytic classifying-map argument","Relative projective embedding; analytic base itself need not be algebraic."),
 ("lem:ch03-ks-flat-cycle-class","CH03-F058","full scheme-multiplicity argument","Flat entire subscheme; no componentwise flatness assumption."),
 ("prop:ch03-ks-analytic-specialization","CH03-F058","full proper-Hilbert/Baire proof","Countably many proper closed analytic exceptions; mere density insufficient."),
 ("lem:ch03-ks-local-families","CH03-F058","full local projectivity construction","Exact classical deformation/base-change/Riemann inputs."),
 ("prop:ch03-ks-primitive-specialization","CH03-F058","full complete-flat-class proof","Actual projectors isolate whole theta, not only restricted action."),
 ("lem:ch03-ks-transcendental-restriction","CH03-F058","full restriction through weight-one slots","No source Hodge-endomorphism algebraicity assumed."),
 ("prop:ch03-ks-quadratic-data","CH03-F057;CH03-F058","full signed-form recovery","All admissible rational forms, both signs, low ranks2–4; no special-group tensor-generation claim."),
 ("rem:ch03-ks-trace-dual-descent","CH03-F057;CH03-F058","separate post-comparison trace-descent proof","All conjugates first shown Hodge; retained alongside connected-spin proof."),
 ("rem:ch03-ks-domain-normalization","CH03-F057;CH03-F058","full formal exact-data consequence","Uses target Clifford isometries, not a K3 endomorphism correspondence."),
 ("conditional:ch03-kuga-satake-specialization","CH03-F058","full own-project conditional theorem",families["CH03-F058"]["limits"]),
 ("conditional:ch03-kuga-satake-all-degrees","CH03-F059","full formal conditional corollary",families["CH03-F059"]["limits"]),
]:
    st(label, family, kind, limit, K + (";"+KT if "trace-dual" in label else ""))

sources = ["chapters/03_moretti_incidence.tex", "chapters/03_quot_coefficient.tex",
           "chapters/03_conditional_kuga_satake.tex"]
source_text = {name:(ROOT/name).read_text() for name in sources}
source_hashes = {name:sha(ROOT/name) for name in sources}
frozen_statements = {x["label"]:x for x in readtsv("CH03_CURRENT_STATEMENT_DESTINATIONS.tsv")}
environment = re.compile(r"\\begin\{(theorem|proposition|lemma|corollary|definition|remark)\}(.*?)\\end\{\1\}", re.S)
statements = []
label_locations = {}
for filename, text in source_text.items():
    for label_match in re.finditer(r"\\label\{([^}]+)\}", text):
        label_locations[label_match.group(1)] = f"{filename}:{text[:label_match.start()].count(chr(10))+1}"
    for match in environment.finditer(text):
        body = match.group(2).strip()
        labels = re.findall(r"\\label\{([^}]+)\}", body)
        assert labels, f"Unlabelled mathematical environment in {filename}"
        label = labels[0]
        prefix = re.match(r"\s*(?:\[[^\]]*\])?\s*((?:\\label\{[^}]+\}\s*)+)", body)
        aliases = re.findall(r"\\label\{([^}]+)\}",prefix.group(1))[1:] if prefix else []
        assert label in metadata, f"Explicit decision missing for {label}"
        meta = metadata[label]
        start = text[:match.start()].count("\n")+1
        end = text[:match.end()].count("\n")+1
        for alias in labels:
            label_locations[alias] = f"{filename}:{start}-{end}"
        old = frozen_statements.get(label,{})
        statements.append(dict(
            supplement_id="SUP-CH03-TAIL-STMT-"+hashlib.sha256(label.encode()).hexdigest()[:12],
            label=label, aliases=";".join(aliases),
            internal_equation_labels=";".join(x for x in labels[1:] if x not in aliases), kind=match.group(1),
            exact_printed_body=body, source_file=filename, lines=f"{start}-{end}",
            body_sha256=hashlib.sha256(body.encode()).hexdigest(), source_sha256=source_hashes[filename],
            family_ids=meta["families"], mathematical_classification=meta["classification"],
            frozen_snapshot_status=old.get("proposed_status","not in frozen current-statement census"),
            frozen_exact_destinations=old.get("exact_inventory_destinations",""),
            proposed_update="separate reviewed supplement only; root per-occurrence decision required",
            evidence=meta["evidence"], exact_boundary=meta["limit"],
            reading_type="current printed environment fully read; prior source/first-save exposures preserved",
            admission="none by this supplement"))

assert set(metadata) == {x["label"] for x in statements}, "Planned/printed label set differs; do not pretend insertion is printed"
statement_path = output("STATEMENTS", statements)

# Explicit scope families are inherited joins, not inferred semantic equality.
tables = [
 ("inventory","CH03_INDEX_ADMISSION_PROPOSAL.tsv","row_id","scope_parts","exact_statement"),
 ("result","CH03_RESULT_ADMISSION_PROPOSAL.tsv","occurrence_id","scope_families","statement"),
 ("idea","CH03_IDEA_ADMISSION_PROPOSAL.tsv","occurrence_id","scope_families","statement"),
 ("transfer","CH03_TRANSFER_ADMISSION_PROPOSAL.tsv","decision_id","scope_families","exact_statement"),
]
joins = []
for typ, table, idkey, famkey, textkey in tables:
    for row in readtsv(table):
        selected = [f for f in row[famkey].split(";") if f in families]
        if not selected:
            continue
        for family in selected:
            decision = families[family]
            remaining = decision["limits"]
            if typ in ("inventory","idea","transfer") and family=="CH03-F063":
                remaining += " Aggregate also contains F060–F062; preserve those independent pending global obligations."
            if family=="CH03-F049":
                remaining += " All-complex-K3 rational vanishing uses frozen known atom CH03-KNOWN:bv-small-diagonal / LIT-CH03-4c930871528bf7e4, printed in03_k3.tex5–11; the new incidence proof has the stated rank-one premises."
            joins.append(dict(
                occurrence_type=typ, occurrence_id=row[idkey], family_id=family,
                original_source_id=row.get("source_id",""),
                exact_original_statement=row[textkey], exact_original_example=row.get("example",""),
                frozen_proposal_file="records/"+table,
                frozen_status=row.get("proposed_status",row.get("proposed_mathematical_status",row.get("current_clause_disposition",""))),
                proposed_status=decision["status"], primary_label=decision["label"],
                actual_locator=label_locations.get(decision["label"],""),
                additional_targets=("known:ch03-incidence-degree-functional;known:ch03-moretti-explicit-degrees" if family in ("CH03-F048","CH03-F049") else ""),
                current_evidence=decision["evidence"], remaining_boundary=remaining,
                join_rule="existing explicit family join plus full statement/example review; no identity merge or inherited PASS promotion",
                admission="proposal only; frozen originals unchanged"))
join_path = output("OCCURRENCE_JOINS", joins)

packet_rows = []
for row in readtsv("research/CH03_REMAINING_STATEMENTS_ONLY.tsv"):
    family = row["family_id"]
    if family not in families:
        continue
    label = families[family]["label"]
    if row["atom"]=="target":
        label="def:ch03-prescribed-kuga-satake-target"
    if row["atom"]=="D-rational":
        label="thm:ch03-k3-determinant"
    packet_rows.append(dict(
        packet_id=row["packet_id"],family_id=family,atom=row["atom"],
        exact_hypotheses=row["hypotheses_and_definitions"],exact_statement=row["statement_only"],
        original_locator=row["exact_source_locator"],original_reading_status=row["primary_reading_status"],
        current_label=label,actual_locator=label_locations.get(label,"chapters/03_k3.tex:5-16"),
        current_proposed_status=families[family]["status"],
        remaining_boundary=families[family]["limits"],
        source_id_join="FIELD:MORETTI:"+row["atom"].split("-")[0] if family.startswith("CH03-F04") or family in ("CH03-F050","CH03-F051") else
                       {"CH03-F057":"FIELD:OPENAI-KS:1.1","CH03-F058":"FIELD:OPENAI-KS:1.2","CH03-F059":"FIELD:OPENAI-KS:1.3","CH03-F063":"B-SK:Quot-coefficient"}[family],
        admission="none"))
packet_path = output("PACKET_JOINS",packet_rows)

# Remaining tables are appended below; all output names remain supplement-only.
known_rows = []
frozen_known = {x["atom_id"]:x for x in readtsv("CH03_KNOWN_ATOM_ADMISSION_PROPOSAL.tsv")}
frozen_known_rows = {x["source_id"]:x["row_id"] for x in readtsv("CH03_KNOWN_ADDITIONS_PROPOSED.tsv")}
bib = (ROOT/"TOME_references.bib").read_text()


def known(slug, keys, statement, locator, targets, receipt, limit="", reuse="", prior_row=""):
    keys_list = keys.split(";")
    missing = [key for key in keys_list if not re.search(r"@\w+\{"+re.escape(key)+r"\s*,",bib)]
    old = frozen_known.get(reuse,{})
    known_rows.append(dict(
        supplement_atom_id="SUP-CH03-TAIL-KNOWN:"+slug,
        bibliography_keys=keys, exact_statement=statement, exact_primary_locator=locator,
        printed_targets=targets, actual_locators=";".join(label_locations.get(l,"existing prior target") for l in targets.split(";")),
        source_ownership="named other-author classical/recent primary at the recorded bounded scope",
        primary_receipts=receipt, proof_reading_limit=limit,
        reuse_frozen_known_atom=reuse, reuse_frozen_proposed_row=frozen_known_rows.get(reuse,""),
        reuse_admitted_prior_row=prior_row,
        proposed_action="reuse exact prior atom and add current occurrence" if reuse or prior_row else "new bounded known-input atom proposed",
        missing_master_bibliography_keys=";".join(missing),
        admission="none; root consolidation required"))


MR="records/CH03_MORETTI_PRIMARY_RECEIPTS.json"
KR="records/CH03_KS_CLASSICAL_PRIMARY_RECEIPTS.json"
BR="records/CH03_BLOCH_BASIC_PRIMARY_BIVARIANT_RECEIPTS.json"
known("moretti-A","CH03-Moretti2026",
      "On a complex projective Picard-rank-one K3, a curve with hyperelliptic normalization passes through any finite number of general points.",
      "Theorem A p1; author TeX119,122–124; proof§4", "known:ch03-moretti-hyperelliptic-connection",MR,
      "Main source110–740 opened, introductory method sketch preceded the integral first save; no arbitrary-point or primitive-system strengthening.")
known("moretti-C","CH03-Moretti2026",
      "A complex polarized Picard-rank-one K3 has a rational Hilbert-square surface with dominating universal incidence.",
      "Theorem C p2; §§1–2 and main proof", "known:ch03-moretti-rational-incidence",MR,
      "Geometric MMP inputs are credited; selected Bayer–Macri/Sawon antecedents were opened, not all their full proofs.")
known("moretti-F","CH03-Moretti2026",
      "For a very general primitive genus r(r+1), respectively(r+1)² K3, |L| has a rational covering family of nodal hyperelliptic curves of geometric genus2r, respectively2r+1.",
      "Proposition F p4; §3; author TeX178–182,460–594", "known:ch03-moretti-primitive-families",MR,
      "Distinct kernel-bundle/Mukai-vector method; very-generality retained; source calls it a proposition.")
known("moretti-B-statement","CH03-Moretti2026",
      "Over a finite extension of a number field, a geometrically Picard-rank-one K3 has Zariski-dense closed points of degree exactly two.",
      "Theorem B p1; author TeX130–142, proof598–607", "known:ch03-moretti-quadratic-points",MR,
      "The source's written support argument only directly gives degree at most2; the book's exact-degree completion is a separate fully printed post-source proof.")
known("moretti-E-geometric-premise","CH03-Moretti2026",
      "Moretti's constructed rational incidence surfaces have a nonzero curve in the nonreduced-incidence image; its curve components are constant-cycle curves.",
      "Corollary E p3; §4 normalization/positivity and constant-cycle proof, author TeX164–167,637–663", "known:ch03-moretti-constant-cycle",MR,
      "The positivity premise is construction-specific, not automatic for arbitrary rational Hilbert-square surfaces.")
known("moretti-incidence-functional","CH03-Moretti2026",
      "For [P]=a h²+b h delta+c delta² with E_HC=2delta, universal evaluation degree is2da−c.",
      "Lemma1.1 and(1.9)p7; author TeX342–378", "known:ch03-incidence-degree-functional",MR+";"+MD,
      "Only the displayed cohomological span; no conflation with constant family degree2.")
known("moretti-Pell-degree","CH03-Moretti2026",
      "On the no-flop divisorial model, least Pell x²−dy²=1 and A|F=phi*(wH) give[P]=(epsilon/w)A(yh−xdelta), N=epsilon*d*x*y/w.",
      "§2.1, equation(2.1), pp7–8; author TeX396–429", "known:ch03-moretti-explicit-degrees",MR+";"+MD,
      "Retains epsilon in{1,2}, w>0, and model restriction. Plane-supported flop corrections and extra coprime series are not discarded or newly certified.")
known("moretti-square-degree","CH03-Moretti2026",
      "For d=k²,k>=2, the rational Lagrangian fibre class(h−kdelta)² has evaluation degree d; the d1 double-cover plane has degree1.",
      "§2.2 p8; author TeX433–452 and degree-two setup", "known:ch03-moretti-explicit-degrees",MR+";"+MD,
      "Geometric rational compactified-Jacobian fibre is the cited input; the displayed polynomial calculation alone is not existence.")
known("rational-curve-generator","CH03-HuybrechtsK3Lectures2016",
      "A primitive ample Picard generator on a complex Picard-rank-one K3 is represented by one integral rational curve.",
      "Chapter13 Theorem1.1 and Corollary1.5, author draft259–263", "lem:ch03-incidence-divisor-diagonal",MR,
      "Uses rational-curve generation and rank-one primitivity; not the small-diagonal theorem.")
known("hilbert-irreducibility","CH03-SerreGalois2007",
      "A geometrically integral generically finite double cover over a rational number-field variety has dense irreducible special fibres on every nonempty rational open.",
      "Propositions3.3.1/3.3.5 and Theorem3.4.1 pp23–27", "known:ch03-moretti-quadratic-points",MR,
      "Exact degree-two completion only; no bound on preliminary finite extension.")
known("bv-point-reuse","BCE-BeauvilleVoisin2004",
      "Points on rational curves of a complex projective K3 have the common integral canonical degree-one class.",
      "Theorem1(a) and proof, pp417–419", "lem:ch03-incidence-divisor-diagonal;known:ch03-moretti-constant-cycle",MR,
      "No circular small-diagonal use in the integral proof.",reuse="CH03-KNOWN:bv-canonical-point")
known("bv-small-diagonal-reuse","BCE-BeauvilleVoisin2004",
      "The rational modified small diagonal vanishes for every complex projective K3 at the canonical mark.",
      "Proposition3.2 p420; prior printed03_k3.tex5–11", "prop:ch03-incidence-integral-annihilator",
      "records/CH03_GEOMETRIC_BIVARIANT_PRIMARY_RECEIPTS.json",
      "Unconditional known rational conclusion is distinct from the rank-one integral incidence proof.",reuse="CH03-KNOWN:bv-small-diagonal")
known("roitman-reuse","BCE-Bloch1979",
      "Prime-to-characteristic torsion in CH0^0 is identified with Albanese torsion; over C and Alb(S)=0 this kills every torsion order.",
      "Theorem4.2 p119", "known:ch03-moretti-constant-cycle",
      "records/CH02_CLASSICAL_SOURCES.tsv;records/CH02_CLASSICAL_SOURCES.md",
      "Exact earlier Chapter2 opening reused; not a new whole-paper audit.",prior_row="LIT-CH02-32141f2d1d0c9994")
known("projective-bundle-reuse","BCE-Stacks02TX",
      "Integral projective-bundle Chow decomposition supplies the projective-space summands used for a rational parameter surface.",
      "Tag02TX Lemma42.36.2", "prop:ch03-incidence-integral-annihilator",
      "records/CH02_NEW_PRIMARY_RECEIPTS.json",
      "Integral Tate consequence also uses surface birational geometry and the blowup formula.",reuse="CH03-KNOWN:projective-space-chow",prior_row="LIT-CH02-64ba2cc99c1615ff")
known("integral-blowup-reuse","BCE-Jiang2023",
      "The integral Chow blowup direct sum has inverse maps given by Chern and push-pull correspondences.",
      "Theorem2.8 p1472; coefficient inverse Theorem2.4(3) pp1470–1471", "prop:ch03-incidence-integral-annihilator",
      "records/CH02_EXTRA_PRIMARY_RECEIPTS.json",
      "Reuses the admitted Chapter2 atom; no new all-motive classification theorem is claimed.",prior_row="LIT-CH02-80b9776431714ac6")

known("full-Clifford-classical","CH03-HuybrechtsK3Lectures2016",
      "The full Clifford spaces carry the polarizable Kuga–Satake weight-one structures and standard multiplication embedding.",
      "Chapter4 Propositions2.5/2.6, Remarks2.7/2.8, author draft66–68", "lem:ch03-ks-full-multiplication",KR,
      "Source positivity antecedents are referenced there; precise fixed-form, sign and Tate conventions are proved in the chapter.")
known("polarized-local-Torelli","CH03-HuybrechtsK3Lectures2016",
      "A polarized K3 has a full19-dimensional local period chart with the stated smooth local polarized deformation.",
      "Chapter6 Corollary2.7/Proposition2.8 and polarized extension, draft107–108", "lem:ch03-ks-generic-group;lem:ch03-ks-local-families",KR,
      "No global moduli family is assumed. Preserve other already opened scopes under the consolidated bibliography key.")
known("weight-one-realization","CH03-MilneShimura2017",
      "Polarizable rational weight-one Hodge structures are realized by complex abelian varieties up to isogeny.",
      "Theorem6.7 and surrounding realization, author16September2017 pp72–73", "eq:ch03-ks-weight-one;lem:ch03-ks-local-families",KR,
      "The notes cite Riemann/Kodaira antecedents; no fresh full rereading of those antecedents is claimed.")
known("weight-one-full-faithfulness","CH03-MilneShimura2017",
      "Rational H1 Hodge maps are induced contravariantly by rational abelian homomorphisms.",
      "Theorem6.8 and Corollary6.9 pp72–73", "eq:ch03-ks-weight-one;eq:ch03-ks-slot-formula",KR,
      "Maps need not preserve the chosen polarization; graph variance and denominators are explicit.")
known("polarizable-pure-reductivity","CH03-DeligneHodge1982",
      "The Hodge group of a polarizable pure rational Hodge structure is reductive.",
      "Proposition3.6, revised1October2018 electronic24–25", "lem:ch03-ks-spin-width",KR,
      "Complete local proof opened; the joint different-weight argument is proved separately, not a general mixed-Hodge assertion.")
known("type-B-weights","CH03-FultonHarris1991",
      "Type-B dominant weights are weakly decreasing nonnegative all-integral or all-half-integral coordinates; the spin highest weight is(1/2,...,1/2).",
      "Section19.4 pp294–296; Proposition20.20 p307", "lem:ch03-ks-spin-width",KR,
      "Exact type-B local statements/proofs opened; general highest-weight classification is a classical prerequisite, not a falsely claimed fresh reading of Lecture14.")
known("Clifford-basis-and-even-algebra","CH03-FultonHarris1991",
      "Clifford monomials form a basis; in odd dimension over C the full even algebra is End(spin), with the equivariant exterior-space description.",
      "Lemmas20.3,20.7,20.9,20.16, pp302–306", "lem:ch03-ks-full-multiplication;lem:ch03-ks-vector-multiplicity",KR,
      "Full parity spaces retained; the particular vector multiplicity is separately proved by signs.")
known("spin-double-cover","CH03-FultonHarris1991",
      "Spin maps onto SO with central kernel{1,-1}; the full left Clifford action is faithful.",
      "Proposition20.28 pp308–309 and surrounding full Clifford construction", "prop:ch03-ks-quadratic-data",KR,
      "Connected-cover use includes low ranks2–4; no low-rank simple-Lie assertion.")
known("Hilbert-projectivity-reuse","BCE-FGA221;BCE-FGA221Erratum",
      "The fixed-Hilbert-polynomial Quot/Hilbert functor is represented by the projective parameter space under the stated projective finite-presentation hypotheses.",
      "Theorems3.1/3.2 pp259–260; supplied TeX466–828; erratum302", "lem:ch03-ks-analytic-hilbert;prop:ch03-ks-analytic-specialization",KR,
      "The longer local proof was opened; original boundedness/EGA prerequisites remain classic citations.",prior_row="LIT-CH02-9be396ca527bbe62")
known("uniform-Hilbert-Grassmannian","BCE-FGA221;BCE-FGA221Erratum",
      "A uniform degree-k ideal realizes a fixed-polynomial projective Hilbert scheme in a Grassmannian and determines each subscheme.",
      "Theorem3.2 construction, Lemmas3.3–3.7 and Proposition3.8, pp260–266; corrected Lemma3.5p302", "lem:ch03-ks-analytic-hilbert",KR,
      "The P<Q correction is retained; not a general compactness claim for arbitrary analytic cycles.")
known("Cartier-top-cycle-multiplicities","CH03-StacksCartierCycle",
      "Cartier restriction of a flat subscheme's top cycle gives the fibre top cycle with every scheme length.",
      "Tag02TB Lemma42.29.5(1)–(2)", "lem:ch03-ks-flat-cycle-class",KR,
      "Full displayed proof opened; one intermediate omission of multiplicity symbols is not inherited.")
known("projective-GAGA","CH03-SerreGAGA1956",
      "Projective analytic coherent subspaces and compact holomorphic maps have the stated algebraic comparison.",
      "Theorems1–3 pp19–27; Propositions13–15 pp29–30", "lem:ch03-ks-analytic-hilbert;prop:ch03-ks-analytic-specialization",KR,
      "Complete local proofs opened; applied to projective fibres, not algebraization of the entire noncompact base.")
known("proper-analytic-image","CH03-Grauert1960;CH03-Grauert1963",
      "The proper holomorphic image of an analytic component is a closed analytic subset.",
      "Section7 Satz1 p60; 1963 correction35–36", "prop:ch03-ks-analytic-specialization",KR,
      "Exact local proper-image proof opened; the corrected exceptional-locus assertion in Satz2 is not used.")
known("Stein-cohomology-base-change","CH03-Grauert1960;CH03-Grauert1963",
      "Stein coherent vanishing and the reduced-flat constant-cohomology base-change conclusions give the stated local free direct images and section extensions.",
      "Section2 Satz3 pp17–18; Section7 Sätze3–5 pp62–64; HauptsatzIp59 with correction", "lem:ch03-ks-local-families",KR,
      "Exact local arguments opened; the long foundational coherence proof was not reread in full.")
known("Ehresmann-local-triviality","CH03-KolarMichorSlovak1993",
      "A proper smooth surjective submersion is locally differentiably trivial.",
      "Lemma9.2 p77, complete flow proof", "lem:ch03-ks-analytic-hilbert;lem:ch03-ks-flat-cycle-class;lem:ch03-ks-local-families",KR,
      "Local differentiable statement; no global analytic triviality.")
known("analytic-component-decomposition","CH03-Demailly2012",
      "Irreducible analytic components are closed and locally finite; countability follows on spaces countable at infinity.",
      "ChapterII Theorem5.3 pp102–103, complete local proof", "prop:ch03-ks-analytic-specialization",KR,
      "Proper images are supplied separately; connectedness alone does not make an image surjective.")
known("Albanese-one-forms","CH03-Demailly2012",
      "The period-integral Albanese map identifies holomorphic one-forms with those of the source.",
      "ChapterVI§9.2, formulas9.11–9.13, pp315–316", "prop:ch03-ks-surface-input",KR,
      "Direct differentiation of the opened construction; abelian projectivity uses polarized weight-one realization.")
known("resolution-reuse","Wlodarczyk2005",
      "Characteristic-zero embedded resolution supplies projective degree-one resolutions of the closed subvarieties and quasi-projective parameter components used.",
      "Theorem1.0.2 p781; exact characteristic-zero convention", "prop:ch03-ks-surface-input;prop:ch03-ks-analytic-specialization",
      "records/CH01_ADDITIONAL_SOURCE_SEARCH.md;records/SOURCE002_KNOWN_PRIMARY_ATOMS.tsv",
      "Prior root/source-worker statement opening reused; no complete resolution-proof audit claimed.",prior_row="LIT-CH01-2f5749f6e44df351")
known("surface-RR-reuse","BCE-BorelSerre1958",
      "Smooth-surface line-bundle Riemann–Roch gives chi(aK)=chi(O)+a(a−1)K²/2.",
      "Smooth Chow GRR: §1p97 and §7p113", "prop:ch03-quot-middle-six-twelve",BR,
      "Existing exact theorem opening reused; no GRR assertion on a singular Quot space.",reuse="CH03-KNOWN:grothendieck-riemann-roch")
known("relative-Serre-duality","CH03-BlochStacksRelativeDuality",
      "Relative Serre duality for the smooth proper surface projection gives the vector-bundle dual shift[-2], with ideal-triangle signs separate.",
      "Tags0B6S/0G81 Remarks48.12.5–6; Tag0BRT Lemma48.15.7; Tag0FVV Lemma48.27.1", "prop:ch03-quot-middle-six-twelve",BR,
      "Fresh bounded opening by bivariant worker, attributed to that worker; does not establish a global fixed formula.")
known("point-Hilbert-smoothness","CH03-BlochFogarty1968",
      "The point Hilbert scheme of a nonsingular surface is smooth of dimension2n, connected at the stated connected-surface hypothesis.",
      "Theorem2.4 p517 with Lemma2.5 pp517–518 and Proposition2.3", "prop:ch03-quot-middle-six-twelve",BR,
      "Full local proof opened by bivariant; projectivity is the separate FGA input. The ordered Hilb² chart and tautological sequence are proved directly here.")
known("finite-flat-tautological-bundles","CH03-BlochStacksFiniteFlatFamilies",
      "The universal finite flat length-n family has finite locally free pushforward of a line bundle, of rank n.",
      "Tag02LS Lemma37.44.1; Tag00NX Lemma10.78.2", "prop:ch03-quot-middle-six-twelve",BR,
      "Local finite-flat algebra input; trace splitting uses characteristic zero. No global virtual-class consequence.")
known_path=output("KNOWN_INPUTS",known_rows)

methods=[]


def method(mid,family,label,claim,mechanism,evidence,exposure,boundary):
    methods.append(dict(method_id=mid,family_ids=family,printed_target=label,
                        actual_locator=label_locations.get(label,""),
                        exact_claim_or_role=claim,distinct_mechanism=mechanism,
                        evidence=evidence,actual_exposure=exposure,
                        remaining_boundary=boundary,admission="none"))


method("SUP-MORETTI-QUADRATIC","CH03-F049","prop:ch03-incidence-integral-annihilator",
       "Integral2N Gamma3=0 and Bezout2gcd consequence",
       "Integral Tate incidence decomposition; normalize both sheets; quadratic graph identity; exact divisor cancellation",
       M+";records/CH03_MORETTI_INCIDENCE_EXACT_CONTROLS.json",
       "First integral derivation before proof bodies, with prior introduction/MMP-Bazhov sketch disclosed",
       "No division by2; nonreduced canonical member and evaluation degree N essential.")
method("SUP-MORETTI-I2-I3","CH03-F049","prop:ch03-incidence-integral-annihilator",
       "Same integral annihilator by a separate calculation",
       "Relative square and cube; conjugate graph; symmetric threefold insertion; coefficient comparison",
       M,"Post-first-save source comparison; not a second blind proof",
       "Distinct method remains printed in the second/third-incidence subsection.")
method("SUP-MORETTI-EXACT-DEGREE2","CH03-F047","known:ch03-moretti-quadratic-points",
       "Closed points of degree exactly2, not only supports of degree<=2",
       "Finite-field-of-definition spreading; integral double cover; Hilbert irreducibility on a rational open; distinct conjugate supports",
       M,"Post-source completion of the literal theorem statement",
       "Finite extension unbounded; geometric Picard rank one and projectivity retained.")
method("SUP-MORETTI-EXPLICIT-DEGREES","CH03-F048;CH03-F049","known:ch03-moretti-explicit-degrees",
       "Pell epsilon*d*x*y/w and square d degree formulas",
       "Known-source geometric constructions plus the three ordered-blowup pushforwards2d,0,-1",
       MD,"Previously source-exposed reconstruction frozen before bounded re-comparison; not blind",
       "w and flop correction remain; extra coprime series not certified.")
method("SUP-QUOT-FIXED-FORMULA","CH03-F063","sec:ch03-quot-middle",
       "Exact fixed/moving Euler expression and coefficient rule are a stated premise",
       "Definitions include all weights, fixed factors, moving ratios, exponent7, both outputs and length distributions",
       Q,"Definitions-only packet preceded local derivation",
       "The formula is not a known external theorem or proved global localization assertion in this section.")
method("SUP-QUOT-SPLIT-DIRECT","CH03-F063","prop:ch03-quot-middle-six-twelve",
       "Each ordered middle pair gives6 alpha², sum12 alpha²",
       "Trace splitting of O^[2]; full moving-ratio cancellation; direct reversed-order expansion; ordered blowup integral",
       Q,"Definitions-first own derivation, saved before coefficient source proof",
       "Orthogonality needed to replace original J by mu²; conditional fixed formula retained.")
method("SUP-QUOT-FOUR-CHERN","CH03-F063","prop:ch03-quot-middle-six-twelve",
       "Same6/12 coefficient by four-Chern and weight-parity route",
       "Keep c1,c2 of both bundles until blowup; even exponent p+2-v=-4 controls reversal",
       Q,"Post-freeze source comparison; distinct retained calculation",
       "Does not establish the low-K² table or global universality.")
method("SUP-KS-WEIGHT1-PROJECTORS","CH03-F057;CH03-F058","eq:ch03-ks-weight-one",
       "Actual H1 operations, cohomological degree projectors and rational cycle-span descent",
       "Transpose graphs with denominators; Lagrange polynomial in[2]*; finite rational row reduction",
       K,"Exposed full reconstruction; exact classical weight-one credit",
       "No Chow-idempotence or unrestricted Hodge-Hom base-change assertion.")
method("SUP-KS-E2","CH03-F057","prop:ch03-ks-surface-input",
       "Actual cover-to-cycle input conversion",
       "Square of the mixed ample divisor E; action -2 exterior-square of its perfect tensor",
       K,"Exposed source reconstruction",
       "No algebraic inverse Lefschetz assumption.")
method("SUP-KS-POINCARE","CH03-F057","rem:ch03-ks-poincare-degree-adjustment",
       "Separate cover-to-cycle construction with target dual Albanese",
       "Normalized Poincare c1²/2; perfectness by polarization-isogeny pullback; action negative exterior square",
       K+";records/derivations/ch03_fresh_surface_c_first_attempt.md",
       "Fresh worker froze the distinct route before any source; this worker read it only after the full1115-line exposed reconstruction",
       "Fresh original C-1..C-5 gates and later closures remain separate.")
method("SUP-KS-SPIN-RECOVERY","CH03-F057","prop:ch03-full-clifford-generation",
       "Recover every prescribed rational full target from one actual nonzero input",
       "Joint rational Lie ideal; weight width; vector multiplicity1; independent slot spans; rational bases and row reduction",
       K,"Full own-project proof printed; source-exposed reconstruction plus distinct frozen reviews",
       "Actual existence remains a premise; no simple-spin replacement or source endomorphism assumption.")
method("SUP-KS-HILBERT","CH03-F058","prop:ch03-ks-primitive-specialization",
       "Algebraic exact full tensor at every fibre",
       "Complete flat class; relative projective embedding; proper Hilbert resolutions; scheme lengths; Baire and fixed cycle coefficients",
       K,"Exposed complete argument; precise classical inputs cited",
       "Very-general full-chart premise, not mere density or a chosen witness family.")
method("SUP-KS-CONNECTED-LIFT","CH03-F057;CH03-F058","prop:ch03-ks-quadratic-data",
       "Every admissible special quadratic datum",
       "Signed spectral roots; connected joint-group spin lifts; rational equivariant Hom; weighted sign average",
       K,"Exposed source method retained",
       "Both signs, ranks2–4 and nonscalar forms; no algebraicity of the source operator.")
method("SUP-KS-TRACE-DUAL","CH03-F057;CH03-F058","rem:ch03-ks-trace-dual-descent",
       "Separate rational descent for all signed Clifford isometries",
       "All Galois conjugates first intertwine circles; trace-dual coefficient maps; normalized trace returns rational cycle",
       KT,"Post-comparison completion, root read and rerun separately",
       "Single-embedding Hodge behavior alone is insufficient.")
method_path=output("METHODS",methods)

corrections=[
 ("MORETTI-PENDING-EXPLICIT-SETUP","CH03-F048;CH03-F049",
  "Pending after CP10: add explicit Pic(S)=ZL, L ample at the start of the new degree subsection. Current text refers to the exact earlier construction theorem; this is a textual precision edit, not an unconditional new scope.",
  "known:ch03-moretti-explicit-degrees","records/CH03_MORETTI_DEGREES_ROOT_INTEGRATION.json"),
 ("MORETTI-PROJECTIVE","CH03-F046;CH03-F048",
  "Primary global projective setup retained despite abbreviated theorem wording.",
  "known:ch03-moretti-hyperelliptic-connection",M),
 ("MORETTI-DEGREE2","CH03-F047",
  "Frozen occurrences saying degree-at-most2 retain their original wording; the current exact-degree2 statement has a separate post-source Hilbert-irreducibility completion.",
  "known:ch03-moretti-quadratic-points",M),
 ("MORETTI-E-F-NAMES","CH03-F050;CH03-F051",
  "Source E is Corollary E and F is Proposition F; frozen inherited theorem labels remain documentary, not mathematical attribution.",
  "known:ch03-moretti-constant-cycle;known:ch03-moretti-primitive-families",M),
 ("MORETTI-N-BASE","CH03-F049",
  "The annihilator uses N=degree of evaluation over S, not the always-two family degree over P; source later remark misnames the base.",
  "prop:ch03-incidence-integral-annihilator",M),
 ("MORETTI-PELL-NORMALIZATION","CH03-F048;CH03-F049",
  "Explicit E_HC=2delta, factor w, and no-flop/model distinction now retained. Source-specific extra coprime-series assertions are outside this certificate.",
  "known:ch03-incidence-degree-functional;known:ch03-moretti-explicit-degrees",MD),
 ("QUOT-PRECOMPARISON-LENGTH","CH03-F063",
  "Before source proof opening, frozen length display corrected from20−6K²+K² to20−3K²+K²; both hashes/times remain in first-save receipt.",
  "prop:ch03-quot-middle-six-twelve",Q),
 ("QUOT-ORTHOGONALITY","CH03-F063",
  "Without orthogonality the isolated integral is6 alpha²−(K alpha)², while original J also has divisor terms; do not identify those two outputs.",
  "eq:ch03-quot-six",Q),
 ("KS-TATE-AND-PURITY","CH03-F057",
  "Multiplication is H(1)→Hom; Deligne's reductivity input is pure polarizable and the joint collection is handled separately.",
  "lem:ch03-ks-full-multiplication;lem:ch03-ks-spin-width",K),
 ("KS-PRIMARY-VERSIONS","CH03-F057;CH03-F058",
  "Deligne2018 Prop3.6pp24–25 replaces older2003p27 locator; FGA P<Q and Grauert1963 corrections retained; Cartier lengths never omitted.",
  "lem:ch03-ks-analytic-hilbert;lem:ch03-ks-flat-cycle-class",K),
 ("KS-RENDERING-AND-DATA","CH03-F057;CH03-F058",
  "Root's1115-line hash retained; theta commas changed to multiplication thin spaces and the odd unit explicitly made rational before integration.",
  "lem:ch03-ks-local-families;def:ch03-prescribed-kuga-satake-target",K),
 ("KS-CONTROL-SCOPE","CH03-F057;CH03-F058",
  "The non-scalar two-dimensional square-root control is formal linear algebra, not a rank2 K3 Hodge-polarization example. The separate rank3 circle model has an algebraic(1,1)line. Neither is asserted geometric transcendental data.",
  "prop:ch03-ks-quadratic-data",K+";"+KT),
]
correction_path=output("CORRECTIONS",[dict(
    correction_id="SUP-CH03-TAIL-"+cid,family_ids=fam,
    exact_correction=text,printed_targets=labels,evidence=evidence,
    inherited_records="preserved; no retroactive rewrite",admission="none")
    for cid,fam,text,labels,evidence in corrections])

evidence_paths=sorted(set(
    path for row in statements for path in row["evidence"].split(";")
    if path.startswith("records/")))
evidence_paths += [
    "records/CH03_MORETTI_INCIDENCE_EXACT_CONTROLS.json",
    "records/CH03_QUOT_MIDDLE_EXACT_CONTROLS.json",
    "records/CH03_KS_EXACT_CONTROLS.json",
    "records/CH03_KS_ROOT_RERUN_CHECKS.json",
    "records/CH03_CONDITIONAL_KS_POSTCOMPARISON_CONTROLS.json",
    "records/CH03_BLOCH_BASIC_PRIMARY_BIVARIANT_RECEIPTS.json",
]
evidence_rows=[]
for path in sorted(set(evidence_paths)):
    p=ROOT/path
    assert p.exists(), f"Missing evidence {path}"
    evidence_rows.append(dict(path=path,sha256=sha(p),
       evidence_type="bounded primary/derivation/comparison/review/control receipt; inspect original exposure scope",
       current_scope="Moretti/Quot/KS tails only; no blanket Chapter3 admission",
       independence_limit="unchanged reruns are not independent implementations; exposed readings are not blind proofs"))
evidence_path=output("EVIDENCE",evidence_rows)

# Every named receipt must exist; absent metadata is a real proposal gate.
for row in known_rows:
    for path in row["primary_receipts"].split(";"):
        assert (ROOT/path).exists(), f"Known-input receipt missing: {path}"

outputs=[statement_path,join_path,packet_path,known_path,method_path,correction_path,evidence_path]
receipt={
    "saved_utc":NOW,"actor":"/root/proof_structure",
    "scope":"Supplement only for MorettiF046–F051, conditional KSF057–F059, and local QuotF063",
    "base_frozen_receipt":"records/CH03_COMPLETE_PROPOSAL_RECEIPT.json",
    "base_saved_utc":base["saved_utc"],"base_files_verified_unchanged":base_hashes,
    "master_readonly_hashes":master_readonly_hashes,
    "source_snapshots":source_hashes,
    "counts":{
        "printed_formal_environments":len(statements),
        "known_input_atoms":len(known_rows),
        "known_reuse_atoms":sum(bool(x["reuse_frozen_known_atom"] or x["reuse_admitted_prior_row"]) for x in known_rows),
        "source_family_joins":len(joins),
        "distinct_source_occurrences":len({(x["occurrence_type"],x["occurrence_id"]) for x in joins}),
        "source_families":len(families),"packet_joins":len(packet_rows),
        "KS_packet_joins":sum(x["family_id"] in ("CH03-F057","CH03-F058","CH03-F059") for x in packet_rows),
        "distinct_methods":len(methods),"local_corrections":len(corrections),
    },
    "output_hashes":{p.name:sha(p) for p in outputs},
    "program":"code/ch03_tail_supplement.py","program_sha256":sha(Path(__file__)),
    "mathematical_admissions":0,"master_mutations":False,"frozen_proposal_mutations":False,
    "remaining_scope":[
        "Root whole-census consolidation and per-occurrence admission.",
        "Moretti's additional coprime-degree series are not certified by the Pell/square normalization insertion.",
        "F063 source occurrences also contain low-K² table clauses and global virtual/localization/universality claims; preserve those independent pending/draft obligations.",
        "No unconditional KS existence or Chow retraction follows from the conditional proof.",
        "Original first-save/exposed chronology and partial long-primary reading qualifications remain unchanged.",
        "After CP10 root will explicitly repeat Pic(S)=ZL, L ample at the new degree subsection opening; current construction-theorem reference retains that scope.",
    ],
}
for name, expected in base_hashes.items():
    assert sha(R/name)==expected, f"Frozen proposal changed during supplement generation: {name}"
for name,expected in master_readonly_hashes.items():
    assert sha(ROOT/name)==expected, f"Master changed during read-only supplement generation: {name}"
(R/f"{PREFIX}_RECEIPT.json").write_text(json.dumps(receipt,indent=2)+"\n")

counts=receipt["counts"]
report=f"""# Chapter 3 Moretti, Quot and Kuga–Satake proposal supplement

Saved {NOW}. This supplement is relative to the immutable handoff of
{base['saved_utc']}; every frozen output hash was verified before and
after generation. No master, frozen proposal, original statement or
inherited check was modified. No mathematical admission was performed.

## What this supplement proposes

The current printed sections contain {counts['printed_formal_environments']}
formal mathematical environments, including the five previously pending
Moretti anchors, the separately tracked exact-degree-two corollary, both
new explicit-degree propositions, the local Quot proposition, and every
KS main/helper/alternative environment. Their complete printed bodies,
aliases versus internal equation labels, snapshot hashes, scope and
evidence are in STATEMENTS.

There are {counts['source_family_joins']} explicit family links across
{counts['distinct_source_occurrences']} distinct source occurrences:
the six aggregate inventory rows, thirty result-ledger occurrences,
nine IDEA occurrences, and six transfer occurrences remain individually
represented. These are occurrence counts, not counts of distinct results.
The {counts['packet_joins']} exact packet joins include all four KS rows.
No exact-ID alias is silently merged or promoted from inherited PASS.

KNOWN_INPUTS gives {counts['known_input_atoms']} bounded classical/recent
input atoms, of which {counts['known_reuse_atoms']} explicitly reuse a
frozen-proposal or admitted earlier atom. Missing bibliography keys,
if any, are reported literally. The project-owned conditional KS proof
and assumed Quot fixed formula are not classified as external known
results. The new basic Quot source openings are attributed to the
bivariant worker, with their local applicability limits.

METHODS retains {counts['distinct_methods']} distinct proof/calculation
routes. CORRECTIONS retains {counts['local_corrections']} source, wording,
normalization and exposure corrections. EVIDENCE pins the actual
receipts; finite controls and unchanged root reruns are not represented
as proofs of geometry or independent implementations.

## Exact disposition

Moretti A/C/F have exact opened-source statements and mechanisms.
The exact-degree-two B conclusion retains its post-source
Hilbert-irreducibility completion. The integral2N/2gcd proof retains
both the normalized-sheet quadratic method and the I2/I3 method.
Canonical nonreduced normalization and E's curve-image premise remain
explicit. The new formulas restore the IDEA's Pell/isotropic degree
clause: ell=2da-c, Pell N=epsilon*d*x*y/w on the stipulated model,
and square N=d. The half-exceptional normalization, w and flop
boundary are retained. The source's extra coprime-series assertions
are separate and are not silently certified.

KS recovery, componentwise specialization and the all-degree
consequence have full project-owned proofs and exact printed
conditional premises. Both cover-to-cycle constructions and both
quadratic-change descents are retained. The initial existence
premise remains a premise; no unconditional KS or Chow-retraction
claim is introduced. Actual first-save and exposed-review histories
are preserved in the named records.

The Quot update covers the conditional k9 middle calculation,
6 per ordered pair and12 total. Its source occurrence additionally
contains low-K² choices and global virtual/localization/universality
claims. Those remain outside this supplement's reviewed local scope;
the separately drafted global surface chapter must receive its own
review and exact joins. In particular the aggregate F060–F063 IDEA
rows must not be admitted wholesale from this local calculation.

## Use in consolidation

Read this supplement together with the original immutable proposal.
The new rows are proposals, not an apply file. Exact printed locations
and hashes refer to the current source snapshots in the receipt.
Any subsequent reflow or additional chapter insertion requires a
new snapshot locator pass; it does not retroactively alter the
recorded mathematical reading.
"""
report += "\nPending after CP10: root will explicitly repeat Pic(S)=ZL, L ample at the new degree subsection opening. The present construction-theorem reference retains that scope; this textual precision edit is not treated as already made.\n"
report_path=R/f"{PREFIX}_REPORT.md"
report_path.write_text(report)
receipt["output_hashes"][report_path.name]=sha(report_path)
(R/f"{PREFIX}_RECEIPT.json").write_text(json.dumps(receipt,indent=2)+"\n")
print(json.dumps(counts,indent=2))
