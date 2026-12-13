"""Reviewed flags crosswalk; never mutates the tome's master inventory.

The hand-written scope comparisons below, not lexical similarity, decide which
records are admission candidates. Broad lexical hits remain discovery records.
Historical credits and verdicts are kept as source data.
"""
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOW = datetime.now(timezone.utc).isoformat(timespec="seconds")
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode"
records = defaultdict(list)
for line in (ROOT / "records/SOURCE_RECORDS.jsonl").open():
    item = json.loads(line)
    records[item["inventory_row_id"]].append(item)
with (ROOT / "INVENTORY.tsv").open(newline="") as stream:
    inventory = {r["row_id"]: r for r in csv.DictReader(stream, delimiter="\t")}

# label: (destination labels, exact comparison, coverage)
formal = {
 "def-flags-filtration": ("def:flags-filtration", "The recursive finite normalized-ball definition is retained, including empty nonincident coverings and compact boundaryless manifold scope.", "full"),
 "def-flags-chambers": ("eq:flags-chamber;eq:flags-quotients;eq:flags-boundary", "The same chamber quotient, higher-generator quotients, normalized boundaries and residual maps are defined in the displayed equations.", "full"),
 "def-flags-linktest": ("eq:flags-links;lem:flags-manifold", "The integral link homology and simply connected vertex-link condition is defined and its equivalence with the manifold condition is proved.", "full"),
 "thm-flags-recognition": ("thm:flags-recognition", "The nonempty finite recognition assertion, canonical coordinate realization, lower flag recovery and transitivity criterion are retained with the explicit nested induction.", "full"),
 "rem-flags-orthogonality": ("prop:flags-orthogonality", "The inherited orthogonality comparison is proved, including equivalence with all residual tests and the adjacent tests.", "full"),
 "thm-flags-algorithms": ("thm:flags-algorithm;q:flags-five", r"The decision ranges \(1\leq n\leq4\) and \(n\geq6\) and the absence of a dimension-five conclusion are retained.", "full"),
 "thm-flags-maps": ("thm:flags-equivalence", "The restricted-map isotopy category, full equivariant target maps with top-orbit bijections, and coordinate quasi-inverse agree.", "full"),
 "thm-flags-obstructions": ("prop:flags-fold;prop:flags-polygon;prop:flags-darts", "All three clauses are printed separately: circle folding, the nonrealizable polygon boundary map, and the actual continuous dart functor's kernel.", "full"),
 "thm-flags-cascade-maps": ("thm:flags-cascades", "The complete cascade realization criterion and unique flag-fixing factor between maps with identical cascades are retained, including its isotopy.", "full"),
 "lem-flags-coordinate": ("lem:flags-chambers", "The coordinate equivalence relation, embedded closed chambers, actual-face subdivision and cone attachment descriptions agree.", "full"),
 "lem-flags-sheet": ("lem:flags-sheet", "The finite-fiber closed-ball extension assertion agrees; the connected cluster-set proof and reverse extension were independently derived.", "full"),
 "lem-flags-parameter": ("lem:flags-parameter", "The parameterized extension statement agrees; compactness gives continuity of both the extension and the inverse family.", "full"),
 "lem-flags-residues": ("lem:flags-residues", "Facet connectivity and higher-generator residue recovery are retained; the mod-two cycle proof now explicitly connects vertex stars and the global adjacency graph.", "full"),
 "prop-flags-cascade": ("lem:flags-coordinates;prop:flags-cascade", "The compatible coordinates and recovery of every lower incidence flag, including lower-orbit bijectivity, are printed across these two results.", "full"),
 "lem-flags-manifold": ("lem:flags-manifold", "The exact topological link criterion agrees. Edwards is read for the non-four-dimensional input; the dimension-four proof uses surface classification and Perelman.", "full"),
 "prop-flags-two-darts": ("ex:flags-two-darts", r"The two-dart chamber sphere, failures of the normalized interval boundary and (R), and every two-generator restriction being the doubled interval \(S^1\), are now all printed.", "full"),
 "prop-flags-lowtests": ("thm:flags-algorithm", "The low-dimensional sphere and ambient manifold subroutines occur in the algorithm proof, with the manifold promise verified before the three-sphere algorithm.", "full"),
 "lem-flags-suspension": ("lem:flags-suspension", r"The full source scope is now printed: connected closed triangulated topological \(d\)-manifolds for \(d\geq2\), with no PL assumption, chamber recovery, and the nontrivial fundamental-group obstruction at both apices.", "full"),
 "lem-flags-general-coordinates": ("lem:flags-coordinates", "Compatible normalized-cell coordinates on general finite admissible spaces are retained, with repeated incidences synchronized by uniqueness of closed-sheet extension.", "full"),
 "lem-flags-map-lifts": ("lem:flags-isotopy;thm:flags-cascades", "Normalized lifts and their lower-incidence agreement occur in the lemma; constancy of the cascade along an admissible isotopy is proved at the end of the theorem.", "full"),
 "lem-flags-flag-isotopy": ("lem:flags-isotopy", "The cellwise flag-fixing isotopy is constructed by lifted boundary isotopies, radial extensions and the relative Alexander deformation.", "full"),
 "lem-flags-top-propagation": ("lem:flags-sides", "A top internal-orbit bijection descends to every lower orbit by the source and target residue identifications.", "full"),
 "lem-flags-two-sides": ("lem:flags-sides", "The top-generator condition is identified with distinct target sides and the local homeomorphism condition by explicit half-ball coordinates.", "full"),
 "prop-flags-fold": ("prop:flags-fold", "The six-edge closed walk and its two fold vertices give the same admissible circle map violating the top-involution requirement.", "full"),
 "prop-flags-polygon-map": ("prop:flags-polygon", "The modulo-index map, all three flag operators and the boundary-degree obstruction to disk realization agree.", "full"),
 "prop-flags-js": ("prop:flags-darts", "The source's literal-functor correction is retained, now checked against the primary definition, Corollary 3.2 and Proposition 5.5.", "full"),
}
selected = {}
def put(row_id, labels, reason, coverage="full", status=None):
    assert row_id in inventory, row_id
    if status is None:
        status = "proved" if coverage == "full" else "undecided"
    selected[row_id] = dict(printed_labels=labels, reason=reason,
                            coverage=coverage, proposed_status=status)

for row_id, row in inventory.items():
    sid = row["source_id"]
    label = sid.rsplit(":", 1)[-1]
    relevant_formal = (
        sid.startswith("E:VOL_IV_B_COMBINATORIAL:") or
        sid.startswith("E:VOL_IV_B_COMBINATORIAL_papers:") or
        any(x["source_type"] in ("current_ours_statement", "volume_tex_statement")
            and x["source_record"].get("paper") in
            ("cartographic_flags", "E_IVB_CARTOGRAPHIC_FLAGS", "E_IVB_FLAGS")
            for x in records[row_id]))
    if relevant_formal:
        labels_in_records = [x["source_record"].get("label") for x in records[row_id]]
        old = next((k for k in [label] + labels_in_records if k in formal), None)
        if old:
            dest, reason, scope = formal[old]
            put(row_id, dest, reason, scope,
                "known, cited" if old.startswith("def-") and scope == "full" else None)

manual = {
 "IV-I-04941": ("thm:flags-algorithm;q:flags-five", r"The research assertion has the same decided ranges \(n\leq4\) and \(n\geq6\); its fifth-dimensional question remains explicitly open.", "full"),
 "IV-I-04942": ("thm:flags-recognition", "The exact essential-image criterion is printed with all three tests and the reconstruction, not just its manifold clause.", "full"),
 "IV-I-04943": ("lem:flags-manifold", "The source's manifold link criterion is the imported criterion and dimension-four deduction proved in this lemma.", "full"),
 "IV-I-04944": ("ex:flags-two-darts", "The two-flag counterexample and every initial and terminal two-generator restriction being a doubled interval circle are all printed.", "full"),
 "IV-I-05926": ("thm:flags-recognition", "The actual draft theorem at 017_conical_maps.tex:284 is nonempty and matches this theorem in full. An integration note mentions a separate empty-object convention; it is not part of that theorem's assertion.", "full"),
 "IV-I-05927": ("lem:flags-sheet", "The actual draft lemma at 017_conical_maps.tex:327 has exactly the finite-fiber closed-ball extension hypotheses and conclusion.", "full"),
 "IV-I-05928": ("thm:flags-cascades", "The draft theorem at 018_flag_morphisms.tex:228 gives orbitwise bijectivity, realization up to admissible isotopy and the unique factor; all clauses are printed.", "full"),
 "IV-I-05929": ("thm:flags-equivalence", "The draft theorem at 018_flag_morphisms.tex:476 gives the same restricted-map equivalence and coordinate quasi-inverse.", "full"),
 "IV-I-05930": ("thm:flags-algorithm;q:flags-five", "The draft algorithm theorem at 019_flag_recognition_algorithms.tex:20 includes the same ranges. Invalid generator data can first be rejected by the displayed finite cartographic definition.", "full"),
 "IV-I-01626": ("thm:flags-recognition;thm:flags-equivalence;thm:flags-cascades", "The source record bundles the original correspondence and unresolved essential image. The printed statements settle the specified finite normalized-ball scope with corrected morphisms; the bundle's other archival context is not a theorem proved here.", "refined"),
 "IV-I-01637": ("prop:flags-cascade;ex:flags-two-darts", "The genuine manifold quotient formula is proved, and abstract generator freeness is tested by an explicit quotient failure.", "full"),
 "IV-I-01714": ("lem:flags-manifold", "The source is a historical Poincare pointer, not a new result. The concrete input now has the verified Morgan--Tian locator.", "historical context"),
 "IV-I-01780": ("", "This is a packet cross-reference spanning flags, cubes and orders; a chapter-level label cannot certify all its claims.", "historical context"),
 "IV-I-01781": ("", "This descriptive packet overview includes finite-group and cube material beyond the printed chapter.", "historical context"),
 "IV-I-01782": ("def:flags-filtration;prop:flags-cascade", "The normalized filtration and the manifold two-incidence conclusion are covered. The separate arbitrary-graph degree warning has no printed counterexample here.", "partial"),
 "IV-I-01783": ("thm:flags-recognition;lem:flags-coordinates", "The admissible sphere-boundary cone realization is proved. A claimed adjunction on unrestricted cascade data or the whole general subdivision discussion is not printed.", "partial"),
 "IV-I-01787": ("thm:flags-recognition;thm:flags-algorithm;q:flags-five", "The essential-image question is answered at the stated finite scope and the decision ranges are proved; the dimension-five decision question is expressly retained.", "partial"),
 "IV-I-01806": ("ex:flags-two-darts", "The exact stronger independent-product freeness counterexample is the regular dihedral action calculated in the proposed insertion and checked independently; final admission requires that paragraph in the chapter.", "awaiting insertion"),
 "IV-I-01817": ("def:flags-filtration;prop:flags-cascade", "The repeated normalized-filtration claim is covered; the separately recorded graph-degree qualification is not printed as its own example.", "partial"),
 "IV-I-01818": ("thm:flags-equivalence;thm:flags-cascades;prop:flags-fold;prop:flags-polygon", "The unqualified original morphism claim is corrected by the proved restricted and orbit-bijective categories, with explicit fold and polygon counterexamples.", "refined"),
 "IV-I-01819": ("prop:flags-cascade;eq:flags-quotients", "Successive higher-generator quotient recovery and the lower descended operators are proved for actual filtered manifolds.", "full"),
 "IV-I-01820": ("thm:flags-recognition;lem:flags-coordinates", "The compatible cone inverse is constructed for the proved recognition class. No adjunction on all unrestricted cascades is asserted.", "partial"),
 "IV-I-01821": ("lem:flags-chambers", "The printed chamber quotient is regular and its first actual-face subdivision is simplicial. The source's general double-subdivision statement on locally finite semisimplicial data is broader and remains unadmitted as a whole.", "partial"),
 "IV-I-00082": ("ex:flags-two-darts;thm:flags-recognition", "The source's claim that generator freeness suffices in dimension two is refuted by the displayed two-dart sphere. The exact replacement is the three-test recognition theorem.", "refuted and corrected"),
 "IV-I-00081": ("lem:flags-manifold;thm:flags-recognition", "The independent suspended-torus control verifies failure of a lower-spheres-only test, but the complete source row also treats ordered-poset and PL assertions that this chapter does not print.", "partial"),
 "IV-D-00088": ("thm:flags-recognition;thm:flags-equivalence;thm:flags-cascades;ex:flags-two-darts", "The idea's normalized attaching multiplicities, all three recognition tests, isotopy quotient, and specified two-dart worked example are printed.", "full"),
 "IV-D-00086": ("prop:flags-cascade;lem:flags-residues", "The manifold incidence specialization is proved. The idea's general thin-ranked-poset result and its eight-flag square example are not printed.", "partial"),
 "IV-D-00090": ("", "Hua's partial-flag gluing theorem is credited in the introduction, but its full statement, proof and the idea's example are not printed in this chapter.", "not admitted"),
 "IV-D-00089": ("", "The Boolean ideal and colored-presheaf construction and its examples are not printed by the normalized-cell recognition theorem.", "not admitted"),
 "IV-D-00138": ("prop:flags-cascade", "The abstract thin-poset flip result has a manifold specialization here, but the full ranked-poset assertion and its required example are not printed.", "partial"),
 "IV-D-00136": ("lem:flags-manifold", "The ambient link condition is relevant, but the idea's rank, cover-step and principal-lower-poset assertions are additional claims not proved here.", "partial"),
 "IV-D-00133": ("", "The weak-lattice contour and diamond example are not printed in this chapter.", "not admitted"),
 "IV-D-00134": ("", "The orientation-doublet fiber product and digon calculation are not printed in this chapter.", "not admitted"),
 "IV-D-00135": ("", "The bounded meet/join pair-type criteria and their edge-existence test are not printed.", "not admitted"),
 "IV-D-00192": ("", "The idea's icosahedral counts and stabilizer calculations require the separate regular-figure argument; general flag residues do not supply those computations.", "not admitted"),
 "IV-D-00243": ("", "The cyclic-orientation dihedral torsor and four-flag digon are not the polygon-boundary obstruction proved here; the two exact draft occurrences remain one idea row.", "not admitted"),
 "IV-I-00813": ("", "The modular-group triangle presentation, its integral matrices, ordered products and central lift require separate checks; the present universal cartographic action proves none of those identifications.", "not admitted"),
 "IV-I-01514": ("", "This source-scope record concerns a cyclic involution presentation and an unavailable archival locus. The chapter makes no identification with its proposed geometric action.", "not admitted"),
 "IV-I-01840": ("", "The standard Coxeter parabolic-coset construction has additional intersection axioms and a polytope conclusion not stated in this chapter.", "not admitted"),
 "IV-I-01945": ("", "This repeated Coxeter-coset statement remains outside the chapter's printed results; its original classical citations remain preserved.", "not admitted"),
 "IV-I-01867": ("ex:flags-two-darts", "The exact lower-quotient freeness failure is now printed by the regular dihedral calculation; the source's additional string C-group repair is not proved in this chapter.", "partial"),
 "IV-I-01957": ("ex:flags-two-darts", "The repeated lower-quotient obstruction has the displayed dihedral witness. The full record also credits an intersection-property repair requiring the Coxeter argument.", "partial"),
 "IV-I-01868": ("ex:flags-two-darts", "Reversing the four displayed generator indices gives the upper-quotient obstruction, but that reversal and the source's full upper-component assertion are not printed.", "partial"),
 "IV-I-01958": ("ex:flags-two-darts", "The source's dual quotient calculation can be obtained by index reversal; this chapter has not printed that complete dual comparison.", "partial"),
 "IV-I-01869": ("", "The arbitrary interval quotient and its abstract-polytope section interpretation require the separate intersection-property statement.", "not admitted"),
 "IV-I-01959": ("", "This repeated interval-quotient assertion is not a printed consequence with all of its source hypotheses and conclusions.", "not admitted"),
 "IV-I-01871": ("", "The adjacent-product order drop and equality for faithful parabolic residues are additional assertions not stated in the current example.", "not admitted"),
 "IV-I-01960": ("", "The repeated residue-order statement requires its own quotient calculation and faithful-residue comparison.", "not admitted"),
 "IV-I-01873": ("", "Restriction of an affine face realization is not constructed in this chapter; its map and ambient affine image require the regular-figure treatment.", "not admitted"),
 "IV-I-01962": ("", "The repeated affine restriction assertion is not among the normalized topological cell results printed here.", "not admitted"),
 "IV-I-01918": ("", "The universal Coxeter interpretation and the distinct eight-flag rank-three dihedral witness are not the four-generator example printed here.", "not admitted"),
 "IV-I-01972": ("", "The repeated universal-Coxeter versus arbitrary-quotient assertion requires the exact source's coset construction and its separate witness.", "not admitted"),
 "IV-I-02008": ("", "The two commuting actions, normal stabilizer and affine spanning argument are not proved by the present topological flag equivalence.", "not admitted"),
 "IV-I-02027": ("", "The repeated commuting-action claim additionally specifies an opposite-group convention; no map establishing that claim is printed here.", "not admitted"),
 "IV-I-02033": ("lem:flags-residues", "Residue connectivity is relevant, but the specified geometric representation fibers and the full affine axioms are not identified with the topological incidences in this chapter.", "partial"),
 "IV-I-02050": ("", "This is a source-locus notation comparison involving the icosahedral quotient; the required quotient realization is not supplied in this chapter.", "not admitted"),
 "IV-D-00105": ("", "The idea's chamber and ordering description of full Coxeter-complex flags needs its own Coxeter residue construction and worked example.", "not admitted"),
}
for row_id, item in manual.items():
    put(row_id, *item)

# The supplied record and the current paragraph are compared separately; do not
# mark a proposed insertion as printed merely because an insertion file exists.
chapter = (ROOT / "chapters/01_flags.tex").read_text()
if r"\langle rs,s\rangle=D_8" in chapter:
    selected["IV-I-01806"].update(coverage="full", proposed_status="proved",
        reason="The printed regular dihedral action has free independent products but a singleton first flag quotient, with explicit failures of the boundary-sphere and residue conditions.")
selected["IV-I-00082"]["proposed_status"] = "false as stated, with the counterexample and the corrected statement"

# Expand the discovery frontier without inventing equality or automatic merges.
needle = re.compile(r"cartograph|conical.maps|normalized.ball|flag.recognition|flag.fixing|admissible.cascade", re.I)
discovery = []
for row_id, srcs in records.items():
    if row_id in selected:
        continue
    hit_sources = []
    for src in srcs:
        if src["source_type"] == "historical_check_event":
            continue
        value = src["source_record"]
        semantic = " ".join(str(value.get(k, "")) for k in
                            ("statement", "text", "statement_tex", "title",
                             "what_the_reader_learns", "example_and_what_it_computes"))
        if needle.search(semantic):
            hit_sources.append(src["source_uid"])
    if hit_sources:
        discovery.append({"row_id": row_id, "source_id": inventory[row_id]["source_id"],
                          "matching_source_uids": hit_sources,
                          "decision": "No admission inferred from a lexical hit; full row comparison remains required."})

def credit_fields(value, trail=""):
    out = {}
    if isinstance(value, dict):
        for key, item in value.items():
            path = trail + "." + key if trail else key
            if re.search(r"credit|found_by|author|provenance|model|referee", key, re.I):
                out[path] = item
            elif isinstance(item, (dict, list)):
                out.update(credit_fields(item, path))
    elif isinstance(value, list):
        for i, item in enumerate(value):
            out.update(credit_fields(item, f"{trail}[{i}]"))
    return out

cols = ["row_id", "source_id", "source_occurrences", "printed_labels", "coverage",
        "proposed_status", "reason", "inherited_credit_fields", "historical_status_records",
        "new_check", "checked_by", "checked_at"]
output = []
for row_id, decision in sorted(selected.items()):
    credits = []
    historical = []
    locators = []
    for src in records[row_id]:
        locators.append({"uid": src["source_uid"], "locator": src["source_locator"],
                         "type": src["source_type"]})
        c = credit_fields(src["source_record"])
        if c:
            credits.append({"uid": src["source_uid"], "fields": c})
        s = {k: v for k, v in src["source_record"].items()
             if k in ("status", "action", "check", "checks", "outcome", "verdict", "same_as")}
        if s:
            historical.append({"uid": src["source_uid"], "fields": s})
    output.append({"row_id": row_id, "source_id": inventory[row_id]["source_id"],
                   "source_occurrences": json.dumps(locators, ensure_ascii=False),
                   **decision,
                   "inherited_credit_fields": json.dumps(credits, ensure_ascii=False),
                   "historical_status_records": json.dumps(historical, ensure_ascii=False),
                   "new_check": "Statement comparison with chapter 1; proof/source scope in records/GATES_FLAGS.md and records/REFEREE_FLAGS.md. No inherited status promoted by this crosswalk.",
                   "checked_by": WHO + "; independent worker prompt_scope_audit",
                   "checked_at": NOW})
with (ROOT / "records/flags_admission_candidates.tsv").open("w", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=cols, delimiter="\t")
    writer.writeheader()
    writer.writerows(output)
(ROOT / "records/flags_discovery_unadmitted.json").write_text(json.dumps(discovery, indent=2, ensure_ascii=False) + "\n")
counts = {
    "created_at": NOW, "reviewed_candidate_rows": len(output),
    "coverage": dict(Counter(r["coverage"] for r in output)),
    "proposed_statuses": dict(Counter(r["proposed_status"] for r in output)),
    "source_occurrences": sum(len(records[r["row_id"]]) for r in output),
    "discovery_rows_not_admitted": len(discovery),
    "master_inventory_modified": False,
    "chapter_sha256": hashlib.sha256(chapter.encode()).hexdigest(),
    "scope": "Per-row comparison, not a proof of all lexically related claims. Exact source records and inherited credits remain in SOURCE_RECORDS.jsonl.",
}
(ROOT / "records/FLAGS_ADMISSION_COUNTS.json").write_text(json.dumps(counts, indent=2) + "\n")
print(json.dumps(counts, indent=2))
