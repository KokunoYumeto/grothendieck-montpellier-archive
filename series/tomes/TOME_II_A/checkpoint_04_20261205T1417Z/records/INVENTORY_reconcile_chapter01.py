#!/usr/bin/env python3
"""Join Chapter 1 assertions to their physical sources, without proof promotion.

The immutable statement-only packet is an editorial extraction, not a quotation
of every source sentence. Body rows explicitly identify that representation.
All source wording, competing later forms and earlier checks remain available at
their exact source locators and in the existing inventory/provenance registers.
"""
import collections
import csv
import hashlib
import json
import re
from pathlib import Path

csv.field_size_limit(10**9)
OUT = Path(__file__).resolve().parent
BASE = OUT.parent
SRC = BASE.parent / "source"
BOOK = "draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/"


def sha(s):
    return hashlib.sha256(s.encode() if isinstance(s, str) else s).hexdigest()


def js(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def tsv(name):
    with (OUT / name).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def save_tsv(name, rows, columns):
    with (OUT / name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def save_jsonl(name, rows):
    (OUT / name).write_text("".join(js(r) + "\n" for r in rows))


def field(s, key):
    # Index JSON excerpts stop at 4,000 characters; individually complete fields
    # can be read without inventing closing braces for a truncated object.
    m = re.search(r'"' + re.escape(key) + r'"\s*:\s*("(?:\\.|[^"\\])*"|\[[^\]]*\]|[0-9]+)', s)
    if m:
        try:
            return json.loads(m.group(1))
        except ValueError:
            pass
    return None


def math_statement(r):
    return (r.get("recovered_statement") or field(r["statement"], "statement")
            or field(r["statement"], "as_he_states") or r["statement"])


inventory = list(csv.DictReader((BASE / "INVENTORY.tsv").open(), delimiter="\t"))
by_sid = {r["source_id"]: r for r in inventory}
packet_map = tsv("CHAPTER_01_STATEMENT_MAP.tsv")
packet_path = OUT / "BLIND_STATEMENTS_CHAPTER_01.md"
packet_text = packet_path.read_text()
packet_hash = sha(packet_path.read_bytes())
headings = list(re.finditer(r"^### ((?:DP|TR|CI|DOC)-\d+)\. (.+)$", packet_text, re.M))
packets = {}
for i, m in enumerate(headings):
    end = headings[i + 1].start() if i + 1 < len(headings) else len(packet_text)
    body = packet_text[m.end():end].strip()
    body = re.split(r"^## ", body, maxsplit=1, flags=re.M)[0].strip()
    source_start = re.search(r"^Source:", body, re.M)
    assertion = body[:source_start.start()].strip() if source_start else body
    # DP-1 and DP-17 use the explicitly stated preceding conventions.
    packets[m[1]] = {"title": m[2], "statement": assertion,
                     "packet_line": packet_text.count("\n", 0, m.start()) + 1,
                     "packet_sha256": packet_hash}

historical = [json.loads(s) for s in (OUT / "INVENTORY_CHECK_PROVENANCE.jsonl").read_text().splitlines()]
audit_judgments = []
for unit, rel, report in [
    ("unit3", "unit3/audit_a/ROW_OUTCOMES.tsv", "unit3/audit_a/REPORT.md"),
    ("unit1", "unit1/audit_a/INDEPENDENT_AUDIT_ROWS_A.tsv", "unit1/audit_a/INDEPENDENT_AUDIT_A.md"),
]:
    path = BOOK + rel
    for line, event in enumerate(csv.DictReader((SRC / path).open(), delimiter="\t"), 2):
        location = path + ":" + str(line)
        targets = []
        ids = {event.get("id", ""), event.get("locator", "")}
        for r in inventory:
            if r["source_id"].startswith("DRAFT_RESULT:"):
                result_id = r["source_id"][len("DRAFT_RESULT:"):].split("@", 1)[0]
                if result_id in ids:
                    targets.append(r["source_id"])
            elif r["source"] == "idea" and (r["source_labels"] in ids or "IDEAS:" + r["source_labels"] in ids):
                targets.append(r["source_id"])
            elif r["source_id"].startswith("S:") and r["source_labels"] in ids:
                targets.append(r["source_id"])
        payload = {"source_audit_row": event, "source_report": BOOK + report,
                   "date": "2026-12-04 (dated source report; the row itself has no date column)",
                   "who": "Source report identifies GPT-6 Astra Pro, /root/read_136_a, inherited effort; numerical effort not exposed",
                   "current_run": "Earlier audit judgment retained, not a check performed in the current tome run"}
        audit_judgments.append({"history_event_id": "H-" + sha(js({"location": location, "event": event}))[:16],
                                "event": payload, "locations": [location], "statement_source_ids": targets})
save_jsonl("INVENTORY_CHAPTER01_AUDIT_JUDGMENTS.jsonl", audit_judgments)
historical = list({r["history_event_id"]: r for r in historical + audit_judgments}.values())
unit_history = {}
for unit in ["unit1", "unit3"]:
    relevant = []
    for event in historical:
        locations = [x for x in event.get("locations", []) if BOOK + unit + "/" in x]
        if locations:
            relevant.append({"history_event_id": event["history_event_id"], "locations": locations,
                             "event": event.get("event", {})})
    unit_history[unit] = {"scope": "Historical unit evidence; row-specific applicability must be read from its original scope. No current proof is asserted.",
                          "events": relevant}
(OUT / "INVENTORY_CHAPTER01_HISTORY.json").write_text(json.dumps(unit_history, ensure_ascii=False, indent=2) + "\n")

body_groups = collections.defaultdict(list)
for row in packet_map:
    if row["source_kind"] == "source body or diagnostic" and not row["inventory_source_id"]:
        body_groups[row["packet_id"]].append(row)

body_rows = []
body_lookup = {}
for pid, group in body_groups.items():
    primary = next((r for r in group if ".tex:" in r["source_location"]), group[0])
    path = primary["source_location"].split(":", 1)[0]
    sid = "BODY:" + path + "#" + pid
    unit = "unit3" if pid.startswith(("DP-", "DOC-")) else "unit1"
    labels = sorted({s for r in group for s in r["source_labels"].split(";") if s})
    locations = [r["source_location"] for r in group]
    ledger_ids = sorted({r["source_result_id"] for r in packet_map if r["packet_id"] == pid and r["source_result_id"]})
    related = [r["inventory_source_id"] for r in packet_map if r["packet_id"] == pid and r["inventory_source_id"]]
    row = {
        "row_id": "TA-B" + sha(sid)[:12], "source": "paper", "source_id": sid,
        "kind": "documentary scope" if pid == "DOC-1" else "inline assertion group",
        "statement": packets[pid]["statement"],
        "place": "Chapter " + primary["chapter_key"] + " / " + packets[pid]["title"],
        "printed_label": "not printed",
        "status": "Current tome integration pending; historical unit audit retained",
        "checks": js({"current_run": "Statement-only source reconciliation; no new proof check",
                       "statement_representation": "Editorial restatement in the frozen Chapter 1 packet; not claimed to be a verbatim source quotation",
                       "packet": "records/BLIND_STATEMENTS_CHAPTER_01.md:" + str(packets[pid]["packet_line"]),
                       "packet_sha256": packet_hash, "historical_unit_evidence": "records/INVENTORY_CHAPTER01_HISTORY.json#" + unit,
                       "linked_ledger_statement_ids": ledger_ids, "related_inventory_source_ids": related}),
        "credited_to": "Attribution and current literature comparison pending; source attribution retained in packet and cited-result rows",
        "reason": "The canonical body states this mathematics inline or in an example/diagnostic. The earlier theorem-environment parser did not create a row for it. This row preserves the complete statement-only extraction and exact source locators; its relation to overlapping ledger and indexed assertions is recorded separately, without semantic merger.",
        "source_recorded_status": "The supplied " + unit + " audit accepts the specified frozen source body and individually scoped diagnostics; exact events and their scopes are retained in records/INVENTORY_CHAPTER01_HISTORY.json. Stale pending sentences are not treated as cancelling later recorded checks.",
        "current_run_status": "awaiting statement-specific current rederivation; historical checks retained",
        "source_location": " ; ".join(locations), "proof_location": " ; ".join(locations),
        "source_run": "HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z",
        "source_labels": ";".join(labels), "source_sha256": sha((SRC / path).read_bytes()),
        "statement_difference": "Statement-only editorial extraction; source wording is identified by file hash and exact lines. No change of mathematical content is approved by this documentary operation.",
        "chapter_key": primary["chapter_key"], "routing_status": "provisional statement-specific source placement",
        "routing_reason": primary["scope"] + "; current proof and final printed placement pending",
    }
    body_rows.append(row)
    body_lookup[pid] = row
save_jsonl("INVENTORY_CHAPTER01_BODY_ROWS.jsonl", body_rows)

complete_packet_rows = []
for row in packet_map:
    r = dict(row)
    if not r["inventory_source_id"]:
        target = body_lookup[r["packet_id"]]
        r["inventory_source_id"] = target["source_id"]
        r["inventory_row_id"] = target["row_id"]
        r["relation"] = "Explicit inline assertion group, editorially extracted from these exact physical source locators; no proof or same-statement verdict"
    complete_packet_rows.append(r)
save_tsv("INVENTORY_CHAPTER01_PACKET_ROWS.tsv", complete_packet_rows, list(packet_map[0]))

# Each entry below is a statement comparison by the inventory worker.  A packet
# identifier is a coverage lead, never an accepted proof-status decision.
manual = {}


def register(short, pids, relation, reason):
    sid = short if short.startswith("E:") else "E:DOSSIER_CRISTAUX_DESCENTES:" + short
    if sid not in by_sid:
        raise ValueError("Missing exact source ID " + sid)
    manual[sid] = (pids, relation, reason)


specs = """
CL-SA15-001|TR-3|packet has narrower stated scope|The source says modules generally; TR-3 explicitly treats finite locally free modules. Do not equate the full coefficient scopes.
CL-SA15-002||outside current packet|Crystalline first Chern class necessity is a separate line-bundle assertion, despite occurring on the same scan.
CL-SA15-003||outside current packet|The proposed sufficiency of a first Chern obstruction is not the rational stratification equivalence.
CL-SA15-005|DP-11|qualified category comparison|The original initial Artinian/residue-field formulation needs its category fixed; DP-11 states initiality for W-algebras with a cutoff on the distinguished p and excludes canonical-base compatibility.
CL-SA15-006|DP-10;DP-12|specified components|The valuation-one carry coefficients and the valuations of the centering constants are separate components of the packet statements.
CL-SA15-007|DP-10;DP-12|specified components|The Lambda box basis and its translated Theta basis are both retained; no PD quotient conclusion follows from either additive basis statement.
CL-SA15-008|DP-12|same normal-form component subject to hypotheses|All-r coefficient ideals are stated explicitly in DP-12. Preserve the characteristic-zero domain and p-local hypotheses and the ordinary-ring qualification.
CL-SA15-009|DP-12|scope qualification required|The exact scalar annihilator is broader than the length statement. Length p^(nu+1) is asserted only when W is a DVR with uniformizer p.
CL-SA15-010|DP-10|same weighted-vanishing component|Weighted monomial vanishing is a ring assertion, distinct from the universal PD initial property.
CL-SA15-011|DP-12|same centering component|The factorial identity for lambda_i is retained. It does not impose canonical-base PD compatibility on the quotient.
CL-SA15-017|DP-8|specified arithmetic component|Legendre's digit identity and the supremum give the thresholds; a full statement and locator remain required.
CL-SA15-018|DP-8|packet specialization|The dossier's valuation formulation is broader than the explicitly mixed-characteristic DVR scope of DP-8. Do not erase this distinction.
CL-SA15-025|DP-1|partial explicit coverage|The conventions and factorial consequence are present; the general multinomial and integer-homogeneity consequences need explicit placement or a known-result locator.
CL-SA15-026|DP-3;DP-5|partial explicit coverage|The free-PD universal property is present; the specific identity with the PD envelope of Sym(M) is not separately stated in the packet.
CL-SA15-027|DP-5|same absolute-envelope component|Absolute initiality is retained; any relative version must name a chosen base PD structure and compatible target category.
CL-SA15-028|DP-5|partial explicit coverage|The precise intersection K intersect J criterion is present. The additional description of the PD ideal generated by x_i needs its own placement.
CL-SA15-029|DP-14|additional ordinary-ideal lemma|The source's N-generator ordinary-nilpotence bound has no PD assumption. The stronger PD-filtration statement in DP-14 does not literally state this ordinary lemma.
CL-SA15-030|DP-15|packet claims a weaker sufficient hypothesis|DP-15 allows element-dependent terminating PD sums; the dossier here assumes uniform nilpotence. The stronger scope needs current proof before replacing the earlier wording.
CL-SA15-031|DP-15|correction candidate|The source's logarithm sign is opposite to the required linear term. Preserve its separate counterexample and corrected statement, pending current rederivation.
CL-SA15-032|DP-7|same digit-generation component|Retain the p-unit digit coefficient; do not identify it with one.
CL-SA15-033|DP-6;DP-7|question not settled by identification alone|The specific incomplete adjacent-power/addition presentation is a separate question. A correct gamma_p criterion does not by itself prove that the manuscript's selected relations suffice.
CL-SA15-034|DP-3|same necessary relation component|The cyclic generator requires (a^n-b^n)d_n=0 when (a-b)u=0, not the stronger ordinary annihilator condition.
CL-SA15-035|DP-6|same uniqueness component|The p-unit iteration orientation is needed over rings with p-torsion and must remain explicit.
CL-SA15-036|DP-6|same criterion with a redundant recorded hypothesis|The source includes the factorial identity; the packet derives it from addition and scalar rules. Current proof must justify this hypothesis removal.
CL-SA15-037|DP-7|negative answer to a recorded question|The coefficient-one wording is a question, not an asserted false theorem. The p=3,n=2 example answers it negatively.
CL-SA15-038|DP-1|principal-ideal specialization|Torsion freeness and landing in the specified ideal are both retained; the principal-generator reduction uses homogeneity.
CL-SA15-039|DP-9|counterexample to a source assertion|Ambient integrality is insufficient. The packet gives a domain counterexample; other source counterexamples remain distinct.
CL-SA15-040|DP-8|same DVR existence component|Preserve weak inequality e<=p-1 and uniqueness; it is not the convergence inequality.
CL-SA15-041|DP-8;DP-14|additional finite-quotient nilpotence assertion|The source concerns induced PD nilpotence on V/(pi^m), m>1. DP-8 only states valuation convergence and does not state this quotient result.
CL-SA15-050|DP-4|partial explicit coverage|Coefficient refinement/permutation identities for arbitrary finite families are broader than the displayed quadratic example and need an explicit general law statement or exact citation.
CL-SA15-051|DP-4|partial explicit coverage|All scalar extensions and coefficient naturality are essential to reconstruction; compatibility on original-module points alone is insufficient.
CL-SA15-088||outside current packet|Determining points of the topoi is a separate question, not a principal-parts or connection theorem.
CL-SA15-147|DP-6;DP-7|same unit and negative-example components|The iterated-gamma_p coefficient and the gamma_(p^i) digit coefficient are different formulas; both are units and share the p=3,n=2 negative example.
CL-SA15-181|TR-1;TR-6|specified components|Multiple scalar actions, principal-parts representability and the extra-vertex construction are separately identified.
CL-SA15-182|TR-5;TR-6|partial explicit coverage|The order-shift maps and stationary sections are present; the full asserted stratified pro-map/category statement needs its coefficient and category hypotheses checked.
CL-SA15-183||additional pro-category question|No Artin-Rees abelian-category theorem is stated in TR-1 through TR-6. Preserve it for Chapter 2 or a precise appendix statement.
CL-SA15-184|TR-6|same construction with explicit scalar qualification|The actual compatible contraction supports this particular limit construction. It does not imply exactness of arbitrary inverse limits or linearity for one common left action.
CL-SA15-185|CI-1|conditional Chapter 2 handoff|Retain realization, boundedness and cohomology/base-change hypotheses; none is erased by the packet.
CL-SA15-186|CI-1|unsettled source strengthening|Flatness alone is not asserted sufficient in CI-1. Merely adding the required cohomology/base-change condition does not supply a counterexample to the original proposal.
CL-SA15-187|CI-2;CI-5|packet has narrower cohomological scope|CI-5 fixes locally Noetherian Q-base, smooth separated finite type and finite locally free crystal. The source's broader wording is retained separately.
CL-SA15-188|CI-6|packet only a field/elliptic specialization|CI-6 treats elliptic curves over an algebraically closed field at Witt length one. It does not prove the full ordinary-abelian-scheme assertion over the indicated Artin base.
SA15-1||outside current packet|The question of points of several topoi is not answered by coefficient-category equivalences.
SA15-2|TR-3|packet has narrower module scope|The Q-base correction is retained, but the packet's finite locally free restriction is narrower than the recorded module assertion.
SA15-3||outside current packet|The line-bundle Chern-obstruction proposal remains separate, with its uncertain coefficient group.
SA15-4||documentary reading record|The resolved adjective and still-uncertain Chern superscript do not create an additional rational transport theorem.
SA15-6|DP-11|qualified category comparison|Keep the original Artinian/residue-field initial-object wording beside the specified universal W-algebra cutoff category.
SA15-7|DP-12|same centering component|Translation by the rational factorial constants is distinct from canonical-base compatibility.
SA15-8|DP-12|same all-r ordinary normal-form component|The exact coefficient moduli and constant modulus are retained; PD descent is not inferred.
SA15-9|DP-10;DP-12|historical computation proposal|A suggested finite computation is not the universal theorem or a current computation; actual previous executed checks remain in the history registry.
SA15-10|DP-10|same weighted-vanishing component|This is the weighted carry consequence, not another identifier for the full initial-object theorem.
SA15-11|DP-10;DP-12|documentary reading record|Factorial placement and carry-letter observations remain reading evidence; no original line is silently reconstructed.
SA15-20|DP-8|packet specialization|The exact valuation formula is retained; the packet fixes a DVR rather than every possible nonarchimedean valuation setting.
SA15-21|DP-6;DP-7;DP-8|historical diagnostic proposal|Digit-sum test ideas are related to several statements, with the original proposal status retained.
SA15-22|DP-8|documentary formula discrepancy|Missing factorial marks and incompatible digit bounds need source-image resolution; do not label the mathematical question open merely because notation is uncertain.
SA15-23||documentary record|Correction marks, cover headings and docket information have no separately asserted Chapter 1 theorem.
SA15-31|DP-1;DP-17|definition and elementary consequences|Retain nonunital versus ambient-ideal scalar conventions, and separately place any general multinomial consequences.
SA15-32|DP-1;DP-2|uniqueness and torsion diagnostic|Torsion-free uniqueness is not existence on an arbitrary ideal; the square-zero example supplies the different-structure contrast.
SA15-33|DP-3;DP-5|partial explicit coverage|The free-PD universal property is present; the precise symmetric-algebra-envelope identity remains an additional explicit consequence to place.
SA15-34|DP-3|historical proof proposal|Free presentations and descent are proposed mechanisms, not extra proof certificates in this run.
SA15-35|DP-5|qualified envelope component|Keep the gamma_1 relation and PD-stable kernel. The cancelled wider pushout calculation supplies no proved extra universal property.
SA15-36|DP-5|partial explicit coverage|The intersection version of quotient descent is retained. The generated-PD-ideal formula is an additional component requiring explicit placement.
SA15-37|DP-5|historical proof proposal|Term-by-term PD-stability checking is recorded as proposed work, not a new independent result.
SA15-38|DP-14;DP-15|composite with one extra ordinary lemma|The ordinary N-generator nilpotence lemma is distinct from the PD-filtration bound; finite Exp/Log has its own termination hypotheses.
SA15-39|DP-15|source-sign correction candidate|The source has (-1)^n and the rational dual-number witness distinguishes it from the correct positive linear term.
SA15-40|DP-3;DP-5|documentary domain and notation issues|Overwritten ideals and the PD argument outside its indicated domain remain source reading evidence, not silently repaired original text.
SA15-48|DP-6;DP-7|partial coverage with a retained question|p-typical generation is present; sufficiency of the manuscript's selected adjacent relations is not thereby proved.
SA15-49|DP-6;DP-7|historical proof proposal|A carry induction is a proposed route for the separate relation-completeness question.
SA15-50|DP-3|necessary relation with uncertain wider scope|The cyclic representative-independence condition is covered; the overwritten boxed range is not reconstructed by topic recognition.
SA15-51|DP-3|historical proof proposal|The substitution/carry suggestion retains its source status and does not certify all missing principal-ideal relations.
SA15-52|DP-3|source-reading gate|Uncertain connector, factorial and boxed range prevent identification of the strongest original relation. This is a source-scope gate, not a verdict that the theorem is open.
SA15-60|DP-6|same p-operation component|Retain the unit iteration orientation in torsion; differing iteration coefficients are not interchangeable.
SA15-61|DP-6|historical proof proposal|Recursion and admissibility tests are distinct from the accepted criterion and must not be counted as extra current checks.
SA15-62|DP-6|documentary reading record|The confirmed factorial and remaining exponent notation are preserved without changing the source text.
SA15-63|DP-6;DP-7|criterion and negative-coefficient answer|The p-operation criterion and the coefficient-one question receive different mathematical dispositions.
SA15-64|DP-7|historical diagnostic proposal|The proposed p=3,n=2 test has a concrete packet counterpart, but the history remains separately attributed.
SA15-69|DP-4|partial coefficient-law coverage|Arbitrary refinement/permutation formulas require explicit placement beyond the packet's quadratic illustration.
SA15-70|DP-4|historical proof proposal|The three-summand test and all-scalar-extension evaluation are not a substitute for the full reconstruction theorem.
SA15-71|DP-4|documentary reading gate|The uncertain summation constraints and final index remain source-reading questions.
SA15-76|DP-1;DP-3|additional torsion-sensitive principal-ideal criterion|The normalized sequence statement allows rings with torsion; DP-1 is explicitly torsion free. Do not count the broader criterion as proved by that specialization.
SA15-77|DP-9|same false sufficiency; different source witness|The source refers to a rank-three torsion-free ring witness, whereas DP-9 uses a domain inside Q[t]. Preserve both arguments when they differ in method.
SA15-78|DP-1;DP-3|historical proof proposal|Representative-independence work is related to the broader principal-ideal criterion and retains its own source status.
SA15-79|DP-9|additional distinct counterexample|A=Z1 plus Zx plus Zy with x^2=2y and xy=y^2=0 is not the packet's domain example. Its complete elementary argument must be retained separately.
SA15-80|DP-3|cancelled-source record|The cancelled representative-independence block is documentary evidence, not a proved general criterion.
SA15-81|DP-8;DP-14|partial coverage|The DVR existence threshold is present; the induced finite-quotient PD-nilpotence assertion is not explicitly stated in the packet.
SA15-202|TR-1;TR-6|specified principal-parts components|Preserve the different scalar actions and the actual shifted augmentation.
SA15-203|TR-1;CI-1|additional completion comparison|The noetherian/coherent recovery of a quotient system from its limit is not part of the purely algebraic representability statement TR-1.
SA15-204|TR-5|documentary page order|Scan 059's textual placement is source provenance, not another differential-operator theorem.
SA15-205|TR-5;TR-6|partial pro-category coverage|Order shift and stationary sections are present; full cartesian base-change and stratified pro-map claims need their precise category statement.
SA15-206|TR-5|same elementary diagnostic|The commutator [partial_t,t]=1 and the left-linear shifted map are the same bounded example.
SA15-207||additional pro-category question|The Artin-Rees abelian-category and quasi-coherence questions remain outside the current transport assertions.
SA15-208|TR-6|specified contractible construction|Preserve the construction-specific compatible contraction; no arbitrary inverse-limit exactness follows.
SA15-209|TR-6|historical computation proposal|The affine-line contraction test is a proposed diagnostic, with existing executed histories retained separately.
SA15-210|CI-1|conditional Chapter 2 handoff|Derived realization, boundedness and relevant inverse-limit conditions remain explicit.
SA15-211|CI-1|unsettled source strengthening|The packet assumes the necessary cohomology/base-change property and does not itself settle whether flatness alone suffices.
SA15-212|CI-1|same qualified spectral-sequence component|The concentration-in-one-row consequence retains all preceding realization and base-change hypotheses.
SA15-213|CI-1|historical audit proposal|An audit of bicomplex and derived-limit terms is not an additional mathematical theorem.
SA15-214|CI-2;CI-5|packet has narrower cohomological scope|The packet fixes locally Noetherian rational base and finite locally free coefficients; broader source coefficient scopes remain recorded.
SA15-215|CI-2|packet contains only the diagnostic specialization|The full polynomial-line H0 and H1 module formulas are stronger than the two formal-line nonvanishing examples stated in CI-2.
SA15-216|CI-6|historical withdrawal with partial example|The packet's elliptic algebraically closed field case diagnoses the failure but does not state every Artin-base ordinary-abelian case.
SA15-217|CI-6|cross-chapter historical comparison|The later Gauss-Manin ordinary-stratification failure is separate from the infinitesimal-cohomology elliptic calculation.
SA15-225||outside current packet|The wider coefficient/Leray and Monsky-Washnitzer programme is not the conditional formalization theorem alone.
SA15-234||outside current packet|The integral/torsion/rational lift-comparison programme retains its separate crystalline and weak-lifting hypotheses.
D12-11||documentary record|A grammatical agreement ending has no mathematical assertion to prove.
D12-12||documentary record|The lecture dates are historical metadata, not a divided-power assertion.
D12-626|DP-1;DP-14;DP-15;DP-16|composite source reminder with correction candidates|The weak factorial-weight cutoff, finite logarithm and noninverse example must be separated. The source's false-as-stated wording is not automatically upgraded in this run.
SA15-297|DP-8|same DVR threshold component|This later manuscript occurrence repeats the weak maximal-ideal existence threshold, not the strict convergence claim.
ASSESSMENT:MP-SA15-64|TR-5|additional pro-category question|The bounded-order operator construction does not settle the full Artin-Rees category question.
ASSESSMENT:MP-SA15-65|TR-6;CI-1|composite qualified programme|Separate the compatible contraction from derived-limit and cohomology/base-change assertions; no unconditional flatness implication is adopted.
ASSESSMENT:MP-SA15-66|CI-6|withdrawn hope with a bounded packet example|The ordinary elliptic field calculation is a diagnostic specialization, not every original proposed p-adic theory.
ASSESSMENT:MP-SA15-82|TR-5;CI-1|broader Chapter 2 cohomology programme|The completed Cech-Alexander calculation and cover-of-final-object statement require their own precise hypotheses and are not wholly covered by order-shift maps.
LINK:020|TR-5|documentary literature lead|The recorded Liu bounded-shift/Serre-quotient source is evidence about the pro-category, not an indexed equivalent theorem.
LINK:051|DP-8|documentary cross-page link|The weak existence and strict nilpotence/convergence boundaries remain separate assertions.
LINK:052|DP-5|documentary cross-page link|Envelope and quotient algebra lead into restricted-site assertions in Chapter 2; only the algebraic components belong to this packet.
LINK:070|DP-6|documentary source locator|The row records p-operation literature; its label 07H4 does not override the packet's actual operative Lemma 23.5.3, Tag 07GS.
LINK:071|DP-4|documentary source locator|Roby's coefficient-law result is a literature lead; recognition does not reconstruct the overwritten manuscript coefficient.
LINK:072|DP-8|documentary source history|The row explicitly distinguishes a prior BO1978 opening from a failed later retrieval; neither is represented as a new opening here.
LINK:096|DP-8|documentary cross-page link|Digit valuations connect the same threshold statements; the link is not a separate proof.
LINK:107|DP-10;DP-11;DP-12;DOC-1|documentary formalization-scope record|Hua's reported r=0 formalization and the all-r mathematics have different source-version scopes; no Lean execution is asserted.
SOURCE:EGA0IV|DP-3;DP-4|source-identity mismatch retained|Despite the index eid's EGA0IV name, its text is a Roby1963 check-event record. It is not an EGA theorem statement and is not merged with a mathematical assertion.
"""
for line in specs.strip().splitlines():
    register(*line.split("|", 3))

external_specs = [
    ("E:RESEARCH_SA15:thm:DE-PD-pi", "DP-6", "same mathematical criterion; proof repair retained", "Results library 229.66. Cleanup fixes the false integer claim for (r^p-r)/p! to p-local integrality; its theorem agrees with Stacks 07GS. Current checking and printed placement remain pending."),
    ("E:RESEARCH_SA17:B:PD-bounds", "DP-23", "stronger integrated statement in frozen supplement 1", "Results library 699.224. Original p-complete ring bounds and later arbitrary Z_(p)-algebra optimal tm-v_p(m!) bound differ. The exact cutoff is finite except p=2,t=1,N>=2. Preserve all versions and rederive the strengthened statement separately; statement-only supplement 1 has SHA256 b47714010689c0001f1d770a928b9e3da27346e703551fe6f23667129bf89b4f."),
    ("E:DOSSIER_DE_RHAM:SA08-C206", "DP-23;EX-4", "additional tail-ideal assertion", "The source gives the whole ideal generated by all divided powers of p of degrees at least i, with exponent the minimum over the tail. It is not the possibly nonmonotone exact-weight exponent. The statement is in the index's final dossier source and is not one of the malformed checkpoint excerpts."),
    ("E:RESEARCH_SA09:A1.1", "DP-3;DP-4", "partial exact classical overlap", "Universal homogeneous-law representation and arbitrary base change agree; the full direct-sum formula in A1.1 is not separately displayed in the packet. No new-result credit is assigned."),
    ("E:hua-hexagon-2611.00125v3:unnumbered-part17-6", "DP-10", "specified factorial component", "Integral block-counting quotient and its prime valuation are a component, not the full finite-ring theorem."),
    ("E:hua-hexagon-2611.00125v3:unnumbered-part17-20", "DP-11", "specified universal-property component", "Retain the characteristic-zero p-local domain and the prescribed vanishing on the distinguished p; canonical-base compatibility is not inferred."),
    ("E:hua-hexagon-2611.00125v3:unnumbered-part17-38", "DP-12", "annihilation component only", "An upper annihilator bound is not by itself the directness or exactness of the normal form."),
    ("E:hua-hexagon-2611.00125v3:unnumbered-part17-52", "DP-12", "r=0 normal-form component", "Direct sum, exact scalar order and length retain their different coefficient hypotheses; the length requires a DVR with uniformizer p."),
    ("E:hua-hexagon-2611.00125v3:unnumbered-part17-83", "DP-12;DOC-1", "all-r proposed/formalization distinction", "The source calls the further quotient formula proposed. An r=0 formalization mark does not establish this family; source status remains distinct from current proof work."),
    ("E:STACKS_EXT_01_LIBRARY:remark-differential-operators", "TR-1;TR-2", "partial overlap with broader coefficient theorem", "Principal-parts representation is common, but differential smoothness, D-module and quasi-nilpotence distinctions in this remark exceed the packet's finite locally free smooth stratification statements."),
    ("E:DOSSIER_DE_RHAM:REF:Sullivan1977", "DP-3;DP-4", "source-identity mismatch retained", "The indexed text is actually a REF:Roby1963 source-check event. Keep exact eid and text, and do not cite it as Sullivan's theorem."),
    ("E:DOSSIER_DE_RHAM:REF:deRham1931", "DP-3;DP-4", "source-identity mismatch retained", "The indexed text is actually a REF:SGA4XVII source-check event about polynomial laws and Gamma. It is not de Rham1931 mathematics."),
]
for spec in external_specs:
    register(*spec)

source_map = []
updates = []


def map_row(r, pids, relation, reason, source_type):
    return {"source_id": r["source_id"], "inventory_row_id": r["row_id"], "source_type": source_type,
            "packet_ids": pids, "scope_relation": relation, "reason": reason,
            "source_statement": math_statement(r), "source_location": r["source_location"],
            "source_recorded_status": r["source_recorded_status"], "historical_checks": r["checks"],
            "library_number": r.get("library_number", ""), "library_survivor": r.get("library_survivor", ""),
            "library_cleanup_statement": r.get("library_proposed_statement", ""),
            "library_cleanup_prior_statement": r.get("library_prior_statement", ""),
            "library_fault": r.get("library_fault", ""), "integration_statement": r.get("integration_proposed_statement", ""),
            "integration_origin": r.get("integration_origin", ""), "integration_literature": r.get("integration_literature", ""),
            "current_status": "Documentary statement/scope reconciliation only; no new proof verdict",
            "printed_label": "", "current_proof_coverage": "pending"}


for sid, (pids, relation, reason) in manual.items():
    source_map.append(map_row(by_sid[sid], pids, relation, reason, "assigned index"))
    if pids and "outside" not in relation:
        # Editorial subject routes only. Composite CI handoffs remain explicit.
        chapters = set("02" if x.startswith("CI-") else "01" for x in pids.split(";"))
        if len(chapters) == 1:
            chapter = next(iter(chapters))
            updates.append({"source_id": sid, "set": {"chapter_key": chapter,
                "place": "Chapter " + chapter + " / " + pids + "; exact printed placement pending",
                "routing_status": "statement-specific reconciliation; proof and final placement pending",
                "routing_reason": relation + ": " + reason}})

idea_packets = {"CR01": "TR-1;TR-5;TR-6", "CR02": "TR-4;CI-1;CI-2;CI-3;CI-5;CI-6",
                "CR05": "DP-10;DP-11;DP-12;DP-13", "CR06": "DP-1;DP-2;DP-3;DP-5;DP-14;DP-15;DP-16;DP-17;DP-18;DP-19;DP-20;DP-21",
                "CR29": "DP-3;DP-4;DP-6;DP-7", "CR30": "DP-8;DP-9;DP-14;DP-16"}
for r in inventory:
    if r["source"] == "idea" and r["source_labels"] in idea_packets:
        pids = idea_packets[r["source_labels"]]
        reason = "Physical IDEA occurrence retained with its exact source version and examples. "
        reason += "This composite spans transport in Chapter 1 and explicit cohomology handoffs to Chapter 2." if r["source_labels"] == "CR02" else "Packet components are coverage leads; no theorem-proof status follows from the IDEA's explanatory text."
        source_map.append(map_row(r, pids, "physical idea record; no duplicate row deleted", reason, "idea"))
        updates.append({"source_id": r["source_id"], "set": {"chapter_key": "01;02" if r["source_labels"] == "CR02" else "01",
            "place": "Chapter 1" + (" and Chapter 2" if r["source_labels"] == "CR02" else "") + " / " + pids + "; coverage pending",
            "routing_status": "explicit IDEA component map; current proof coverage pending", "routing_reason": reason}})

finding_packets = {"1.": "DP-9", "2.": "DP-7", "3.": "DP-13", "4.": "DP-19", "5.": "DP-22"}
for r in inventory:
    if r["source_id"].startswith("FINDING:") and "/NEW_FINDINGS_UNIT3.md#" in r["source_id"]:
        title = r["source_id"].split("#", 1)[1]
        pid = next(v for k, v in finding_packets.items() if title.startswith(k))
        reason = "The complete source section is retained in INVENTORY_FINDINGS_COVERAGE.jsonl; its original inventory lead stopped before a displayed formula. The frozen packet now supplies its complete statement-only restatement without deleting the original lead or source version."
        source_map.append(map_row(r, pid, "same diagnostic subject; complete statement now exposed", reason, "draft finding"))
        updates.append({"source_id": r["source_id"], "set": {"chapter_key": "01", "place": "Chapter 1 / " + pid + "; proof coverage pending",
            "routing_status": "finding matched to a precise packet diagnostic", "routing_reason": reason,
            "current_proposed_statement": packets[pid]["statement"],
            "current_qualification_source": "records/BLIND_STATEMENTS_CHAPTER_01.md:" + str(packets[pid]["packet_line"]),
            "current_qualification_status": "Complete editorial statement extraction; no current mathematical acceptance",
            "statement_difference": "Original source lead preserved; complete statement-only packet extraction supplied in current_proposed_statement. Source unit audit and stale pending sentences retain their dated scope."}})

ledger_packet = collections.defaultdict(set)
for r in packet_map:
    if r["source_kind"] == "cited-result ledger statement":
        ledger_packet[r["source_result_id"]].add(r["packet_id"])
for r in inventory:
    if r["source_id"].startswith("DRAFT_RESULT:"):
        result_id = r["source_id"][len("DRAFT_RESULT:"):].split("@", 1)[0]
        if result_id in ledger_packet:
            source_map.append(map_row(r, ";".join(sorted(ledger_packet[result_id])), "complete retained ledger statement version",
                "Exact physical versions are in INVENTORY_DRAFT_RESULT_MAP.tsv. Differing accepted/pending application histories are retained; no current proof verdict follows from their text identity or rephrasing.", "draft result ledger"))

for r in body_rows:
    pid = r["source_id"].split("#")[-1]
    source_map.append(map_row(r, pid, "new explicit inventory representation of inline source mathematics",
        "Editorial packet restatement tied to exact source lines and hash; distinct ledger/index rows are linked without semantic merger.", "source body assertion group"))
for r in packet_map:
    if r["source_kind"] == "source body or diagnostic" and r["inventory_source_id"]:
        source_map.append(map_row(by_sid[r["inventory_source_id"]], r["packet_id"], "exact formal source-body occurrence",
            "Existing theorem-environment identity retained; current proof checking pending.", "formal body statement"))

source_columns = ["source_id", "inventory_row_id", "source_type", "packet_ids", "scope_relation", "reason", "source_statement", "source_location", "source_recorded_status", "historical_checks", "library_number", "library_survivor", "library_cleanup_statement", "library_cleanup_prior_statement", "library_fault", "integration_statement", "integration_origin", "integration_literature", "current_status", "printed_label", "current_proof_coverage"]
save_tsv("INVENTORY_CHAPTER01_SOURCE_MAP.tsv", source_map, source_columns)
save_jsonl("INVENTORY_CHAPTER01_RECONCILIATION_UPDATES.jsonl", updates)

versions = []
for r in source_map:
    if r["library_cleanup_statement"] or r["integration_statement"] or (r["source_type"] == "draft result ledger" and "@" in r["source_id"]):
        versions.append(r)
save_tsv("INVENTORY_CHAPTER01_VERSIONS.tsv", versions, source_columns)

original_routes = [r for r in tsv("ARCHITECTURE_ROW_ROUTES.tsv") if r["chapter_key"] == "01"]
route_review = []
for route in original_routes:
    r = by_sid[route["eid"]]
    match = manual.get(r["source_id"])
    if match:
        pids, relation, reason = match
        covered = "has a statement-specific comparison; full coverage not asserted"
    else:
        pids, relation = "", "outside the selected DP/TR packet"
        covered = "not covered by the current packet"
        sid = r["source_id"]
        if sid.startswith(("E:RESEARCH_SA08:", "E:RESEARCH_SA08_C3_D031:")):
            reason = "The actual statement concerns graded/simplicial PD de Rham algebras, cohomology operations, liftings or homotopical comparison. It is not the ungraded PD algebra/transport assertion selected for this unit; chapter routing requires a separate subject decision."
        elif sid.startswith("E:VOL_III_B_CRYSTALS:"):
            reason = "The actual volume statement is an additional cochain, graded-algebra or lifting result. Its occurrence in a provisional divided-power subject route does not establish coverage by DP-1 through DP-23."
        elif sid.startswith("E:DOSSIER_DE_RHAM:"):
            reason = "Read the exact retained source statement: it concerns a graded/cochain/convolution construction or a source-check record outside this selected unit. The original provisional subject route remains to be reconciled."
        else:
            reason = "The retained exact statement has no demonstrated same-scope counterpart in this packet. A shared algebraic term or source metadata is insufficient to count it as printed or proved."
    route_review.append({"source_id": r["source_id"], "inventory_row_id": r["row_id"],
                         "library_number": r["library_number"], "original_route": "01",
                         "packet_ids": pids, "coverage": covered, "scope_relation": relation, "reason": reason,
                         "source_statement": math_statement(r), "source_location": r["source_location"],
                         "recovered_statement_location": r["recovered_statement_location"],
                         "source_recorded_status": r["source_recorded_status"],
                         "current_proof_coverage": "pending; no current proof verdict from this routing review"})
save_tsv("INVENTORY_CHAPTER01_ORIGINAL_ROUTE_REVIEW.tsv", route_review, list(route_review[0]))
remaining = [r for r in source_map if r["source_type"] == "assigned index" and
             re.search(r"additional|partial|narrower|question|gate|unsettled|outside|qualified category|composite", r["scope_relation"])]
save_tsv("INVENTORY_CHAPTER01_REMAINING_SCOPE.tsv", remaining, source_columns)

# A chapter with no demonstrated index-eid equivalent gets an explanatory
# register attached to real rows, never an invented library number or fake eid.
cartier = []
decisions = [json.loads(s) for s in (OUT / "INVENTORY_CARTIER_ACCEPTED_DECISIONS.jsonl").read_text().splitlines()]
for decision in decisions:
    sid = decision["source_id"]
    r = by_sid[sid]
    cartier.append({"source_id": sid, "inventory_row_id": r["row_id"], "chapter_key": "12",
        "printed_label": r["printed_label"], "library_number": r["library_number"],
        "library_link_decision": "No demonstrated indexed equivalent with a library number",
        "reason": "The exact draft/IDEA statement is covered in Chapter 12. The bounded cote93/177–186 and provisional-route audit establishes no same-scope index eid; all nine provisional indexed routes were unrelated and were corrected. A shared word such as Cartier or Pfaffian is insufficient for a library link.",
        "evidence": "records/INVENTORY_CARTIER_INDEX_AUDIT.tsv; records/INVENTORY_CARTIER_LIBRARY_LINKS.tsv; records/CARTIER_COVERAGE.tsv"})
save_tsv("INVENTORY_CARTIER_LIBRARY_ABSENCE.tsv", cartier, ["source_id", "inventory_row_id", "chapter_key", "printed_label", "library_number", "library_link_decision", "reason", "evidence"])

counts = {"packet_physical_rows": len(packet_map), "previous_blank_body_or_diagnostic_rows": sum(not x["inventory_source_id"] for x in packet_map),
          "new_inline_assertion_groups": len(body_rows), "all_packet_rows_have_inventory_ids": all(r["inventory_source_id"] for r in complete_packet_rows),
          "source_comparison_rows": len(source_map), "source_types": dict(collections.Counter(r["source_type"] for r in source_map)),
          "index_statement_comparisons": len(manual), "version_comparisons": len(versions),
          "historical_unit_event_objects": {k: len(v["events"]) for k, v in unit_history.items()},
          "documentary_updates": len(updates), "current_proof_status_upgrades": 0,
          "original_chapter01_index_routes_reviewed": len(route_review),
          "original_routes_with_no_packet_counterpart": sum(not r["packet_ids"] for r in route_review),
          "bounded_index_scope_items_remaining": len(remaining),
          "cartier_library_absence_rows": len(cartier), "packet_sha256": packet_hash,
          "limit": "This is a statement, scope and provenance reconciliation. It is not an exhaustive audit of every mathematically related chapter or a proof certificate."}
(OUT / "INVENTORY_CHAPTER01_COUNTS.json").write_text(json.dumps(counts, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(counts, ensure_ascii=False, indent=2))
