"""Guarded four-target citation amendment. Preparation never changes canon."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, csv, io, json, hashlib, difflib, os, tempfile
A = Path(__file__).resolve().parents[1]
P = A / "records/C5_workers/relative_abelianization_human_method_addition_01"
D = A / "records/C5_root/abelianization_human_method_integration_20261213"
FIXED = {
    P / "FRAGMENT_MANIFEST.json": "d3bae7ebe89e1c7409ff5df76ba62b805939365f20e1aa7777a428ca5899932f",
    P / "INSERTION_PLAN.json": "0c4c0526f48a03a0a416cd8477b381d1afcbd8e9e391a418a9b485b74a1cbe20",
    P / "RELATIVE_ABELIANIZATION_SPLITTING_PROPOSED_v3.tex": "c31eca9ce21201017ad4a2245f9f897fbada0b7f7c4b7897ceef3412b08ac2ac",
}
TARGETS = {"chapters/01v_relative_abelianization_splitting.tex", "PROVENANCE.tsv", "LITERATURE.tsv", "TOME_references.bib"}
csv.field_size_limit(10**9)
sha = lambda data: hashlib.sha256(data).hexdigest()
now = lambda: datetime.now(timezone.utc).isoformat()
def require(ok, why):
    if not ok: raise RuntimeError(why)
def table(raw):
    r = csv.DictReader(io.StringIO(raw.decode(), newline=""), delimiter="\t")
    rows = list(r)
    require(all(None not in x and all(v is not None for v in x.values()) for x in rows), "Malformed TSV")
    return r.fieldnames, rows
def verified_payloads():
    fm = json.loads((P / "FRAGMENT_MANIFEST.json").read_text())
    pins = {str(p): h for p, h in FIXED.items()}
    for item in list(fm["active_files"].values()) + fm["external_pins"]:
        pins[item["path"]] = item["sha256"]
    pins[str(Path(__file__).resolve())] = sha(Path(__file__).read_bytes())
    for path, h in pins.items(): require(sha(Path(path).read_bytes()) == h, "Changed input: " + path)
    plan = json.loads((P / "INSERTION_PLAN.json").read_text())
    require({x["path"] for x in plan["targets"]} == TARGETS and len(plan["targets"]) == 4, "Target set")
    for path, h in plan["protected_canonical_files"].items():
        require(sha((A / path).read_bytes()) == h, "Protected registry changed: " + path)
    before, after, append_evidence = {}, {}, {}
    for item in plan["targets"]:
        name = item["path"]; old = (A / name).read_bytes(); part = Path(item["source"]).read_bytes()
        require(sha(old) == item["before_sha256"], "CAS failed: " + name)
        if name.endswith(".tsv"):
            f, rows = table(old); ff, extra = table(part)
            require(f == ff and len(f) == 9 and len(extra) == 1, "Fragment schema/count")
            if name == "LITERATURE.tsv":
                require(extra[0]["identifier"] not in {r["identifier"] for r in rows}, "Duplicate source")
            else:
                require(extra[0] not in rows and extra[0]["checked_by"] and extra[0]["checked_at"], "Duplicate/unchecked credit")
            out = io.StringIO(newline=""); w = csv.DictWriter(out, f, delimiter="\t", lineterminator="\n")
            w.writerows(extra); suffix = out.getvalue().encode()
            require(old.endswith(b"\n"), "Unterminated registry")
            data = old + suffix; append_evidence[name] = suffix
            require(data.startswith(old) and len(rows) + 1 == item["new_row_count"], "Raw prefix/count")
        elif name.endswith(".bib"):
            require(b"{C5ADarnePalmerSoulie2022," not in old, "Duplicate bibliography key")
            suffix = b"\n\n" + part; data = old + suffix; append_evidence[name] = suffix
        else:
            data = part
        require(sha(data) == item["after_sha256"], "After-hash mismatch: " + name)
        before[name], after[name] = old, data
    return plan, pins, before, after, append_evidence
def prepare():
    require(not D.exists(), "Existing integration directory")
    plan, pins, before, after, evidence = verified_payloads()
    out = dict(prepared_at_utc=now(), prepared_by="/root/native_c_finalize", canonical_writer="/root",
               sealed_proposal_plan_sha256=sha((P / "INSERTION_PLAN.json").read_bytes()),
               files=plan["targets"], inputs=pins, protected=plan["protected_canonical_files"],
               counts_after=plan["counts_after"], no_full_register_snapshots=True,
               new_mathematical_CHECK_events=0, new_statuses=0, new_tiers=0, new_independence=0)
    D.mkdir(parents=True)
    for name, suffix in evidence.items(): (D / (name + ".append")).write_bytes(suffix)
    name = "chapters/01v_relative_abelianization_splitting.tex"
    (D / "BODY_COMPLETE.diff").write_text("".join(difflib.unified_diff(
        before[name].decode().splitlines(True), after[name].decode().splitlines(True),
        fromfile="canonical/" + name, tofile="citation-successor/" + name)))
    (D / "PLAN.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(dict(plan=str(D / "PLAN.json"), sha256=sha((D / "PLAN.json").read_bytes()),
                          targets=4, canonical_mutations=0), indent=2))
def load_plan(expected):
    require(sha((D / "PLAN.json").read_bytes()) == expected, "Plan digest")
    saved = json.loads((D / "PLAN.json").read_text())
    require(not (D / "INTEGRATION.json").exists(), "Already applied")
    for path, h in saved["inputs"].items(): require(sha(Path(path).read_bytes()) == h, "Plan input changed")
    plan, pins, before, after, evidence = verified_payloads()
    require(plan["targets"] == saved["files"] and pins == saved["inputs"], "Reconstruction mismatch")
    return saved, before, after
def atomic_write(path, data):
    fd, tmp = tempfile.mkstemp(prefix=".dps-amendment-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as f: f.write(data); f.flush(); os.fsync(f.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)
def apply(expected):
    plan, before, after = load_plan(expected); actual = now(); changed = []
    try:
        for item in plan["files"]:
            name = item["path"]; require(sha((A / name).read_bytes()) == item["before_sha256"], "Late CAS")
            atomic_write(A / name, after[name]); changed.append(name)
        for item in plan["files"]: require(sha((A / item["path"]).read_bytes()) == item["after_sha256"], "After hash")
        for name, h in plan["protected"].items(): require(sha((A / name).read_bytes()) == h, "Protected change")
    except BaseException:
        for name in reversed(changed): atomic_write(A / name, before[name])
        raise
    receipt = dict(plan, actual_integrated_at_utc=actual, completed_at_utc=now(),
                   plan_sha256=expected, status="APPLIED, citation and provenance only",
                   mathematical_statement_and_two_proofs_unchanged=True, old_registry_prefixes_preserved=True,
                   chapter_admission=False, pdf_promotion=False)
    (D / "INTEGRATION.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(dict(receipt=str(D / "INTEGRATION.json"),
                          sha256=sha((D / "INTEGRATION.json").read_bytes()), actual=actual), indent=2))
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("action", choices=["prepare", "verify", "apply"])
    p.add_argument("--plan-sha256"); args = p.parse_args()
    if args.action == "prepare": prepare()
    else:
        require(bool(args.plan_sha256), "Exact plan digest required")
        if args.action == "verify":
            load_plan(args.plan_sha256); print(json.dumps(dict(verified_at_utc=now(), targets=4, canonical_mutations=0)))
        else: apply(args.plan_sha256)
