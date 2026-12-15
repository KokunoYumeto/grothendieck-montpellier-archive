#!/usr/bin/env python3
"""Compile the new Witt section, with and without its two source passages.

Everything generated for this smoke check stays in a separate scratch
directory.  Common bibliography and passage registries are not edited.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parents[1]
SOURCE = WORKSPACE / "sources/TOME_II_A"
SMOKE = WORKSPACE / "witt_covectors_smoke"


def run(command, cwd, env, log):
    result = subprocess.run(command, cwd=cwd, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log.write_text(result.stdout)
    if result.returncode:
        raise RuntimeError(f"{command[0]} returned {result.returncode}: {result.stdout[-5000:]}")
    return result


def main():
    SMOKE.mkdir(exist_ok=True)
    runtime = SMOKE / "runtime"
    runtime.mkdir(exist_ok=True)
    package = ROOT.parent / "runtime/texlive-luatex_2024.20250309-1_all.deb"
    digest = hashlib.sha256(package.read_bytes()).hexdigest()
    if digest != "c6601d6856af0b9cd25c64fcdab4a219a6ce7fd7a37724f532305add28fc72ff":
        raise RuntimeError("Private LuaTeX package hash mismatch")
    lua = runtime / "luatex"
    if not (lua / "usr/share/texlive/texmf-dist/tex/luatex/luaotfload/luaotfload-main.lua").exists():
        subprocess.run(["dpkg-deb", "-x", str(package), str(lua)], check=True)
    styles = runtime / "styles"
    styles.mkdir(exist_ok=True)
    archive = (SOURCE / "tools/archive.sty").read_text()
    archive = archive.replace(
        r"\newfontfamily\ArchiveCyrillic{LibertinusSerif-Regular.otf}[Scale=MatchLowercase]",
        r"\newfontfamily\ArchiveCyrillic{DejaVuSerif.ttf}[Path=/usr/share/fonts/truetype/dejavu/,Scale=MatchLowercase]")
    (styles / "archive.sty").write_text(archive)
    shutil.copyfile(ROOT / "code/tome_archive_links.lua", styles / "archive_links.lua")
    shutil.copyfile(ROOT.parent / "runtime/tome_styles/ulem.sty", styles / "ulem.sty")
    cache = runtime / "cache"
    cache.mkdir(exist_ok=True)
    env = os.environ.copy()
    roots = [str(lua / "usr/share/texlive/texmf-dist"),
             str(Path.home() / ".texlive2025/texmf-config"),
             str(Path.home() / ".texlive2025/texmf-var"), str(Path.home() / "texmf"),
             "/etc/texmf", "/usr/share/texmf", "/usr/share/texlive/texmf-dist"]
    env.update({"TEXMF": "{" + ",".join(roots) + "}",
                "TEXFORMATS": str(runtime) + os.pathsep,
                "TEXMFCACHE": str(cache), "openout_any": "a",
                "TEXINPUTS": os.pathsep.join([str(styles), str(SOURCE / "tools"), str(ROOT), ""])})
    if not (runtime / "lualatex.fmt").exists():
        run(["luahbtex", "--ini", "--jobname=lualatex", "--progname=lualatex",
             "-interaction=nonstopmode", "lualatex.ini"], runtime, env,
            runtime / "format_build.log")
    run(["python", str(SOURCE / "tools/fill_his.py"),
         str(ROOT / "records/CONTINUATION_WITT_COVECTORS_HIS_PASSAGES_PROPOSED.tsv"),
         str(SOURCE)], SMOKE, env, SMOKE / "fill_his.log")
    references = (ROOT / "records/CONTINUATION_WITT_COVECTORS_REFERENCES.bib").read_text()
    kedlaya = re.search(r"@misc\{TomeACh02KedlayaWitt,.*?\n\}",
                        (ROOT / "TOME_references.bib").read_text(), re.S)
    if not kedlaya:
        raise RuntimeError("Expected existing Kedlaya bibliography entry absent")
    (SMOKE / "references.bib").write_text(references + "\n" + kedlaya.group(0) + "\n")
    preamble = str(ROOT / "TOME_PREAMBLE.tex")
    fragment = str(ROOT / "chapters/ch04_witt_covectors.tex")
    body = (r"\documentclass[11pt,openany]{book}" + "\n" +
            r"\input{" + preamble + "}\n" +
            r"\begin{document}" + "\n" +
            r"\setcounter{chapter}{3}" + "\n" +
            r"\chapter{Finite group schemes and Dieudonn\'e theory}" + "\n" +
            r"\input{" + fragment + "}\n" +
            r"\bibliographystyle{plainnat}" + "\n" +
            r"\bibliography{references}" + "\n" + r"\end{document}" + "\n")
    audits = []
    for stem, prefix in [("WITT", ""),
                         ("WITT_WITH_HIS", r"\PassOptionsToPackage{on}{hislayer}" + "\n")]:
        (SMOKE / (stem + ".tex")).write_text(prefix + body)
        run(["latexmk", "-gg", "-lualatex", "-interaction=nonstopmode", "-halt-on-error",
             "-file-line-error", stem + ".tex"], SMOKE, env,
            SMOKE / (stem + "_console.txt"))
        log = (SMOKE / (stem + ".log")).read_text(errors="replace")
        widths = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide", log)]
        audit = {"edition": stem, "returncode": 0,
                 "overfull_count": len(widths), "largest_overfull_pt": max(widths, default=0),
                 "overfull_over_2pt": sum(x > 2 for x in widths),
                 "missing_characters": len(re.findall("Missing character", log)),
                 "undefined_references": len(re.findall(r"Reference .* undefined", log)),
                 "undefined_citations": len(re.findall(r"Citation .* undefined", log)),
                 "missing_his_passages": len(re.findall(r"his/.* not found", log)),
                 "log_sha256": hashlib.sha256(log.encode()).hexdigest(),
                 "pdf": str(SMOKE / (stem + ".pdf"))}
        audits.append(audit)
        (ROOT / "logs").mkdir(exist_ok=True)
        (ROOT / f"logs/CONTINUATION_WITT_COVECTORS_{stem}.log").write_text(log)
        print(json.dumps(audit), flush=True)
    result = {"checked_at_utc": datetime.now(timezone.utc).isoformat(),
              "scope": "isolated fragment with proposed passages and three exact bibliography entries",
              "common_registries_modified": False, "editions": audits,
              "production_fragment_sha256": hashlib.sha256(
                  (ROOT / "chapters/ch04_witt_covectors.tex").read_bytes()).hexdigest(),
              "visual_review": "pending; this program audits compiler logs only"}
    (ROOT / "checks/CONTINUATION_WITT_COVECTORS_TYPESETTING.json").write_text(
        json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
