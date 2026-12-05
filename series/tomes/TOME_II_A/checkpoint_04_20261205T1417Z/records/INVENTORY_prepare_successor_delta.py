#!/usr/bin/env python3
"""Prepare conditional successor dispositions, never apply their acceptance."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

D = Path(__file__).resolve().parents[1]
R = D / "records"
CH = "chapters/02_divided_powers_transport.tex"
chapter = (D / CH).read_text()
chapter_hash = hashlib.sha256((D / CH).read_bytes()).hexdigest()
labels_declared = set(re.findall(r"\\label\{([^}]+)\}", chapter))
inventory = {r["source_id"]: r for r in csv.DictReader((D / "INVENTORY.tsv").open(), delimiter="\t")}
classification = list(csv.DictReader((R / "INVENTORY_CHAPTER01_GAP_CLASSIFICATION.tsv").open(), delimiter="\t"))


def load(name):
    return [json.loads(x) for x in (R / name).read_text().splitlines() if x]


def save(name, rows):
    (R / name).write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows))


def check_object(text):
    try:
        obj = json.loads(text or "{}")
        return obj if isinstance(obj, dict) else {"retained_original_checks": obj}
    except (ValueError, TypeError):
        return {"retained_original_checks_text": text}


frozen_names = ["PD_STATEMENT_ONLY_REPROOF.md", "PD_EXTRA_STATEMENT_ONLY_REPROOF.md",
                "PD_ENVELOPE_STATEMENT_ONLY_REPROOF.md", "ROOT_PD_BLIND.md",
                "ROOT_PD_EXTRA_BLIND.md", "ROOT_PD_ENVELOPE_PRESENTATION.md",
                "ROOT_CHAPTER01_SCOPE_COMPLETIONS.md", "ROOT_CARTESIAN_Q_BLIND.md",
                "CARTESIAN_STATEMENT_ONLY_REPROOF.md"]
frozen = {n: hashlib.sha256((R / n).read_bytes()).hexdigest() for n in frozen_names}
delta = []


def decision(eid, status, labels, reason, credit="", kind="remaining scope acceptance", statement=""):
    old = inventory[eid]
    checks = check_object(old.get("checks", ""))
    checks["chapter01_successor_scope_review"] = {
        "chapter_sha256": chapter_hash,
        "source_comparison": "records/INVENTORY_CHAPTER01_SUCCESSOR_DELTA.tsv",
        "frozen_proof_records": frozen,
        "referee_record": "records/CHAPTER01_REFEREE_SUCCESSOR.md",
        "approval": "PROPOSAL ONLY: separate referee accepted this corrected frozen successor; root row acceptance, build and visual gates pending",
        "scope_boundary": "The inventory author matches statements and labels; no extra blind proof is claimed. Historical checks and source versions remain retained."
    }
    values = {
        "status": status, "chapter_key": "01", "printed_label": labels[0],
        "place": "Chapter 01 / " + labels[0],
        "proof_location": "; ".join(CH + "#" + x for x in labels),
        "reason": reason,
        "current_run_status": "Current exact successor statement matched; acceptance conditional on root successor gate",
        "routing_status": "exact successor component labels identified; conditional decision",
        "routing_reason": reason,
        "checks": json.dumps(checks, ensure_ascii=False, sort_keys=True),
    }
    if credit:
        values["credited_to"] = credit
    result = {"source_id": eid, "decision_type": kind, "old_status": old["status"],
              "mathematical_source_statement": statement or old["statement"],
              "source_location": old.get("source_location", ""),
              "all_component_labels": labels, "specific_reason": reason,
              "review_state": "PROPOSAL ONLY; no main status promotion",
              "chapter_sha256": chapter_hash, "set": values}
    delta.append(result)
    return result


prefix = "E:DOSSIER_CRISTAUX_DESCENTES:"
gate_lookup = {r["source_id"]: r for r in load("INVENTORY_CHAPTER01_SCOPE_GATES_PROPOSED.jsonl")}
specs = {
    "CL-SA15-005": ("proved", ["cor:pd-witt-artinian", "thm:pd-finite-initial", "cor:pd-annihilator-length"],
        "The W(k), perfect-k source category is now stated as a local Artinian specialization with residue k, maximal ideal (p,Lambda_1,...,Lambda_nu), length p^(nu+1) and total-weight cutoff. The required compatibility of the residue identification with the W(k)-structure is now explicit and accepted by the separate successor referee."),
    "SA15-6": ("proved", ["cor:pd-witt-artinian", "thm:pd-finite-initial", "cor:pd-annihilator-length"],
        "The source's finite Witt presentation, maximal ideal and initial-object claim are covered with the explicit coefficient structure and total-weight cutoff. This does not substitute the canonical PD structure on pW for the universal truncated structure; compatible residue identification is required in the repaired corollary."),
    "CL-SA15-018": ("proved", ["prop:pd-valuation-general", "eq:pd-valuations"],
        "The real-valued normalized valuation statement now includes the weak nonnegative/positive threshold and the strict convergence threshold. It imposes no DVR or completeness assumption and makes no claim for arbitrary ordered value groups."),
    "SA15-20": ("proved", ["prop:pd-valuation-general", "eq:pd-valuations", "prop:pd-digit"],
        "Legendre's digit formula now proves the exact source valuation boundary without discreteness; n=p^j witnesses nonconvergence at equality. The uniformizer reformulation on 5/047 retains its separate DVR hypothesis."),
    "CL-SA15-025": ("known, cited", ["cor:pd-multinomial", "eq:pd-axioms", "eq:pd-factorial"],
        "The finite-family addition/multiplication and integer-homogeneity consequences are explicitly stated as classical PD identities. They are cited to the verified PD sources, rather than treated as a new theorem."),
    "SA15-31": ("known, cited", ["cor:pd-multinomial", "eq:pd-axioms", "eq:pd-factorial", "prop:pd-zero-product"],
        "The printed finite multinomial and integer-scalar formulas cover this compound source item. Integer homogeneity in a nonunital algebra is distinguished from the additional full ambient-ring scalar axiom."),
    "CL-SA15-050": ("known, cited", ["prop:pd-coefficient-refinement", "eq:pd-law-coefficients", "eq:pd-law-refinement", "prop:pd-polynomial-laws"],
        "The full arbitrary-scalar-extension coefficient expansion, permutation symmetry, multihomogeneity and finite row-sum refinement are printed with Roby IV.1 pp265-267. Binary refinement is explicitly included; the earlier quadratic-only illustration no longer limits coverage."),
    "CL-SA15-051": ("known, cited", ["prop:pd-law-reconstruction", "prop:pd-coefficient-refinement", "prop:pd-polynomial-laws"],
        "The vague compatible-family converse is given its precise valid scope: a set map on R[T_1,T_2,...] tensor M commuting with every R-algebra endomorphism, or the homogeneous Gamma-module universal datum. This is Roby IV.4 pp270-271; bare symmetry/refinement alone is not certified sufficient."),
    "SA15-69": ("known, cited", ["prop:pd-coefficient-refinement", "prop:pd-law-reconstruction", "prop:pd-polynomial-laws"],
        "The source's coefficient/refinement computation and reconstruction question are placed together with the complete finite-family formula and Roby's every-endomorphism converse. The source index/ink alternatives remain documentary, with no silent stronger converse."),
    "SA15-22": ("proved", ["eq:pd-digit-bound", "prop:pd-digit", "prop:pd-valuation-general"],
        "This curated row is a correct diagnostic of the erroneous literal digit estimates, not itself a false assertion. The successor states 1<=s_p(n)<=(p-1)(ell+1) for digits indexed0 through ell and s_p(n)/n->0, retaining the recorded ink alternatives."),
    "SA15-40": ("proved", ["rem:pd-historical-axiom-corrections", "eq:pd-axioms", "prop:pd-envelope-presentation-1", "prop:pd-envelope-presentation-2"],
        "This row correctly diagnoses the I/J and scalar-domain defects. The successor explicitly indexes generators by source ideal I and writes gamma_n(ax)=a^n gamma_n(x), a in A and x in I; the envelope result answers the meaningful mathematics while other overwritten letters remain documentary."),
    "D12-626": ("false as stated; corrected statement proved", ["rem:pd-historical-axiom-corrections", "eq:pd-axioms", "thm:pd-exp-log", "ex:pd-weak-logarithm"],
        "The printed square-zero controls refute gamma_0 membership in a proper ideal and the addition formula with x in both factors, then state the corrected axioms. The same source row's Exp/Log components are classical at the exact Grothendieck1974 IV.1.2-1.3 scope; later crystalline headings are documentary, not an accepted application."),
    "SA15-205": ("proved", ["thm:transport-cartesian", "cor:transport-cartesian-sheaves", "cor:transport-cartesian-differentials", "prop:transport-formalization", "prop:transport-contraction", "ex:transport-cartesian-ar", "rem:transport-cartesian-scope"],
        "The full historical Q^i assertion is now covered in the ordinary pro-category actually specified at7/003, with arbitrary rings and arbitrary module sheaves, natural simplicial base-change and fixed-order differential compatibility. The bounded-shift maps at7/007 are retained, but their simultaneous base-change comparison is separately refuted; no equality of the two categories is asserted."),
}
for short, (status, labels, reason) in specs.items():
    eid = prefix + short
    credit = ""
    if short in {"CL-SA15-025", "SA15-31"}:
        credit = "Classical PD axioms and their elementary consequences; Stacks23.2-23.5 and Roby1963, exact source register"
    elif short in {"CL-SA15-050", "CL-SA15-051", "SA15-69"}:
        credit = "Roby1963, IV.1 pp265-267 and IV.4 pp270-271, with exact every-endomorphism reconstruction hypothesis"
    elif short == "SA15-205":
        credit = "Grothendieck1968 Sections6.2-6.3 and Liu2025/Fiorot2007 are classical antecedents at their stated scopes; the chapter proves the exact arbitrary-ring/sheaf comparison and category boundary"
    decision(eid, status, labels, reason, credit, statement=gate_lookup[eid]["mathematical_source_statement"])

for eid, reason in [
    ("E:RESEARCH_SA17:B:finite-PD", "The every-prime finite algebra and K are identical to the indexed lemma. The full PD generating polynomial gives gamma_p(x²)=u, gamma_p(y²)=v, gamma_p(xy)=0 and uv nonzero, including p=2 with coinciding terms added. This closes the whole algebraic lemma; no separate Dieudonne application is included."),
    ("E:VOL_III_B_CRYSTALS:lem-dieu-finite-detector", "The exact indexed generating polynomial, including coincident degrees at p=2, is printed for the same nine-dimensional algebra. The uniform total-weight identity K^[2p+1]=0 proves the source's nilpotent-PD assertion, beyond individual operation termination. The later reduced-Dieudonne/crystalline application remains outside this eid and acceptance.")]:
    decision(eid, "proved", ["prop:pd-all-prime-detector", "eq:pd-detector-polynomial"], reason,
             "Stacks07LJ supplies the classical finite algebra construction at odd p; the characteristic-two operation is corrected here and the all-prime polynomial/uniform nilpotence are explicitly proved")

# PE row identities already exist; only their exact attribution changes here.
pe = load("INVENTORY_CHAPTER01_PE_ROWS.jsonl")
for i, row in enumerate(pe, 1):
    status = "known, cited" if i in (1, 3) else "proved"
    credits = {
        1: "Classical free PD module/envelope presentation: Roby and Stacks Lemma60.2.4 Tag07HC; explicit K intersection J=KJ formulation proved in the chapter",
        2: "Explicit complete prime-power ring presentation of the classical PD envelope; Roby/Stacks free and envelope constructions credited; no priority claim",
        3: "Stacks Lemma60.2.4 Tag07HC, one-generator zero-base-PD specialization; the powered annihilator relations and p-local reformulation are stated explicitly",
    }
    row["credited_to"] = credits[i]
    reason = {
        1: "PE-1 is registered as the module form of the classical envelope construction, now credited to07HC. The exact K intersection J=KJ identity and arbitrary coefficient scope are proved; it is not presented as a newly discovered envelope theorem.",
        2: "PE-2 gives the complete scalar, prime-power addition and adjacent-power ordinary ring relations, including the i=0 relation. It answers the clean5/033 universal-envelope question; it does not certify arbitrary chosen operations on an already fixed ideal.",
        3: "PE-3 is the known one-generator07HC presentation with powered annihilator relations, not linear annihilators. The explicit p-local elimination is included. Only the unambiguous principal-ideal question is answered; the overwritten5/035 box remains a separate documentary reading gate.",
    }[i]
    decision(row["source_id"], status, [row["printed_label"]], reason, credits[i], "pending PE acceptance")
save("INVENTORY_CHAPTER01_PE_ROWS.jsonl", pe)

# Four new current result identities, with exact proof-free packet statements.
cq_packet = (R / "BLIND_STATEMENTS_CARTESIAN_Q.md").read_text()
cq_hash = hashlib.sha256((R / "BLIND_STATEMENTS_CARTESIAN_Q.md").read_bytes()).hexdigest()
cq_specs = [
    ("cartesian-ordinary-pro", "thm:transport-cartesian", "theorem", "Arbitrary rings/modules, ordinary pro-category, all simplicial maps and actions; no flatness or finiteness hypothesis"),
    ("cartesian-arbitrary-sheaves", "cor:transport-cartesian-sheaves", "corollary", "Any scheme morphism and arbitrary coefficient module sheaf; no separatedness, quasi-compactness or quasi-coherence assumption"),
    ("cartesian-comparison-not-ar", "ex:transport-cartesian-ar", "counterexample", "The specified canonical two-variable comparison fails in the bounded-shift quotient; no claim about every possible abstract isomorphism"),
    ("cartesian-differential-compatibility", "cor:transport-cartesian-differentials", "corollary", "All simplicial comparisons commute with a finite-order differential operator using one uniform order shift; the sheaf form requires a global finite order bound"),
]
additions = load("INVENTORY_CURRENT_ADDITIONS.jsonl")
addition_map = {r["source_id"]: r for r in additions}
for r in pe:
    addition_map[r["source_id"]] = r
cq_rows = []
for index, (suffix, label, kind, scope) in enumerate(cq_specs, 1):
    eid = "CURRENT_DERIVATION:CH01:" + suffix
    statement = re.search(r"^## CQ-" + str(index) + r"\. .*?\n(.*?)(?=^## |\Z)", cq_packet, re.M | re.S).group(1).strip()
    checks = {"packet": "records/BLIND_STATEMENTS_CARTESIAN_Q.md#CQ-" + str(index),
              "packet_sha256": cq_hash, "root_blind_record": frozen["ROOT_CARTESIAN_Q_BLIND.md"],
              "fresh_blind_record": frozen["CARTESIAN_STATEMENT_ONLY_REPROOF.md"],
              "current_scope": scope,
              "acceptance": "Root successor acceptance pending; exact current proof records retained"}
    row = {"row_id": "TA-N" + hashlib.sha256(eid.encode()).hexdigest()[:12], "source": "current derivation",
           "source_id": eid, "kind": kind, "statement": statement,
           "chapter_key": "01", "place": "Chapter 01 / " + label, "printed_label": label,
           "status": "Current cartesian scope proved in frozen records; root successor acceptance pending",
           "checks": json.dumps(checks, ensure_ascii=False, sort_keys=True),
           "credited_to": "Classical formalization antecedents Grothendieck1968, Liu2025 and Fiorot2007 are cited at their exact scopes; the stated arbitrary-coefficient comparison/category distinction is proved here",
           "reason": "CQ-" + str(index) + ": " + scope + ". Registered as a current result, with no fabricated original eid.",
           "source_recorded_status": "Current proof-free packet and separate root/fresh statement-only derivations; exact successor acceptance pending",
           "current_run_status": "Current proof records retained; root successor gate pending",
           "source_location": "records/BLIND_STATEMENTS_CARTESIAN_Q.md#CQ-" + str(index),
           "source_sha256": cq_hash, "source_run": "Current Tome II.A Cartesian completion, 2026-12-05",
           "source_labels": "CQ-" + str(index), "proof_location": CH + "#" + label,
           "routing_status": "exact current printed label; conditional acceptance", "routing_reason": scope}
    addition_map[eid] = row
    inventory[eid] = row
    cq_rows.append(row)
    decision(eid, "proved", [label], row["reason"], row["credited_to"], "new CQ result acceptance")
save("INVENTORY_CHAPTER01_CQ_ROWS.jsonl", cq_rows)
save("INVENTORY_CURRENT_ADDITIONS.jsonl", list(addition_map.values()))

# Classical reattribution is statement-specific. Compound rows retain their
# proved/corrected status when an uncited quantitative or diagnostic component remains.
classic_full = {
    prefix + "CL-SA15-030",
    "DRAFT_RESULT:PD:EXP_LOG", "DRAFT_RESULT:PD:WEAK_LOG",
}
exp_related = [r for r in inventory.values() if r.get("chapter_key") == "01"
               and any(x in (r.get("printed_label", "") + " " + r.get("proof_location", ""))
                       for x in ("thm:pd-exp-log", "ex:pd-weak-logarithm"))
               and r["source_id"] not in gate_lookup]
for row in exp_related:
    eid = row["source_id"]
    full = eid in classic_full or (eid.startswith("BODY:") and eid.endswith(("#DP-15", "#DP-16")))
    labs = list(dict.fromkeys(re.findall(r"#([^; ]+)", row["proof_location"])))
    if not labs:
        labs = [row["printed_label"]]
    if full:
        reason = "The exact " + ("pointwise terminating inverse Exp/Log statement" if "WEAK_LOG" not in eid and not eid.endswith("#DP-16") else "weighted-logarithm condition and truncated-Witt failure of inverse exponential") + " is explicitly classical in Grothendieck1974 IV.1.2 pp68-69 and IV.1.3 Example3 pp70-71, now cited in the chapter. Earlier current derivations remain check evidence; no new-theorem attribution is retained for this row. Source identity: " + eid + "."
    else:
        reason = row["reason"] + " The Exp/Log or weak-log component is now explicitly credited to Grothendieck1974 IV.1.2-1.3 pp68-71; the row's other quantitative/counterexample components retain their existing mathematical status."
    decision(eid, "known, cited" if full else row["status"], labs, reason,
             row.get("credited_to", "") + "; Grothendieck1974 IV.1.2 pp68-69, IV.1.3 Example3 pp70-71 (only the exact Exp/Log and weak-log components)",
             "classical attribution update")

old = inventory[prefix + "SA15-50"]
decision(old["source_id"], "known, cited", ["prop:pd-envelope-presentation-3", "prop:pd-envelope-presentation-1"],
         "The accepted unambiguous principal-ideal annihilator relations are the one-generator specialization of Stacks07HC, whose new citation is now printed. The statement remains valid, with powered annihilators and the p-local reformulation; the overwritten final5/035 box belongs to the separate documentary row SA15-52.",
         "Stacks Lemma60.2.4 Tag07HC, known presentation; the chapter gives its module and principal p-local forms",
         "classical PE attribution update")

assert len({r["source_id"] for r in delta}) == len(delta)
missing = [(r["source_id"], x) for r in delta for x in r["all_component_labels"] if x not in labels_declared]
assert not missing, missing
save("INVENTORY_CHAPTER01_SUCCESSOR_DELTA_PROPOSED.jsonl", delta)
fields = ["source_id", "decision_type", "old_status", "candidate_status", "component_labels", "specific_reason", "source_location"]
with (R / "INVENTORY_CHAPTER01_SUCCESSOR_DELTA.tsv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, delimiter="\t"); w.writeheader()
    for r in delta:
        w.writerow({"source_id": r["source_id"], "decision_type": r["decision_type"], "old_status": r["old_status"],
                    "candidate_status": r["set"]["status"], "component_labels": ";".join(r["all_component_labels"]),
                    "specific_reason": r["specific_reason"], "source_location": r["source_location"]})

text = ["# Chapter 1 successor: compact conditional delta", "",
        "These proposals have not been accepted into main mathematical statuses. The previous136+81 root-approved decisions remain intact.", "",
        "Compared chapter SHA256: `" + chapter_hash + "`. The separate referee accepted this corrected successor after the Witt residue-compatibility and TeX typo repairs. Root row acceptance and the build/visual gates remain. No earlier blind record is overwritten.", "",
        "The delta contains15 previously remaining scopes,3 PE current rows,4 CQ current rows, exact classical Exp/Log attribution updates, and the classical SA15-50 presentation attribution. It does not repeat the136 accepted statement matches.", "",
        "| Source identity | Candidate status | Exact printed components | Decision |", "|---|---|---|---|"]
for r in delta:
    text.append("| `" + r["source_id"] + "` | " + r["set"]["status"] + " | " + ", ".join("`" + x + "`" for x in r["all_component_labels"]) + " | " + r["specific_reason"].replace("|", "\\|") + " |")
text += ["", "## Library eligibility", "", "All four identity routes are in LIBRARY_LINKS.tsv. The two added routes699.233 and252.2 are exact finite-PD algebra matches, including the latter's full polynomial/nilpotence. They do not carry the later Dieudonne application. Aux-derived numbering/pages must be refreshed after the accepted successor build.", "",
         "## Source and proof limits", "", "Classical statements are credited at exact opened scopes. PE-1/PE-3 and pointwise Exp/Log are not new-theorem claims. Roby's converse requires every polynomial-ring endomorphism. The Q comparison uses ordinary pro morphisms; its specific bounded-shift analogue is false. Historical statuses, raw statements, check events, final/checkpoint versions and source-reading flags remain untouched."]
(R / "INVENTORY_CHAPTER01_SUCCESSOR_REVIEW.md").write_text("\n".join(text) + "\n")

# Statement-only remaining-target packet: all targets are now printed/derived,
# and no unproved extras are silently added to the successor.
packet = ["# Chapter 1: remaining target statements and exact row gates", "",
          "This packet contains statements and scope boundaries only, not source proofs. All targets below are present in the successor identified in INVENTORY_CHAPTER01_SUCCESSOR_REVIEW.md; proof-ready is distinct from root/referee/build acceptance. No additional precise Chapter1 theorem was found beyond this list.", ""]
groups = [
    ("Witt specialization", ["CL-SA15-005", "SA15-6"], "cor:pd-witt-artinian"),
    ("General real-valued valuation", ["CL-SA15-018", "SA15-20"], "prop:pd-valuation-general"),
    ("Classical finite multinomial and integer scalar formulas", ["CL-SA15-025", "SA15-31"], "cor:pd-multinomial"),
    ("Classical coefficient refinement and exact reconstruction", ["CL-SA15-050", "CL-SA15-051", "SA15-69"], "prop:pd-coefficient-refinement;prop:pd-law-reconstruction"),
    ("Literal formula corrections", ["SA15-22", "SA15-40", "D12-626"], "eq:pd-digit-bound;rem:pd-historical-axiom-corrections"),
    ("Full cartesian Q scope", ["SA15-205"], "thm:transport-cartesian;cor:transport-cartesian-sheaves;ex:transport-cartesian-ar;cor:transport-cartesian-differentials"),
]
for name, shorts, labels in groups:
    packet += ["## " + name, "", "Printed labels: `" + labels.replace(";", "`, `") + "`.", ""]
    for short in shorts:
        row = gate_lookup[prefix + short]
        source = inventory[row["source_id"]]
        packet += ["- **" + row["source_id"] + "**: " + row["mathematical_source_statement"],
                   "  Source locator: `" + source["source_location"] + "`."]
    packet += [""]
packet += ["## All-prime finite detector", "",
           "Exact source IDs: `E:RESEARCH_SA17:B:finite-PD` (699.233) and `E:VOL_III_B_CRYSTALS:lem-dieu-finite-detector` (252.2). Printed at `prop:pd-all-prime-detector` and `eq:pd-detector-polynomial`.", "",
           "For every prime p, B=F_p[x,y,u,v]/(x^3,x²y,xy²,y³,xu,yu,xv,yv,u²,v²), K=(x²,xy,y²,u,v), has basis1,x,y,x²,xy,y²,u,v,uv. For z=a x²+bxy+c y²+d u+e v+fuv, the complete PD polynomial is 1+zT+de uv T²+(a^p u+c^p v)T^p+(a^p e+c^p d)uv T^(p+1)+a^p c^p uv T^(2p), with coincident degrees added. It satisfies K^[2p+1]=0 and gamma_p(x²)gamma_p(y²)-gamma_p(xy)^2=uv nonzero. No later Dieudonne application is included.", "",
           "## Exact supplemental packets", "", "- `CHAPTER01_REMAINING_SOURCE_STATEMENTS.md`: full coefficient/refinement statement, Roby every-endomorphism converse, real-valued valuation scope, I/J domain repairs; no proofs.",
           "- `BLIND_STATEMENTS_CARTESIAN_Q.md`: full CQ1-4 definitions/statements, ordinary versus bounded-shift category and arbitrary sheaf scope; no proofs.",
           "- `BLIND_STATEMENTS_PD_ENVELOPE_PRESENTATION.md`: complete PE1-3 statements and the clean5/033 question; no proofs. Literal overwritten5/035 remains a documentary reading issue.", ""]
(R / "INVENTORY_CHAPTER01_REMAINING_MATH_PACKET.md").write_text("\n".join(packet))

# Exact mandatory carryovers, not a draft or an assertion of complete Chapter2 scope.
carry = [r for r in classification if r["classification"] == "Chapter 2 handoff"]
assert len(carry) == 34
carry_fields = ["row_id", "source_id", "statement_only", "source_location", "source_recorded_status", "current_status", "chapter01_component_labels", "specific_handoff_reason", "historical_check_ids"]
carry_rows = []
carry_text = ["# Mandatory Chapter 2 carryovers from the Chapter 1 audit", "", "Exactly34 retained rows. This is a statement-only handoff, not a chapter draft and not the full Chapter2 inventory. Existing historical/current checks are preserved; a Chapter2 route does not certify its mathematical claims. Chapter1 drafting is not continued here.", ""]
for index, r in enumerate(carry, 1):
    source = inventory[r["source_id"]]
    check = check_object(source.get("checks", ""))
    ids = check.get("historical_event_ids", [])
    out = {"row_id": source["row_id"], "source_id": source["source_id"], "statement_only": r["source_statement"],
           "source_location": r["source_location"], "source_recorded_status": source.get("source_recorded_status", ""),
           "current_status": source["status"], "chapter01_component_labels": r["component_labels"],
           "specific_handoff_reason": r["specific_reason"], "historical_check_ids": ";".join(ids)}
    carry_rows.append(out)
    carry_text += ["## " + str(index) + ". " + source["source_id"], "", r["source_statement"], "",
                   "Source: `" + r["source_location"] + "`.", "",
                   "Retained source status: " + source.get("source_recorded_status", "") + ". Current disposition: " + source["status"] + ".", "",
                   "Required scope: " + r["specific_reason"], "",
                   "Existing Chapter1 component labels (if any): " + (r["component_labels"] or "none") + ". Historical event IDs: " + ("; ".join(ids) or "none recorded on this row") + ".", ""]
with (R / "INVENTORY_CHAPTER02_MANDATORY_CARRYOVER.tsv").open("w", newline="") as f:
    w=csv.DictWriter(f, fieldnames=carry_fields, delimiter="\t");w.writeheader();w.writerows(carry_rows)
(R / "INVENTORY_CHAPTER02_MANDATORY_STATEMENTS.md").write_text("\n".join(carry_text))

counts = {"chapter_sha256": chapter_hash, "delta_rows": len(delta),
          "by_decision_type": dict(Counter(r["decision_type"] for r in delta)),
          "by_candidate_status": dict(Counter(r["set"]["status"] for r in delta)),
          "reason_max_multiplicity": max(Counter(r["specific_reason"] for r in delta).values()),
          "undeclared_labels": missing, "new_current_CQ_rows_pending": len(cq_rows),
          "mandatory_Chapter2_carryovers": len(carry), "acceptance_applied": False,
          "remaining_mathematical_targets_outside_successor_list": [],
          "completed_gates": ["corrected frozen successor identity", "separate successor referee"],
          "required_gates": ["root row approval", "build/visual review and refreshed aux links"]}
(R / "INVENTORY_CHAPTER01_SUCCESSOR_PROPOSAL_VALIDATION.json").write_text(json.dumps(counts, indent=2) + "\n")
print(json.dumps(counts, indent=2))
