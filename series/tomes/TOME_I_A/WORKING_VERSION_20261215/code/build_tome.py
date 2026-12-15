#!/usr/bin/env python3
"""Build both current editions with a standard complete TeX installation.
Intermediate files stay outside the tome; only successful PDFs/logs are copied.
"""
from pathlib import Path
import argparse, os, shutil, subprocess, tempfile

parser = argparse.ArgumentParser()
parser.add_argument("--engine", choices=("lualatex", "pdflatex", "xelatex"), default="lualatex")
parser.add_argument("--tome", type=Path, default=Path(__file__).resolve().parents[1])
args = parser.parse_args()
tome = args.tome.resolve()
with tempfile.TemporaryDirectory(prefix="tome-build-") as temporary:
    build = Path(temporary)
    env = os.environ.copy()
    env["BIBINPUTS"] = str(tome) + os.pathsep + env.get("BIBINPUTS", "")
    env["BSTINPUTS"] = str(tome) + os.pathsep + env.get("BSTINPUTS", "")
    for stem in ("TOME", "TOME_WITH_HIS_TEXT"):
        command = [args.engine, "-interaction=nonstopmode", "-halt-on-error", "-output-directory=" + str(build), stem + ".tex"]
        subprocess.run(command, cwd=tome, env=env, check=True)
        subprocess.run(["bibtex", stem], cwd=build, env=env, check=True)
        subprocess.run(command, cwd=tome, env=env, check=True)
        subprocess.run(command, cwd=tome, env=env, check=True)
        for suffix in (".pdf", ".log"):
            shutil.copyfile(build / (stem + suffix), tome / (stem + suffix))
