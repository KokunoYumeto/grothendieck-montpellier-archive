"""Record completed proof reviews, without manufacturing mathematical checks."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parents[1]
NOW = datetime.now(timezone.utc).isoformat()
CREDIT = "GPT-6 Astra (OpenAI), ChatGPT Pro mode"
TABLES = ["INVENTORY", "CHECK_EVENTS", "PROVENANCE", "LITERATURE",
          "LIBRARY_LINKS", "SOURCE_FINDINGS", "GLOSSARY"]
data, headers = {}, {}
for name in TABLES:
    with (ROOT / (name + ".tsv")).open(newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        headers[name], data[name] = reader.fieldnames, list(reader)
originals = (BASE / "inputs/TOME_I_A/index/STACKS_INTEGRATION.jsonl").read_text().splitlines()
with (ROOT / "records/C7_split_zero_1003_1022_mapping.tsv").open() as stream:
    mapping = list(csv.DictReader(stream, delimiter="\t"))
with (BASE / "inputs/TOME_I_A/index/LIBRARY.tsv").open() as stream:
    library = {r["eid"]: r for r in csv.DictReader(stream, delimiter="\t") if r["eid"]}

def append(table, keys, row):
    if any(all(r.get(k, "") == row.get(k, "") for k in keys) for r in data[table]):
        return
    assert not (set(row) - set(headers[table]))
    data[table].append({k: str(row.get(k, "")) for k in headers[table]})

def statement(label):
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
        for i, char in enumerate(body):
            depth += char == "["
            depth -= char == "]"
            if not depth:
                body = body[i+1:]
                break
    body = re.sub(r"\\label\{[^}]+\}", "", body).strip()
    return str(path.relative_to(ROOT)), kind, body

def event(n, label, suffix, typ, outcome, scope, evidence, independence, when=None):
    eid = f"C7:JETS-SATURATION:{n}:{suffix}"
    source_id = json.loads(originals[n-1])["id"] if isinstance(n, int) else n
    append("CHECK_EVENTS", ["event_id"], dict(
        statement_id=label, date=NOW[:10], who=CREDIT + "; root and separate same-model workers",
        type=typ, outcome=outcome, event_id=eid, row_id=source_id,
        event_utc=NOW if when is None else when, scope=scope, evidence=evidence,
        source_ledger="Exact original source and primary-reading limits are retained in the named comparison.",
        independence=independence, registration_note="Registered at " + NOW,
        linked_statement_ids=source_id))
    return eid

mapping.append(dict(
    original_line="952", original_id="E:CLOSING_UP_PVSNP:main-saturation-recovery",
    canonical_label="thm:bounded-excess-saturation-recovery", disposition="proved",
    exact_link="Complete composite recovery theorem from explicitly established general/prefix/certified engines, with independently derived hypersurface algorithms and the explicit equal-degree regular tuple/colon/Cartier/norm algorithm. Original cofactor versus processed scalar scopes remain distinct.",
    native_sources="ClosingUpHeightRecovery2026 indexed statement and complete proof, public654.6 statement; available counting presentations652–745 and saturation_ci276–382,1090–1331. Native Closing Up main.tex was unavailable and not read.",
    human_credit="Coquand and C. Tête (2018), Theorem11, determinant annihilator identity; Stacks00SB,0BUS,09I7 for complete intersections, associated primes and Artin–Schreier theory; human inputs of the separately printed established engines retained."
))
processed = []
for item in mapping:
    n = int(item["original_line"])
    src = json.loads(originals[n-1])
    assert src["id"] == item["original_id"]
    label = item["canonical_label"]
    rows = [r for r in data["INVENTORY"] if r["source_id"] == src["id"] or r["row_id"] in [src["id"], "AG:" + src["id"]]]
    assert len(rows) == 1
    row = rows[0]
    assert not row["status"] or row["printed_label"] == label
    place, kind, body = statement(label)
    sat = n == 952
    prefix = "C7_saturation_952" if sat else "C7_split_zero_1003_1022"
    initial = "records/" + prefix + ("_independent.md" if sat else "_initial.md")
    root = "records/" + prefix + "_root_derivation.md"
    comparison = "records/" + prefix + ("_source_comparison.md" if sat else "_comparison.md")
    duplicate = item["disposition"] == "consequence"
    checks = [
        event(n, label, "ROOT", "targeted proof check", "COMPLETE_ROOT_DERIVATION",
              item["exact_link"], root + ";" + comparison,
              "Substantive source-aware second reconstruction; no unexposed or external verification claim."),
        event(n, label, "INITIAL", "used and rechecked in this run" if duplicate else "independent re-proof",
              "ESTABLISHED_CONSEQUENCE" if duplicate else "COMPLETE_DECLARED_DEPENDENCY_DERIVATION",
              "Exact earlier exposure and statement dependencies retained. 1013 and1022 are previously exposed consequences, not fresh blind proofs. 952 does not newly reconstruct the entire projection/prefix/certification engines.",
              initial, "Separate same-model worker. Frozen before new target proof reads; exposure boundaries remain those of the initial.",
              when="2026-12-14T16:44:00+00:00" if sat else ""),
        event(n, label, "SOURCE", "targeted proof check", "EXACT_SOURCE_COMPARISON",
              item["native_sources"], comparison,
              "Source-aware comparison after freeze; inaccessible Closing Up native ranges are not claimed as read.")
    ]
    tier = ("Whole-entry tier(a), standard human analytic/local-ring or low-rank Lie result, with the supplied/current explicit proof separately AI credited."
            if n in [1005, 1006, 1009, 1010, 1012] else
            "Whole-entry tier(d), an explicit assembly or consequence with exact human prerequisites retained; no novelty claim.")
    old = row["checks"]
    row.update(kind=kind, statement=body, place=place, printed_label=label, status="proved",
               checks=(old + "; " if old else "") + "; ".join(checks),
               credited_to=CREDIT + "; " + item["human_credit"],
               reason=item["exact_link"] + " " + tier)
    for role, names, source_keys, locators, scope in [
        ("source", CREDIT, "C6ClosingUpHeightRecovery2026;C6CountingVarieties2026" if sat else "SPLIT_ZERO_CORPUS; exact native keys in the printed credit",
         item["native_sources"], item["exact_link"] + " " + tier),
        ("human inputs and retained comparison", item["human_credit"], "Exact primary keys in the printed source credit",
         item["human_credit"], "Human results retain human credit; Hua2026, where inherited, remains an AI comparison source.")
    ]:
        append("PROVENANCE", ["statement", "role", "sources"], dict(
            statement=row["row_id"], role=role, names=names, sources=source_keys,
            locators=locators, new_and_whose=scope,
            read="Exact actual readings and limits are in " + comparison,
            checked_by=CREDIT + "; root and same-model comparator", checked_at=NOW))
    entry = library.get(src["id"])
    if entry or sat:
        append("LIBRARY_LINKS", ["eid", "library_number"], dict(
            eid=src["id"], library_number=entry["library_number"] if entry else "654.6",
            tome="A", label=label, theorem_number="", page=""))
    processed.append(dict(original_line=n, source_id=src["id"], label=label))

for rid, label, evidence, scope in [
    ("C7:AUX:all-split-zero-semiring-primes", "thm:split-zero-all-semiring-primes",
     "records/C7_split_zero_1003_1022_initial.md;records/C7_split_zero_1003_1022_root_derivation.md",
     "Full ideal and prime classification, needed for the dimension upper bound; not an extra original occurrence."),
    ("C7:AUX:equal-degree-regular-tuple", "lem:equal-degree-regular-tuple",
     "records/C7_saturation_952_independent.md;records/C7_saturation_952_root_derivation.md",
     "Explicit Frobenius-stable exceptional-set and Artin–Schreier tower construction; polynomial numerical-degree algorithm, c>=1. No extra original coverage.")
]:
    place, kind, body = statement(label)
    eid = event(rid, label, "ROOT", "targeted proof check", "COMPLETE_SUPPORTING_PROOF_REDERIVED",
                scope, evidence, "Separate initial/helper derivations and source-aware root derivation, all by the stated same model.")
    append("INVENTORY", ["row_id"], dict(
        row_id=rid, source="C7 supporting mathematical result", source_id=rid, kind=kind,
        statement=body, place=place, printed_label=label, status="proved", checks=eid,
        credited_to=CREDIT + "; exact human prerequisites in the immediate printed credit",
        reason=scope + " Whole-entry tier(d); no priority claim."))
    append("PROVENANCE", ["statement", "role", "sources"], dict(
        statement=rid, role="proof", names=CREDIT,
        sources="Native split-zero classification or counting saturation method, with exact human primary inputs",
        locators=evidence, new_and_whose=scope,
        read="Complete initial and current proof rederived; source comparison retained separately.",
        checked_by=CREDIT + "; root and separate same-model workers", checked_at=NOW))

event(952, "thm:bounded-excess-saturation-recovery", "COMPUTATION",
      "computation or formal certificate", "PASS_FINITE_EXACT_CONTROLS",
      "196 line-gcd queries including degree1073741831; four scalar identities; explicit excess-two colon/Cartier calculation and projective count;620 norm-rescaling cases. Finite controls, not universal formal verification.",
      "records/C7_saturation_952_independent_checks.py;records/C7_saturation_952_independent_checks.json",
      "Executed before target proof comparison by the separate worker.",
      when="2026-12-14T16:30:08.449074+00:00")
for n, label, scope in [
    (1017, "thm:terminal-segment-adjunction", "769 subset-tail cases at ranks0 through6, both adjunction equivalences and endpoints."),
    (1009, "thm:a3-d3-compact-cover", "231 sum-zero and365 even-sum lattice vectors; both explicit inverse formulas and norms. Does not certify the Lie-group cover.")
]:
    event(n, label, "COMPUTATION", "computation or formal certificate", "PASS_FINITE_CONTROLS",
          scope, "records/C7_split_zero_1003_1022_initial.md",
          "Fresh inline finite controls recorded in the frozen initial; no universal or formal-verification claim.", when="")

for key, authors, title, year, where, how in [
    ("c7sz:Lee2024", "John M. Lee", "Introduction to Complex Manifolds", "2024",
     "prop:holomorphic-truncated-local-rings", "Author chapter excerpt: charts pp2–3, Theorem1.21 pp14–16 and Corollary1.27 p18; exact analytic input."),
    ("c7sz:StacksValuation", "The Stacks Project Authors", "Valuation rings", "2026",
     "thm:truncated-local-ideal-chain", "Definition10.50.13 and Lemmas10.50.15,17,18; direct least-order proof printed, zero ideal separated."),
    ("c7sz:EGNO2015", "Pavel Etingof;Shlomo Gelaki;Dmitri Nikshych;Viktor Ostrik", "Tensor Categories", "2015",
     "prop:primitive-dimension-characters", "Definition3.3.3, Proposition3.3.6 pp53–54 and Definition5.11.1 p108; pointed FP dimension only."),
    ("c7sz:Etingof2024Lie", "Pavel Etingof", "Lie Groups and Lie Algebras", "2024",
     "thm:a3-d3-compact-cover", "Example31.10 p168 is complex; section35.1 p187 supplies unitary sphere quotient. Compact real cover explicitly proved."),
]:
    append("LITERATURE", ["identifier"], dict(identifier=key, authors=authors, title=title,
        date=year, where_used=where, how_used=how))
append("PROVENANCE", ["statement", "role", "sources"], dict(
    statement="lem:equal-degree-regular-tuple", role="human prerequisites",
    names="The Stacks Project Authors; classical Artin–Schreier theory",
    sources="Stacks", locators="Tags00SB,0BUS,09I7",
    new_and_whose="Standard human complete-intersection and finite-field input; current explicit deterministic construction credited to the named AI workers.",
    read="Primary passages actually read after freeze by comparator; root separately inspected09I7 and rederived the required special cases.",
    checked_by=CREDIT, checked_at=NOW))

finding_event = event(1006, "thm:truncated-local-ideal-chain", "DVR-ZERO-SCOPE",
    "targeted proof check", "NONZERO_IDEAL_QUALIFICATION",
    "Native07 proof417–419 omits the zero ideal from the untruncated DVR sentence; all quotient preimages contain nonzero(t^m), so the target theorem is unaffected.",
    "records/C7_split_zero_1003_1022_comparison.md;records/C7_split_zero_1003_1022_root_derivation.md",
    "Comparator and root read the exact native sentence after the initial derivation.")
append("SOURCE_FINDINGS", ["finding_id"], dict(
    finding_id="C7-SF-DVR-ZERO-IDEAL", source="c7sz:Native07",
    version="Supplied AI working copy", locator="Proof of prop:ideal-chain-local, lines417–419",
    source_claim="Every ideal of the untruncated convergent power-series DVR is(t^k) for a finite k>=0.",
    kind="Missing nonzero-ideal qualification in an intermediate sentence",
    evidence="The zero ideal differs from(t^k) for every finite k because t^k is a nonzero germ.",
    repair="State the classification for nonzero ideals, add the zero ideal separately, then apply it to inverse images containing nonzero(t^m). Complete proof: thm:truncated-local-ideal-chain.",
    results_still_valid="All ideals of the truncated quotient are still exactly I_0,...,I_m; the chain/cube lattice identification is unchanged.",
    check_events=finding_event, verification_limit="Source-aware exact local comparison by two same-model workers; no novelty, external review, or whole-source audit claimed.",
    appendix_label="sf:nonzero-dvr-ideal-qualification"))
for english, notation, meaning, defined in [
    ("terminal-segment adjoints", "L_m and R_m", "Least tail containing a subset and greatest tail contained in it, as poset adjoints.", "thm:terminal-segment-adjunction"),
    ("holomorphic jet ideal chain", "I_k", "Intrinsic powers of the maximal ideal modulo its m-th power.", "thm:truncated-local-ideal-chain"),
    ("equal-degree regular tuple", "f_1,...,f_c", "Explicit degree-delta regular sequence constructed by extension-degree avoidance.", "lem:equal-degree-regular-tuple"),
]:
    append("GLOSSARY", ["english", "notation"], dict(english=english, notation=notation,
        meaning=meaning, defined_tome=defined, notes="Current formulation; no manuscript wording attributed to Grothendieck."))
for name in TABLES:
    with (ROOT / (name + ".tsv")).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=headers[name], delimiter="\t")
        writer.writeheader()
        writer.writerows(data[name])
inv = data["INVENTORY"]
decided = [r for r in inv if r["status"] in ["proved","known, cited","false as stated","false as stated, with the counterexample and the corrected statement"]]
summary = dict(registered_utc=NOW, originals=processed, new_original_count=21, new_auxiliary_count=2,
    inventory_rows=len(inv), blank=sum(not r["status"] for r in inv),
    proved=sum(r["status"]=="proved" for r in inv), represented=len(decided),
    canonical=len({r["printed_label"] for r in decided}),
    table_counts={n:len(data[n]) for n in TABLES})
(ROOT / "records/C7_jets_saturation_registration.json").write_text(json.dumps(summary,indent=2)+"\n")
print(json.dumps({k:v for k,v in summary.items() if k!="originals"},indent=2))
