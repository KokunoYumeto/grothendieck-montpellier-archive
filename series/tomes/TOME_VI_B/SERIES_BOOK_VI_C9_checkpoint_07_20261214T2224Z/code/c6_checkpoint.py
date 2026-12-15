#!/usr/bin/env python3
"""Select the resumable current C6 state and stream it into 95 MiB ZIP volumes.

Use --dry-run to inspect selection without creating an archive. All current TeX
is retained, including unchanged/restored chapters. Historical administration,
rendered images, duplicate PDFs and build intermediates are not transport data.
"""
from pathlib import Path
from collections import defaultdict
from bisect import bisect_right
import argparse
import ast
import csv
import hashlib
import io
import json
import re
import zipfile

STATE = Path(__file__).resolve().parents[2]
LIMIT = 95 * 1024 * 1024
EDITIONS = ("TOME", "TOME_WITH_HIS_TEXT")
IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".eps", ".ps",
          ".tif", ".tiff", ".bmp", ".ppm", ".pgm"}
INTERMEDIATES = {".aux", ".bbl", ".blg", ".toc", ".out", ".fls", ".fdb_latexmk",
                 ".synctex", ".pyc", ".pyo", ".stdout", ".tmp", ".bak"}
SOURCE_ASSETS = {".bib", ".sty", ".cls", ".bst", ".def"}
CURRENT_TOOLS = {
    "c6_checkpoint.py", "c6_build.py", "c6_runtime.py", "c6_pdf_check.py",
    "c6_record_result.py", "c6_refresh_current_reports.py",
    "c6_render_checkpoint_samples.py", "c6_prepare_checkpoint.py",
}
CURRENT_RECORDS = {
    "current_build.json", "current_pdf_checks.json", "current_completion_check.txt",
    "progress_reviews.json",
}
CURRENT_BUILD_CHECKS = {
    "compiled_labels.tsv", "TOME.edges.tsv", "TOME_WITH_HIS_TEXT.edges.tsv",
    "TOME.measurement.json", "TOME_WITH_HIS_TEXT.measurement.json",
    "visual_review.json",
}
EVIDENCE_TABLES = {
    "CHECK_EVENTS.tsv", "INHERITED_CHECK_EVENTS.tsv", "SOURCE_FINDINGS.tsv",
    "LITERATURE.tsv", "PROVENANCE.tsv", "METHOD_CREDITS.tsv",
    "READING_FLAGS.tsv", "SOURCE_TIERS.tsv", "INVENTORY.tsv",
}
MATH_NAME = re.compile(
    r"(?:^|_)(?:checks?|controls?|tests?|replay|independent|proof|derivation|"
    r"compute|enumerat\w*|census|witness\w*|certificate\w*|hulls?|rank\w*|"
    r"smith|tor|cup|bar|homology|cohomology|matri\w*|cyclic|finite|quotient|"
    r"moore|rmodels)(?:_|\d|\.|$)", re.I
)
CLEAR_RECORD_ADMIN = re.compile(
    r"(?:receipt|seal)|^(?:visual|render|facsimile|preview|metadata|PATCH_METADATA)", re.I
)
ADMIN = re.compile(
    r"^(?:c[2345]_|c6_(?:prepare_|print_)|admit|amend|align|assemble|"
    r"build_|central_|checkpoint|collect|copy_|credit|fetch|finish|fix_|"
    r"formal_progress|integrate|metadata|notes?\d|post|prepare|prod|"
    r"record|render|restore|restoration|review|resume|snapshot|stage|sync|"
    r"check_coefficient_tags|compare_sources|compress|directmeta|editorial|"
    r"finalize|history|kan22_tex|links|new_scan|normalize|path_registration|"
    r"pending|plan|private_runtime|progress_review|prooflabels|readings|"
    r"reassemble|reconcile|research_copies|results_relative|scan_details|"
    r"second_restore|supplementary_(?:audit|inventory)|telegram|toc|"
    r"verify_link_migration|visual_review)"
    r"|(?:_production|_receipts?|_history|_sheets|_metadata|_links)\."
    r"|prod(?:_final)?\.py$"
)
ASSET_COMMAND = re.compile(
    r"\\(input|include|includegraphics|includepdf|bibliography|addbibresource|"
    r"usepackage|RequirePackage|documentclass|bibliographystyle|"
    r"lstinputlisting|verbatiminput)(?:\[[^\]]*\])?\{([^{}]+)\}"
)
FILE_TOKEN = re.compile(
    r"(?<![\w])(?:[\w.-]+/)*[\w.-]+\."
    r"(?:py|sh|js|cpp|lua|json|jsonl|csv|tsv|txt|md|tex|bib|npy|npz|bin|dat)"
)
PATH_TOKEN = re.compile(
    r"(?:code|work_notes|records)/[\w./-]+"
)


class Volumes(io.RawIOBase):
    def __init__(self, base):
        self.base = base
        self.position = self.size = 0
        self.file = None
        self.parts = []
        self.whole = hashlib.sha256()
        self.part = None

    def writable(self):
        return True

    def seekable(self):
        return False

    def tell(self):
        return self.position

    def finish_part(self):
        if self.file:
            self.file.close()
            self.parts.append(dict(name=self.path.name, size=self.size,
                                   sha256=self.part.hexdigest()))
            self.file = None

    def write(self, data):
        self.whole.update(data)
        total = len(data)
        view = memoryview(data)
        while view:
            if self.file is None:
                self.path = Path(str(self.base) + f".part{len(self.parts)+1:02d}")
                self.file = self.path.open("xb")
                self.part = hashlib.sha256()
                self.size = 0
            take = min(len(view), LIMIT - self.size)
            self.file.write(view[:take])
            self.part.update(view[:take])
            self.size += take
            self.position += take
            view = view[take:]
            if self.size == LIMIT:
                self.finish_part()
        return total


class PartReader(io.RawIOBase):
    """Seekable view of transport parts; CRC checking needs no joined copy."""
    def __init__(self, folder, parts):
        self.paths = [folder / p["name"] for p in parts]
        self.starts = [0]
        for part in parts:
            self.starts.append(self.starts[-1] + part["size"])
        self.position = 0

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.position

    def seek(self, offset, whence=0):
        pos = offset if whence == 0 else (
            self.position + offset if whence == 1 else self.starts[-1] + offset)
        if pos < 0:
            raise ValueError("Negative seek")
        self.position = pos
        return pos

    def read(self, size=-1):
        remaining = max(0, self.starts[-1] - self.position)
        if size < 0:
            size = remaining
        size = min(size, remaining)
        chunks = []
        while size:
            index = bisect_right(self.starts, self.position) - 1
            take = min(size, self.starts[index + 1] - self.position)
            with self.paths[index].open("rb") as stream:
                stream.seek(self.position - self.starts[index])
                chunk = stream.read(take)
            if len(chunk) != take:
                raise IOError("Truncated checkpoint part")
            chunks.append(chunk)
            self.position += take
            size -= take
        return b"".join(chunks)


HELPER = r'''#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,zipfile,sys
folder=Path(__file__).resolve().parent
manifest=json.loads((folder/'manifest.json').read_text())
base=folder if len(sys.argv)<2 else Path(sys.argv[1])
output=base/manifest['archive_name']
whole=hashlib.sha256();size=0
parts=manifest['parts']
single=len(parts)==1 and parts[0]['name']==output.name
out=None if single else output.open('xb')
try:
 for part in parts:
  digest=hashlib.sha256();count=0
  with (base/part['name']).open('rb') as f:
   while data:=f.read(1024*1024):
    digest.update(data);whole.update(data);count+=len(data);size+=len(data)
    if out:out.write(data)
  assert count==part['size'] and digest.hexdigest()==part['sha256'],part['name']
finally:
 if out:out.close()
assert size==manifest['archive_size'] and whole.hexdigest()==manifest['archive_sha256']
with zipfile.ZipFile(output) as z:
 bad=z.testzip()
 assert bad is None,bad
 names=z.namelist()
 assert len(names)==len(set(names))
 assert set(names)==set(manifest['selection']['archive_members'])
 assert {n for n in names if n.lower().endswith('.pdf')}==set(manifest['selection']['expected_pdfs'])
 assert all(Path(n).suffix.lower() not in manifest['selection']['image_extensions'] for n in names)
 assert set(manifest['selection']['all_current_tex']).issubset(names)
print('Verified all parts, whole SHA-256, sizes, selection assertions and every ZIP member CRC:',output)
'''


def exclusion(path, state, expected_pdfs, current_out):
    """Hard exclusions also constrain dependency promotion."""
    if path.suffix.lower() in IMAGES:
        return "rendered/image artifact"
    if path.suffix.lower() == ".pdf" and path not in expected_pdfs:
        return "duplicate or non-root PDF"
    if "__pycache__" in path.parts or path.suffix.lower() in INTERMEDIATES:
        return "cache/build intermediate"
    if path.name.endswith((".synctex.gz", ".archive-links.tsv", ".archive-scales.tsv")):
        return "build intermediate"
    if path.suffix.lower() == ".log" and path.parent not in {
            p.parent for p in expected_pdfs}:
        return "earlier/duplicate log"
    if path != current_out and re.search(
            r"checkpoint.*(?:_out\.md|delivery.*\.json)$", path.name, re.I):
        return "old checkpoint output/delivery receipt"
    if ({"record_programs", "restoration"} & set(path.parts)
            and path.suffix.lower() != ".tex" and CLEAR_RECORD_ADMIN.search(path.name)):
        return "historical receipt/seal/render helper"
    # C++ sources and saved mathematical binary data stay; an ELF executable
    # is a rebuild product regardless of its filename or extension.
    with path.open("rb") as stream:
        if stream.read(4) == b"\x7fELF":
            return "compiled ELF rebuild intermediate"
    return None


def select_state(state, checkpoint_number):
    state = state.resolve()
    workspace = state.parent
    current_out = state / f"{state.name}_checkpoint_{checkpoint_number:02d}_out.md"
    # Excluded render/check artifacts can disappear during a visual refresh.
    # Their totals describe this initial listing and never restat those files.
    initial_sizes = {}
    for p in state.rglob("*"):
        if p.is_file():
            try:
                initial_sizes[p] = p.stat().st_size
            except FileNotFoundError:
                continue
    files = sorted(initial_sizes)
    tomes = sorted(p for p in state.iterdir()
                   if p.is_dir() and (p / "TOME.tex").is_file())
    if not tomes:
        raise ValueError("No current tome root found")
    for tome in tomes:
        for name in ("GLOSSARY.tsv", "STYLE.md"):
            if not (tome / name).is_file():
                raise FileNotFoundError("Incoming006 current-tome record missing: " + str(tome / name))
    roots = [t / (stem + ".tex") for t in tomes for stem in EDITIONS]
    for root in roots:
        if not root.is_file():
            raise FileNotFoundError(root)
    expected_pdfs = {p.with_suffix(".pdf") for p in roots}
    for path in expected_pdfs | {p.with_suffix(".log") for p in roots}:
        if not path.is_file():
            raise FileNotFoundError("Current paired deliverable/log missing: " + str(path))

    kept = {}
    why = {}
    external_assets = set()

    def add(path, reason):
        path = path.resolve()
        if path not in kept and path.is_file():
            blocked = exclusion(path, state, expected_pdfs, current_out)
            if blocked:
                return False
            if not path.is_relative_to(workspace):
                return False
            kept[path] = reason
            return True
        return False

    for p in files:
        rel = p.relative_to(state)
        parts = rel.parts
        # The user's all-TeX rule takes precedence over session-name heuristics.
        if p.suffix.lower() == ".tex":
            kept[p] = "all current TeX, including unchanged/restored"
            continue
        blocked = exclusion(p, state, expected_pdfs, current_out)
        if blocked:
            why[p] = blocked
            continue
        if p in expected_pdfs:
            add(p, "one current PDF per TeX root")
        elif p in {r.with_suffix(".log") for r in roots}:
            add(p, "latest root build log")
        elif p.suffix.lower() in SOURCE_ASSETS:
            add(p, "bibliography/style/source asset")
        elif len(parts) == 1:
            if p.suffix.lower() in {".md", ".tsv", ".json"}:
                add(p, "current series state/resume")
        elif len(parts) == 2 and p.parent in tomes:
            if p.suffix.lower() in {".md", ".tsv", ".json"}:
                add(p, "current tome state table/report")
        elif "work_notes" in parts:
            add(p, "current C6 proof/resume note")
        elif "records" in parts:
            i = parts.index("records")
            tail = parts[i + 1:]
            if tail and tail[0] == "mathematical_checks":
                add(p, "current mathematical check/proof record")
            elif len(tail) == 1 and tail[0] in CURRENT_RECORDS:
                add(p, "latest current build/check summary")
            elif len(tail) == 2 and tail[0] == "build_current" and tail[1] in CURRENT_BUILD_CHECKS:
                add(p, "latest compiled/check data")
            else:
                why[p] = "historical session/visual/build record"
        elif "code" in parts:
            i = parts.index("code")
            tail = parts[i + 1:]
            if len(tail) > 1 and tail[0].startswith("c6_"):
                add(p, "C6 mathematical program/literal witness")
            elif tail and tail[0] == "record_programs":
                add(p, "historical mathematical check/replay program or support data")
            elif tail and tail[0] == "restoration" and p.suffix.lower() in {
                    ".md", ".txt", ".tsv", ".json", ".py", ".js", ".cpp"}:
                add(p, "useful earlier proof/reading note or mathematical support")
            elif tail and tail[0] == "runtime_specs":
                add(p, "pinned current runtime reconstruction specification")
            elif len(tail) == 1 and tail[0] in CURRENT_TOOLS:
                add(p, "current build/check/maintenance tool")
            elif MATH_NAME.search(p.name):
                add(p, "historical mathematical check program; completeness first")
            elif tail and tail[0] not in {"record_programs", "restoration"} and not ADMIN.search(p.name):
                add(p, "conservative mathematical-code/data retention")
            else:
                why[p] = "historical administrative code"
        else:
            why[p] = "unneeded historical working record"

    # Resolve project assets actually input by the current TeX entrypoints.
    # Attached-input custom styles retain their workspace-relative paths in ZIP.
    queue = list(roots)
    visited = set()
    system_packages = set()
    while queue:
        p = queue.pop()
        if p in visited:
            continue
        visited.add(p)
        text = re.sub(r"(?m)(?<!\\)%.*$", "", p.read_text(errors="replace"))
        tome = next((t for t in tomes if p.is_relative_to(t)), tomes[0])
        for command, raw in ASSET_COMMAND.findall(text):
            ext = {
                "input": ".tex", "include": ".tex", "bibliography": ".bib",
                "addbibresource": ".bib", "usepackage": ".sty",
                "RequirePackage": ".sty", "documentclass": ".cls",
                "bibliographystyle": ".bst",
            }.get(command)
            for name in raw.split(","):
                name = name.strip().replace(r"\_", "_")
                if not name or "\\" in name or "#" in name:
                    continue
                names = [name]
                if not Path(name).suffix and ext:
                    names.append(name + ext)
                if command in {"includegraphics", "includepdf"} and not Path(name).suffix:
                    names.extend(name + e for e in sorted(IMAGES | {".pdf"}))
                bases = [p.parent, tome, tome / "tools",
                         workspace / "inputs" / tome.name / "tools",
                         workspace / "inputs" / tome.name]
                found = next((b / n for b in bases for n in names if (b / n).is_file()), None)
                if found is None:
                    if command in {"usepackage", "RequirePackage", "documentclass", "bibliographystyle"}:
                        system_packages.add(name)
                    continue
                found = found.resolve()
                blocked = exclusion(found, state, expected_pdfs, current_out)
                if blocked:
                    raise ValueError("Required TeX input conflicts with lean policy: "
                                     + str(found) + " (" + blocked + ")")
                add(found, "actual project TeX input")
                if not found.is_relative_to(state):
                    external_assets.add(found)
                if found.suffix.lower() in {".tex", ".sty", ".cls"}:
                    queue.append(found)

    # Check/source/reading tables identify useful earlier mathematics even when
    # filenames look administrative. Original record paths can name mirrored
    # programs; preserve that lookup rather than losing the cited check.
    mirrored = {}
    for tome in tomes:
        index = tome / "code/record_programs/INDEX.tsv"
        if index.is_file():
            with index.open() as stream:
                for row in csv.DictReader(stream, delimiter="\t"):
                    mirrored[row["original"]] = tome / row["mirror"]
    by_name = defaultdict(list)
    by_module = defaultdict(list)
    for p in files:
        by_name[p.name].append(p)
        if p.suffix == ".py":
            by_module[p.stem].append(p)
    scanned = set()
    while True:
        candidates = [
            p for p in kept if p not in scanned and
            (p.suffix.lower() in {".tex", ".py", ".sh", ".js", ".cpp"} or
             p.name in EVIDENCE_TABLES or
             (p.suffix.lower() == ".md" and
              ("work_notes" in p.parts or "mathematical_checks" in p.parts
               or "restoration" in p.parts)))
        ]
        if not candidates:
            break
        for p in candidates:
            scanned.add(p)
            text = p.read_text(errors="replace").replace(r"\_", "_")
            tome = next((t for t in tomes if p.is_relative_to(t)), tomes[0])
            tokens = set(FILE_TOKEN.findall(text)) | set(PATH_TOKEN.findall(text))
            for token in tokens:
                exact = [p.parent / token, tome / token, state / token, workspace / token]
                if token in mirrored:
                    exact.append(mirrored[token])
                matches = [q for q in exact if q.is_file() and q.is_relative_to(state)]
                if not matches and "/" not in token:
                    matches = by_name.get(token, [])
                for q in matches:
                    add(q, "explicit TeX/proof/code dependency")
            if p.suffix == ".py":
                try:
                    tree = ast.parse(text)
                except SyntaxError:
                    continue
                modules = []
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        modules.extend(a.name for a in node.names)
                    elif isinstance(node, ast.ImportFrom) and node.module:
                        modules.append(node.module)
                for module in modules:
                    for q in by_module.get(module.split(".")[-1], []):
                        add(q, "local import dependency of retained code")

    members = {p.relative_to(workspace).as_posix(): p for p in kept}
    all_tex = sorted(p.relative_to(workspace).as_posix() for p in files
                     if p.suffix.lower() == ".tex")
    expected = sorted(p.relative_to(workspace).as_posix() for p in expected_pdfs)
    assert_selection(set(members), all_tex, expected)
    counts = defaultdict(lambda: {"files": 0, "bytes": 0})
    excluded = defaultdict(lambda: {"files": 0, "bytes": 0})
    for p, reason in kept.items():
        counts[reason]["files"] += 1
        counts[reason]["bytes"] += p.stat().st_size
    for p in files:
        if p not in kept:
            reason = why.get(p, "unselected historical/administrative material")
            excluded[reason]["files"] += 1
            excluded[reason]["bytes"] += initial_sizes[p]
    report = {
        "policy": "Completeness first: current TeX and source inputs; state/build checks; "
                  "all C6 mathematical programs, witnesses and proof notes; useful earlier "
                  "mathematical checks and reading notes; check/source-table dependency "
                  "closure; exclude clear historical bookkeeping and bulk render payloads.",
        "evidence_dependency_tables": sorted(EVIDENCE_TABLES),
        "pdf_policy": "Exactly one TOME.pdf and one TOME_WITH_HIS_TEXT.pdf in each tome directory; "
                      "one PDF per current TeX entrypoint and no PDF elsewhere.",
        "current_outgoing_note": current_out.relative_to(workspace).as_posix(),
        "current_state_policy": "Keep RESTORED_FROM.md, current progress/timer state, "
                                "latest visual findings without images, and only this "
                                "checkpoint's outgoing note.",
        "selected_files": len(kept),
        "selected_bytes": sum(p.stat().st_size for p in kept),
        "excluded_files": len(files) - sum(p.is_relative_to(state) for p in kept),
        "excluded_bytes": sum(initial_sizes[p] for p in files if p not in kept),
        "included_by_reason": dict(sorted(counts.items())),
        "excluded_by_reason": dict(sorted(excluded.items())),
        "all_current_tex": all_tex,
        "expected_pdfs": expected,
        "image_extensions": sorted(IMAGES),
        "external_project_inputs": sorted(p.relative_to(workspace).as_posix() for p in external_assets),
        "system_tex_packages_not_copied": sorted(system_packages),
        "runtime_policy": "Current c6_runtime.py and pinned runtime_specs are retained; "
                          "third-party runtime caches are reconstructed, not archived.",
        "archive_members": sorted(members),
        "member_details": [
            {"name": name, "bytes": members[name].stat().st_size, "reason": kept[members[name]]}
            for name in sorted(members)
        ],
        "assertions": {"all_current_tex_retained": True, "one_pdf_per_tex_root": True,
                       "no_pdf_outside_tome_roots": True, "no_images": True,
                       "no_duplicate_archive_members": True},
    }
    return members, report


def assert_selection(names, all_tex, expected_pdfs):
    if not set(all_tex).issubset(names):
        raise AssertionError("Current TeX omitted: " + repr(sorted(set(all_tex) - names)))
    pdfs = {n for n in names if Path(n).suffix.lower() == ".pdf"}
    if pdfs != set(expected_pdfs):
        raise AssertionError("PDF pair/root policy failed: " + repr(pdfs))
    if any(Path(n).suffix.lower() in IMAGES for n in names):
        raise AssertionError("Image artifact in checkpoint selection")
    if any("__pycache__" in Path(n).parts or Path(n).suffix.lower() in INTERMEDIATES for n in names):
        raise AssertionError("Cache or build intermediate in checkpoint selection")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("number", type=int)
    parser.add_argument("--dry-run", action="store_true", help="Select and validate only; write no archive")
    parser.add_argument("--selection-json", type=Path, help="Optional complete selection report")
    args = parser.parse_args()
    members, selection = select_state(STATE, args.number)
    if args.selection_json:
        args.selection_json.write_text(json.dumps(selection, indent=2) + "\n")
    if args.dry_run:
        summary = {k: v for k, v in selection.items()
                   if k not in {"archive_members", "member_details", "all_current_tex"}}
        summary["current_tex_count"] = len(selection["all_current_tex"])
        print(json.dumps(summary, indent=2), flush=True)
        return

    base = STATE.parent / (STATE.name + f"_checkpoint_{args.number:02d}.zip")
    if base.exists() or Path(str(base) + ".part01").exists():
        raise FileExistsError(base)
    out = Volumes(base)
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED,
                         compresslevel=6, allowZip64=True) as z:
        for name, p in sorted(members.items()):
            before = p.stat()
            z.write(p, name)
            after = p.stat()
            if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                raise RuntimeError("File changed during checkpoint: " + str(p))
    out.finish_part()
    if len(out.parts) == 1:
        (base.parent / out.parts[0]["name"]).rename(base)
        out.parts[0]["name"] = base.name
    if any(p["size"] > LIMIT for p in out.parts):
        raise AssertionError("Transport volume exceeds 95 MiB")

    # Verify both single and split archives without constructing a duplicate ZIP.
    with zipfile.ZipFile(PartReader(base.parent, out.parts)) as z:
        names = z.namelist()
        if len(names) != len(set(names)) or set(names) != set(members):
            raise AssertionError("Archive member list differs from validated selection")
        assert_selection(set(names), selection["all_current_tex"], selection["expected_pdfs"])
        bad = z.testzip()
        if bad:
            raise RuntimeError("CRC failed: " + bad)
    manifest = dict(
        archive_name=base.name, archive_size=out.position,
        archive_sha256=out.whole.hexdigest(), max_part_bytes=LIMIT,
        parts=out.parts, zip_members=len(members), selection=selection,
        crc_verified=True, archive_assertions_verified=True,
        scope="Lean resumable C6 state, including all current TeX and required proof witnesses."
    )
    mf = base.with_name(base.stem + "_manifest.json")
    mf.write_text(json.dumps(manifest, indent=2) + "\n")
    helper = base.with_name(base.stem + "_REASSEMBLY.zip")
    with zipfile.ZipFile(helper, "x", zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json", json.dumps(manifest, indent=2) + "\n")
        z.writestr("reassemble.py", HELPER)
        z.writestr("README.txt",
                   "Extract beside the transport files. Run python reassemble.py. "
                   "One unsplit ZIP is verified in place; multiple parts are joined without "
                   "overwriting an existing ZIP. Sizes, SHA-256, selection assertions and "
                   "every member CRC are checked.\n")
    print(json.dumps({k: v for k, v in manifest.items() if k != "selection"},
                     indent=2), flush=True)


if __name__ == "__main__":
    main()
