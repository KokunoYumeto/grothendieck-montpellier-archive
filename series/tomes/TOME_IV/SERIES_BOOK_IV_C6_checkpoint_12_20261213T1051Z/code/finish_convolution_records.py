"""Complete explanatory records after the separately gated Chapter 6 admission.

Prepared without executing.  This script derives dates, counts and page names
from the actual admission.  It does not change the manuscript, inventory,
provenance, status, link or event tables, and creates no new proof event.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import io
import json
import re

R = Path(__file__).resolve().parents[1]
W = R.parent / "work_analysis/convolution_chapter"
A = R.parent / "work_analysis/convolution_root_independent"
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; /root/prompt_scope_audit"
ADMISSION = R / "records/CONVOLUTION_ADMISSION_RECEIPT.json"
DONE = R / "records/CONVOLUTION_POST_ADMISSION_RECORDS.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def rows(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def tsv_text(values, fields):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t")
    writer.writeheader()
    writer.writerows(values)
    return stream.getvalue()


def main():
    assert ADMISSION.is_file(), "The independent admission must be completed first."
    admission = load(ADMISSION)
    admission_hash = sha(ADMISSION)
    if DONE.exists():
        assert load(DONE)["admission_receipt_sha256"] == admission_hash
        print(json_text({"already_completed": True, "receipt": str(DONE)}))
        return
    audit_path = R / "records/CONVOLUTION_AUDIT_RECEIPT.json"
    audit = load(audit_path)
    packet = R / "records/convolution"
    candidate_path = packet / "CHAPTER_CANDIDATE_RECEIPT.json"
    candidate = load(candidate_path)
    formal = {item["label"]: item for item in load(packet / "CHAPTER_PRINTED_STATEMENTS.json")}
    formal_verdicts = {item["label"]: item for item in rows(R / "records/convolution_statement_verdicts.tsv")}
    decisions = rows(packet / "CHAPTER_ROW_CANDIDATES.tsv")
    row_verdicts = {item["row_id"]: item for item in rows(R / "records/convolution_row_verdicts.tsv")}
    changes = load(R / "records/CONVOLUTION_ADMISSION_CHANGES.json")
    binding_path = R / "records/CONVOLUTION_FINAL_PAGE_BINDING.json"
    binding = load(binding_path)
    build_path = R / "records/build/BUILD_CHECK.json"
    bounds_path = R / "records/build/PAGE_BOUNDS.json"
    assert sha(build_path) == binding["build_check_sha256"]
    assert sha(bounds_path) == binding["page_bounds_sha256"]
    build = load(build_path)
    page_bounds = load(bounds_path)
    chapter = R / "chapters/06_convolution.tex"
    cleaned = "".join(line for line in chapter.read_text().splitlines(keepends=True)
                      if not line.lstrip().startswith(r"\resultid{"))
    assert audit["approved_for_admission"] is True and binding["approved"] is True
    assert sha(chapter) == admission["chapter_sha256"] == audit["chapter_sha256"]
    assert hashlib.sha256(cleaned.encode()).hexdigest() == admission["mathematical_text_sha256"]
    assert sha(audit_path) == admission["independent_audit_sha256"]
    assert sha(binding_path) == admission["final_page_binding_sha256"]
    assert set(formal) == set(formal_verdicts)
    assert set(row_verdicts) == {item["row_id"] for item in decisions}
    assert admission["formal_statements"] == len(formal) == candidate["formal_count"]
    assert admission["rows_changed"] == len(changes) == len(audit["eligible_inventory_row_ids"])
    assert admission["eligible_row_statuses"] == audit["eligible_row_statuses"]
    actual_statuses = dict(Counter(item["after"]["status"] for item in changes))
    assert actual_statuses == admission["admitted_statuses"]
    assert candidate["numbers_final"] is True
    assert all(item["coverage"] == "full" for item in decisions)
    gates = R / "records/GATES_CONVOLUTION.md"
    assert gates.is_file() and all(label in gates.read_text() for label in formal)
    source_path = A / "CHAPTER_06_PRIMARY_SCOPE_ADDENDUM.json"
    source = load(source_path)
    hj_path = A / "HORN_JOHNSON_PRINTED_PAGE_REVIEW.json"
    hj = load(hj_path)
    hj_attribution = A / "CURRENT_RUN_ATTRIBUTION_ADDENDUM.json"
    assert hj_attribution.is_file()
    assert sha(R.parent / hj["proof_repair_file"]) == hj["proof_repair_sha256"]
    for item in source["images"] + hj["images"]:
        assert sha(R.parent / item.get("path", item.get("file"))) == item["sha256"]
    source_metadata = load(packet / "CHAPTER_HUMAN_SOURCES.json")
    exact_locators = load(packet / "CHAPTER_EXACT_LOCATORS.json")
    assert set(exact_locators) == set(formal)

    at = admission["admitted_at"]
    count = admission["rows_changed"]
    proved = actual_statuses.get("proved", 0)
    known = actual_statuses.get("known, cited", 0)
    nformal = admission["formal_statements"]
    marker = "<!-- convolution-post-admission:" + admission["chapter_sha256"] + " -->"
    updates = {}
    before = {}

    def prepare(path, text):
        assert path not in updates
        before[str(path.relative_to(R))] = sha(path) if path.exists() else None
        updates[path] = text

    def append(relative, body):
        path = R / relative
        old = path.read_text()
        assert marker not in old, "Partial record completion needs review: " + relative
        prepare(path, old.rstrip() + "\n\n" + marker + "\n\n" + body.strip() + "\n")

    def place(label):
        item = formal[label]
        return item["printed_name"] + ", page " + item["page"]

    findings = [
        ("thm:conv-two-point", r"The sharp weighted two-point profile and every equality case on arbitrary finite or infinite groups.", r"The displacement \(d=cb^{-1}\) gives the overlap; each occupied segment in an incomplete right orbit contributes exactly one to its defect."),
        ("thm:conv-chain-boundary", r"The exact generator comparison connecting core axioms with full weak-majorization extremality and several-factor peaks.", r"One common placement is used in every positive generator expansion. An inverse-largest-value indicator recovers each partial sum in the converse."),
        ("thm:conv-cosets", r"The complete finite-label parity condition and the actual torsion lift needed for a reflection homomorphism.", r"Returning coset-complement powers force the highest levels to agree. The converse constructs the families and uses \(h\in v^2K\) with \(h^r=e\)."),
        ("thm:conv-symmetry", r"Exact reversal and translation laws and a witness for every noncommuting pair.", r"Outer translations and reflected reversal have explicit inverse maps. The weighted noncommuting witness distinguishes the two peak values."),
        ("ex:conv-c4-table", r"A complete four-element core with exact kernel data and both failed concentration comparisons.", r"Every family and generator product is listed, and the interval square and cube are compared with the two-element subgroup."),
        ("lem:conv-integer-paths", r"The direct integer interval comparison from truncated representation counts.", r"Disjoint increasing paths select the required cells with bounded multiplicity for each sum. The separate injective finite-support transport to Lev's prime theorem is retained."),
        ("cor:conv-binary-core", r"The exact binary core, including label group, projection, kernel isomorphism and translated families.", r"Huczynska–Rakhmonov–Yip compression is applied simultaneously to inputs and testing set; positive levels and the generator criterion give the finite-function scope."),
        ("rem:conv-welch", r"The explicit binary-order rearrangement map and its connection with Welch's precise domains.", r"The full nonnegative integrable class, bounded restriction and finite counting-measure identity are stated and compared by the actual map."),
    ]
    finding_table = "\n".join("| " + place(label) + " | " + finding + " | " + mechanism + " |"
                              for label, finding, mechanism in findings)
    append("NEW_FINDINGS.md", f'''## Convolution: admitted Chapter 6

Admission: {at}. The chapter has {nformal} formal blocks and changes {count} complete inventory rows: {proved} proved and {known} known, cited. These refinements retain the earlier AI contribution and the exact human sources; admission supplies no new-priority claim.

| Printed result | Finding at its exact scope | Decisive comparison |
|---|---|---|
{finding_table}

The common-order source proof is repaired by largest-value partial sums while preserving its conclusion. The Horn–Johnson padding and stochastic-completion controls are recorded with exact inspected page images and complete repaired inequalities. The three-by-five numerical profile appears once, with its two distinct proofs.
''')
    append("NOTATION.md", r'''## Convolution: domains and maps

| Notation | Domain and meaning |
|---|---|
| \(\mathcal P(X)\) | Nonnegative real functions with finite support on any set \(X\). |
| \(M_k(f)\), \(R(f,g)\) | Sum of the largest \(k\) values, and the pairing of decreasing value lists, completed with zeroes. |
| \(f'\prec f\) | Every largest-value partial sum is bounded; equal total mass is not imposed. |
| \(f'\sim f\) | Equality of the complete decreasing value lists. |
| \((f*g)(x)\) | \(\sum_y f(y)g(y^{-1}x)\), in the displayed order. |
| \(\check f\) | The reflected function \(x\mapsto f(x^{-1})\). |
| \(\mathcal A_a\), \(\mathcal C_a\) | A chain of actual finite subsets and its finite nonnegative indicator cone. |
| \(\rho:\widetilde G\to G\) | The specified reflection homomorphism of a core system. |
| \(i:T(G)\to\ker\rho\) | The actual kernel isomorphism with \(T(G)=\{t:t^2=e\}\), at the stated subgroup scope. |
| \(q=vK\) | The class in \(N_G(K)/K\) used for the parity condition. Its reflection lift is an actual \(h\in v^2K\). |
| \(d=cb^{-1}\) | The right displacement controlling the weighted two-point overlap \(\lvert A\cap Ad\rvert\). |
| \(D_G(m)\) | The attained maximum overlap, with the stated prime-order criterion and empty-input convention. |
| \(\mathcal B_+\) | Welch's bounded restriction \(L^1_+\cap L^\infty\); the full Hypothesis A domain and finite counting-measure identification are printed separately. |

All ordered products and covariance equations retain these conventions. The proof that a chain grading need not be a direct-sum decomposition uses the actual sum map and its displayed kernel element.
''')
    append("DECISIVE_STEPS.md", r'''## Convolution

Positive levels turn rearrangement equality into comparability of actual finite sets. The finite convex majorant extends equimeasurable comparisons to weak replacements. One input placement is then kept across every term of a positive generator expansion; subadditivity of each largest-value sum and equality for common target order make the sum argument valid.

A third indicator on inverse largest-value positions recovers each prescribed partial sum. This identifies exactly where cardinality completeness enters the converse from three-factor peaks. The level-closure proof uses a unique maximizing set at a strict value boundary and translates the reflected indicator back into the class.

Coset-complement powers have an exact alternating expression. When a label returns, equal-sized highest levels in one chain must coincide; this yields the parity condition. The reflected families require an actual element of the prescribed coset with the specified order bound. The quotient-only example tests that missing lift directly.

For a weighted two-point input, one overlap determines the entire decreasing profile. Each incomplete orbit segment contributes one missing overlap. This gives every equality case, including finite unions of complete orbits and the single proper segment. The noncommuting symmetry witness and the wrong-side translation example use explicit group elements and profiles.

The integer proof packs disjoint increasing paths in the sorted sum array; the threshold identity transports their truncated counts to all largest-value comparisons. Lev's prime theorem supplies the separately printed finite-support embedding route. A subgroup provides the composite obstruction. Binary compression includes the test set and terminates; the explicit labels, kernel and translations convert the set comparison into the stated core.

The MWW source correction changes an entrywise step to the valid largest-value argument. The Horn–Johnson correction changes the padding bound to the smallest positive entry of the target vector and completes the shifted substochastic matrix to a doubly stochastic matrix. Both known conclusions remain valid, with the exact source scopes and independent chapter proofs retained.
''')
    append("GATES.md", f'''## Chapter 6: convolution

The complete chapter was admitted at {at}. It has {nformal} formal blocks and {count} new exact whole-row decisions. `records/GATES_CONVOLUTION.md` gives every item-level gate and the chapter-level analysis; `records/CONVOLUTION_AUDIT_RECEIPT.json` binds all statements, contexts, source assertions and final candidate files.

Gate 0 identifies the exact Grothendieck statements and questions, Horn–Johnson's classical convex theorem, Lev's cyclic comparison, Huczynska–Rakhmonov–Yip compression, the MWW common-order lemma and Welch's precise map domains. Gate 1 is the sharp profile/equality classification and the complete chain, coset, kernel and symmetry results. Gate 2 consists of the positive-level expansion, common-order partial sums, returning powers, orbit defects and compression maps. Gate 3 binds the separate root statement-input reconstruction, the full after-exposure comparison and the exact finite certificates.

Gate 4 retains every actual parameter and domain, including arbitrary sets, finite and infinite groups, empty supports, the specified positive weights, index-two cosets and the complete Welch domains. Gate 5 compares the closest inspected human statements through explicit maps, and records the two source-proof repairs without discarding their valid conclusions. Gate 6 gives the result-first opening and source statements in field terms; Gates 7–8 keep the distinct methods together with their necessary controls. The {candidate['source_occurrence_count']} occurrences and {candidate['historical_event_count']} historical checks retain their separate identities and dates.

No new proof event is created by compiling these explanations. Both final PDFs, their complete page inspections, measured bounds and clean logs are bound in the separate admission. The tome remains incomplete outside the admitted scope.
''')
    path = R / "GATES.md"
    text, substitutions = re.subn(r"The first five admitted chapters contain \d+ printed formal statements\.",
                                 f"The first six admitted chapters contain {admission['all_formal_statements']} printed formal statements.",
                                 updates[path], count=1)
    assert substitutions == 1
    updates[path] = text
    pdf_lines = []
    for stem, item in build.items():
        assert not item["log_problems"] and not item["overfull_above_2pt"]
        pdf_lines.append(f"- {stem}: {page_bounds[stem]['pages']} physical pages; PDF SHA256 {item['pdf_sha256']}; log SHA256 {item['log_sha256']}.")
    summary = f'''## Chapter 6 admission, {at}

Chapter 6 is admitted with {nformal} formal statements and {count} new complete row decisions: {proved} proved and {known} known, cited. The exact review retains {candidate['source_occurrence_count']} occurrences and {candidate['historical_event_count']} original check events. Cumulative inventory statuses: {json.dumps(admission['whole_inventory_statuses'], ensure_ascii=False)}.

The cumulative formal count is {admission['all_formal_statements']}. Chapter access tiers: {json.dumps(admission['formal_access_tiers'], ensure_ascii=False)}, with definitions counted separately. Current totals are {admission['library_link_rows_total']} library links, {admission['integration_link_rows_total']} integration links, {admission['provenance_rows_total']} provenance rows and {admission['current_events_total']} current check events. The actual status changes and full source mappings are in records/CONVOLUTION_ADMISSION_CHANGES.json.

All selected whole-row scopes are printed and separately reviewed. The exact classical statements are known and cited; compound refinements preserve their human inputs and earlier AI contribution. The root's pre-proof reconstruction and the writer's later assembly checks keep their own dates and exposure boundaries. This record completion creates no additional mathematical movement or checking event.

Both final builds and every final page are approved:

{chr(10).join(pdf_lines)}

The next manuscript chapter is the audited profinite/cartographic material. It begins only after this admission; its exact 26-formal and 90-row packet remains subject to assembly and final source, context, row and PDF checks.
'''
    report_addition = (packet / "CHAPTER_REPORT_ADDITIONS.md").read_text()
    append("REPORT.md", summary + "\n\n" + report_addition)
    append("PROGRESS_LEDGER.md", summary)
    append("REFEREE.md", f'''## Chapter 6: separate root review

The reviewer approved all {nformal} formal assertions, all {count} new whole-row decisions and all necessary contexts. The four main families were reconstructed from the statement packet before the prepared proof was opened, with prior familiarity disclosed. The additional integer proof was kept beside the prime-embedding argument. Later source and setup changes were checked at their actual targeted scope.

The review corrected the full Welch domain comparison, the three-by-five folio locator, the exact known status of three classical whole statements and 18 further whole-row instances, the individual source reasons, and the hashing distinction between 36 integration records and their actual draft assertions. It refined the library and integration destinations without dropping whole-row coverage. The HJ original-page review confirmed the padding defect and supplied the full repaired partial sums and stochastic completion. The MWW conclusion was preserved with the valid common-order argument.

The exact individual mechanisms and limits are in records/convolution_statement_verdicts.tsv and records/convolution_row_verdicts.tsv. Final source, context and PDF hashes are bound separately. No human expert or proof-assistant review is implied.
''')
    append("records/HOW_THE_RUN_WORKED.md", r'''## Chapter 6 roles, exposure and source access

The prepared contributor froze its reconstruction with its own prior human-source exposure recorded. Root then received the main definitions and statements, derived the four main families and direct integer path argument, and froze that work before opening the prepared proof fragment. Root subsequently read all prepared formal blocks, all selected assertions and the actual draft statements behind the integration records. The current writer's exposure receipt precedes its reading of both proof packets; it makes only a targeted assembly/comparison claim.

The final source work distinguished the bounded announcement and full integrable definition in Welch, visually checked the manuscript folios and rotated passages, and sought the exact classical convex theorem in Horn–Johnson. The uncertain padding glyph was not treated as a printed error until the page image was opened. Root's full five-page image receipt, the writer's narrower two-page receipt and the complete repaired inequalities remain separate. A current-run attribution addendum preserves the first receipt while supplying the prescribed model/setting display.

Candidate refreshes preserve the first 45 writer-event dates and all 147 inherited check events. Later HJ source comparisons carry their actual dates. Each integration record retains both the bookkeeping string and the actual formal assertion, with distinct hashes. The independent admission changes only the reviewed whole rows; this explanatory script creates no proof events and performs no new source read.
''')
    append("OPEN_DECISIONS.md", f'''## Convolution after Chapter 6

All {count} selected convolution rows are admitted at their complete source scope. There is no held row inside this exact selected packet. This does not classify the whole inventory or unrelated convolution questions. The manuscript's partial-sum endpoint glyph remains a documentary reading uncertainty; the first-partial-sum mathematical control is proved and its status does not depend on resolving that glyph. The bounded Hua own-publication search remains recorded, while the actual public documentary attribution is used without an invented locator.

The next chapter's packet and every other undecided inventory row retain their existing statuses until their separate assembly and admission.
''')
    plan = R / "TOME_PLAN.md"
    old_plan = plan.read_text()
    phrase = "The active manuscript chapter is convolution."
    assert old_plan.count(phrase) == 1 and marker not in old_plan
    revised = (f"Chapter 6 is convolution, admitted with {nformal} formal statements and {count} complete row decisions. "
               "The active manuscript chapter is profinite cartography.")
    prepare(plan, old_plan.replace(phrase, revised).rstrip() + "\n\n" + marker
            + f"\n\n## Convolution admission and next chapter, {at}\n\n"
            + "The audited profinite/cartographic packet is the next assembly. Its prior proof checks and source roles remain separate from a final printed-chapter review.\n")

    # Copy only authored receipts; no unchanged human text or image is returned.
    receipt_names = ["CHAPTER_06_PRIMARY_SCOPE_ADDENDUM.json", "HORN_JOHNSON_PRINTED_PAGE_REVIEW.json",
                     "HORN_JOHNSON_PRINTED_PROOF_REPAIR.md", "CURRENT_RUN_ATTRIBUTION_ADDENDUM.json",
                     "CHAPTER_06_ASSERTION_IDENTITY_RESOLUTION.json"]
    for name in receipt_names:
        source_file = A / name
        assert source_file.is_file()
        target = packet / name
        assert not target.exists()
        prepare(target, source_file.read_text())
    reading_path = R / "records/READING_SCOPE.tsv"
    old_readings = rows(reading_path)
    reading_fields = list(old_readings[0])
    uses = {
        14: "Two-point/involution profiles and the three-by-five binary example.",
        15: "Complement, co-singleton and three-by-three small-group computations.",
        16: "Indexed chains, reflection, kernel and alignment data.",
        18: "Rearrangement, equality, dual comparison and the unresolved partial-sum endpoint.",
        19: "Peak, equimeasurable, chain, self-pair and ordered-symmetry tests.",
        20: "Several-factor, identity-value, indicator and triple tests.",
        21: "Nested levels, finite-set intersections, coverage and level closure.",
    }
    new_readings = []
    for item in source["images"]:
        entry = {
            "cote": "68", "scan": str(item["physical_page"]), "page_file": Path(item["path"]).name,
            "read_scope": ("Chapter 6 root original-image review; manuscript folio " + str(item["manuscript_folio"])
                           + ". " + item["scope"] + " Actual read interval: " + " to ".join(source["read_interval_utc"])
                           + ". Record completion supplies no new read date."),
            "mathematical_use": uses[item["manuscript_folio"]],
            "reading_flag": "Physical PDF page and manuscript folio are recorded separately. The exact image and rotation are bound in records/convolution/CHAPTER_06_PRIMARY_SCOPE_ADDENDUM.json.",
            "source_sha256": item["sha256"], "checked_by": source["reader"]}
        assert set(entry) == set(reading_fields)
        assert entry not in old_readings
        new_readings.append(entry)
    prepare(reading_path, tsv_text(old_readings + new_readings, reading_fields))
    scope_path = R / "records/CONVOLUTION_READING_SCOPES.json"
    assert not scope_path.exists()
    prepare(scope_path, json_text({
        "compiled_at": datetime.now(timezone.utc).isoformat(), "compiled_by": WHO,
        "admitted_at": at, "source_metadata": source_metadata,
        "exact_per_formal_locators": exact_locators,
        "root_manuscript_reading_receipt_sha256": sha(source_path),
        "root_HJ_image_receipt_sha256": sha(hj_path), "root_attribution_addendum_sha256": sha(hj_attribution),
        "manuscript_image_records_added": len(new_readings),
        "actual_dates": "All dates remain those of the authored source receipts. This compilation adds no read or proof event.",
        "scope": "Exact human access and source-correction records, with earlier AI contribution stored separately. No unchanged human text or image copied."}))

    forbidden = {R / name for name in ["TOME.tex", "INVENTORY.tsv", "PROVENANCE.tsv", "CHECK_EVENTS.tsv",
                 "LIBRARY_LINKS.tsv", "records/STATEMENT_STATUS.tsv", "records/INTEGRATION_LINKS.tsv"]}
    assert not forbidden.intersection(updates)
    assert chapter not in updates and ADMISSION not in updates and audit_path not in updates
    assert all("\x0b" not in value and "\x0c" not in value for value in updates.values())
    completion = {
        "at": datetime.now(timezone.utc).isoformat(), "who": WHO, "admitted_at": at,
        "admission_receipt_sha256": admission_hash, "independent_audit_sha256": sha(audit_path),
        "candidate_receipt_sha256": sha(candidate_path), "gate_dossier_sha256": sha(gates),
        "chapter_sha256": admission["chapter_sha256"], "rows_changed_by_prior_admission": count,
        "admitted_statuses": actual_statuses, "formal_statements": nformal,
        "reading_rows_appended": len(new_readings), "new_check_events": 0,
        "before_sha256": before,
        "after_sha256": {str(path.relative_to(R)): hashlib.sha256(text.encode()).hexdigest() for path, text in updates.items()},
        "scope": "Post-admission explanations and exact existing source scopes only; no manuscript, inventory, status, provenance, event, link, prior admission, proof or PDF changed."}
    for path, text in updates.items():
        assert (sha(path) if path.exists() else None) == before[str(path.relative_to(R))]
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(path.name + ".convolution-prepared")
        assert not temporary.exists()
        temporary.write_text(text)
        temporary.replace(path)
    DONE.write_text(json_text(completion))
    print(json_text(completion))


if __name__ == "__main__":
    main()
