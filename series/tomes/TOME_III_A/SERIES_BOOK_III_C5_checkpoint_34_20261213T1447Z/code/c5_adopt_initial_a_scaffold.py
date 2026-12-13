"""Install the fully read shared-source scaffold; no mathematics is admitted."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

A=Path(__file__).resolve().parents[1]
R=A/"records/C5_workers/a_inventory_ops/his_interface_proposal"
P=A/"code/proposals/tome_a_minimal_v3"
def sha(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
manifest=R/"PROPOSAL_MANIFEST.json"
assert sha(manifest)=="54f7e41ba628aab15cb92fff9e6e0895133705da0156cef4c5381bb393d1f236"
m=json.loads(manifest.read_text())
names=["TOME.tex","TOME_WITH_HIS_TEXT.tex","TOME_SHARED.tex","TOME_BODY.tex",
       "preamble.tex","frontmatter.tex","public_front_notice.tex","HIS_FRONT.tex"]
for name in names:
    q=P/"source_proposals"/name
    assert sha(q)==m["files"][str(q)]["sha256"]
    assert not (A/name).exists()
for name in ["c5_a_build.py","c5_a_pdf_review.py","c5_a_prepare_empty_his.py"]:
    assert sha(P/name)==m["files"][str(P/name)]["sha256"]
for path,digest in m["external_tool_hashes"].items():assert sha(Path(path))==digest
for name in names:shutil.copyfile(P/"source_proposals"/name,A/name)
record={"at_utc":datetime.now(timezone.utc).isoformat(),
        "identity":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root",
        "read_scope":"Complete revision2 builder and PDF audit driver; complete revision3 diff, HIS helper, proposal manifest and all proposed TeX; complete received fill_his.py, hislayer.sty and archive.sty. No semantic manuscript-page reading is inferred.",
        "active_code_location":str(P),"code_kept_in_place_for_parent_path_resolution":True,
        "created_sources":{name:sha(A/name) for name in names},
        "source_proposal_manifest_sha256":sha(manifest),
        "mathematical_chapter_present":(A/"chapters/01_arithmetic_quotient.tex").exists(),
        "build_executed":False,"chapter_admitted":False,
        "new_mathematical_credit":0,"new_actual_pdf_views":0}
q=A/"records/C5_initialization/INITIAL_SCAFFOLD_ADOPTED.json"
with q.open("x") as f:json.dump(record,f,indent=2);f.write("\n")
print(json.dumps({"at_utc":record["at_utc"],"source_files":len(names),"receipt":str(q),"receipt_sha256":sha(q)},indent=2))
