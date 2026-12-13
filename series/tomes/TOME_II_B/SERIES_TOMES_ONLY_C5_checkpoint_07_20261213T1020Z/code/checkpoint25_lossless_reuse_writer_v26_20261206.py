'New checkpoint25 v26 lossless alias-aware external-encoding writer. Retains both exact CP24 transports, grounds duplicate text paths in immutable member aliases, and creates the new text encoding outside the logical tree. Root owns all execution.'

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import zipfile


BLOCK = 1024 * 1024
LIMIT = 536870912 - 1048576
PREFIX = "TOME_II_B/"
FORMAT = 'tome-full-lossless-checkpoint-v26'
SOURCE_ROOTS = (
    Path("/workspace/scratch/5bf771930fc0/source"),
    Path("/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_001/extracted"),
)
HISTORY_PATH = 'records/history/CHECKPOINT25_CP24_BASELINE_V25_20261206/PACKAGE_MANIFEST_CHECKPOINT24.json'
BASELINE = {'checkpoint': 24, 'archive_bytes': 525974553, 'archive_sha256': '897d01244687e12b47f83420966dd70edfe43c5340cfd59e7bf0381a6c27ddab', 'manifest_sha256': 'bba6883e446a7542c2ed561c02e5adc6b3d3af14d98322f723ba546ffa3b178f', 'manifest_history_path': 'records/history/CHECKPOINT25_CP24_BASELINE_V25_20261206/PACKAGE_MANIFEST_CHECKPOINT24.json', 'historical_bundle_sha256': '1bca1c223bc4cf0e6f221bf80c41a5a31ee478bdbacbe7635552ce520a405a54', 'reused_text_bundle_sha256': 'a113aba39d910d40ee9ec0dffa8417c7a5a6f244537064ec34fbda072317ce0b', 'reused_text_index_sha256': 'e6fe5dbbed6ffaeb774d1239efb4ceb3dc5714a6d614a5f836abd5de10aae608'}


TEXT_BUNDLE_PATH = 'records/TEXT_ASSETS_CP25_V26.tar.xz'
TEXT_INDEX_PATH = 'records/CHECKPOINT25_TEXT_ASSET_BUNDLE_INDEX_V26_20261206.json'
TEXT_INDEX_FORMAT = 'tome-checkpoint25-text-assets-v26'
TEXT_PREPARER_PATH = 'code/checkpoint25_text_bundle_prepare_v26_20261206.py'
TEXT_SUFFIXES = frozenset({".tsv", ".json", ".jsonl", ".md", ".tex", ".bib", ".txt", ".log", ".csv", ".patch", ".py", ".sh", ".sty", ".cls", ".aux", ".toc", ".out", ".bbl", ".blg", ".fls", ".fdb_latexmk", ".yaml", ".yml", ".part", ".js", ".diff", ".bst", ".sha256", ".list", ".stderr"})


def text_eligible(name, row, covered, excluded):
    return (row["bytes"] > 0 and name not in covered and name not in excluded
            and not name.startswith("code/checkpoint25_")
            and not name.startswith("records/CHECKPOINT25_")
            and PurePosixPath(name).suffix.lower() in TEXT_SUFFIXES)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def utc():
    return datetime.now(timezone.utc).isoformat()


def safe_name(name):
    require(isinstance(name, str) and name and "\\" not in name and "\0" not in name,
            "Invalid path: " + repr(name))
    relative = PurePosixPath(name)
    require(not relative.is_absolute() and ".." not in relative.parts
            and relative.as_posix() == name and name != ".", "Unsafe relative path: " + repr(name))
    return name


def file_identity(path):
    value = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        before = os.fstat(stream.fileno())
        while True:
            block = stream.read(BLOCK)
            if not block:
                break
            value.update(block)
            size += len(block)
        after = os.fstat(stream.fileno())
    require((before.st_ino, before.st_size, before.st_mtime_ns)
            == (after.st_ino, after.st_size, after.st_mtime_ns)
            and size == after.st_size, "File changed during hashing: " + str(path))
    return size, value.hexdigest()


def canonical_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    separators=(",", ":")).encode()).hexdigest()


def census(root):
    files = []
    directories = []
    for path in sorted(root.rglob("*")):
        require(not path.is_symlink(), "Symlink inside deliverable tree: " + str(path))
        name = safe_name(path.relative_to(root).as_posix())
        mode = stat.S_IMODE(path.stat().st_mode)
        if path.is_dir():
            directories.append({"path": name, "mode": mode})
        else:
            require(path.is_file(), "Nonregular deliverable object: " + name)
            require(not name.lower().endswith(".zip"), "Nested ZIP forbidden: " + name)
            size, sha = file_identity(path)
            files.append({"path": name, "bytes": size, "sha256": sha, "mode": mode})
    return {"files": files, "directories": directories}


def source_census(trees):
    hashes = set()
    rows = []
    for tree in trees:
        require(tree.is_dir(), "Missing required supplied-source tree: " + str(tree))
        count = 0
        aggregate = hashlib.sha256()
        for path in sorted(tree.rglob("*")):
            if not path.is_file():
                continue
            size, sha = file_identity(path)
            hashes.add(sha)
            row = [path.relative_to(tree).as_posix(), size, sha]
            aggregate.update(json.dumps(row, ensure_ascii=False, separators=(",", ":")).encode() + b"\n")
            count += 1
        rows.append({"root": str(tree.resolve()), "files_checked": count,
                     "ordered_path_size_sha256_census_sha256": aggregate.hexdigest()})
    return hashes, rows


def compressed_size(path):
    # Size planning only. No intermediate compressed file or full RAM copy.
    compressor = zipfile.LZMACompressor()
    size = 0
    with path.open("rb") as stream:
        while True:
            block = stream.read(BLOCK)
            if not block:
                break
            size += len(compressor.compress(block))
    return size + len(compressor.flush())


def compressed_memory_size(data):
    compressor = zipfile.LZMACompressor()
    return len(compressor.compress(data)) + len(compressor.flush())


def zip_info(name, size, mode, compression):
    info = zipfile.ZipInfo(PREFIX + name, date_time=(1980, 1, 1, 0, 0, 0))
    info.create_system = 3
    info.external_attr = (stat.S_IFREG | mode) << 16
    info.compress_type = compression
    info.file_size = size
    return info


class LimitedFile:
    """Seekable ZIP output with a hard 512 MiB minus 1 MiB size ceiling."""

    def __init__(self, stream):
        self.stream = stream

    def write(self, data):
        require(self.stream.tell() + len(data) <= LIMIT,
                "New ZIP would exceed required size/headroom limit; partial archive retained")
        return self.stream.write(data)

    def __getattr__(self, name):
        return getattr(self.stream, name)


def write_member(package, root, row, stored=False, external_source=None):
    compression = zipfile.ZIP_STORED if stored else zipfile.ZIP_LZMA
    info = zip_info(row["path"], row["bytes"], row["mode"], compression)
    value = hashlib.sha256()
    count = 0
    path = external_source if external_source is not None else root / row["path"]
    with path.open("rb") as source, package.open(info, "w") as target:
        before = os.fstat(source.fileno())
        require(stat.S_IMODE(before.st_mode) == row["mode"], "Source mode differs before ZIP copy")
        while True:
            block = source.read(BLOCK)
            if not block:
                break
            target.write(block)
            value.update(block)
            count += len(block)
        after = os.fstat(source.fileno())
    require((count, value.hexdigest()) == (row["bytes"], row["sha256"])
            and (before.st_size, before.st_mtime_ns, before.st_ino, before.st_mode)
                == (after.st_size, after.st_mtime_ns, after.st_ino, after.st_mode),
            "Frozen member changed while copied: " + row["path"])
    return info.compress_size



NOT_BEFORE = "2026-12-06T18:34:30+00:00"
REUSED_TEXT_PATH = "records/TEXT_ASSETS_CP24_V6.tar.xz"
REUSED_TEXT_INDEX_PATH = "records/CHECKPOINT24_TEXT_ASSET_BUNDLE_INDEX_V6_20261206.json"
REUSED_TEXT_SHA = "a113aba39d910d40ee9ec0dffa8417c7a5a6f244537064ec34fbda072317ce0b"
REUSED_TEXT_INDEX_SHA = "e6fe5dbbed6ffaeb774d1239efb4ceb3dc5714a6d614a5f836abd5de10aae608"
REUSED_TEXT_BYTES = 44817076
REUSED_TEXT_FILES = 3538
REUSED_TEXT_ORIGINAL_BYTES = 561729513
REUSE_POLICY = "Only exact same-path size/SHA256/mode members provide current contents; every prior member remains fully validated."


def read_reused_text_inputs(root, prior, by_path):
    """Check the complete CP24 text index; select only exact current identities."""
    metadata = prior["text_asset_bundle"]
    require(metadata["path"] == REUSED_TEXT_PATH
            and metadata["bytes"] == REUSED_TEXT_BYTES
            and metadata["sha256"] == REUSED_TEXT_SHA
            and metadata["mode"] == 0o644
            and metadata["files"] == REUSED_TEXT_FILES
            and metadata["original_bytes"] == REUSED_TEXT_ORIGINAL_BYTES
            and metadata["index_path"] == REUSED_TEXT_INDEX_PATH
            and metadata["index_sha256"] == REUSED_TEXT_INDEX_SHA,
            "Exact verified CP24 text transport metadata differs")
    require(all(by_path[REUSED_TEXT_PATH][key] == metadata[key]
                for key in ("bytes", "sha256", "mode")),
            "Retained CP24 text transport changed")
    raw = (root / REUSED_TEXT_INDEX_PATH).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == REUSED_TEXT_INDEX_SHA
            and by_path[REUSED_TEXT_INDEX_PATH]["sha256"] == REUSED_TEXT_INDEX_SHA,
            "Retained complete CP24 text index changed")
    index = json.loads(raw)
    require(index.get("format") == "tome-checkpoint24-text-assets-v6"
            and index.get("checkpoint") == 24 and index.get("baseline_checkpoint") == 22,
            "Retained CP24 text index provenance differs")
    old_text = {row["path"]: row for row in prior["files"]
                if row["storage"] == "text_asset_bundle"}
    indexed = {row["path"]: row for row in index["files"]}
    fields = ("path", "bytes", "sha256", "mode")
    require(len(indexed) == len(index["files"]) == len(old_text) == REUSED_TEXT_FILES
            and set(indexed) == set(old_text), "Complete prior text membership differs")
    for name, row in old_text.items():
        require(name in by_path and all(indexed[name][key] == row[key] for key in fields),
                "Missing prior path or prior text metadata differs: " + name)
    require(sum(row["bytes"] for row in old_text.values()) == REUSED_TEXT_ORIGINAL_BYTES
            and all(index["bundle"][key] == metadata[key]
                    for key in ("path", "bytes", "sha256", "mode", "files", "original_bytes")),
            "Prior text aggregate differs")
    active = {name: row for name, row in old_text.items()
              if all(by_path[name][key] == row[key] for key in ("bytes", "sha256", "mode"))}
    return old_text, active


def reused_text_descriptor(prior, by_path, old_text, active, selected, aliases):
    result = dict(prior["text_asset_bundle"])
    result.update({
        "baseline_checkpoint": 24,
        "active_files": len(active),
        "active_original_bytes": sum(row["bytes"] for row in active.values()),
        "active_member_paths_sha256": canonical_digest(sorted(active)),
        "reuse_policy": REUSE_POLICY,
        "superseded_members": [
            {"path": name,
             "prior": {key: old_text[name][key] for key in ("bytes", "sha256", "mode")},
             "current": {key: by_path[name][key] for key in ("bytes", "sha256", "mode")},
             "current_storage": ("retained_member_alias" if name in aliases else
                                 "text_asset_bundle" if name in selected else "zip_member")}
            for name in sorted(set(old_text) - set(active))],
    })
    return result


def require_packaging_time(freeze):
    require(freeze.get("not_before_utc") == NOT_BEFORE,
            "Root freeze must retain the exact earliest packaging time")
    require(datetime.now(timezone.utc) >= datetime.fromisoformat(NOT_BEFORE),
            "Checkpoint25 packaging is not authorized before " + NOT_BEFORE)



def derive_retained_aliases(prior, by_path, eligible):
    """Ground cross-path aliases directly in immutable prior transport members."""
    providers = {}
    for row in prior["files"]:
        if row["storage"] == "historical_asset_bundle":
            role = "historical_asset_bundle"
        elif row["storage"] == "text_asset_bundle":
            role = "reused_text_asset_bundle"
        else:
            continue
        key = tuple(row[k] for k in ("bytes", "sha256", "mode"))
        providers.setdefault(key, []).append((role, row["path"]))
    result = {}
    for name in sorted(eligible):
        row = by_path[name]
        candidates = providers.get(tuple(row[k] for k in ("bytes", "sha256", "mode")))
        if not candidates:
            continue
        role, member = sorted(candidates)[0]
        require(member != name, "A same-path prior member must use its ordinary retained provider")
        result[name] = {key: row[key] for key in ("path", "bytes", "sha256", "mode")}
        result[name].update({"provider_bundle": role, "provider_member": member})
    return result


def external_bundle_path(root, freeze):
    value = freeze.get("external_text_bundle_path")
    require(isinstance(value, str) and Path(value).is_absolute(),
            "Root must bind one absolute external encoding path")
    path = Path(value).resolve()
    archive = Path(freeze["archive"]).resolve()
    require(not path.is_relative_to(root) and path != archive
            and path.parent.is_dir() and path.name == PurePosixPath(TEXT_BUNDLE_PATH).name
            and freeze.get("transport_only_archive_path") == TEXT_BUNDLE_PATH,
            "External encoding path must be separate, concrete, and exactly declared")
    require(not (root / TEXT_BUNDLE_PATH).exists()
            and not (root / TEXT_BUNDLE_PATH).is_symlink(),
            "Transport-only archive path collides with a logical TOME path")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--baseline-archive", type=Path, required=True)
    parser.add_argument("--freeze-receipt", type=Path, required=True)
    parser.add_argument("--source", type=Path, action="append", required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    archive = args.archive.resolve()
    baseline_archive = args.baseline_archive.resolve()
    freeze_path = args.freeze_receipt.resolve()
    supplied_roots = [path.resolve() for path in args.source]
    require(len(supplied_roots) == 2 and set(supplied_roots) == {path.resolve() for path in SOURCE_ROOTS},
            "Both exact original and SOURCE001 overlay source trees are required")
    require(root.name == "TOME_II_B", "Unexpected deliverable root name")
    require(archive.name == "TOME_II_B_checkpoint_25.zip", "Unexpected checkpoint archive name")
    require(not archive.is_relative_to(root) and archive != baseline_archive,
            "Archive must be outside the frozen deliverables and distinct from prior ZIP")
    require(not archive.exists(), "Refuse to replace an existing ZIP")
    require(archive.parent.is_dir(), "Concrete destination directory must already exist")
    require(freeze_path.is_relative_to(root) and freeze_path.is_file(),
            "Freeze receipt must already be an in-tree authored record")
    freeze = json.loads(freeze_path.read_bytes())
    require_packaging_time(freeze)
    require(freeze.get("checkpoint") == 25 and freeze.get("authorized_by") == "root"
            and freeze.get("workers_paused") is True
            and Path(freeze["archive"]).resolve() == archive, "Missing concrete root freeze authorization")
    started = utc()
    require(file_identity(baseline_archive)
            == (BASELINE["archive_bytes"], BASELINE["archive_sha256"]),
            "Exact verified CP24 archive identity differs")
    prior_raw = (root / "PACKAGE_MANIFEST.json").read_bytes()
    require(hashlib.sha256(prior_raw).hexdigest() == BASELINE["manifest_sha256"],
            "Working prior manifest is not the exact verified CP24 manifest")
    require((root / HISTORY_PATH).read_bytes() == prior_raw,
            "Exact retained prior-manifest history copy is absent or different")
    prior = json.loads(prior_raw)
    require(prior["checkpoint"] == 24 and prior["format"] == "tome-full-lossless-checkpoint-v6"
            and prior["completion_status"] == "INCOMPLETE"
            and "progress_review_asset_bundle" not in prior,
            "Prior checkpoint identity differs")
    with zipfile.ZipFile(baseline_archive) as package:
        require(package.read(PREFIX + "PACKAGE_MANIFEST.json") == prior_raw,
                "Preserved baseline archive manifest differs")
        old_infos = {info.filename.removeprefix(PREFIX): info for info in package.infolist()}
    old_rows = {row["path"]: row for row in prior["files"]}
    old_rows.update({row["path"]: row for row in prior["empty_generated_auxiliaries_represented_by_metadata"]})
    historical = {row["path"]: row for row in prior["files"]
                  if row["storage"] == "historical_asset_bundle"}
    require(len(historical) == 2438, "Historical manifest census differs")
    initial = census(root)
    by_path = {row["path"]: row for row in initial["files"]}
    require(by_path["PACKAGE_MANIFEST.json"]["mode"] == by_path[HISTORY_PATH]["mode"],
            "Retained prior manifest copy must preserve the canonical prior file mode")
    require(set(old_rows) <= set(by_path), "An original CP24 file path is missing")
    require({row["path"] for row in prior["directories"]} <= {row["path"] for row in initial["directories"]},
            "An original CP24 directory path is missing")
    for name, row in historical.items():
        require(all(by_path[name][key] == row[key] for key in ("bytes", "sha256", "mode")),
                "Historical member bytes or mode changed; exact transport reuse forbidden: " + name)
    bundle = dict(prior["historical_asset_bundle"])
    require(bundle["sha256"] == BASELINE["historical_bundle_sha256"]
            and all(by_path[bundle["path"]][key] == bundle[key] for key in ("bytes", "sha256")),
            "Historical transport identity differs")
    bundle["reuse"] = "Exact CP22 historical compressed bytes retained once as ZIP_STORED; every covered current path/size/SHA256/mode checked before reuse."
    old_text, active = read_reused_text_inputs(root, prior, by_path)
    require(freeze.get("authorize_text_bundle_preparation") is True
            and freeze.get("text_bundle_outputs") == [TEXT_INDEX_PATH],
            "Frozen authorization does not cover the exact prepared text outputs")
    external_encoding = external_bundle_path(root, freeze)
    require(external_encoding.is_file(), "Prepared external encoding is missing")
    text_index_raw = (root / TEXT_INDEX_PATH).read_bytes()
    text_index = json.loads(text_index_raw)
    require(text_index.get("format") == TEXT_INDEX_FORMAT and text_index.get("checkpoint") == 25
            and text_index.get("baseline_checkpoint") == 24
            and text_index.get("baseline_manifest_sha256") == BASELINE["manifest_sha256"],
            "Text index provenance differs")
    freeze_name = freeze_path.relative_to(root).as_posix()
    require(text_index.get("freeze_receipt") == freeze_name
            and text_index.get("freeze_receipt_sha256") == by_path[freeze_name]["sha256"]
            and text_index.get("preparer_path") == TEXT_PREPARER_PATH
            and text_index.get("preparer_sha256") == by_path[TEXT_PREPARER_PATH]["sha256"],
            "Text preparer or freeze receipt identity differs")
    text_bundle = dict(text_index["bundle"])
    text_bundle["index_path"] = TEXT_INDEX_PATH
    text_bundle["index_sha256"] = hashlib.sha256(text_index_raw).hexdigest()
    text_bundle["transport_only"] = True
    require(text_bundle["path"] == TEXT_BUNDLE_PATH and text_bundle["mode"] == 0o644
            and text_index.get("transport_only") is True
            and text_index.get("external_prepared_path") == str(external_encoding)
            and file_identity(external_encoding) == (text_bundle["bytes"], text_bundle["sha256"])
            and stat.S_IMODE(external_encoding.stat().st_mode) == text_bundle["mode"],
            "Prepared external text encoding differs")
    text = {row["path"]: row for row in text_index["files"]}
    covered = set(historical) | set(active)
    excluded = {"PACKAGE_MANIFEST.json", HISTORY_PATH, TEXT_BUNDLE_PATH, TEXT_INDEX_PATH,
                bundle["path"], REUSED_TEXT_PATH, REUSED_TEXT_INDEX_PATH, freeze_name}
    eligible = {name for name, row in by_path.items() if text_eligible(name, row, covered, excluded)}
    aliases = derive_retained_aliases(prior, by_path, eligible)
    covered |= set(aliases)
    selected = {name for name, row in by_path.items() if text_eligible(name, row, covered, excluded)}
    require(text_index.get("retained_member_aliases")
            == [aliases[name] for name in sorted(aliases)],
            "Alias index is not the exact deterministic immutable-member map")
    require(len(text) == len(text_index["files"]) == text_bundle["files"] and text
            and set(text) == selected, "Text selection is incomplete, duplicate, or broadened")
    require(text_index["selection_policy"] == {
                "eligible_suffixes": sorted(TEXT_SUFFIXES), "excluded_exact_paths": sorted(excluded),
                "excluded_prefixes": ["code/checkpoint25_", "records/CHECKPOINT25_"],
                "prior_covered_members_excluded": len(covered), "nonempty_only": True,
                "ordering": "suffix, descending byte count, path"}, "Text selection policy differs")
    require(text_index["files"] == sorted(text_index["files"],
                key=lambda row: (PurePosixPath(row["path"]).suffix.lower(), -row["bytes"], row["path"])),
            "Text payload ordering differs")
    for name, row in text.items():
        safe_name(name)
        require(all(row[key] == by_path[name][key] for key in ("bytes", "sha256", "mode")),
                "Current text payload differs: " + name)
    require(sum(row["bytes"] for row in text.values()) == text_bundle["original_bytes"],
            "Text byte aggregate differs")
    preparation_input = {"files": [row for row in initial["files"]
                                   if row["path"] != TEXT_INDEX_PATH],
                         "directories": initial["directories"]}
    require(canonical_digest(preparation_input) == text_index["preparation_input_census_sha256"]
            and len(preparation_input["files"]) == text_index["preparation_input_files"],
            "Frozen tree changed after external preparation beyond the exact one logical index")
    reused = reused_text_descriptor(prior, by_path, old_text, active, selected, aliases)
    require(text_index.get("reused_text_asset_bundle") == reused,
            "Text index prior-reuse accounting differs")
    stored_transports = {bundle["path"], REUSED_TEXT_PATH, text_bundle["path"]}
    require(len(stored_transports) == 3, "Transport paths overlap")
    source_hashes, sources = source_census(supplied_roots)
    collisions = [row["path"] for row in initial["files"]
                  if row["bytes"] and row["sha256"] in source_hashes]
    require(not collisions, "Unchanged supplied-source bytes require a documented exact exception; refusing silent omission: " + repr(collisions))
    files = []
    empties = []
    for original in initial["files"]:
        if original["path"] == "PACKAGE_MANIFEST.json":
            continue
        row = dict(original)
        row["storage"] = ("historical_asset_bundle" if row["path"] in historical else
                          "reused_text_asset_bundle" if row["path"] in active else
                          "retained_member_alias" if row["path"] in aliases else
                          "text_asset_bundle" if row["path"] in text else "zip_member")
        if row["path"] in aliases:
            row.update({key: aliases[row["path"]][key]
                        for key in ("provider_bundle", "provider_member")})
        if row["bytes"]:
            files.append(row)
        else:
            row["reason"] = "Exact current empty file retained as an explicit zero-byte ZIP member and restoration metadata."
            empties.append(row)
    completion = (root / "REPORT.md").read_text().splitlines()[0]
    require(completion == "INCOMPLETE", "Unexpected report completion status")
    changed = [{"path": name,
                "baseline": {key: old_rows[name][key] for key in ("bytes", "sha256", "mode")},
                "current": {key: by_path[name][key] for key in ("bytes", "sha256", "mode")}}
               for name in sorted(old_rows)
               if any(by_path[name][key] != old_rows[name][key]
                      for key in ("bytes", "sha256", "mode"))]
    manifest = {
        "format": FORMAT, "created_utc": utc(), "checkpoint": 25,
        "completion_status": completion, "source_root_required": True,
        "preserved_baseline": BASELINE,
        "superseded_prior_transport_description": {
            "path": "PACKAGE_MANIFEST.json", "sha256": BASELINE["manifest_sha256"],
            "retained_exactly_at": HISTORY_PATH,
            "reason": "Canonical transport manifest superseded; exact prior bytes retained as history."},
        "historical_asset_bundle": bundle,
        "reused_text_asset_bundle": reused,
        "text_asset_bundle": text_bundle,
        "transport_only_members": [TEXT_BUNDLE_PATH],
        "compression": "Direct logical bytes use ZIP/LZMA. Both logical CP24 transports remain exact. Immutable cross-path aliases preserve duplicate logical files without repeated payload encoding. One external new text encoding is stored once as an explicitly declared transport-only ZIP member; every original/current logical path remains separately indexed.",
        "restoration": "Extract the outer ZIP, then run python code/checkpoint25_lossless_verify_v26_20261206.py restore-extracted .; existing different logical files are refused. Only the exactly declared transport-only encoding is removed after full logical restoration is verified; both older logical transports remain.",
        "snapshot": {
            "mode": "Root-authorized frozen tree; all current files and directories retained, except the declared canonical prior manifest whose exact history copy is retained.",
            "freeze_receipt": freeze_path.relative_to(root).as_posix(),
            "freeze_receipt_sha256": by_path[freeze_path.relative_to(root).as_posix()]["sha256"],
            "complete_input_census_sha256": canonical_digest(initial),
            "input_files": len(initial["files"]), "input_directories": len(initial["directories"]),
            "postcondition": "Publication requires complete post-close input census equality and independent archive plus frozen-tree verification.",
            "no_separate_snapshot": True, "no_historical_recompression": True,
            "prior_manifest_original_location": "PACKAGE_MANIFEST.json"},
        "source_exclusion_verification": {
            "trees": sources, "distinct_source_hashes": len(source_hashes),
            "nonempty_collisions": 0, "required_tool_or_style_files_dropped": 0,
            "documented_exact_exceptions_applied": [],
            "policy": "No unchanged supplied source, prior checkpoint ZIP, or raw external-paper copy is introduced. All current nonempty bytes were checked against both supplied-source trees."},
        "baseline_path_retention": {"all_original_nonempty_paths_present": len(prior["files"]),
                                    "all_original_empty_paths_present": len(prior["empty_generated_auxiliaries_represented_by_metadata"]),
                                    "current_changed_baseline_files": changed},
        "writer_provenance": "New CP25 v26 is grounded in the exact verified CP24 archive and manifest. Both prior transports remain intact, including every superseded member. Exact immutable-member aliases supply duplicate logical paths. A new external 4 MiB NORMAL/BT4 encoding supplies remaining current text without becoming a logical user-work file. Root separately preserves and classifies the unpublished failed v25 encoding; no successful archive or CP24 logical path is omitted.",
        "directories": initial["directories"],
        "empty_generated_auxiliaries_represented_by_metadata": empties,
        "files": files,
    }
    manifest_raw = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    direct = [row for row in files + empties if row["storage"] == "zip_member"]
    direct.append({key: text_bundle[key] for key in ("path", "bytes", "sha256", "mode")})
    predicted = 22  # End of central directory; no comment, directories or ZIP64 structures.
    compression_plan = {}
    reused_size_estimates = 0
    for row in direct:
        name = row["path"]
        if name in stored_transports:
            amount = row["bytes"]
        elif name == HISTORY_PATH:
            amount = old_infos["PACKAGE_MANIFEST.json"].compress_size
        elif name in old_rows and name in old_infos and old_infos[name].compress_type == zipfile.ZIP_LZMA \
                and (row["bytes"], row["sha256"]) == (old_rows[name]["bytes"], old_rows[name]["sha256"]):
            amount = old_infos[name].compress_size
            reused_size_estimates += 1
        else:
            amount = compressed_size(root / name)
        compression_plan[name] = amount
        predicted += amount + 76 + 2 * len((PREFIX + name).encode("utf-8"))
    manifest_compressed = compressed_memory_size(manifest_raw)
    predicted += manifest_compressed + 76 + 2 * len((PREFIX + "PACKAGE_MANIFEST.json").encode())
    require(predicted <= LIMIT,
            "Frozen size plan exceeds 512 MiB minus 1 MiB; no ZIP started. An explicit lossless audit-bundle plan is required.")
    space = os.statvfs(archive.parent)
    require(space.f_bavail * space.f_frsize >= predicted + 16 * BLOCK,
            "Insufficient destination capacity for one archive plus 16 MiB operating reserve")
    print(json.dumps({"phase": "frozen size plan passed", "predicted_archive_bytes": predicted,
                      "required_maximum_bytes": LIMIT, "input_files": len(initial["files"]),
                      "historical_files_verified_before_reuse": len(historical),
                      "unchanged_direct_compressed_sizes_reused_for_planning": reused_size_estimates,
                      "new_snapshot_or_bundle_file_created_by_writer": False,
                      "prepared_text_bundle_files": len(text),
                      "reused_text_active_files": len(active),
                      "reused_text_superseded_files": len(old_text) - len(active)}), flush=True)
    with archive.open("xb") as output:
        with zipfile.ZipFile(LimitedFile(output), "w", allowZip64=False) as package:
            for number, row in enumerate(direct, 1):
                amount = write_member(package, root, row, stored=row["path"] in stored_transports,
                                      external_source=external_encoding if row["path"] == TEXT_BUNDLE_PATH else None)
                require(amount == compression_plan[row["path"]],
                        "Compressed-size prediction changed; partial archive retained: " + row["path"])
                if number % 500 == 0:
                    print(json.dumps({"phase": "direct files", "written": number,
                                      "total": len(direct)}), flush=True)
            info = zip_info("PACKAGE_MANIFEST.json", len(manifest_raw), 0o644, zipfile.ZIP_LZMA)
            package.writestr(info, manifest_raw)
            require(info.compress_size == manifest_compressed, "Manifest compressed-size plan differs")
        output.flush()
        os.fsync(output.fileno())
    require(archive.stat().st_size == predicted, "Closed ZIP size differs from complete frozen size plan")
    final = census(root)
    require(final == initial, "Complete post-close frozen-tree census differs; archive must not be published")
    require(file_identity(baseline_archive) == (BASELINE["archive_bytes"], BASELINE["archive_sha256"]),
            "Preserved CP24 archive changed during construction")
    require(file_identity(external_encoding) == (text_bundle["bytes"], text_bundle["sha256"])
            and stat.S_IMODE(external_encoding.stat().st_mode) == text_bundle["mode"],
            "External encoding changed during construction")
    size, sha = file_identity(archive)
    result = {"construction_started_utc": started, "construction_completed_utc": utc(),
              "archive": str(archive), "bytes": size, "sha256": sha,
              "manifest_sha256": hashlib.sha256(manifest_raw).hexdigest(),
              "headroom_bytes": 536870912 - size, "required_headroom_bytes": 1048576,
              "completion_status": completion, "nonempty_logical_files": len(files),
              "empty_files": len(empties), "historical_files": len(historical),
              "direct_zip_files": len(direct),
              "logical_direct_zip_files": len(direct) - 1,
              "transport_only_files": 1,
              "retained_member_alias_count": len(aliases),
              "retained_member_alias_bytes": sum(row["bytes"] for row in aliases.values()),
              "text_bundle_files": len(text), "text_bundle_bytes": text_bundle["bytes"],
              "reused_text_active_files": len(active),
              "reused_text_superseded_files": len(old_text) - len(active),
              "all_three_transports_retained_exactly": True,
              "complete_pre_post_census_equality": True,
              "complete_input_census_sha256": canonical_digest(initial),
              "baseline_archive_still_exact": True, "no_previous_zip_modified": True,
              "no_full_snapshot_or_writer_intermediate_bundle": True,
              "prepared_current_text_transport_retained_exactly": True,
              "independent_verification_required_before_save": True,
              "record_scope": "Returned after complete frozen-tree verification; no post-checkpoint receipt was inserted into its own input tree."}
    print(json.dumps(result, ensure_ascii=False, indent=2), flush=True)


if __name__ == "__main__":
    main()
