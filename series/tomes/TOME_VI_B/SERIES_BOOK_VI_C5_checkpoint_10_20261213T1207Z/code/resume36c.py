#!/usr/bin/env python3
"""Build both editions with LuaLaTeX and record actual log diagnostics.

Usage: python code/build_editions.py --package /path/to/unpacked/TOME_VI_B
Requires a complete LuaLaTeX installation, BibTeX, and the unchanged source
package's tools/hislayer.sty and tools/archive.sty. Environment variables may
point at an additional TeX tree; no source or font package is bundled here.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def diagnostics(path):
    text = path.read_text(errors="replace") if path.exists() else ""
    over = [float(x) for x in re.findall(r"Overfull \\[hv]box \(([-.0-9]+)pt too (?:wide|high)\)", text)]
    return {
        "overfull_all": len(over),
        "overfull_gt_2pt": sum(x > 2 for x in over),
        "largest_overfull_pt": max(over, default=0),
        "missing_characters": text.count("Missing character:"),
        "undefined_references_or_citations": bool(re.search(r"There were undefined (references|citations)", text)),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--package", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    package = args.package.resolve()
    env = os.environ.copy()
    env.update(MALLOC_ARENA_MAX="1", MALLOC_TRIM_THRESHOLD_="65536")
    env["TEXINPUTS"] = str(package / "tools") + os.pathsep + env.get("TEXINPUTS", "")
    build = root / "build"
    build.mkdir(exist_ok=True)
    records = []

    def run(command, name, attempt=1):
        copies={}
        if command[0]=="lualatex":
            for ext in [".toc",".aux",".out",".bbl"]:
                f=root/(Path(command[-1]).stem+ext)
                if f.exists():copies[f]=f.read_bytes()
        subenv=env.copy()
        if command[0]=='lualatex' and Path('/lib/x86_64-linux-gnu/libjemalloc.so.2').is_file():
            subenv.update(LD_PRELOAD='/lib/x86_64-linux-gnu/libjemalloc.so.2', MALLOC_CONF='narenas:1,dirty_decay_ms:50,muzzy_decay_ms:50,background_thread:true,metadata_thp:disabled,thp:never')
        result = subprocess.run(command, cwd=root, env=subenv, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True, errors="replace")
        (build / (name + ".stdout")).write_text(result.stdout)
        records.append({"command": command, "exit_code": result.returncode, "transcript": "build/" + name + ".stdout"})
        if result.returncode==-9 and copies:
            for f,t in copies.items():f.write_bytes(t)
            path=build/("interrupted_"+report["started_at_utc"].replace(":","-")+"_"+name+"_"+str(attempt)+".stdout")
            path.write_text(result.stdout)
            records[-1]['transcript']='build/'+path.name
            if attempt<5:return run(command,name,attempt+1)
        if result.returncode:
            print(result.stdout[-3500:])
            raise RuntimeError("Build failed: " + " ".join(command))

    report = {"started_at_utc": datetime.now(timezone.utc).isoformat(), "engine": "LuaLaTeX", "commands": records}
    try:
        run([sys.executable, str(package / "tools/fill_his.py"), "HIS_PASSAGES.tsv", str(package)], "fill_his")
        if (root / "HIS_ALIGNMENTS.tsv").exists():
            run([sys.executable, str(root / "code/align_his.py"), "--package", str(package)], "align_his")
        old=json.loads((root/'records/constant36/FIRST_AUDIT.json').read_text())
        assert old['final']['TOME']['pdf_sha256']==hashlib.sha256((root/'TOME.pdf').read_bytes()).hexdigest()
        report['before_final_passes']=old['before_final_passes']
        report['final']=old['final']
        report['previous_run']='records/constant36/FIRST_AUDIT.json'
        for stem in ("TOME_WITH_HIS_TEXT",):
            run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", stem + ".tex"], stem + "_pass1")
            report.setdefault("before_final_passes", {})[stem] = diagnostics(root / (stem + ".log"))
            run(["bibtex", stem], stem + "_bibtex")
            for number in (2, 3):
                run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", stem + ".tex"], stem + "_pass" + str(number))
            pdf = root / (stem + ".pdf")
            report.setdefault("final", {})[stem] = dict(diagnostics(root / (stem + ".log")),
                pdf_bytes=pdf.stat().st_size, pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest())
        report["build_success"] = True
        report["typesetting_log_gate"] = all(
            d["overfull_gt_2pt"] == d["missing_characters"] == 0
            and not d["undefined_references_or_citations"] for d in report["final"].values())
        report["visual_review"] = "Required separately; a successful build is not visual review."
    except Exception as error:
        report["build_success"] = False
        report["error"] = str(error)
        raise
    finally:
        report["finished_at_utc"] = datetime.now(timezone.utc).isoformat()
        (build / "BUILD_AUDIT.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({"build_success": report["build_success"], "typesetting_log_gate": report["typesetting_log_gate"], "final": report["final"]}, indent=2))


if __name__ == "__main__":
    main()


