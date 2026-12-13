#!/usr/bin/env python3
"""Apply individually reviewed verdicts; this is not an automatic proof checker.

Run only after reading the named statements and reviews. Printed-text fields stay
empty until actual tome admission. Input checks are never removed or relabelled.
"""
from pathlib import Path
import csv
import datetime
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
REC = ROOT / "records"
if (REC / "ADJUDICATIONS.tsv").exists():
    raise SystemExit("Initial verdict registration already exists; use a separately reviewed append batch. No file changed.")
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I / TOME_I_A; root"

def read_tsv(path):
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return reader.fieldnames, list(reader)

def write_tsv(path, fields, rows):
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

frozen = {
    "MEROMORPHIC_ROOT_REPROOF.md": "e30a15c0a99ebd07ac4789bb9e0d82c1e12637fab779753de0e2e03b26634fdf",
    "COHEN_ROOT_REPROOF.md": "37e983f9587da9ec6c56105830d840f3b3e3124de06cb319c1b56f9f3e6d4096",
    "MORPHISMS_REPROOF.md": "cbf3c3a17486ad75a4f37f107486875baf56044b9bcfc369e9709e4d6441c173",
    "POWER_SERIES_ROOT_REPROOF.md": "0ac3b803aa7829536a1e8c70c1b0b34db9f81a2c56d37dd0dacbf3d3e0a83821",
}
for name, expected in frozen.items():
    actual = hashlib.sha256((REC / "independent" / name).read_bytes()).hexdigest()
    if actual != expected:
        raise SystemExit(f"Frozen proof changed: {name}")

rows = []
def add(row_id, cluster, status, statement, source_relation, proof, review,
        credit, human_placement, pending):
    rows.append(dict(row_id=row_id, cluster=cluster, mathematical_status=status,
        checked_scope=statement, relation_to_input=source_relation,
        proof_record="records/independent/" + proof,
        comparison_record="records/independent/" + review,
        credited_to=credit, human_source_placement=human_placement,
        remaining_admission_work=pending, who=WHO,
        human_expert_review="none recorded", formal_certificate="none",
        printed_label="not printed"))

add("E:VOL_III_D_SCHEMES_papers:thm-meromorphic-realization", "meromorphic realization", "proved",
    r"For every nonzero local ring \((A,\mathfrak m)\), the realizable meromorphic stalks inside \(Q(A)\) are exactly \(S^{-1}A\) for multiplicative sets of nonzerodivisors. Each is realized on an affine scheme at a closed point, with a closed copy of \(\operatorname{Spec}A\) preserving its local rings and only clopen field points outside. The realization is reduced when \(A\) is reduced.",
    "Index/library statement and integration variant read; all-primes construction in the library is covered by the frozen proof.",
    "MEROMORPHIC_ROOT_REPROOF.md", "MEROMORPHIC_REVIEW_BY_SOURCES.md",
    "ours: preceding VOL_III_D_SCHEMES_papers manuscript, GPT-6 Astra (OpenAI), ChatGPT Pro mode; independent verification in this run",
    "Refines Kleiman p. 204; denominator definitions in Lê, cote 23 scans 045–047, and Stacks 01WZ, 01X2. These human places do not state the full realization theorem.",
    "The affine realization has a checked working proof; final wording, complete prior-source search and whole-volume provenance admission remain pending. The frozen control's finite-witness sentence has a separately recorded correction.")
add("E:VOL_III_D_SCHEMES_papers:thm-meromorphic-support", "closed support criterion", "proved",
    r"For \(X=\operatorname{Spec}R\), all meromorphic stalks equal their local total quotient rings if and only if \(\operatorname{Supp}_R(0:_R a)\) is closed for every \(a\in R\). This holds in particular when every principal annihilator is finitely generated.",
    "Index/library and integration statements compared at identical scope; the coherent-ring consequence follows from finite generation of principal annihilators.",
    "MEROMORPHIC_ROOT_REPROOF.md", "MEROMORPHIC_REVIEW_BY_SOURCES.md",
    "ours: preceding VOL_III_D_SCHEMES_papers manuscript, GPT-6 Astra (OpenAI), ChatGPT Pro mode; independent verification in this run",
    "Refinement of the annihilator-localization argument in Stacks 02OV(1), with the standard denominator sheaf in Stacks 01WZ and 01X2.",
    "The closed-support equivalence is proved in the working reconstruction; it awaits the chapter's final statement and the volume-wide source-placement gate.")
add("E:VOL_III_D_SCHEMES_papers:cor-meromorphic-cartier", "Cartier germs", "proved",
    r"At a realization with local ring \(A\) and meromorphic ring \(S^{-1}A\), the Cartier group is \((S^{-1}A)^\times/A^\times\) and the effective Cartier monoid is \(\{a\in A:a/1\in(S^{-1}A)^\times\}/A^\times\). A regular principal ideal \((a)\) extends near the point precisely when \(a/1\) is a unit in the localized ring.",
    "Index/library and integration statements agree after the notation is expanded; quotient-of-sheaves and regular-generator invariance are checked.",
    "MEROMORPHIC_ROOT_REPROOF.md", "MEROMORPHIC_REVIEW_BY_SOURCES.md",
    "ours: preceding VOL_III_D_SCHEMES_papers manuscript, GPT-6 Astra (OpenAI), ChatGPT Pro mode; deduction from the realization and standard Cartier definitions",
    "Stacks 01WR and 01WS give the precise effective-Cartier definitions; the inherited 01WQ citation named only a section. Lê cote 23 scan 046 supplies the historical correction.",
    "The Cartier quotient and effective-equation criterion are checked; they will be placed with the realization theorem after the complete source census.")

uniform = r"For a countable surjective ring tower \(A=\varprojlim A_n\) and a specified ordinary base-change-compatible module system \(M_n\), finite presentation sizes \((p,q)\) bounded independently of \(n\) are equivalent to an ordinary finitely presented realization over \(A\). The bounds are \(2q\) generators and \(2(p+q)\) relations in general, \(q\) and \(2(p+q)\) in the adic case, and \(q\) and \(p\) in the semilocal adic case. The inverse limit itself need not be finitely presented, even for a complete local principal-adic system with \(p=q=1\)."
add("E:VOL_III_D_SCHEMES_papers:theorem-uniform-adic-presentations", "uniform presentations", "proved", uniform,
    r"The indexed earlier version has the weaker general relation bound \(2(p+2q)\). The current stage-2 statement and both reconstructions prove \(2(p+q)\), which implies that indexed assertion. No falsehood is attributed to the weaker version.",
    "COHEN_ROOT_REPROOF.md", "COHEN_REVIEW_BY_SOURCES.md",
    "ours: preceding Cohen manuscript, GPT-6 Astra (OpenAI), ChatGPT Pro mode; two same-model statement-only reconstructions in this run",
    "Stacks 00O3, 00DV, 00DT, 0AME and 0315 were read for the elementary ingredients. Bhatt Lemma 4.2 is related derived effectivity, not this arbitrary-tower statement.",
    "The complete module criterion, three presentation bounds and local counterexample are checked. The chapter's other lifting statements and provenance review remain pending.")
add("E:VOL_III_D_SCHEMES:thm:24-local-effectivity", "semilocal presentations", "proved",
    r"For a nonzero semilocal ring \(A\), a proper ideal \(I\), and \(A\cong\varprojlim_n A/I^{n+1}\), a compatible system with presentations using \(q\) generators and \(p\) relations at every level has an ordinary finitely presented realization with \(q\) generators and at most \(p\) relations.",
    "The original indexed semilocal theorem is exactly the semilocal branch of the stronger stage-2 criterion; input crosswalk and both formulations were read.",
    "COHEN_ROOT_REPROOF.md", "COHEN_REVIEW_BY_SOURCES.md",
    "ours: preceding VOL_III_D_SCHEMES semilocal theorem, GPT-6 Astra (OpenAI), ChatGPT Pro mode; independent verification in this run",
    "Schanuel, CRT and unit lifting at Stacks 00O3, 00DT and 0AME supply the inspected human ingredients; cote 37 scans 093, 097 and 098 give the historical effectivity context.",
    "The semilocal assertion will be absorbed into the full presentation theorem, retaining this identifier and its historical checks. No printed replacement label yet exists.")
add("AG:morphisms-additions-lemma-a-localiso-qc", "local isomorphisms", "proved",
    r"A separated local isomorphism \(f:P\to T\) with locally Noetherian underlying target space is quasi-compact if and only if its fibers over the generic points of all irreducible target components are finite; equivalently, all fibers are finite.",
    "Exact integration statement and proof compared with the frozen reconstruction; topological Noetherianity suffices and separatedness is retained.",
    "MORPHISMS_REPROOF.md", "MORPHISMS_COMPARISON.md",
    "ours: preceding integration's criterion; same-model independent proof in this run; full novelty search still pending",
    "Stacks 04ZA, 04ZB and 01K4 were read for the topology and affine-local quasi-compactness ingredients. The complete criterion has not been attributed to a human author without a matching source.",
    "The generic-fiber criterion and both boundary controls are checked; source search for the full formulation and chapter placement are not complete.")
add("E:OBJ_H0A2-1:statement-47", "fiber component dimensions", "known, cited",
    r"Let \(f:X\to Y\) be finite type, with \(Y\) integral and locally Noetherian. If every irreducible component of \(X\) dominates \(Y\) and every generic-fiber component has dimension at least \(d\), then every component of every nonempty fiber has dimension at least \(d\). Properness and unibranchness are unnecessary.",
    "The proper indexed statement and the integration's version without properness were both checked. The stronger locally finite-type semicontinuity formulation is in the proof record but is not silently substituted into the indexed wording.",
    "MORPHISMS_REPROOF.md", "MORPHISMS_COMPARISON.md",
    "Grothendieck–Dieudonné, EGA IV, Lemma 13.1.1 and Theorem 13.1.3; direct componentwise consequence",
    "EGA IV 13.1.1, pp. 188–189, and Stacks 02FZ/02FX; complete numerical argument inspected. Relation to cote 58 scan 023 still needs the archive reading.",
    "The numerical dimension assertion is settled as known mathematics. The archive comparison and the final locus of its citation remain pending.")

power = r"For every extension \(k\subseteq K\) of characteristic-zero fields and every \(n\ge1\), the ordinary differential module \(\Omega_{K[[t_1,\ldots,t_n]]/k}\) is not projective. Thus the power-series algebra is not formally smooth over \(k\) for the discrete topology, with no finiteness hypothesis on \(\Omega_{K/k}\)."
for rid, relation, pending in [
    ("E:VOL_III_D_SCHEMES:theorem-characteristic-zero-power-series-obstruction",
     "Original indexed theorem and exact current Cohen statement were compared; the same full coefficient-field scope is proved.",
     "The ordinary-differential obstruction is checked at its full stated scope; the positive-characteristic branches and complete chapter census remain pending."),
    ("E:VOL_III_D_SCHEMES_papers:theorem-characteristic-zero-power-series-obstruction",
     "The papers index carries the same characteristic-zero theorem; its source variant is identified separately from the volume index.",
     "This papers-index occurrence will share the final power-series theorem, preserving its own historical events; no printed label has yet been admitted.")]:
    add(rid, "power-series differentials", "proved", power, relation,
        "POWER_SERIES_ROOT_REPROOF.md", "POWER_SERIES_REVIEW_BY_SOURCES.md",
        "ours: preceding characteristic-zero proof, GPT-6 Astra (OpenAI), ChatGPT Pro mode; broader scope than the same-coefficient-field Tanimoto consequence",
        "Tanimoto Theorem 3.2, pp. 170–171, covers the same-coefficient-field nonsmoothness. Stacks 031J, 031K, 0320–0321 supply inspected formal-smoothness and derivation ingredients. The arbitrary coefficient-extension proof is retained.", pending)

stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
for row in rows:
    row["recorded_at"] = stamp
    row["event_id"] = "CURRENT:" + hashlib.sha256(row["row_id"].encode()).hexdigest()[:16]
    row["proof_sha256"] = hashlib.sha256((ROOT / row["proof_record"]).read_bytes()).hexdigest()
    row["comparison_sha256"] = hashlib.sha256((ROOT / row["comparison_record"]).read_bytes()).hexdigest()

fields, inventory = read_tsv(ROOT / "INVENTORY.tsv")
by_id = {row["row_id"]: row for row in inventory}
for row in rows:
    target = by_id[row["row_id"]]
    if target["printed_label"] != "not printed" or target["statement"]:
        raise SystemExit("Refusing to overwrite an admitted statement")
    target["status"] = row["mathematical_status"]
    target["credited_to"] = row["credited_to"]
    target["reason"] = row["remaining_admission_work"]
    note = row["event_id"] + " in records/ADJUDICATIONS.tsv; exact checked scope and frozen proof/review hashes recorded there."
    if note not in target["checks"]:
        target["checks"] += " Current run: " + note
write_tsv(ROOT / "INVENTORY.tsv", fields, inventory)

fields, states = read_tsv(REC / "WORK_STATE.tsv")
decisions = {row["row_id"]: row for row in rows}
for state in states:
    if state["row_id"] in decisions:
        row = decisions[state["row_id"]]
        state["workflow_state"] = "mathematical verdict recorded; chapter admission pending"
        state["mathematical_status"] = row["mathematical_status"]
        state["current_run_mathematical_check"] = row["event_id"]
write_tsv(REC / "WORK_STATE.tsv", fields, states)
write_tsv(REC / "ADJUDICATIONS.tsv", list(rows[0]), rows)

summary = {"recorded_at": stamp, "inventory_rows_with_verdict": len(rows),
    "proved": sum(r["mathematical_status"] == "proved" for r in rows),
    "known_cited": sum(r["mathematical_status"] == "known, cited" for r in rows),
    "distinct_clusters": len({r["cluster"] for r in rows}),
    "printed_rows": 0, "admitted_chapters": 0,
    "human_provenance_census": "pending", "human_expert_review": "none recorded"}
(REC / "ADJUDICATION_SUMMARY.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
