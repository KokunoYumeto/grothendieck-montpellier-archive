"""Complete explanatory records after the separately gated Chapter 8 admission.

Prepare only until root authorizes execution.  All movement counts and dates
come from the actual admission receipt.  Existing proof events, source reads,
manuscript bytes, inventory decisions and earlier admissions are untouched.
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
B = R.parent
W = B / "work_analysis/conformal_chapter"
O = B / "work_analysis/conformal_independent_belyi"
G = B / "work_analysis/conformal_chapter_gates"
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; /root/prompt_scope_audit"
ADMISSION = R / "records/CONFORMAL_ADMISSION_RECEIPT.json"
DONE = R / "records/CONFORMAL_POST_ADMISSION_RECORDS.json"
csv.field_size_limit(10**9)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def rows(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def encoded(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def tsv(values, fields):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t")
    writer.writeheader()
    writer.writerows(values)
    return stream.getvalue()


def main():
    assert ADMISSION.is_file(), "Root must admit Chapter 8 before record completion."
    admission = load(ADMISSION)
    admission_hash = sha(ADMISSION)
    if DONE.exists():
        assert load(DONE)["admission_receipt_sha256"] == admission_hash
        print(encoded({"already_completed": True, "receipt": str(DONE)}))
        return

    packet = R / "records/conformal"
    audit_path = R / "records/CONFORMAL_AUDIT_RECEIPT.json"
    audit = load(audit_path)
    binding_path = R / "records/CONFORMAL_FINAL_PAGE_BINDING.json"
    binding = load(binding_path)
    candidate_path = packet / "CHAPTER_CANDIDATE_RECEIPT.json"
    candidate = load(candidate_path)
    chapter = R / "chapters/08_conformal.tex"
    mathematical_text = "".join(line for line in chapter.read_text().splitlines(keepends=True)
                                if not line.lstrip().startswith(r"\resultid{"))
    assert audit["approved_for_admission"] is True and binding["approved"] is True
    assert sha(chapter) == admission["chapter_sha256"] == audit["chapter_sha256"]
    assert hashlib.sha256(mathematical_text.encode()).hexdigest() == admission["mathematical_text_sha256"]
    assert sha(audit_path) == admission["independent_audit_sha256"]
    assert sha(binding_path) == admission["final_page_binding_sha256"]
    assert sha(candidate_path) == binding["candidate_receipt_sha256"]
    assert candidate["numbers_final"] is True
    formal = {x["label"]: x for x in load(packet / "CHAPTER_PRINTED_STATEMENTS.json")}
    verdicts = {x["label"]: x for x in rows(R / "records/conformal_statement_verdicts.tsv")}
    decisions = rows(packet / "CHAPTER_ROW_CANDIDATES.tsv")
    row_verdicts = {x["row_id"]: x for x in rows(R / "records/conformal_row_verdicts.tsv")}
    changes = load(R / "records/CONFORMAL_ADMISSION_CHANGES.json")
    assert set(formal) == set(verdicts) and len(formal) == admission["formal_statements"]
    assert set(row_verdicts) == {x["row_id"] for x in decisions}
    assert len(decisions) == candidate["candidate_row_count"]
    eligible = {x["row_id"] for x in decisions if x["coverage"] == "full"}
    held = [x for x in decisions if x["coverage"] != "full"]
    assert eligible == set(audit["eligible_inventory_row_ids"])
    assert {x["row_id"] for x in held} == set(admission["held_inventory_row_ids"])
    assert len(changes) == admission["rows_changed"] == len(eligible)
    statuses = dict(Counter(x["after"]["status"] for x in changes))
    assert statuses == admission["admitted_statuses"]
    assert admission["eligible_row_statuses"] == audit["eligible_row_statuses"]
    gates = R / "records/GATES_CONFORMAL.md"
    assert gates.is_file() and all(label in gates.read_text() for label in formal)

    history = load(packet / "CHAPTER_HISTORICAL_CHECK_PRESERVATION.json")
    assert history["historical_events"] == admission["historical_check_events_preserved"]
    assert sha(B / history["historical_file"]) == history["historical_file_sha256"]
    exact = load(packet / "CHAPTER_EXACT_LOCATORS.json")
    assert set(exact) == set(formal)
    source_binding = load(packet / "CHAPTER_HUMAN_SOURCE_BINDING.json")
    historical_metadata_resolution = []
    for source in source_binding["source_receipts"]:
        if source["path"] == "work_analysis/conformal_chapter/CHAPTER_BIBLIOGRAPHY_RECORDS.json":
            # This source-read binding predates the exact approved note compression.
            # Resolve only these preserved bytes, then verify the literal current delta.
            saved = W / "bibliography_tail_repair_01/before/candidate/CHAPTER_BIBLIOGRAPHY_RECORDS.json"
            compression_path = W / "bibliography_tail_repair_01/BIBLIOGRAPHY_COMPRESSION_RECEIPT.json"
            rebind_path = W / "CHAPTER_BIBLIOGRAPHY_AUX_REBIND.json"
            assert sha(saved) == source["sha256"]
            assert sha(compression_path) == "6eda11d095cbe9422ee7fa2b685a397dfb4bfc99d6c3a8e8448ac5040c0ddd47"
            assert sha(rebind_path) == "30f31c9fc85f03e0e40182ff72f9e6dad491aba4fd40ac03f71445c430584086"
            assert candidate["bibliography_aux_rebind"]["sha256"] == sha(rebind_path)
            compression = load(compression_path)
            expected_current = load(saved)
            entry = [x for x in expected_current["entries"] if x["key"] == "CSLangley"]
            assert len(entry) == 1 and entry[0]["fields"]["note"] == compression["old_note"]
            entry[0]["fields"]["note"] = compression["new_note"]
            assert expected_current == load(B / source["path"])
            exact_change = [x for x in compression["changes"] if x["path"] == source["path"]]
            assert len(exact_change) == 1
            assert exact_change[0]["before_sha256"] == source["sha256"]
            assert exact_change[0]["after_sha256"] == sha(B / source["path"])
            historical_metadata_resolution.append({
                "original_binding": source, "resolved_historical_path": str(saved.relative_to(B)),
                "resolved_sha256": sha(saved), "current_path": source["path"],
                "current_sha256": sha(B / source["path"]),
                "compression_receipt_sha256": sha(compression_path),
                "additive_auxiliary_binding_sha256": sha(rebind_path),
                "scope": "Only the exact CSLangley note changed; all source-read dates and other metadata fields are identical."})
        else:
            assert sha(B / source["path"]) == source["sha256"], source["path"]
    assert len(historical_metadata_resolution) == 1

    # Preserve the four actual row checks.  They precede admission and are not
    # generated again by this script or confused with the formal-review events.
    cusp_path = R / "records/CONFORMAL_CUSP_ROW_PROOF_CHECK.json"
    cusp = load(cusp_path)
    event_path = R / "CHECK_EVENTS.tsv"
    event_hash = sha(event_path)
    event_rows = rows(event_path)
    review05_path = R / "records/progress/REVIEW_05.json"
    review05 = load(review05_path)
    cusp_events = []
    actual_checks = review05["actual_undecided_entry_proof_checks"]
    assert {x["row_id"] for x in actual_checks} == {x["row_id"] for x in cusp["checks"]}
    for check in actual_checks:
        assert check["receipt_sha256"] == sha(cusp_path)
        assert check["complete_proof_check_receipt"] == str(cusp_path.relative_to(R))
        expected = check["actual_check_event"]
        assert expected["statement_id"] == check["row_id"]
        assert expected["date"] == cusp["checked_at_utc"]
        matches = [event for event in event_rows if event == expected]
        assert len(matches) == 1, check["row_id"]
        cusp_events.append(matches[0])
    assert len(cusp_events) == 4

    fac_path = O / "FACSIMILE_SOURCE_RECEIPT.json"
    fac = load(fac_path)
    translation = load(packet / "CHAPTER_READER_PASSAGE_RECEIPT.json")
    assert sha(B / translation["original_french"]) == translation["original_french_sha256"]
    assert sha(B / translation["original_image"]) == translation["original_image_sha256"]
    assert sha(B / translation["translation"]) == translation["translation_sha256"]
    controls_path = G / "gates_0_5/PRIMARY_SOURCE_FAILED_CONTROLS_RECEIPT.json"
    controls = load(controls_path)
    controls_tex = controls_path.with_name("PRIMARY_SOURCE_FAILED_CONTROLS.tex")
    assert controls["wolpert"]["prior_no_error_assessment"].startswith("withdrawn")

    at = admission["admitted_at"]
    count = admission["rows_changed"]
    nformal = admission["formal_statements"]
    proved = statuses.get("proved", 0)
    known = statuses.get("known, cited", 0)
    marker = "<!-- conformal-post-admission:" + admission["chapter_sha256"] + " -->"
    updates, before = {}, {}

    def prepare(path, text):
        assert path not in updates
        before[str(path.relative_to(R))] = sha(path) if path.exists() else None
        updates[path] = text

    def append(relative, body):
        path = R / relative
        old = path.read_text()
        assert marker not in old, "A partial completion requires review: " + relative
        prepare(path, old.rstrip() + "\n\n" + marker + "\n\n" + body.strip() + "\n")

    def place(label):
        x = formal[label]
        return x["printed_name"] + ", page " + x["page"]

    findings = [
        ("thm:cs-working-radius-domain", "Exact cap-radius image, unique canonical representative and positive definite Hessian.", "The energy pairing is symmetric positive definite; the area defect and the extremal disk support function prove the global image and inverse."),
        ("thm:cs-working-radius-limit", "Every large-length limit, including vanishing-weight cap collapse.", "Weighted Jenkins--Strebel convergence is transported to pointed disk domains and normalized maps, keeping the critical graph and the individual caps distinct through their actual inclusions."),
        ("thm:cs-working-cap-finite-jets", "Finite coefficients of one positive canonical cap recover every boundary length.", "The local Schwarzian equation, a global sextic differential and its divisor bound give finite linear recovery; double-pole coefficients then give the lengths."),
        ("thm:cs-working-cap-exact", "The exact two-cusp radius and the complete labelled tensor image.", "The direct two-cusp connection and gamma phase select the geodesic branch, establish monotonicity and evaluate both endpoints."),
        ("thm:cs-working-toric-fibers", "Every independent-length tensor fiber and its equal-length retraction.", "Strictly convex minimization on the fixed logarithmic-coordinate slice gives every signed squared-length difference exactly once."),
        ("thm:cs-working-toric-isotopy", "Two isotopic cuts with different canonically retained tangent tensors.", "The explicit four-point calculation identifies both capped normalizations and compares their actual tensor coefficients."),
        ("thm:cs-working-collar-nonorder", "The exact first collar response and variable-width sign changes.", "The Fermi curvature calculation gives the Neumann forcing; coercivity and the high-frequency boundary profile give the nonlinear sign control."),
        ("thm:cs-working-collar-explicit", "A fixed analytic inward-cut example with a certified negative metric response.", "The explicit collar, mode estimate and nonlinear remainder bounds yield the stated numerical inequality while the integrated equation forces positivity elsewhere."),
    ]
    finding_table = "\n".join("| " + place(label) + " | " + result + " | " + mechanism + " |"
                              for label, result, mechanism in findings)
    append("NEW_FINDINGS.md", f'''## Conformal surgery: admitted Chapter 8

Admission: {at}. The chapter contains {nformal} formal statements and changes {count} complete source rows: {proved} proved and {known} known and cited. Earlier AI proofs retain their recorded models, versions and original checks; no new priority claim follows from this assembly or its independent comparisons.

| Printed result | Finding at its complete scope | Decisive argument |
|---|---|---|
{finding_table}

The canonical same-fiber external-domain witness, the entire negative-sign analytic-sewing family, the proper folded-welding construction and its outer-root quotient are printed with their explicit maps. The separate source controls preserve the human theorems while identifying the exact failed normalization or phase formula, without importing an unproved global repair.
''')
    append("NOTATION.md", r'''## Canonical caps, tensors and collar response

| Notation | Printed domain and meaning |
|---|---|
| \((X;P)\), \(\kappa=2g-2+n\) | The fixed marked compact conformal surface and its positive stability index. |
| \(I\), \(\ell_i\), \(\lambda_i=\ell_i/(2\pi)\), \(x_i=\lambda_i^2\) | The active marks, their positive boundary lengths and the parameters used in the energy and radius maps. |
| \(D_i(x)\), \(r_i(x)\), \(F_i(x)=\log r_i(x)\) | The complete canonical pointed disks, their frame-dependent radii and the logarithmic radius map. |
| \(H(a)\), \(K\) | The weighted extremal logarithmic-radius support function and its strict support-inequality domain. Their definitions include the inactive marked punctures. |
| \(\Phi\), \(F=\nabla\Phi\) | The strictly convex radius potential, fixed up to a constant. |
| \(A=E\sqcup L\), \(\mathcal H\) | Active graph edges and external legs, and the corresponding incident half-edge set. The nonempty case and empty-data case are stated separately with their exact maps. |
| \(P\), \(D\), \((s,c)\mapsto(PF(s),c,Ds)\) | The printed sum and signed-difference maps, and the full independent-length product coordinates. |
| \(q_e\in T_{p_e^+}X\otimes T_{p_e^-}X\) | The nonzero tangent tensor retained by a toric edge pairing, including its phase. |
| \(Q(\ell,\theta)=r(\ell)^2e^{i\theta}\) | The actual labelled two-cusp tensor map with image \(0<|q|<16\). |
| \(K_X^m(kP)\), \(\operatorname{Sch}\) | The printed differential bundle and the Schwarzian in its fixed coordinate convention. |
| \(u_\epsilon\), \(h\) | The nonlinear conformal factor of the cut metric and its first variation after the specified domain identification. |
| \((\Delta_g-2)h=0\), \(\partial_nh=a_i-a_i''\) | The collar-response equation and the outward-normal boundary condition; derivatives are in original boundary arclength. |

The peripheral-cover constants are explicitly identified by \(B_i=C_i\). Coordinate primes mean differentiation or a changed coordinate as specified at each occurrence. The normal-node tensor is transported by \(a'=\alpha\beta a\) and the inverse tangent-frame transformations, so the resulting tensor is unchanged.
''')
    append("DECISIVE_STEPS.md", r'''## Conformal surgery

Reflection reconstructs the analytic boundary charts from the interior map and its boundary homeomorphism. The restriction between the two boundary stalks is injective, and the explicit square-root germ proves its image proper. The reciprocal unit-circle quotient retains precisely the product tangent tensor.

The variation of a canonical cap produces a symmetric positive energy pairing. The area defect bounds the difference between its logarithmic-radius pairing and the extremal disk support function. These two estimates give local invertibility, strict convexity, properness to the exact support domain and the unique global inverse. The same argument on active faces and its controlled large-length limit retain both positive-weight Strebel disks and the individual vanishing caps.

The local Schwarzian identity translates a normalized cap jet into the projective connection. The global sextic differential and divisor degree show that the finite jet comparison forces equality. A finite linear system then recovers the connection, and its prescribed poles recover the whole length vector. At two cusps the direct local connection, hypergeometric substitution and nonzero Wronskian prove the actual developing-map statement; no limiting positive-parameter monodromy assertion is substituted for that proof.

For a graph of capped components, sum coordinates give the exact tensor/radius image. Constrained convex minimization on each sum slice gives every signed length-difference vector once. Scaling that difference vector gives the explicit fiber-preserving retraction. The finite stabilizer and frame-change maps are printed rather than inferred from the names of the spaces.

Gamma identities determine the normalized phase and its adjacent geodesic branch. Their integral transforms give monotonicity and the exact two endpoint constants. Wolpert's twist identity and the countable isometry-group image obstruct the asserted holomorphic tensor coordinate on its actual complex quotient. The cubic four-point data and the explicit involution supply both the isotopy counterexample and the canonical same-fiber external-domain witness.

The slit construction uses a full folded quasisymmetric circle map, its proper extension and the exact inverse Beltrami coefficient. Reflection controls the junction, removability proves the precise uniqueness quotient, and the actual outer automorphism identifies the retained root. The rectifiable-output obstruction compares the two actual welded realizations through the piecewise conformal homeomorphism.

Finally, Fermi coordinates give the exact boundary curvature after a variable cut. The coercive Neumann operator supplies the first response and the nonlinear estimate. The high-frequency boundary profile makes that response negative at the selected point, while the integrated equation forces positivity elsewhere. Componentwise comparison and the orientation double give the exact disconnected and nonorientable extensions.
''')
    append("GATES.md", f'''## Chapter 8: conformal caps, sewing domains, and collar response

The chapter was admitted at {at}, with {nformal} formal statements and {count} complete row decisions. `records/GATES_CONFORMAL.md`, `records/CONFORMAL_AUDIT_RECEIPT.json` and the per-result verdict table bind the complete gate answers. The final whole-statement access tiers are {json.dumps(admission['formal_access_tiers'], ensure_ascii=False)}. Every own result has its descriptive title and approximately 150-word abstract; definitions are counted separately.

Gate 0 identifies Grothendieck's questions, the key Mondello and Arbarello--Cornalba inputs, and each additional human source at its exact used scope. Question and rests_on roles are reserved for the tome-level paper rows. The separately approved {admission['existing_provenance_rows_schema_repaired']} earlier metadata repairs preserve every original source, reading field and check date; they create no proof or status change.

Gates 1--2 give the exact image, recovery and obstruction questions and the seven-step energy, Schwarzian, fiber, welding and collar mechanisms. Gate 3 separates the statement-first reconstruction groups from later proof comparison, canonical source audit and final assembled review. The four actual whole-row cusp proof checks at {cusp['checked_at_utc']} remain separate from both the preserved formal-review events and the admission checks. Gate 4 retains active-set, stability, cusp, phase, component and orientation scopes. Gate 5 compares all {candidate['candidate_row_count']} selected rows, with {candidate['source_occurrence_count']} original occurrences and {history['historical_events']} inherited events preserved; {len(held)} original row remains held.

Gates 6--8 concern the tome and each own result, not a new standalone paper. The short chapter title is retained. The direct area-defect argument remains beside the extremal-length argument, and the new source controls retain the exact useful human inputs without broadening their printed proofs. Both final editions have independently bound page-view chains. Record completion itself creates no new mathematical movement.
''')
    gp = R / "GATES.md"
    revised, replacements = re.subn(r"The first seven admitted chapters contain \d+ printed formal statements\.",
        f"The first eight admitted chapters contain {admission['all_formal_statements']} printed formal statements.", updates[gp], count=1)
    assert replacements == 1
    updates[gp] = revised

    pdf_lines = []
    for stem, info in admission["pdfs"].items():
        assert not info["log_problems"] and not info["overfull_above_2pt"]
        assert sha(R / (stem + ".pdf")) == info["pdf_sha256"]
        assert sha(R / (stem + ".log")) == info["log_sha256"]
        pdf_lines.append("- " + stem + ": " + str(admission["page_bounds"][stem]["pages"])
                         + " physical pages; PDF SHA256 " + info["pdf_sha256"]
                         + "; log SHA256 " + info["log_sha256"] + ".")
    summary = f'''## Chapter 8 admission, {at}

Chapter 8 is admitted with {nformal} formal statements and {count} complete inventory decisions: {proved} proved and {known} known and cited. Its {candidate['source_occurrence_count']} original source occurrences produce {candidate['flattened_occurrence_row_bindings']} preserved flattened row associations; these two counts are not interchanged. All {history['historical_events']} inherited checking events keep their identities and dates. The selected held row has its exact reason in OPEN_DECISIONS.md.

Cumulative inventory statuses: {json.dumps(admission['whole_inventory_statuses'], ensure_ascii=False)}. The cumulative formal count is {admission['all_formal_statements']}. Totals are {admission['library_link_rows_total']} library links, {admission['integration_link_rows_total']} integration links, {admission['provenance_rows_total']} provenance rows and {admission['current_events_total']} current check events. These counts and the admission time are read from the actual transaction receipt.

All 207 unique canonical assertions and 117 original reasons were read through exact-hash groups, followed by their full row bindings and the nonidentical integration witnesses. The writer does not claim a fresh reading of every duplicate body or every human proof. All current statements have literal printed context maps. The separate mathematical reviewers' exposure boundaries and original completion times remain intact.

Both final editions have actual new-page views or exact pixel-identity links to earlier views, with clean final build logs:

{chr(10).join(pdf_lines)}

No later chapter is admitted by these checks. Remaining material continues through its own statement, source, context and PDF gates.
'''
    source_controls = r'''
### Exact source corrections and preserved credit

The whole two-cusp uniformization is proved at its full scope and is classified as a derived assembly. Fırat's inspected formulas have positive parameters; the direct chapter proof obtains the cusp residues, proves uniqueness of the three-pole sphere connection, substitutes the hypergeometric solutions and computes \(W=-i\lambda\ne0\). Equality of Schwarzians gives the actual Möbius comparison, and the real dilation fixes a generalized circle through \(0,\infty\). The four earlier exact-source-match classifications are superseded without rewriting their original receipts. The source's equation (4.1) is correct; an immediately corrected reading of it is not reported as a source error.

Wolpert's normal-line cocycle on pp. 28--29 remains a known human input to the local plumbing assembly. Its absolute pairing normalization fails the exact identity-coordinate control. On \(zw=t\), put \(\eta=dz/z-dw/w\) and \(\phi=zw\eta^2\). Pullback by \(\zeta\mapsto(\zeta,t/\zeta)\) gives \(\phi=4t(d\zeta/\zeta)^2\). The Laurent pairing is \(4t\), so Lemma 4 gives \(-4\pi\), whereas the displayed Theorem 16 gives \(-\pi\). This withdraws the earlier no-error assessment; it does not prove that one scalar repairs every general coefficient. The chapter imports the normal transition \(\partial_\tau\equiv(F'(0)G'(0))^{-1}\partial_t\) modulo stratum directions, which also follows from the printed first-order coordinate map.

Bishop's existence theorem retains its human credit. The inverse-Beltrami reduction on p. 63 needs the derivative phase. The exact coefficient is
\[
 \nu(\Phi(w))=-\frac{\Phi_{\bar w}(w)}{\overline{\Phi_w(w)}}
 =-\mu_\Phi(w)\frac{\Phi_w(w)}{\overline{\Phi_w(w)}}.
\]
For \(\varphi_{\bar z}=\nu\varphi_z\), the chain rule makes \((\varphi\circ\Phi)_{\bar w}=0\). The failed control is \(\Phi(w)=iw+\tfrac12\bar w\): the phase-free choice \(\varphi(z)=z+\tfrac i2\bar z\) gives \(\tfrac{5i}{4}w+\bar w\), while the corrected \(\varphi_0(z)=z-\tfrac i2\bar z\) gives \(\tfrac{3i}{4}w\). The coefficient bound is unchanged because the phase has modulus one. Applying that coefficient on the two image domains and zero on the seam supplies the corrected common postcomposition; the full source-control note records the resulting boundary and area statements. The later geometric construction was read without claiming a fresh proof of every omitted case.

The whole local-plumbing result still combines the Hubbard--Koch analytic family and Wolpert's known normal-line transition, with the explicit cotangent and frame maps printed. Its classification is not a priority claim for the normal line. The WKB remark concerns exact missing uniformity in the cited local estimates, not an unsupported declaration that the source's uniformization theorem is false.
'''
    append("REPORT.md", summary + source_controls)
    append("PROGRESS_LEDGER.md", summary + f"\nThe four row-specific proof checks already occurred at {cusp['checked_at_utc']}; this explanatory update preserves them verbatim and adds no event. The {admission['existing_provenance_rows_schema_repaired']} role-schema repairs and the source-control notes are metadata work, not additional row admissions.\n")
    append("REFEREE.md", f'''## Conformal surgery: complete scope and final review

The separate reconstruction groups cover all {nformal} formal targets with their actual prior exposure recorded. Root then read the complete prepared proof text, the sealed analytic replacements, the residual fiber witness, every canonical source assertion and reason, every final context, and the exact subsequent amendments. The writer's source and assembly work follows earlier proof exposure and is not labelled a second independent reconstruction.

The audit retained the complete cusp proof, the original nonempty graph hypothesis, all independent length differences, the exact negative-sign family and coordinate-frame maps, and the actual canonical same-fiber external-domain witness. It preserved the held original connectedness row while printing the independently proved componentwise and orientation-double statements. The {candidate['library_links']} literal library joins and {candidate['integration_label_links']} integration-label links refer to exact approved destinations.

Human-source proof scopes remain bounded. The newly read Bishop pages and Wolpert node-normal passage have separately dated controls, with the earlier no-error assessment explicitly withdrawn where it failed. The chapter's known input statements retain their human authors. No human expert review or proof-assistant verification is claimed. The final PDF evidence counts actual viewed pages and exact prior-pixel identities separately.
''')
    append("records/HOW_THE_RUN_WORKED.md", r'''## Conformal surgery: exposure, corrections and assembly

The source packet preceded the current assembly. Root froze the main and remaining statement-input derivations before opening the complete prepared proof. The analytic, collar, gamma, plumbing and slit reviewers supplied their separately bounded reconstructions. Later complete comparisons retained their original dates; new source checks were not backdated into those freezes.

The writer compared 207 canonical assertion bodies and 117 original reasons through exact-hash groups, then retained all 339 row bindings and 1,199 distinct occurrences. Ten underlying draft assertions replaced bookkeeping text only in the resolved current view, while the original records stayed intact. Three original graph contexts supplied the nonempty active-set hypothesis missing from one library summary. None of this was described as fresh reading of every duplicated proof body.

All inventory contexts are literal mathematical text printed in the chapter. The private prepared proof remained unchanged; corrections and additions were applied to a separate assembly and bound by exact diffs. The direct two-cusp proof, canonical fiber witness, complete collar formula and frame transports were reviewed as new assembly clauses. The source-credit addition for the normal line changed no formal or proof block.

The original French boundary-sheaf theorem is quoted over its closed line interval. A line-aligned English translation retains uncertainty marks and the distinct physical, manuscript and archive numbering. The temporary input overlay symlinks only required source pairs and calls the original passage filler once. It does not return an unchanged copy of the supplied French file.

Final metadata refreshes preserve actual checking dates. The four row-specific cusp checks remain actual pre-admission events, distinct from the 94 formal review events and the final assembled checks. The role-schema transaction changes only the exact approved fields of 37 older provenance rows. This completion script adds no source read, proof event, status decision or manuscript edit.
''')
    hold_lines = "\n".join("- " + x["row_id"] + " (" + x["source_id"] + "): " + x["reason"] for x in held)
    append("OPEN_DECISIONS.md", f'''## Conformal surgery after Chapter 8

The {count} eligible rows have been admitted at their complete original scope. The following selected row remains undecided, with its full original record and individual reason preserved:

{hold_lines}

The printed componentwise and orientation-cover results are proved at their own explicit scopes. They do not silently rewrite the unresolved convention of the held original assertion. The remaining wider corpus is outside this chapter's admission.
''')
    plan = R / "TOME_PLAN.md"
    old_plan = plan.read_text()
    phrase = "The active manuscript chapter is conformal surgery."
    assert old_plan.count(phrase) == 1 and marker not in old_plan
    replacement = (f"Chapter 8 is conformal caps, sewing domains, and collar response, admitted with {nformal} formal statements "
                   f"and {count} complete row decisions. The next active manuscript chapter is selected from the remaining audited packets.")
    prepare(plan, old_plan.replace(phrase, replacement).rstrip() + "\n\n" + marker
            + f"\n\n## Conformal admission, {at}\n\nThe held original source scope remains in OPEN_DECISIONS.md. "
            + "Subsequent chapters require their own complete statements, source rows, context and final PDF gates.\n")

    # Copy only authored receipts and new mathematical commentary, never the
    # unchanged human PDF, image or supplied original page text.
    authored = {
        "PROOFREAD.md": W / "PROOFREAD.md",
        "WRITER_GATES_CONFORMAL.md": W / "WRITER_GATES_CONFORMAL.md",
        "WRITER_EXPOSURE_BEFORE_ASSEMBLY.json": W / "WRITER_EXPOSURE_BEFORE_ASSEMBLY.json",
        "CONFORMAL_CUSP_ROW_PROOF_CHECK_PRESERVED.json": cusp_path,
        "PRIMARY_SOURCE_FAILED_CONTROLS_RECEIPT.json": controls_path,
        "PRIMARY_SOURCE_FAILED_CONTROLS.tex": controls_tex,
        "WOLPERT_NODE_SOURCE_RECEIPT.json": controls_path.with_name("WOLPERT_NODE_SOURCE_RECEIPT.json"),
        "WOLPERT_NODE_SOURCE_RECEIPT_INITIAL.json": controls_path.with_name("WOLPERT_NODE_SOURCE_RECEIPT_INITIAL.json"),
    }
    for name, source in authored.items():
        target = packet / name
        if target.exists():
            assert target.read_bytes() == source.read_bytes(), name
        else:
            prepare(target, source.read_text())

    reading_path = R / "records/READING_SCOPE.tsv"
    old_reads = rows(reading_path)
    fields = list(old_reads[0])
    new_reads = []
    original_observer = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; /root/belyi_arithmetic"
    for entry in fac["pages"]:
        image = Path(entry["image"])
        assert sha(image) == entry["sha256"]
        row = {"cote": "67", "scan": str(entry["physical_pdf_page"]), "page_file": image.name,
               "read_scope": entry["actual_read"] + " " + fac["read_timing"] + " Completion bound: " + fac["completed_by_utc"] + ".",
               "mathematical_use": entry["topic"],
               "reading_flag": "Actual original-image reading by the named prepared-packet worker, after its independent freeze; not a new writer image view.",
               "source_sha256": entry["sha256"], "checked_by": original_observer}
        assert set(row) == set(fields)
        if row not in old_reads:
            new_reads.append(row)
    for kind, path_key, hash_key in [("image", "original_image", "original_image_sha256"),
                                    ("French page text", "original_french", "original_french_sha256")]:
        row = {"cote": "67", "scan": "54", "page_file": Path(translation[path_key]).name,
               "read_scope": translation["personal_access"] + " Receipt prepared at " + translation["prepared_at"] + "; no per-line reading time is invented.",
               "mathematical_use": "Boundary sheaves and the closed Theorem1 paragraph, quoted lines4--22; manuscript page1 and archive foliation56.",
               "reading_flag": "Writer's actual complete " + kind + " read and line-aligned English translation check; original source uncertainty retained.",
               "source_sha256": translation[hash_key], "checked_by": translation["translator"]}
        assert set(row) == set(fields)
        if row not in old_reads:
            new_reads.append(row)
    prepare(reading_path, tsv(old_reads + new_reads, fields))
    extra_sources = [
        B / "work_analysis/conformal_root_independent/PRIMARY_SOURCE_READS.json",
        B / "work_analysis/conformal_root_independent/PRIMARY_SOURCE_READS_ADDITIONAL.json",
        B / "work_analysis/conformal_root_independent/ARBARELLO_CORNALBA_READ_ADDENDUM.json",
        B / "work_analysis/conformal_root_final/ROOT_ADDITIONAL_PRIMARY_SOURCE_READS.json",
        B / "work_analysis/conformal_root_final/ROOT_CONTEXT_AND_ITEM58_READ_20261211.json",
        B / "work_analysis/conformal_root_final/ROOT_LANGLEY_ADDITIONAL_PRIMARY_READ.json",
    ]
    prepare(R / "records/CONFORMAL_READING_SCOPES.json", encoded({
        "compiled_at": datetime.now(timezone.utc).isoformat(), "compiled_by": WHO, "admitted_at": at,
        "source_metadata_binding": source_binding, "exact_per_formal_locators": exact,
        "historical_metadata_resolution": historical_metadata_resolution,
        "prepared_original_image_receipt_sha256": sha(fac_path),
        "writer_translation_receipt_sha256": sha(packet / "CHAPTER_READER_PASSAGE_RECEIPT.json"),
        "root_and_additional_source_receipts": [{"path": str(p.relative_to(B)), "sha256": sha(p), "record": load(p)} for p in extra_sources],
        "source_failed_controls_receipt_sha256": sha(controls_path),
        "root_final_review_sha256": sha(audit_path), "reading_rows_appended": len(new_reads),
        "scope": "Compilation of actual attributed reads and unchanged source dates. No new source read or proof check, and no unchanged human source copy."}))

    forbidden = {R / name for name in ["TOME.tex", "INVENTORY.tsv", "PROVENANCE.tsv", "CHECK_EVENTS.tsv",
                 "LIBRARY_LINKS.tsv", "records/STATEMENT_STATUS.tsv", "records/INTEGRATION_LINKS.tsv"]}
    assert not forbidden.intersection(updates)
    assert chapter not in updates and ADMISSION not in updates and audit_path not in updates
    assert sha(event_path) == event_hash
    assert all("\x0b" not in value and "\x0c" not in value for value in updates.values())
    completion = {
        "at": datetime.now(timezone.utc).isoformat(), "who": WHO, "admitted_at": at,
        "admission_receipt_sha256": admission_hash, "independent_audit_sha256": sha(audit_path),
        "candidate_receipt_sha256": sha(candidate_path), "gate_dossier_sha256": sha(gates),
        "chapter_sha256": admission["chapter_sha256"], "rows_changed_by_prior_admission": count,
        "admitted_statuses": statuses, "held_inventory_row_ids": admission["held_inventory_row_ids"],
        "formal_statements": nformal, "reading_rows_appended": len(new_reads), "new_check_events": 0,
        "four_prior_row_checks_preserved": cusp_events, "cusp_check_receipt_sha256": sha(cusp_path),
        "review05_actual_event_record_sha256": sha(review05_path),
        "check_events_sha256_unchanged": event_hash, "before_sha256": before,
        "historical_metadata_resolution": historical_metadata_resolution,
        "after_sha256": {str(p.relative_to(R)): hashlib.sha256(text.encode()).hexdigest() for p, text in updates.items()},
        "scope": "Explanatory post-admission records and existing reading scopes only. No authoritative decision, event, manuscript, source input, PDF or prior admission changes."}
    for path, text in updates.items():
        assert (sha(path) if path.exists() else None) == before[str(path.relative_to(R))]
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(path.name + ".conformal-prepared")
        assert not temporary.exists()
        temporary.write_text(text)
        temporary.replace(path)
    assert sha(event_path) == event_hash
    DONE.write_text(encoded(completion))
    print(encoded(completion))


if __name__ == "__main__":
    main()
