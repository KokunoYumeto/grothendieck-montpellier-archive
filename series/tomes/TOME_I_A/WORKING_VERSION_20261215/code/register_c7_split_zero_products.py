"""Register completed mathematical work; this script does not check proofs."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parents[1]
NOW = datetime.now(timezone.utc).isoformat()
CREDIT = "GPT-6 Astra (OpenAI), ChatGPT Pro mode"
NAMES = ["INVENTORY", "CHECK_EVENTS", "PROVENANCE", "SOURCE_FINDINGS",
         "LITERATURE", "LIBRARY_LINKS", "GLOSSARY"]
tables, fields = {}, {}
for name in NAMES:
    with (ROOT / (name + ".tsv")).open(newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        fields[name] = reader.fieldnames
        tables[name] = list(reader)
sources = (BASE / "inputs/TOME_I_A/index/STACKS_INTEGRATION.jsonl").read_text().splitlines()
with (ROOT / "records/C7_split_zero_983_1002_mapping.tsv").open() as stream:
    mapping = list(csv.DictReader(stream, delimiter="\t"))
with (BASE / "inputs/TOME_I_A/index/LIBRARY.tsv").open() as stream:
    library = {r["eid"]: r for r in csv.DictReader(stream, delimiter="\t") if r["eid"]}

def append(name, identity, data):
    if any(all(r.get(k, "") == data.get(k, "") for k in identity) for r in tables[name]):
        return
    assert not (set(data) - set(fields[name])), (name, set(data) - set(fields[name]))
    tables[name].append({k: str(data.get(k, "")) for k in fields[name]})

def printed(label):
    matches = []
    for path in (ROOT / "chapters").glob("*.tex"):
        text = path.read_text()
        if "\\label{" + label + "}" not in text:
            continue
        for m in re.finditer(r"\\begin\{(theorem|proposition|lemma|corollary|counterexample)\}(.*?)\\end\{\1\}", text, re.S):
            if "\\label{" + label + "}" in m.group():
                matches.append((path, m.group(1), m.group(2).lstrip()))
    assert len(matches) == 1, (label, len(matches))
    path, kind, body = matches[0]
    if body.startswith("["):
        depth = 0
        for i, ch in enumerate(body):
            if ch == "[":
                depth += 1
            elif ch == "]":
                depth -= 1
                if not depth:
                    body = body[i+1:]
                    break
    body = re.sub(r"\\label\{[^}]+\}", "", body).strip()
    return str(path.relative_to(ROOT)), kind, body

def event(n, label, suffix, typ, outcome, scope, evidence, independence, refined=""):
    eid = f"C7:SPLIT-PRODUCTS:{n}:{suffix}"
    source_id = json.loads(sources[n-1])["id"]
    initial = suffix == "INITIAL"
    append("CHECK_EVENTS", ["event_id"], dict(
        statement_id=label, date=NOW[:10], who=CREDIT + "; " + ("separate same-model worker" if initial else "root and source-aware comparator"),
        type=typ, outcome=outcome, event_id=eid, row_id=source_id,
        event_utc="" if initial else NOW, scope=scope, evidence=evidence,
        source_ledger="Exact physical source rows and native/public scope retained in the mapping and comparison.",
        independence=independence,
        registration_note=("Initial frozen before native/index proofs; exact wall-clock freeze time not supplied in the frozen file. Registered at " + NOW) if initial else "Registration of the completed mathematical check.",
        linked_statement_ids=source_id, refined_statement_id=refined))
    return eid

# The correction is already a distinct original index entry. Register that
# existing occurrence rather than inventing a duplicate auxiliary row.
mapping.append(dict(
    original_line="1223",
    original_id="E:SPLIT_ZERO_CORPUS:thm:monoid-reconstruction-refined",
    canonical_label="cor:split-zero-nullary-presentation",
    disposition="proved",
    exact_link="The corrected quotient is the corollary; the preceding extra-zero assertion is proved in ce:split-zero-monoid-reconstruction. Both complete proofs and the full supplied index proof agree. No extra auxiliary occurrence is created.",
    native_sources="Original1223 supplied integration-index statement and complete proof; Native01 faulty presentation322–367 and following ordinary contracted convention407–420. The additional further_foundations.tex source was not retrieved or read.",
    human_credit="Faul, Goswami, Joubert and Manuell (2024), Definition3.6, adjoining a new zero; Hua2026 retained as AI comparison, not human verification."
))
processed = []
for item in mapping:
    n = int(item["original_line"])
    original = json.loads(sources[n-1])
    assert original["id"] == item["original_id"]
    label = item["canonical_label"]
    rows = [r for r in tables["INVENTORY"] if r["source_id"] == original["id"] or r["row_id"] in [original["id"], "AG:" + original["id"]]]
    assert len(rows) == 1, (n, len(rows))
    row = rows[0]
    assert not row["status"] or row["printed_label"] == label
    place, kind, body = printed(label)
    false = n == 992
    consequence = item["disposition"] in ["consequence", "refined consequence"]
    checks = [
        event(n, label, "ROOT",
              "refuted, with the refined statement's id" if false else "targeted proof check",
              "EXACT_NATIVE_PRESENTATION_REFUTED" if false else "COMPLETE_DERIVATION_OR_EXACT_CONSEQUENCE_CHECKED",
              item["exact_link"], "records/C7_split_zero_983_1002_root_derivation.md;records/C7_split_zero_983_1002_mapping.tsv",
              "Root read and rederived the complete mathematical fragment after the separate initial; this is source-aware.",
              "cor:split-zero-nullary-presentation" if false else ""),
        event(n, label, "INITIAL",
              "used and rechecked in this run" if consequence else "independent re-proof",
              "EXACT_ESTABLISHED_CONSEQUENCE" if consequence else ("CONDITIONAL_PRESENTATION_DERIVATION" if n in [992, 1223] else "COMPLETE_STATEMENT_FIRST_DERIVATION"),
              "Exact earlier chapter/style exposure and authorized established statements are disclosed. For992/1223 the unspecified relation input was recorded; the conditional calculation was identified with the actual native presentation only after the freeze.",
              "records/C7_split_zero_983_1002_initial.md;SHA256:c9a9758666b8cb9f974a797e8bd5ebf2ddfc8e9b093aafe8ea64cc4a53b480ef",
              "No new proof count for an established duplicate; the conditional presentation calculation is not retroactively called a proof of an unspecified congruence."),
        event(n, label, "SOURCE", "targeted proof check", "EXACT_SOURCE_SCOPE_COMPARED",
              item["native_sources"], "records/C7_split_zero_983_1002_comparison.md",
              "Source-aware native and supplied-index comparison after the frozen initial. Original1223's additional native file is not claimed as read.")
    ]
    reason = item["exact_link"]
    reason += (" The product-family sheaf is the exact prior human construction in Stacks Example6.7.5; its scope is credited as tier(a)."
               if n == 983 else " Whole-entry tier(d), with all exact human prerequisites and earlier AI correction credits retained; no novelty claim.")
    old_checks = row.get("checks", "")
    row.update(kind=kind, statement=body, place=place, printed_label=label,
               status="false as stated" if false else "proved",
               checks=(old_checks + "; " if old_checks else "") + "; ".join(checks),
               credited_to=CREDIT + "; " + item["human_credit"], reason=reason)
    append("PROVENANCE", ["statement", "role", "sources"], dict(
        statement=row["row_id"], role="source", names=CREDIT,
        sources="SPLIT_ZERO_CORPUS; exact supplied native keys in printed source credits",
        locators=item["native_sources"], new_and_whose=reason,
        read="Complete current treatment, root derivation, declared native/source comparison; exposure and inaccessible-file boundaries retained.",
        checked_by=CREDIT + "; root and separate same-model comparator", checked_at=NOW))
    append("PROVENANCE", ["statement", "role", "sources"], dict(
        statement=row["row_id"], role="human inputs and retained comparison",
        names=item["human_credit"],
        sources="Exact human keys and AI comparison keys retained in the printed source credit",
        locators=item["human_credit"],
        new_and_whose="Human results are not relabelled as AI discoveries. Hua2026 is expressly an AI-produced comparison source.",
        read="Bounded primary passages recorded in comparison section6; root separately read Stacks006X and034T.",
        checked_by=CREDIT + "; comparator; root", checked_at=NOW))
    if original["id"] in library:
        entry = library[original["id"]]
        append("LIBRARY_LINKS", ["eid", "library_number"], dict(
            eid=original["id"], library_number=entry["library_number"], tome="A",
            label=label, theorem_number="", page=""))
    processed.append(dict(original_line=n, source_id=original["id"], row_id=row["row_id"], label=label, status=row["status"]))

controls = json.loads((ROOT / "records/C7_split_zero_nullary_controls.json").read_text())
eid = event(992, "ce:split-zero-monoid-reconstruction", "COMPUTATION",
            "computation or formal certificate", "PASS_FOUR_ELEMENT_TABLES",
            "64 ordered triples, four laws per triple; commutativity, identities and the noninjective evaluation map. Finite transcription control, not universal formal verification.",
            "code/check_split_zero_nullary.py;records/C7_split_zero_nullary_controls.json",
            "Source-aware reproducible replay after the independent inline table control.")
for row in tables["CHECK_EVENTS"]:
    if row["event_id"] == eid:
        row["event_utc"] = controls["completed_utc"]
append("SOURCE_FINDINGS", ["finding_id"], dict(
    finding_id="C7-SF-SPLIT-ZERO-NULLARY",
    source="c7sz:Native01;c7sz:Native12",
    version="Supplied AI working manuscripts; Native01 dynamic date, Native12 April2026",
    locator="Native01 theorem322–367 and contracted-algebra definition407–420; Native12 proposition343–355",
    source_claim="The ordinary monoid semiring modulo only the displayed binary addition relations is canonically G(R).",
    kind="Missing nullary zero relation",
    evidence="The quotient is G(R) with an additional external zero. In the F2 case it has four elements; the proposed inverse sends tau to a nonzero basis class. The following explicit contracted algebra confirms the ordinary convention.",
    repair="Impose [tau]=0. Complete normal-form proof: cor:split-zero-nullary-presentation, with ce:split-zero-monoid-reconstruction.",
    results_still_valid="All binary relations, the corrected reconstruction, and unrelated product, localization, support and monoid-prime conclusions.",
    check_events="C7:SPLIT-PRODUCTS:992:ROOT;C7:SPLIT-PRODUCTS:992:INITIAL;C7:SPLIT-PRODUCTS:992:SOURCE;" + eid,
    verification_limit="Already corrected in the supplied index, including original1223; no novelty or priority claim. Conditional initial before relations were retrieved; root and integration checks source-aware; no human or formal verification.",
    appendix_label="sf:split-zero-monoid-nullary-zero"))
for identifier, authors, title, where, how in [
    ("c7sz:StacksProductSheaves", "The Stacks Project Authors", "Sheaves and stalks on topological spaces", "prop:product-support-sheaf;cor:divisor-product-semimodules;prop:divisor-support-retract;cor:divisor-shadow-reduced", "Exact prior construction Example6.7.5 Tag006X, Remark6.7.2 and stalk warning Example6.11.5; complete indicated passages read after freeze."),
    ("c7sz:StacksUFD", "The Stacks Project Authors", "Factorization", "thm:split-zero-ufd-monoid-primes", "Definition10.120.4 and complete Lemma10.120.5 Tag034T give the human UFD input.")
]:
    append("LITERATURE", ["identifier"], dict(identifier=identifier, authors=authors,
        title=title, date="accessed2026-12-14", where_used=where, how_used=how))
for english, notation, meaning, defined in [
    ("equal-support product", "G(A) times_B G(B)", "Fiber product over the Boolean support character; canonically G(A times B).", "thm:split-zero-support-fiber-product"),
    ("nullary zero relation", "[tau]=0", "Relation identifying the basis symbol of the absorbing monoid element with the empty formal sum.", "cor:split-zero-nullary-presentation"),
    ("idempotent localization", "C[a^-1] = aC", "Localization at an idempotent, with aC given multiplicative identity a.", "thm:semiring-idempotent-localization"),
]:
    append("GLOSSARY", ["english", "notation"], dict(english=english, notation=notation,
        meaning=meaning, defined_tome=defined, notes="Current split-zero formulation; no manuscript term attributed to Grothendieck."))
for name in NAMES:
    with (ROOT / (name + ".tsv")).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields[name], delimiter="\t")
        writer.writeheader()
        writer.writerows(tables[name])
inventory = tables["INVENTORY"]
decided = [r for r in inventory if r["status"] in ["proved", "known, cited", "false as stated", "false as stated, with the counterexample and the corrected statement"]]
summary = {
    "registered_utc": NOW, "originals": processed,
    "new_original_count": len(processed), "new_auxiliary_count": 0,
    "inventory_rows": len(inventory),
    "blank": sum(not r["status"] for r in inventory),
    "proved": sum(r["status"] == "proved" for r in inventory),
    "represented": len(decided),
    "canonical": len({r["printed_label"] for r in decided}),
    "tables": {name: len(tables[name]) for name in NAMES},
    "original1223_scope": "Exact already-existing corrected occurrence, not an invented auxiliary; index full proof compared, additional native file not read.",
}
(ROOT / "records/C7_split_zero_products_registration.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps({k:v for k,v in summary.items() if k != "originals"}, indent=2))
