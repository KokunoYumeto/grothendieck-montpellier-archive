"""Register actually completed C7 mathematics and its exact printed statements.

The script records existing proofs, source comparisons and computations. It does
not perform or certify those mathematical checks, and creates no new original
coverage for auxiliary/refined formulations.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parents[1]
NOW = datetime.now(timezone.utc).isoformat()
CREDIT = "GPT-6 Astra (OpenAI), ChatGPT Pro mode"
TABLE_NAMES = [
    "INVENTORY", "CHECK_EVENTS", "PROVENANCE", "LITERATURE",
    "LIBRARY_LINKS", "SOURCE_FINDINGS", "GLOSSARY",
]
TABLES = {}
FIELDS = {}
for name in TABLE_NAMES:
    with (ROOT / (name + ".tsv")).open(newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        FIELDS[name] = reader.fieldnames
        TABLES[name] = list(reader)

originals = (BASE / "inputs/TOME_I_A/index/STACKS_INTEGRATION.jsonl").read_text().splitlines()

def original(number):
    return json.loads(originals[number - 1])

def append_unique(table, identity, record):
    candidates = [r for r in TABLES[table] if all(r.get(k, "") == record.get(k, "") for k in identity)]
    if candidates:
        return
    unknown = set(record) - set(FIELDS[table])
    assert not unknown, (table, unknown)
    TABLES[table].append({k: str(record.get(k, "")) for k in FIELDS[table]})

def printed_statement(place, label):
    text = (ROOT / place).read_text()
    pattern = r"\\begin\{(theorem|proposition|lemma|corollary|counterexample)\}(.*?)\\end\{\1\}"
    matches = [m for m in re.finditer(pattern, text, re.S)
               if "\\label{" + label + "}" in m.group(0)]
    assert len(matches) == 1, (label, len(matches))
    kind, body = matches[0].groups()
    body = body.lstrip()
    if body.startswith("["):
        level = 0
        for index, character in enumerate(body):
            if character == "[":
                level += 1
            elif character == "]":
                level -= 1
                if level == 0:
                    body = body[index + 1:]
                    break
        else:
            raise ValueError("Unclosed theorem title: " + label)
    body = re.sub(r"\\label\{[^}]+\}", "", body).strip()
    return kind, body

def event(label, number, suffix, event_type, outcome, scope, evidence,
          when=None, independence="", refined="", registration="",
          worker="root"):
    eid = f"C7:COMPLETED:{number}:{suffix}"
    source_id = original(number)["id"] if isinstance(number, int) else ""
    append_unique("CHECK_EVENTS", ["event_id"], dict(
        statement_id=label, date=(when or NOW)[:10],
        who=f"{CREDIT}; SERIES_BOOK_I_C7 / TOME_I_A; {worker}",
        type=event_type, outcome=outcome, event_id=eid, row_id=source_id,
        event_utc=when or NOW, scope=scope, evidence=evidence,
        source_ledger="Original index locator retained in provenance; exact native/public reading scopes in the named records.",
        independence=independence, registration_note=registration,
        linked_statement_ids=source_id, refined_statement_id=refined,
    ))
    return eid

def provenance(statement, role, names, sources, locators, scope, read,
               worker="root", when=None):
    append_unique("PROVENANCE", ["statement", "role", "sources"], dict(
        statement=statement, role=role, names=names, sources=sources,
        locators=locators, new_and_whose=scope, read=read,
        checked_by=f"{CREDIT}; SERIES_BOOK_I_C7 / TOME_I_A; {worker}",
        checked_at=when or NOW,
    ))

cofactor_place = "chapters/13_explicit_cofactors.tex"
cofactor_labels = {
    931: "ce:postprocessed-original-cofactor-output",
    933: "lem:cofactor-line-gcd-oracle",
    935: "cor:actual-ideal-linear-prefix",
    936: "lem:finite-sparse-interpolation",
    937: "thm:supplied-factored-linear-prefix",
    938: "ce:postprocessed-original-cofactor-output",
    939: "thm:unspecified-sparse-cofactor",
    940: "cor:sparse-cofactor-tuple",
    943: "lem:rational-cofactor-oracle",
    945: "ce:postprocessed-original-cofactor-output",
}
initials = {
    931: ("C6_clean_bounded_cofactors_931.md", "2026-12-14T00:12:10.004264+00:00"),
    933: ("C6_clean_cofactor_oracles_933_943.md", "2026-12-14T00:13:51.590777+00:00"),
    943: ("C6_clean_cofactor_oracles_933_943.md", "2026-12-14T00:13:51.590777+00:00"),
    936: ("C6_clean_sparse_interpolation_936.md", "2026-12-14T00:15:36.455004+00:00"),
    935: ("C6_clean_prefix_consequences_935_937.md", "2026-12-14T00:21:54.971928+00:00"),
    937: ("C6_clean_prefix_consequences_935_937.md", "2026-12-14T00:21:54.971928+00:00"),
}
for number in [938, 939, 940, 945]:
    initials[number] = ("C6_clean_sparse_cofactor_extensions_938_939_940_945.md",
                        "2026-12-14T00:18:59.094629+00:00")
targets = {n: (cofactor_place, label) for n, label in cofactor_labels.items()}
targets.update({
    914: ("chapters/13_trace_cap.tex", "prop:trace-cap-recognition"),
    954: ("chapters/04_arf_quadratic_forms.tex", "lem:arf-translation"),
    955: ("chapters/04_arf_quadratic_forms.tex", "lem:odd-witt-index"),
    956: ("chapters/13_prime_class_minor.tex", "ce:prime-class-zero-minor"),
    957: ("chapters/13_quintic_precision.tex", "prop:quintic-count-precision"),
})
all_ids = []
for number, (place, label) in targets.items():
    source = original(number)
    source_id = source["id"]
    matches = [r for r in TABLES["INVENTORY"]
               if r["source_id"] in [source_id, "AG:" + source_id]
               or r["row_id"] in [source_id, "AG:" + source_id]]
    assert len(matches) == 1, (number, source_id, len(matches))
    row = matches[0]
    assert not row["status"] or row["printed_label"] == label, (number, row["status"])
    kind, body = printed_statement(place, label)
    false = number in {931, 938, 945}
    checks = []
    if number in cofactor_labels:
        root_evidence = "records/C7_cofactor_root_derivation.md;records/C7_cofactor_output_scope.md"
        checks.append(event(label, number, "ROOT",
            "refuted, with the refined statement's id" if false else "targeted proof check",
            "LITERAL_POSTPROCESSED_ORIGINAL_OUTPUT_REFUTED" if false else "COMPLETE_PROOF_REDERIVED",
            "Complete source-aware root derivation, exact bit/output conventions, all characteristic and degree parameters. Valid unprocessed conclusions retained; residual refinements explicit.",
            root_evidence, refined="cor:residual-cofactor-recovery" if false else "",
            independence="Root read the retained initial and complete treatment. This is a separate substantive source-aware reconstruction, not a new unexposed proof."))
        name, freeze = initials[number]
        checks.append(event(label, number, "RETAINED-INITIAL",
            "targeted proof check" if number == 935 else "independent re-proof",
            "RETAINED_COMPLETE_DERIVATION",
            "Retained C6 initial with exact prior-method exposure disclosed in its own header. For938 the later varying-dimensional postprocessing objection is not backdated to this initial.",
            "records/" + name, when=freeze,
            independence="935 is an explicitly source-aware consequence of established908; other targets have statement-only target reconstruction with earlier saturation-method exposure disclosed.",
            registration="Recorded in C7 at " + NOW + "; this does not assert a fresh independent event at registration.",
            worker="retained separate same-model worker"))
        checks.append(event(label, number, "NATIVE",
            "targeted proof check", "FULL_LOCAL_SOURCE_COMPARISON",
            "Native statements and full proofs compared in presentations.tex/saturation_ci.tex; preprocessing governing scope and original/residual outputs checked explicitly.",
            "records/C7_cofactor_treatment.tex;records/C7_cofactor_output_scope.md",
            independence="Comparator had source exposure and does not claim blindness.",
            worker="continuation_protocol; root reviewed the complete mathematical comparison"))
        reason = ("Original's literal postprocessing extension is false as stated; the unprocessed theorem and scalar conclusion remain valid. Full counterexamples and exact positive residual refinement are printed. Whole-entry tier(d)."
                  if false else "Complete proof printed, root rederived, retained independent initial and full native comparison preserved. Whole-entry tier(d); human methods separately credited.")
    elif number == 914:
        root_evidence = "records/C7_trace_cap_914_root_derivation.md"
        checks.append(event(label, number, "ROOT", "targeted proof check",
            "COMPLETE_PROOF_REDERIVED", "Exact trace obstruction, finite-field uncertainty, both cap branches, witnesses, bit costs and degenerate input/output conventions.",
            root_evidence, independence="Source-aware second reconstruction after the separate frozen initial; no external verification claim."))
        checks.append(event(label, number, "INITIAL", "independent re-proof",
            "COMPLETE_INITIAL_BEFORE_TARGET_PROOF", "Independent complete derivation, including the translate-rank inequality and all cap values, frozen before native or C6 trace/cap proofs.",
            "records/C7_trace_cap_914_independent.md", when="2026-12-14T15:51:45+00:00",
            independence="Separate same-model worker; exact earlier unrelated exposure disclosed in the initial.",
            registration="Registered at " + NOW, worker="split_zero_independent"))
        checks.append(event(label, number, "NATIVE", "targeted proof check",
            "NATIVE_SCOPE_PRESERVED", "structured.tex159–177 and governing context, introduction/core encoding conventions; Kahn–Meshulam primary §2–3 read after freeze.",
            "records/C7_trace_cap_914_source_comparison.md",
            when="2026-12-14T16:05:11+00:00", worker="split_zero_independent"))
        report = json.loads((ROOT / "records/C7_trace_cap_914_root_checks_output.json").read_text())
        checks.append(event(label, number, "COMPUTATION", "computation or formal certificate",
            "PASS_FINITE_DEFINITION_BASED_CONTROLS", "466 trace comparisons,2526 cap comparisons,6650 nonzero private uncertainty cases; direct truth-table populations and witnesses.",
            "code/check_trace_cap_current.py;records/C7_trace_cap_914_root_checks_output.json",
            when=report["root_completed_utc"], independence="Source-aware replay; no new independent proof or universal formal certificate."))
        reason = "Full deterministic recognition and constructive failure/success branches. Explicit-coordinate input convention charges output length; binary-only dimension headers use L+m. Whole-entry tier(d); finite-field uncertainty theorem credited to Kahn–Meshulam."
    else:
        checks.append(event(label, number, "ROOT", "targeted proof check",
            "COMPLETE_PROOF_REDERIVED", "Complete Arf/Witt, ideal/genus-character, or smooth-quintic/formal-height/count argument rederived; exact human-source reading scopes retained.",
            "records/C7_arf_prime_quintic_root_derivation.md;records/C7_arf_prime_quintic_comparison.md",
            independence="Source-aware root reconstruction after reading the retained initial and full draft."))
        checks.append(event(label, number, "RETAINED-INITIAL", "independent re-proof",
            "COMPLETE_INITIAL_BEFORE_TARGET_PROOF", "The marker-delimited complete initial is unchanged; exact original block hashes retained in the comparison.957 uses its expressly authorized established height theorem.",
            "records/C6_clean_arf_prime_quintic_954_957.md",
            when="2026-12-14T00:12:23.383722+00:00",
            independence="Separate same-model worker; target statements only before the freeze; exact earlier unrelated exposure disclosed.",
            registration="Registered in C7 at " + NOW + "; original freeze time preserved.",
            worker="retained separate same-model worker"))
        checks.append(event(label, number, "SOURCE", "targeted proof check",
            "PUBLIC_EDITION_AND_PRIMARY_SCOPE_COMPARED", "Complete public result-library proofs read for683.6,.7,.9,.176,.238 and compared. Native TeX not read; no native-text claim. Human primary scopes specified separately.",
            "records/C7_arf_prime_quintic_comparison.md;records/C7_arf_prime_quintic_root_derivation.md",
            worker="continuation_protocol; root"))
        report = json.loads((ROOT / "records/C7_arf_prime_quintic_checks_output.json").read_text())
        stamp = next((v for k, v in report.items()
                      if isinstance(v, str) and "2026-12-14T15:" in v), NOW)
        checks.append(event(label, number, "COMPUTATION", "computation or formal certificate",
            "PASS_FINITE_EXACT_CONTROLS", "4368 Arf translation identities,35 odd forms,1291 maximal singular spaces; exact ideal norms/residues; smooth-quintic coefficient controls and direct projective counts overF2/F4. Scope depends on the named result.",
            "code/check_arf_prime_quintic_current.py;records/C7_arf_prime_quintic_checks_output.json",
            when=stamp, independence="Current source-aware replay; universal arguments are separately proved."))
        reason = ("Known human Arf translation/classification, with complete direct proof and prescribed-subspace consequences. Tier(a) human theorem; supplied formulation/current proof separately AI credited."
                  if number in {954, 955} else
                  "Complete supplied explicit construction proved, compared with its public edition and exact human inputs, and checked by current finite controls. Whole-entry tier(d); no new-discovery claim.")
    row.update(kind=kind, statement=body, place=place, printed_label=label,
               status="false as stated" if false else "proved",
               checks="; ".join(checks), credited_to=CREDIT + "; human results and methods separately credited in the printed text and PROVENANCE.tsv",
               reason=reason)
    all_ids.append(row["row_id"])
    refs = source.get("source", [])
    locators = "; ".join(x.get("locator", "") for x in refs)
    source_key = "C6CountingVarieties2026" if number < 954 else "C6PermanentLevelFleet2026"
    provenance(row["row_id"], "source", CREDIT, source_key, locators,
               reason, "Exact public/native comparison scope in the named records; unread native954–957 files are not treated as read.",
               worker="root and separate same-model comparator")
    number_match = re.search(r"(?:results-library|Results-library)\s+([0-9]+\.[0-9]+)", locators)
    assert number_match, (number, locators)
    append_unique("LIBRARY_LINKS", ["eid", "library_number"], dict(
        eid=source_id, library_number=number_match.group(1), tome="A",
        label=label, theorem_number="", page=""))

auxiliary = [
    ("C7:REFINEMENT:bounded-total-cofactors", "thm:bounded-total-cofactor-recovery",
     "Valid unprocessed original931 theorem; degree bounds refer to the displayed original cofactors."),
    ("C7:REFINEMENT:designated-sparse-cofactor", "thm:designated-sparse-cofactor",
     "Valid unprocessed original938 theorem; both degree and support refer to the same original designated cofactor."),
    ("C7:REFINEMENT:individual-degree-cofactors", "thm:individual-degree-cofactor-recovery",
     "Valid unprocessed original945 theorem, strengthened by the proved polynomial support bound for fixed individual cofactor degree."),
    ("C7:REFINEMENT:residual-cofactor-recovery", "cor:residual-cofactor-recovery",
     "Exact positive residual-output refinement of the false postprocessing-output clauses of931,938,945."),
    ("C7:AUX:principal-cofactor-unit-ideal", "lem:principal-cofactor-unit-ideal",
     "Complete supporting saturation cancellation, unit-ideal and coordinate-degree proof."),
    ("C7:AUX:cofactor-cartier-extraction", "lem:cofactor-cartier-extraction",
     "Complete supporting Cartier projection and coefficient extraction proof."),
]
for rid, label, reason in auxiliary:
    kind, body = printed_statement(cofactor_place, label)
    checks = event(label, rid, "ROOT", "targeted proof check", "COMPLETE_PROOF_REDERIVED",
                   reason, "records/C7_cofactor_root_derivation.md;records/C7_cofactor_output_scope.md",
                   independence="Substantive source-aware reconstruction; not an additional original source occurrence.")
    append_unique("INVENTORY", ["row_id"], dict(
        row_id=rid, source="C7 checked refinement or supporting deduction", source_id=rid,
        kind=kind, statement=body, place=cofactor_place, printed_label=label,
        status="proved", checks=checks, credited_to=CREDIT,
        reason=reason + " No extra original coverage counted. Whole-entry tier(d), human prerequisites retained."))
    provenance(rid, "source", CREDIT, "C6CountingVarieties2026",
               "presentations.tex; exact affected theorem locators in C7_cofactor_output_scope.md",
               reason + " No tier(c) claim.", "Complete mathematical treatment and exact native scope compared.")

cofactor_controls = json.loads((ROOT / "records/C7_cofactor_controls_output.json").read_text())
for label in ["lem:cofactor-cartier-extraction", "thm:bounded-total-cofactor-recovery",
              "ce:postprocessed-original-cofactor-output", "lem:finite-sparse-interpolation"]:
    event(label, label, "COMPUTATION", "computation or formal certificate",
          "PASS_FINITE_EXACT_CONTROLS",
          "Smooth-cubic common-kernel/scalar controls in characteristics2,7;192 Cartier identities; exact whole-power supports; fixed-multiplier collisions.",
          "code/check_cofactor_controls.py;records/C7_cofactor_controls_output.json",
          when=cofactor_controls["timestamp_utc"],
          independence="Source-aware finite algebraic controls; output-growth and universal complexity proofs are printed separately.")

human = [
    (914, "uses", "Jeff Kahn; Roy Meshulam", "C7KahnMeshulam1991", "§2 Fourier conventions; Theorem2,§3,pp19–20", "Known finite-field support uncertainty theorem. Complete translate-rank proof independently supplied.", "Root and independent worker read the specified primary scope after the independent freeze."),
    (954, "same", "Cahit Arf; Turku Ozlum Celik", "C6Arf1941;C7Celik2019", "Arf definitionp152,Satz5pp154–157; Celik arXiv1901.08459v1 §2.1 equation(3)p4", "Tier(a) exact human translation identity; linear-subspace consequence explicitly proved.", "Specified primary passages and coordinate proof read; published later Celik version not claimed read."),
    (955, "same", "Cahit Arf; Chris Peters; Hans Sterk", "C6Arf1941;C7PetersSterk2024", "Arf Satz6p157; Peters–Sterk Cor8.2.3/Ex8.2.4p175,Thm8.3.3pp178–179", "Tier(a) characteristic-two classification and singular splitting; complete prescribed-subspace argument printed.", "Exact primary statements/proofs inspected. Auxiliary Remark8.3.2 corrected separately without changing classification credit."),
    (954, "related", "Gavril Farkas; David Mumford", "C7Farkas2012;C7MumfordTheta1971", "Farkas §1,pp2–3,Definitions1.1–1.3; Mumford introductionpp181–182", "Related theta-characteristic context; not a claim that the full parity theorem is rederived.", "Only the specified actual-read scope is asserted."),
    (955, "related", "Gavril Farkas; David Mumford", "C7Farkas2012;C7MumfordTheta1971", "Farkas §1,pp2–3; Mumford introductionpp181–182", "Related geometric context retained from the original correct human credits.", "Specified actual-read scope only."),
    (956, "related", "Sarah Zerbes", "C6Zerbes2025NumberTheory", "NumberTheoryI,Example6.49,p40", "Human class-group example; extra norm23/norm71 representatives and explicit minor belong to the supplied AI construction.", "Primary example and governing notation read."),
    (957, "uses", "Jan Stienstra", "C6Stienstra1987", "Theorem1,p907; base change paragraphp908", "Human formal-group logarithm; the established printed height criterion supplies the divisibility step.", "Actual rendered theorem/base-change pages read; no complete-paper audit claim."),
    (936, "related", "Adam R. Klivans; Daniel A. Spielman", "C7KlivansSpielman2001", "Author version §§1–3,needed Lemma3,§§6.1–6.3,Theorem11,printedpp11–12", "Human sparse-substitution method; inspected fixed-multiplier step has a finite-field gap, with the variable-marker repair fully proved here.", "Root and separate source-aware comparator read governing passages and actual source version."),
    (935, "source-only prior method", "Chandan Saha; Ramprasad Saptharishi; Nitin Saxena", "C7SahaSaptharishiSaxena2013", "Author version Theorem6.3,p23;Theorem6.5,p26", "Original source's human-method credit retained. Current proof uses the established Raz–Shpilka construction.", "Root read the title and cited theorem statements; their proofs were not newly audited and their algorithms are not current dependencies."),
    (937, "source-only prior method", "Chandan Saha; Ramprasad Saptharishi; Nitin Saxena", "C7SahaSaptharishiSaxena2013", "Author version Theorem6.3,p23;Theorem6.5,p26", "Original source's human-method credit retained; not silently reassigned to AI.", "Statements read; no new proof audit or use of those algorithms claimed."),
]
for number, role, names, keys, locators, scope, read in human:
    provenance(original(number)["id"], role, names, keys, locators, scope, read)
for number in [931, 938, 939, 945]:
    provenance(original(number)["id"], "uses", "Nicholas M. Katz", "C6Katz1972",
               "Algorithm(2.3.7.14),SpecialCase(2.3.7.17),printedpp35–36",
               "Human coherent Frobenius coefficient formula, with complete cofactor/Cartier derivation printed.",
               "Comparator read actual author pages; root rederived coefficient reduction using the established result.", worker="continuation_protocol; root")
for number in [935, 937]:
    provenance(original(number)["id"], "uses", "Ran Raz; Amir Shpilka", "C6RazShpilka2005",
               "Author manuscript §2.2,Claim3,Theorem4 and their proofs",
               "Human row-space identity-testing method, complete specific restriction engine established earlier in the tome.",
               "Comparator's primary reading recorded; root rederived the prefix application.", worker="continuation_protocol; root")
provenance(original(937)["id"], "uses", "Thierry Coquand; C. Tête", "C6CoquandTete2018",
           "Theorem11,Corollary12", "Human regular-sequence determinant/colon theorem.",
           "Carried established source credit through the printed annihilator-trace lemma; no fresh primary-proof reread claimed.")

literature = [
    ("C7KahnMeshulam1991", "Jeff Kahn;Roy Meshulam", "On mod p transversals", "1991", "prop:trace-cap-recognition", "Human finite-field uncertainty theorem, §2–3,Theorem2,pp19–20; actual primary scope read."),
    ("C6Arf1941", "Cahit Arf", "Untersuchungen über quadratische Formen in Körpern der Charakteristik2.(TeilI.)", "1941", "lem:arf-translation;lem:odd-witt-index", "Definitionp152,Satz5pp154–157,Satz6p157; exact source locators replace the less precise supplied locator."),
    ("C7Celik2019", "Turku Ozlum Celik", "A Thomae-like Formula: Algebraic Computations of Theta Constants", "2019", "lem:arf-translation", "Inspected arXiv1901.08459v1; exact translation equation(3)p4 and coordinate proof."),
    ("C7PetersSterk2024", "Chris Peters;Hans Sterk", "Symmetric and Quadratic Forms, with Applications to Coding Theory, Algebraic Geometry and Topology", "2024", "lem:odd-witt-index;sf:artin-schreier-trace-tower", "June2024-labelled author PDF, title footnote16Sep2024; exact classification and separate local construction correction."),
    ("C7Farkas2012", "Gavril Farkas", "Theta characteristics and their moduli", "2012", "sec:arf-quadratic-refinements", "Related human context §1pp2–3; no full parity-theorem audit."),
    ("C7MumfordTheta1971", "David Mumford", "Theta characteristics of an algebraic curve", "1971", "sec:arf-quadratic-refinements", "Related human context, introductionpp181–182; original author's copy inspected."),
    ("C6Zerbes2025NumberTheory", "Sarah Zerbes", "Number Theory I", "2025", "ce:prime-class-zero-minor", "Author course notes Example6.49,p40; extra primes/minor separately attributed."),
    ("C6PermanentLevelFleet2026", CREDIT, "Permanent level spaces, graph circuits, and arithmetic obstructions", "2026", "lem:arf-translation;lem:odd-witt-index;ce:prime-class-zero-minor;prop:quintic-count-precision", "Complete public-edition proofs683.6,.7,.9,.176 and cleanup pointer.238; native TeX not read."),
    ("C7KlivansSpielman2001", "Adam R. Klivans;Daniel A. Spielman", "Randomness Efficient Identity Testing of Multivariate Polynomials", "2001", "lem:finite-sparse-interpolation;sf:fixed-multiplier-exponents", "Exact17-page author-hosted version; substitution method credited and finite-field proof-step limitation scoped."),
    ("C7ShpilkaTal2026", "Amir Shpilka;Yann Tal", "Polynomial Identity Testing and Reconstruction for Depth-4 Powering Circuits of High Degree", "2026", "sf:fixed-multiplier-exponents", "ECCCReport29,§2.2,printedpp10–11 expressly states order(lambda)>degree; earlier condition credited, not an alleged new erratum."),
    ("C7SahaSaptharishiSaxena2013", "Chandan Saha;Ramprasad Saptharishi;Nitin Saxena", "A Case of Depth-3 Identity Testing, Sparse Factorization and Duality", "2013", "cor:actual-ideal-linear-prefix;thm:supplied-factored-linear-prefix", "Original source-only method attribution; root read theorem statements6.3p23 and6.5p26, not their proofs; current engine has separate Raz–Shpilka credit."),
]
for key, authors, title, year, where, how in literature:
    append_unique("LITERATURE", ["identifier"], dict(identifier=key, authors=authors,
        title=title, date=year, where_used=where, how_used=how))

findings = [
    dict(finding_id="C7-SF-POSTPROCESSED-ORIGINAL-OUTPUT", source="C6CountingVarieties2026",
         version="Supplied counting checkpoint12", locator="presentations.tex498–574,576–654,889–948,1142–1248; originals931,938,945",
         source_claim="The postprocessing clauses apply residual degree/support promises while retaining the named original explicit cofactor output.",
         kind="False original-output extension; valid main theorems preserved",
         evidence="Fixed cubic rows have original cofactor support3^r at input lengthO(r); varying dimensionQ=2^r gives support(Q+1)^r whileL=O(rQ^2),originalb=Q^2−1,residualR=1.",
         repair="Name the processed rows and recover their processed cofactors, as in cor:residual-cofactor-recovery. Keep the three unprocessed theorems separately.",
         results_still_valid="All unprocessed recovery theorems, scalar conclusions, and original939 residual/scalar statement.",
         check_events=";".join(f"C7:COMPLETED:{n}:ROOT" for n in [931,938,945]),
         verification_limit="Complete local statements/proofs and governing preprocessing scope compared; fixed family retained initial, varying-dimensional family source-aware and separately rederived by root. No full-source certification.",
         appendix_label="sf:postprocessed-original-cofactor-output"),
    dict(finding_id="C7-SF-KLIVANS-SPIELMAN-MULTIPLIER", source="C7KlivansSpielman2001",
         version="17-page author-hosted ran3.ps version", locator="§6.3,Theorem11,printedpp11–12",
         source_claim="After support separation, multiplying a substituted variable by2 makes its exponent recoverable from the changed coefficient over the stated finite fields.",
         kind="Finite-field proof-step gap",
         evidence="Explicit characteristic2 and7 distinct-monomial collisions satisfy the stated field-size bounds. Extensions preserve the order of the existing element2.",
         repair="Use a variable marker and bivariate interpolation as proved in lem:finite-sparse-interpolation; a multiplier of sufficiently large order is an alternative condition already explicit in Shpilka–Tal§2.2.",
         results_still_valid="Theorem11 interpolation conclusion is not refuted; only the inspected coefficient-recovery inference is corrected.",
         check_events="C7:COMPLETED:KS-FINDING:ROOT;C7:COMPLETED:lem:finite-sparse-interpolation:COMPUTATION",
         verification_limit="Exact author version and governing passages read by root and source-aware second worker. Bounded earlier-notice search found an earlier explicit order condition; no novelty or global errata claim.",
         appendix_label="sf:fixed-multiplier-exponents"),
    dict(finding_id="C7-SF-PETERS-STERK-TRACE-TOWER", source="C7PetersSterk2024",
         version="Author PDF labelledJune2024; title footnote16Sep2024", locator="Remark8.3.2,printedp178/PDF185",
         source_claim="The Artin–Schreier coefficients c_j have relative trace1 and their product has absolute trace1; the final intermediate field is printed as F_(2^m).",
         kind="Coefficient/root substitution and intermediate-field exponent errors",
         evidence="Eachc_j lies in the preceding field, so its relative trace is0; the whole product lies in the penultimate field and has absolute trace0 for everym≥1. Towerdegree is2^m.",
         repair="Replace the coefficient product by the product of roots s_j, each of relative trace1. Forr=2^m s withs odd useE=F_(2^(2^m)); trace transitivity then gives1.",
         results_still_valid="Theorem8.3.3 characteristic-two classification under its polar-nondegeneracy convention, and original955.",
         check_events="C7:COMPLETED:PS-FINDING:ROOT;C7:COMPLETED:PS-FINDING:SECOND",
         verification_limit="Root read rendered page; second same-model source-aware check after exposure to the issue and repair. Bounded author-page/errata search, inaccessible directories disclosed; no global priority claim.",
         appendix_label="sf:artin-schreier-trace-tower"),
]
for finding in findings:
    append_unique("SOURCE_FINDINGS", ["finding_id"], finding)
event("sf:fixed-multiplier-exponents", "KS-FINDING", "ROOT",
      "targeted proof check", "LOCAL_GAP_AND_REPAIR_PROVED",
      "Exact finite-field obstruction, both counterexamples, governing theorem scope and earlier explicit order condition.",
      "records/C7_sparse_interpolation_primary_finding.md;records/C7_cofactor_root_derivation.md",
      independence="Source-aware root and separate same-model comparison, not an independent initial or complete paper audit.")
event("sf:artin-schreier-trace-tower", "PS-FINDING", "ROOT",
      "targeted proof check", "TRACE_TOWER_REPAIR_PROVED",
      "Root derived the relative-trace zero and root-product trace-one identities and read the actual rendered source page.",
      "records/C7_artin_schreier_trace_finding.md;records/C7_arf_prime_quintic_root_derivation.md",
      independence="Source-aware root derivation.")
event("sf:artin-schreier-trace-tower", "PS-FINDING", "SECOND",
      "targeted proof check", "SOURCE_AWARE_SECOND_CHECK_CONFIRMED",
      "Actual governing fields/classification conventions, all-m coefficient-product tracezero, root repair and missing intermediate-field exponent; exactF4 control.",
      "records/C7_artin_schreier_trace_finding.md",
      independence="Separate same-model worker after exposure to root's proposed issue; not blind, external or formal verification.",
      worker="inspect_received_archives")

glossary = [
    ("Arf invariant", r"\operatorname{Arf}(q)", "Parity invariant of a nondegenerate quadratic refinement overF2, defined by its symplectic coordinate sum.", "lem:arf-translation"),
    ("Totally singular subspace", r"q|_W=0", "A linear subspace on which the quadratic refinement vanishes identically; polarization then vanishes on that subspace.", "lem:odd-witt-index"),
    ("Principal saturation cofactor", r"f_i=gh_i", "The homogeneous factor remaining after division by the geometrically integral saturated hypersurface equation.", "sec:explicit-cofactors-linear-prefixes"),
    ("Residual cofactor", r"\widetilde h_i=\widetilde f_i/g", "The cofactor of a processed row; its explicit support need not control that of the corresponding original cofactor.", "rem:residual-cofactor-output"),
    ("Walsh polynomial overF3", r"\sum_a c_a\chi_a", "A collected finite-field character expansion on a Boolean cube, with masks multiplied by exclusive-or.", "sec:trace-cap-recognition"),
    ("Fibre population", r"H(x)=|Y_x|", "Integer number of nonzero private completions, distinguished from its residue modulo3.", "sec:trace-cap-recognition"),
]
for english, notation, meaning, label in glossary:
    append_unique("GLOSSARY", ["english", "defined_tome"], dict(
        french="", english=english, notation=notation, notation_grothendieck="",
        meaning=meaning, defined_grothendieck="", defined_tome=label,
        variants="", notes="C7 definition; no manuscript-specific French terminology or historical notation asserted."))

for name in TABLE_NAMES:
    with (ROOT / (name + ".tsv")).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, FIELDS[name], delimiter="\t")
        writer.writeheader()
        writer.writerows(TABLES[name])

status_counts = {}
for row in TABLES["INVENTORY"]:
    status_counts[row["status"]] = status_counts.get(row["status"], 0) + 1
summary = dict(registered_utc=NOW, original_decisions=len(targets),
               auxiliary_or_refined_rows=len(auxiliary),
               table_counts={n: len(TABLES[n]) for n in TABLE_NAMES},
               inventory_statuses=status_counts,
               original_row_ids=all_ids,
               scope="Mathematical work already completed and documented; registration is not itself a proof check.")
(ROOT / "records/C7_completed_blocks_registration.json").write_text(
    json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
print(json.dumps(summary, indent=2, ensure_ascii=False))
