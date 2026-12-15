"""Recreate the full task-owned LuaLaTeX runtime from pinned dependencies.

From Tome A:
  python code/setup_tex_runtime.py
  python code/build_c7_current.py ../../tex_runtime/run_tex.py

Generated dependency trees, cache, maps and formats stay outside the checkpoint.
Credit: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
"""
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import tarfile
import urllib.request

CODE = Path(__file__).resolve().parent
RUNTIME = CODE.parents[2] / "tex_runtime"
SPEC = json.loads((CODE / "tex_dependencies.json").read_text())
WRAPPER = """from pathlib import Path
import os, subprocess, sys
r = Path(__file__).resolve().parent
e = os.environ.copy()
e['TEXMFOUTPUT'] = str(r.parent)
e['TEXMF'] = '{' + str(r/'selected_texmf') + ',/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
for k,v in [('TEXMFVAR','var'),('TEXMFCONFIG','config'),('TEXMFCACHE','cache')]:
    e[k] = str(r/v)
s = e.get('TOME_SOURCE_DIR', os.getcwd())
e['TEXINPUTS'] = s + '//:' + s + '/tools//:'
e['BIBINPUTS'] = s + '//:'
a = sys.argv[1:]
if not a:
    raise SystemExit('usage: run_tex.py lualatex|bibtex|texlua ...')
if a[0] == 'lualatex':
    a.insert(1, '--fmt=' + str(r/'lualatex.fmt'))
raise SystemExit(subprocess.run(a, env=e).returncode)
"""

def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def get_package(spec, name):
    path = RUNTIME / name
    if not path.is_file() or sha(path) != spec["package_sha256"]:
        with urllib.request.urlopen(spec["url"], timeout=45) as src, path.open("wb") as dst:
            shutil.copyfileobj(src, dst, 1024 * 1024)
    if path.stat().st_size != spec["package_bytes"] or sha(path) != spec["package_sha256"]:
        raise RuntimeError("Pinned dependency size/hash mismatch: " + name)
    return path

def extract_tree(path, prefix):
    count = 0
    proc = subprocess.Popen(["dpkg-deb", "--fsys-tarfile", str(path)], stdout=subprocess.PIPE)
    with tarfile.open(fileobj=proc.stdout, mode="r|") as archive:
        for member in archive:
            name = member.name.removeprefix("./")
            if not member.isfile() or not name.startswith(prefix):
                continue
            relative = Path(name[len(prefix):])
            if relative.is_absolute() or ".." in relative.parts:
                raise RuntimeError("Invalid dependency member path")
            target = RUNTIME / "selected_texmf" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.extractfile(member) as src, target.open("wb") as dst:
                shutil.copyfileobj(src, dst)
            count += 1
    if proc.wait() or count == 0:
        raise RuntimeError("Dependency extraction failed: " + str(path))
    return count

def make_type1_map():
    lines = {}
    for row in SPEC["system_type1_maps"]:
        path = Path(row["path"])
        if not path.is_file() or sha(path) != row["sha256"]:
            raise RuntimeError("System Type1 map missing or changed: " + str(path))
        for line in path.read_text().splitlines():
            value = line.strip()
            if not value or value.startswith(("%", "#")):
                continue
            key = value.split()[0]
            if key in lines and lines[key] != value:
                raise RuntimeError("Conflicting font-map entry: " + key)
            lines[key] = value
    target = RUNTIME / "selected_texmf/fonts/map/pdftex/recovery/pdftex.map"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines.values()) + "\n")
    return target

def runtime_environment():
    env = os.environ.copy()
    env["TEXMF"] = "{" + str(RUNTIME/"selected_texmf") + ",/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}"
    env["TEXMFOUTPUT"] = str(RUNTIME.parent)
    for key, sub in (("TEXMFVAR","var"), ("TEXMFCONFIG","config"), ("TEXMFCACHE","cache")):
        folder = RUNTIME / sub
        folder.mkdir(exist_ok=True)
        env[key] = str(folder)
    return env

def setup():
    RUNTIME.mkdir(parents=True, exist_ok=True)
    if shutil.disk_usage(RUNTIME).free < 256 * 1024 * 1024:
        raise RuntimeError("Insufficient free disk for the full font runtime")
    tree = RUNTIME / "selected_texmf"
    patch = SPEC["local_compatibility_patch"]
    def expected(row):
        return patch["after_sha256"] if row["path"].endswith("/luacolor.lua") else row["sha256"]
    active_ready = all((tree / row["path"]).is_file()
                       and sha(tree / row["path"]) == expected(row)
                       for row in SPEC["active_files"])
    lua_ready = all((tree/"tex/luatex/luaotfload"/name).is_file() for name in
                    ("luaotfload-main.lua", "luaotfload-init.lua",
                     "luaotfload-database.lua", "fontloader-basics-gen.lua"))
    if not active_ready or not lua_ready:
        extract_tree(get_package(SPEC, "texlive-luatex.deb"), "usr/share/texlive/texmf-dist/")
        for row in SPEC["active_files"]:
            if sha(tree / row["path"]) != row["sha256"]:
                raise RuntimeError("Active dependency mismatch: " + row["path"])
        target = tree / "tex/latex/luacolor/luacolor.lua"
        text = target.read_text()
        if text.count(patch["old"]) != 1:
            raise RuntimeError("Expected luacolor compatibility guard was not found")
        target.write_text(text.replace(patch["old"], patch["new"]))
        if sha(target) != patch["after_sha256"]:
            raise RuntimeError("Patched luacolor hash mismatch")
    fontdir = tree / "fonts/opentype/public/lm"
    required_fonts = ("lmroman10-regular.otf", "lmroman10-bold.otf",
                      "lmroman10-italic.otf", "lmsans10-regular.otf",
                      "lmmono10-regular.otf")
    if not all((fontdir/name).is_file() for name in required_fonts):
        extract_tree(get_package(SPEC["fonts_package"], "fonts-lmodern.deb"), "usr/share/texmf/")
    if not all((fontdir/name).is_file() for name in required_fonts):
        raise RuntimeError("Latin Modern OpenType fonts are incomplete")
    make_type1_map()
    env = runtime_environment()
    wrapper = RUNTIME / "run_tex.py"
    if not wrapper.is_file() or wrapper.read_text() != WRAPPER:
        wrapper.write_text(WRAPPER)
    fmt = RUNTIME / "lualatex.fmt"
    if not fmt.is_file():
        subprocess.run(["luahbtex", "--ini", "--jobname=lualatex", "--progname=lualatex",
                        "--interaction=nonstopmode", "--halt-on-error", "lualatex.ini"],
                       cwd=RUNTIME, env=env, check=True)
    print("LuaLaTeX runtime ready:", fmt)
    return fmt

if __name__ == "__main__":
    setup()
