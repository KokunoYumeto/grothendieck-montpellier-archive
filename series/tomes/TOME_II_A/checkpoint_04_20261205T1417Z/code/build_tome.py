#!/usr/bin/env python3
"""Build both editions using the original attached tools, then audit logs.

Usage: python code/build_tome.py /absolute/path/to/unpacked/TOME_II_A
Original supplied files are dependencies, not copied into return packages.
"""
import argparse
import json
import os
import re
import subprocess
import hashlib
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", type=Path)
    args = ap.parse_args()
    root = Path(__file__).resolve().parents[1]
    source = args.source.resolve()
    if not (source / "tools" / "tome_done.py").is_file():
        raise SystemExit("The unpacked original source package is required.")
    env = os.environ.copy()
    # LuaTeX's restricted output policy otherwise rejects luaotfload's private
    # font-cache writes outside the build directory. This variable applies
    # only to these trusted local builds; no system configuration is changed.
    env["openout_any"] = "a"
    # This runtime ships the complete TeX tree but may lack Debian's ls-R
    # database and prebuilt formats. A private format is sufficient; no
    # system directory or package permission is changed.
    probe = subprocess.run(["kpsewhich", "lualatex.fmt"], env=env,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if probe.returncode:
        runtime = root.parent / "runtime" / "tex"
        runtime.mkdir(parents=True, exist_ok=True)
        luapackage = root.parent / "runtime" / "texlive-luatex"
        luatree = luapackage / "usr/share/texlive/texmf-dist"
        if not (luatree / "tex/luatex/luaotfload/luaotfload-main.lua").is_file():
            url = "https://deb.debian.org/debian/pool/main/t/texlive-base/texlive-luatex_2024.20250309-1_all.deb"
            package = runtime.parent / "texlive-luatex_2024.20250309-1_all.deb"
            if not package.exists():
                with urllib.request.urlopen(url, timeout=60) as response:
                    package.write_bytes(response.read())
            digest = hashlib.sha256(package.read_bytes()).hexdigest()
            if digest != "c6601d6856af0b9cd25c64fcdab4a219a6ce7fd7a37724f532305add28fc72ff":
                raise SystemExit("The pinned Debian LuaTeX package hash does not match.")
            subprocess.run(["dpkg-deb", "-x", str(package), str(luapackage)], check=True)
        roots = [str(luatree), str(Path.home() / ".texlive2025/texmf-config"),
                 str(Path.home() / ".texlive2025/texmf-var"),
                 str(Path.home() / "texmf"), "/etc/texmf", "/usr/share/texmf",
                 "/usr/share/texlive/texmf-dist"]
        env["TEXMF"] = "{" + ",".join(roots) + "}"
        env["TEXFORMATS"] = str(runtime) + os.pathsep
        env["TEXMFCACHE"] = str(runtime / "cache")
        (runtime / "cache").mkdir(exist_ok=True)
        if not (runtime / "lualatex.fmt").is_file():
            with (runtime / "format_build.log").open("w") as stream:
                subprocess.run(["luahbtex", "--ini", "--jobname=lualatex",
                                "--progname=lualatex", "-interaction=nonstopmode",
                                "lualatex.ini"], cwd=runtime, env=env,
                               stdout=stream, stderr=subprocess.STDOUT, check=True)
    # The supplied diplomatic renderer eagerly declares a Cyrillic font even
    # when the selected passages contain no Cyrillic. Retain all its reading
    # marks and choose an installed Cyrillic-capable font if Libertinus is
    # absent. The original source tool remains unchanged.
    styles = root.parent / "runtime" / "tome_styles"
    styles.mkdir(parents=True, exist_ok=True)
    ulem = styles / "ulem.sty"
    if not ulem.is_file():
        with urllib.request.urlopen("https://ctan.math.illinois.edu/macros/latex/contrib/ulem/ulem.sty", timeout=30) as response:
            ulem.write_bytes(response.read())
    if hashlib.sha256(ulem.read_bytes()).hexdigest() != "c97c15736b46cf13071c52070c07aa933fc8253748422d0df56e97286b563685":
        raise SystemExit("The pinned ulem package hash does not match.")
    # The attached archive.sty references this helper, but the helper is not
    # present in the supplied archive. Our adapter keeps visible reading marks,
    # measures margin-note widths, and records the limited hyperlink behavior.
    if not (source / "tools" / "archive_links.lua").is_file():
        (styles / "archive_links.lua").write_bytes((root / "code" / "tome_archive_links.lua").read_bytes())
    style = (source / "tools" / "archive.sty").read_text()
    if not subprocess.run(["kpsewhich", "LibertinusSerif-Regular.otf"], env=env,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip():
        style = style.replace(
            r"\newfontfamily\ArchiveCyrillic{LibertinusSerif-Regular.otf}[Scale=MatchLowercase]",
            r"\newfontfamily\ArchiveCyrillic{DejaVuSerif.ttf}[Path=/usr/share/fonts/truetype/dejavu/,Scale=MatchLowercase]")
    (styles / "archive.sty").write_text(style)
    env["TEXINPUTS"] = str(styles) + os.pathsep + str(source / "tools") + os.pathsep + env.get("TEXINPUTS", "")
    (root / "logs").mkdir(exist_ok=True)
    subprocess.run(["python", str(root / "code" / "generate_library_style.py"),
                    str(source)], cwd=root, check=True)
    subprocess.run(["python", str(source / "tools" / "fill_his.py"),
                    "HIS_PASSAGES.tsv", str(source)], cwd=root, check=True)
    audits = []
    for stem in ["TOME", "TOME_WITH_HIS_TEXT"]:
        result = subprocess.run(["latexmk", "-g", "-lualatex", "-interaction=nonstopmode",
                                 "-halt-on-error", "-file-line-error", stem + ".tex"],
                                cwd=root, env=env, text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        (root / "logs" / (stem + "_console.txt")).write_text(result.stdout)
        logpath = root / (stem + ".log")
        log = logpath.read_text(errors="replace") if logpath.exists() else ""
        widths = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide", log)]
        audit = {"edition": stem, "returncode": result.returncode,
                 "overfull_count": len(widths), "overfull_over_2pt": sum(x > 2 for x in widths),
                 "largest_overfull_pt": max(widths, default=0),
                 "missing_characters": len(re.findall("Missing character", log)),
                 "undefined_references": len(re.findall(r"Reference .* undefined", log)),
                 "undefined_citations": len(re.findall(r"Citation .* undefined", log))}
        audit["timestamp_utc"] = datetime.now(timezone.utc).isoformat()
        audit["log_sha256"] = hashlib.sha256(log.encode()).hexdigest()
        # Preserve every future successful or failed raw build log separately.
        # The convenient latest copies above must not erase the run history.
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        archive = root / "logs" / "history"
        archive.mkdir(exist_ok=True)
        (archive / (stem + "_" + stamp + ".log")).write_text(log)
        (archive / (stem + "_" + stamp + "_console.txt")).write_text(result.stdout)
        with (root / "checks" / "typesetting_history.jsonl").open("a") as stream:
            stream.write(json.dumps(audit) + "\n")
        audits.append(audit)
        print(json.dumps(audit))
        if result.returncode:
            print(result.stdout[-6000:])
            break
    (root / "checks" / "typesetting_latest.json").write_text(json.dumps(audits, indent=2) + "\n")
    if len(audits) != 2 or any(a["returncode"] for a in audits):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
