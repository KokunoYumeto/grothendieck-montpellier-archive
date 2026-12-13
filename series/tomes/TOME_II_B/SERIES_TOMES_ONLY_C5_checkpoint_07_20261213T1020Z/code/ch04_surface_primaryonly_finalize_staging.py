#!/usr/bin/env python3
"""Finalize the worker-owned staging set, then leave it stable for root copying."""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess

ROOT=Path("/tmp/tome_ch04_post_checkpoint18/surface")
REC=ROOT/"records"/"derivations"
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write_new(path, raw):
    if path.exists():
        if path.read_bytes()!=raw:
            raise FileExistsError("Refusing to overwrite: "+str(path))
    else:
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(raw)

historical=json.loads((REC/"ch04_surface_primaryonly_frozen_manifest_v1.json").read_text())
for item in historical["artifacts"]:
    path=ROOT/item["relative_path"]
    if sha(path)!=item["sha256"]:
        raise ValueError("Frozen artifact mismatch: "+str(path))
if sha(REC/"ch04_surface_primaryonly_frozen_manifest_v1.json")!="411c0a070085b96c4aa25af295a794e2c1dc9f8e279afaaf38c8a128588bd545":
    raise ValueError("Frozen manifest mismatch")

ledger=json.loads((REC/"ch04_surface_primaryonly_source_ledger_v2.json").read_text())
for entry in ledger["supplied_classical_latex"]:
    p=Path(entry["path"])
    entry["sha256"]=sha(p)
    entry["raw_bytes"]=p.stat().st_size
    entry["hash_verified_utc"]=now
    entry.pop("hash_status",None)
for entry in ledger["supplied_classical_headers_only"]:
    p=Path("/workspace/scratch/5bf771930fc0/source/latex_sources/SGA7_FR/current")/entry["filename"]
    entry["path"]=str(p)
    entry["sha256"]=sha(p)
    entry["raw_bytes"]=p.stat().st_size
    entry["hash_verified_utc"]=now
    entry["directory_status"]="Exact path verified; only its earlier input headers were read as mathematical text"

recovery=json.loads((REC/"ch04_surface_primaryonly_source_recovery_v1.json").read_text())
ledger["cache_recovery_after_executor_restart"]={
    "report":"ch04_surface_primaryonly_source_recovery_v1.json",
    "report_sha256":sha(REC/"ch04_surface_primaryonly_source_recovery_v1.json"),
    "all_seven_historical_primary_pdfs_recovered_with_identical_hashes":all(
        r["status"]=="retrieved" and r["matches_historical_sha256"]
        for r in recovery["records"] if r["name"].endswith(".pdf")),
    "all_four_previously_hashed_discovery_pages_recovered_identically":all(
        r["status"]=="retrieved" and r["matches_historical_sha256"]
        for r in recovery["records"] if r["name"].endswith(".html") and r["expected_sha256"]),
    "milne_article_index":"New dated retrieval, because no historical raw hash had been recorded",
    "historical_discovery_api_raw_responses":"Lost with /tmp; not regenerated and not claimed recovered",
    "historical_text_extractions":"Lost with /tmp; raw primary PDFs are recovered identically",
    "source_cache_outside_deliverable":"/tmp/ch04_surface_primaryonly_sources",
    "search_engine_calls":0
}
ledger["authorization_and_isolation"]["persistence"]="All frozen proof/source-ledger/program bytes are now verified in authorized external staging; TOME_II_B remains unwritten by this worker."
ledger["production_validation"]={
    "candidate_sha256":sha(ROOT/"code"/"ch04_surface_primaryonly_section_candidate.tex"),
    "compile_receipt":"ch04_surface_primaryonly_compile_receipt_v1.json",
    "result":"The restarted runtime lacks pdflatex.fmt; the attempt stopped before reading the proof. No successful compilation is claimed.",
    "further_builds":"Stopped on root instruction; root handles the common LuaLaTeX runtime and both-edition build."
}
ledger["outstanding_persistence_tasks"]=[
    "Root copies the stable owned staging set into the project before a fresh checkpoint snapshot.",
    "Root handles the common TeX runtime and production builds.",
    "No outstanding mathematical reduction or source-scope bridge is being represented as a future task."
]
ledger["version_note"]="v3 preserves all earlier immutable ledgers, adds actual supplied-LaTeX hashes, byte-identical primary recovery receipts, and current persistence/build status. Freeze-time statements in older records remain historical statements."
ledger["finalized_utc"]=now
ledger_path=REC/"ch04_surface_primaryonly_source_ledger_v3.json"
write_new(ledger_path,(json.dumps(ledger,indent=2,sort_keys=True)+"\n").encode())

manifest_path=REC/"ch04_surface_primaryonly_verified_manifest_v1.json"
receipt_path=REC/"ch04_surface_primaryonly_verified_manifest_receipt_v1.json"
excluded={str(manifest_path),str(receipt_path)}
paths=sorted(Path(s) for s in subprocess.check_output(["rg","--files",str(ROOT)],text=True).splitlines())
files=[]
for p in paths:
    if str(p) not in excluded:
        files.append({"relative_path":str(p.relative_to(ROOT)),"bytes":p.stat().st_size,"sha256":sha(p)})
manifest={
    "utc":now,
    "status":"VERIFIED ON DISK; STAGING HELD STABLE FOR ROOT COPYING",
    "root":str(ROOT),
    "file_count":len(files),
    "files":files,
    "self_reference_exclusions":[str(manifest_path.relative_to(ROOT)),str(receipt_path.relative_to(ROOT))],
    "preferred_complete_proof":"records/derivations/ch04_surface_primaryonly_complete_derivation_v2.md",
    "preferred_source_ledger":"records/derivations/ch04_surface_primaryonly_source_ledger_v3.json",
    "production_candidate":"code/ch04_surface_primaryonly_section_candidate.tex",
    "bibliography_candidate":"code/ch04_surface_primaryonly_references.bib",
    "immutable_initial_pre_source_freeze":{"path":"/workspace/scratch/5bf771930fc0/TOME_II_B/records/derivations/ch04_surface_primaryonly_initial_independent.md","sha256":"326444228a322ee4116bafd859bb272b6a51c9356c1b97e06b5905ae6a9ceb9c","utc":"2026-12-06 01:18:38 UTC"},
    "raw_primary_cache":"/tmp/ch04_surface_primaryonly_sources",
    "primary_cache_inside_staging":False,
    "project_tree_written_by_worker_after_checkpoint_freeze":False,
    "math_status":"Full equivalence proved; arbitrary characteristic, original-field tests, actual fixed classes, generic geometric connectedness, and imperfect-field descent are explicit.",
    "build_status":ledger["production_validation"]["result"],
    "historical_cache_loss":"API discovery response files and old extraction/render files were lost on restart. All seven primary PDFs and four hashed discovery pages were recovered byte-identically; no historical response is invented."
}
raw=(json.dumps(manifest,indent=2,sort_keys=True)+"\n").encode()
write_new(manifest_path,raw)
receipt={
    "utc":now,
    "manifest":str(manifest_path),
    "manifest_sha256":hashlib.sha256(raw).hexdigest(),
    "manifested_file_count":len(files),
    "manifested_bytes":sum(x["bytes"] for x in files),
    "source_ledger_v3_sha256":sha(ledger_path),
    "complete_proof_v2_sha256":sha(REC/"ch04_surface_primaryonly_complete_derivation_v2.md"),
    "production_tex_sha256":sha(ROOT/"code"/"ch04_surface_primaryonly_section_candidate.tex"),
    "state":"STAGING STABLE; no further worker writes pending"
}
receipt_raw=(json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode()
write_new(receipt_path,receipt_raw)
print(receipt_raw.decode(),end="")
