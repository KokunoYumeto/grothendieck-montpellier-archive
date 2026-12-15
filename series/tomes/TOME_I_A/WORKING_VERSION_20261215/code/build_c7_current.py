"""Build both current editions through a supplied TeX runtime wrapper.

Usage: python code/build_c7_current.py /path/to/tex_runtime/run_tex.py
Successful PDFs are installed only after final diagnostics are inspected.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os
import re
import subprocess
import sys

SOURCE = Path(__file__).resolve().parents[1]
RUNTIME = Path(sys.argv[1]).resolve()
BASE = RUNTIME.parent.parent
environment = os.environ.copy()
environment["TOME_SOURCE_DIR"] = str(SOURCE)
started = datetime.now(timezone.utc).isoformat()
source_hashes = {
    str(p.relative_to(SOURCE)): hashlib.sha256(p.read_bytes()).hexdigest()
    for p in SOURCE.rglob("*")
    if p.is_file() and p.suffix in {".tex", ".sty", ".bib"}
    and "records" not in p.parts
}

def build(name, directory):
    output = BASE / directory
    output.mkdir(exist_ok=True)
    stages = [
        ("lua1", "lualatex", SOURCE),
        ("bib", "bibtex", output),
        ("lua2", "lualatex", SOURCE),
        ("lua3", "lualatex", SOURCE),
    ]
    if "--settle-only" in sys.argv[2:]:
        stages = [("lua4", "lualatex", SOURCE)]
    for stage, binary, cwd in stages:
        command = [sys.executable, str(RUNTIME), binary]
        if binary == "lualatex":
            command += ["-interaction=nonstopmode", "-halt-on-error",
                        "-output-directory=" + str(output), name + ".tex"]
        else:
            command += [name]
        transcript = output / (name + "_C7_" + stage + ".console")
        with transcript.open("w") as stream:
            process = subprocess.run(command, cwd=cwd, env=environment,
                                     stdout=stream, stderr=subprocess.STDOUT)
        print(json.dumps({"edition": name, "stage": stage,
                          "returncode": process.returncode}, ensure_ascii=False), flush=True)
        if process.returncode:
            return {"edition": name, "status": "FAILED", "stage": stage,
                    "transcript": str(transcript),
                    "tail": transcript.read_text(errors="replace")[-5000:]}
    log = (output / (name + ".log")).read_text(errors="replace")
    pdf = output / (name + ".pdf")
    diagnostics = {
        "tex_errors": re.findall(r"^!.*", log, re.M),
        "overfull": re.findall(r"Overfull.*", log),
        "missing_characters": re.findall(r"Missing character:.*", log),
        "undefined": re.findall(r".*(?:undefined references|undefined citations|Citation .* undefined|Reference .* undefined).*", log),
        "duplicate_labels": re.findall(r".*(?:multiply defined|destination with the same identifier).*", log),
        "rerun": re.findall(r".*(?:Rerun to get|Label\(s\) may have changed).*", log),
    }
    return {"edition": name, "status": "COMPILED", "output": str(output),
            "bytes": pdf.stat().st_size,
            "sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
            "diagnostics": diagnostics}

results = []
with ThreadPoolExecutor(max_workers=2) as pool:
    pending = [pool.submit(build, "TOME", "build_C7_A"),
               pool.submit(build, "TOME_WITH_HIS_TEXT", "build_C7_A_his")]
    for future in as_completed(pending):
        result = future.result()
        results.append(result)
        print(json.dumps(result, ensure_ascii=False), flush=True)
after_hashes = {name: hashlib.sha256((SOURCE / name).read_bytes()).hexdigest()
                for name in source_hashes}
report = {
    "started_utc": started,
    "completed_utc": datetime.now(timezone.utc).isoformat(),
    "source_files": source_hashes,
    "source_stable": after_hashes == source_hashes,
    "results": results,
    "scope": "Compilation diagnostics only; PDFs are not automatically installed or mathematically certified.",
}
(SOURCE / "records/C7_incremental_build_report.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False) + "\n")
