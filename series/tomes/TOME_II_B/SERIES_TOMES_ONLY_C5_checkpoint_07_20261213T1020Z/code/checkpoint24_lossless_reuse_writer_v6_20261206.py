"""New checkpoint24 version6 writer: exact CP22 historical transport plus frozen text.

The actual restored CP22 ZIP and canonical manifest are the baseline.
Only its historical tar.xz is reused byte-for-byte. The second transport is
the current-text bundle created once by the standalone root-authorized v6
preparer. CP23 and its progress transport are unavailable and are not assumed.
This writer checks the complete text selection and its pre-preparation census.

Run only after root authorizes the concrete destination and all writers pause.
No old ZIP is uploaded, replaced, renamed or deleted. A failed new partial ZIP
remains at its exclusive destination. The freeze receipt must be an existing
in-tree JSON with checkpoint24, authorized_by root, workers_paused true and
the exact archive path. The sole generated PACKAGE_MANIFEST.json is inside
the new archive; root installs it only after independent verification. Every
original CP22 path and every actual current file/directory, byte and mode is
retained. All prior v1-v5 source bodies remain untouched.
"""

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
FORMAT = "tome-full-lossless-checkpoint-v6"
SOURCE_ROOTS = (
    Path("/workspace/scratch/5bf771930fc0/source"),
    Path("/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_001/extracted"),
)
HISTORY_PATH = "records/history/CHECKPOINT24_CP22_BASELINE_V5_20261206/PACKAGE_MANIFEST_CHECKPOINT22.json"
BASELINE = {
    "checkpoint": 22,
    "archive_bytes": 533001452,
    "archive_sha256": "2bed3458b7cf7b659fb975e9d9ed0823a3b8302e0366cfd8d1e395f732d30f24",
    "manifest_sha256": "32e055ae01186ab4b52e28be76fd4121b119083548be81c15dced4bfe86e50f5",
    "manifest_history_path": "records/history/CHECKPOINT24_CP22_BASELINE_V5_20261206/PACKAGE_MANIFEST_CHECKPOINT22.json",
    "historical_bundle_sha256": "1bca1c223bc4cf0e6f221bf80c41a5a31ee478bdbacbe7635552ce520a405a54"
}


TEXT_BUNDLE_PATH = "records/TEXT_ASSETS_CP24_V6.tar.xz"
TEXT_INDEX_PATH = "records/CHECKPOINT24_TEXT_ASSET_BUNDLE_INDEX_V6_20261206.json"
TEXT_INDEX_FORMAT = "tome-checkpoint24-text-assets-v6"
TEXT_PREPARER_PATH = "code/checkpoint24_text_bundle_prepare_v6_20261206.py"
TEXT_SUFFIXES = frozenset({".tsv", ".json", ".jsonl", ".md", ".tex", ".bib", ".txt", ".log", ".csv", ".patch", ".py", ".sh", ".sty", ".cls", ".aux", ".toc", ".out", ".bbl", ".blg", ".fls", ".fdb_latexmk", ".yaml", ".yml", ".part", ".js", ".diff", ".bst", ".sha256", ".list", ".stderr"})


def text_eligible(name, row, covered, excluded):
    return (row["bytes"] > 0 and name not in covered and name not in excluded
            and not name.startswith("code/checkpoint24_")
            and not name.startswith("records/CHECKPOINT24_")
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


def write_member(package, root, row, stored=False):
    compression = zipfile.ZIP_STORED if stored else zipfile.ZIP_LZMA
    info = zip_info(row["path"], row["bytes"], row["mode"], compression)
    value = hashlib.sha256()
    count = 0
    with (root / row["path"]).open("rb") as source, package.open(info, "w") as target:
        while True:
            block = source.read(BLOCK)
            if not block:
                break
            target.write(block)
            value.update(block)
            count += len(block)
    require((count, value.hexdigest()) == (row["bytes"], row["sha256"]),
            "Frozen member changed while copied: " + row["path"])
    return info.compress_size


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
    require(archive.name == "TOME_II_B_checkpoint_24.zip", "Unexpected checkpoint archive name")
    require(not archive.is_relative_to(root) and archive != baseline_archive,
            "Archive must be outside the frozen deliverables and distinct from prior ZIP")
    require(not archive.exists(), "Refuse to replace an existing ZIP")
    require(archive.parent.is_dir(), "Concrete destination directory must already exist")
    require(freeze_path.is_relative_to(root) and freeze_path.is_file(),
            "Freeze receipt must already be an in-tree authored record")
    freeze = json.loads(freeze_path.read_bytes())
    require(freeze.get("checkpoint") == 24 and freeze.get("authorized_by") == "root"
            and freeze.get("workers_paused") is True
            and Path(freeze["archive"]).resolve() == archive, "Missing concrete root freeze authorization")
    started = utc()
    require(file_identity(baseline_archive)
            == (BASELINE["archive_bytes"], BASELINE["archive_sha256"]),
            "Exact restored CP22 archive identity differs")
    prior_raw = (root / "PACKAGE_MANIFEST.json").read_bytes()
    require(hashlib.sha256(prior_raw).hexdigest() == BASELINE["manifest_sha256"],
            "Working prior manifest is not the exact restored CP22 manifest")
    require((root / HISTORY_PATH).read_bytes() == prior_raw,
            "Exact retained prior-manifest history copy is absent or different")
    prior = json.loads(prior_raw)
    require(prior["checkpoint"] == 22 and prior["format"] == "tome-full-lossless-checkpoint-v2"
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
    require(set(old_rows) <= set(by_path), "An original CP22 file path is missing")
    require({row["path"] for row in prior["directories"]} <= {row["path"] for row in initial["directories"]},
            "An original CP22 directory path is missing")
    for name, row in historical.items():
        require(all(by_path[name][key] == row[key] for key in ("bytes", "sha256", "mode")),
                "Historical member bytes or mode changed; exact transport reuse forbidden: " + name)
    bundle = dict(prior["historical_asset_bundle"])
    require(bundle["sha256"] == BASELINE["historical_bundle_sha256"]
            and all(by_path[bundle["path"]][key] == bundle[key] for key in ("bytes", "sha256")),
            "Historical transport identity differs")
    bundle["reuse"] = "Exact CP22 historical compressed bytes retained once as ZIP_STORED; every covered current path/size/SHA256/mode checked before reuse."
    require(freeze.get("authorize_text_bundle_preparation") is True
            and freeze.get("text_bundle_outputs") == [TEXT_BUNDLE_PATH, TEXT_INDEX_PATH],
            "Frozen authorization does not cover the exact prepared text outputs")
    text_index_raw = (root / TEXT_INDEX_PATH).read_bytes()
    text_index = json.loads(text_index_raw)
    require(text_index.get("format") == TEXT_INDEX_FORMAT and text_index.get("checkpoint") == 24
            and text_index.get("baseline_checkpoint") == 22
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
    require(text_bundle["path"] == TEXT_BUNDLE_PATH and text_bundle["mode"] == 0o644
            and all(by_path[TEXT_BUNDLE_PATH][key] == text_bundle[key]
                    for key in ("bytes", "sha256", "mode")), "Prepared text transport differs")
    text = {row["path"]: row for row in text_index["files"]}
    covered = set(historical)
    excluded = {"PACKAGE_MANIFEST.json", HISTORY_PATH, TEXT_BUNDLE_PATH, TEXT_INDEX_PATH,
                bundle["path"], freeze_name}
    selected = {name for name, row in by_path.items() if text_eligible(name, row, covered, excluded)}
    require(len(text) == len(text_index["files"]) == text_bundle["files"] and text
            and set(text) == selected, "Text selection is incomplete, duplicate, or broadened")
    require(text_index["selection_policy"] == {
                "eligible_suffixes": sorted(TEXT_SUFFIXES), "excluded_exact_paths": sorted(excluded),
                "excluded_prefixes": ["code/checkpoint24_", "records/CHECKPOINT24_"],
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
                                   if row["path"] not in {TEXT_BUNDLE_PATH, TEXT_INDEX_PATH}],
                         "directories": initial["directories"]}
    require(canonical_digest(preparation_input) == text_index["preparation_input_census_sha256"]
            and len(preparation_input["files"]) == text_index["preparation_input_files"],
            "Frozen tree changed after text preparation beyond the exact two outputs")
    stored_transports = {bundle["path"], text_bundle["path"]}
    require(len(stored_transports) == 2, "Transport paths overlap")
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
                          "text_asset_bundle" if row["path"] in text else "zip_member")
        if row["bytes"]:
            files.append(row)
        else:
            row["reason"] = "Exact current empty file retained as an explicit zero-byte ZIP member and restoration metadata."
            empties.append(row)
    completion = (root / "REPORT.md").read_text().splitlines()[0]
    require(completion == "INCOMPLETE", "Unexpected report completion status")
    changed = [{"path": name, "baseline_sha256": old_rows[name]["sha256"],
                "current_sha256": by_path[name]["sha256"]}
               for name in sorted(old_rows)
               if (by_path[name]["bytes"], by_path[name]["sha256"])
               != (old_rows[name]["bytes"], old_rows[name]["sha256"])]
    manifest = {
        "format": FORMAT, "created_utc": utc(), "checkpoint": 24,
        "completion_status": completion, "source_root_required": True,
        "preserved_baseline": BASELINE,
        "superseded_prior_transport_description": {
            "path": "PACKAGE_MANIFEST.json", "sha256": BASELINE["manifest_sha256"],
            "retained_exactly_at": HISTORY_PATH,
            "reason": "Canonical transport manifest superseded; exact prior bytes retained as history."},
        "historical_asset_bundle": bundle,
        "text_asset_bundle": text_bundle,
        "compression": "Direct current bytes use ZIP/LZMA. Two tar.xz transports are stored once without recompression: exact CP22 historical bytes and the root-frozen current text bundle. Every logical member remains separately indexed.",
        "restoration": "Extract the outer ZIP, then run python code/checkpoint24_lossless_verify_v6_20261206.py restore-extracted .; existing different files are refused.",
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
        "writer_provenance": "New CP24 version6 is grounded in the actual restored CP22 archive and manifest. One exact historical transport and one newly prepared explicit 4 MiB NORMAL/BT4 current-text transport are used. CP23/progress reuse is not claimed. All retained v1-v5 implementations and the original CP22 archive remain untouched.",
        "directories": initial["directories"],
        "empty_generated_auxiliaries_represented_by_metadata": empties,
        "files": files,
    }
    manifest_raw = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    direct = [row for row in files + empties if row["storage"] == "zip_member"]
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
                      "prepared_text_bundle_files": len(text)}), flush=True)
    with archive.open("xb") as output:
        with zipfile.ZipFile(LimitedFile(output), "w", allowZip64=False) as package:
            for number, row in enumerate(direct, 1):
                amount = write_member(package, root, row, stored=row["path"] in stored_transports)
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
            "Preserved CP22 archive changed during construction")
    size, sha = file_identity(archive)
    result = {"construction_started_utc": started, "construction_completed_utc": utc(),
              "archive": str(archive), "bytes": size, "sha256": sha,
              "manifest_sha256": hashlib.sha256(manifest_raw).hexdigest(),
              "headroom_bytes": 536870912 - size, "required_headroom_bytes": 1048576,
              "completion_status": completion, "nonempty_logical_files": len(files),
              "empty_files": len(empties), "historical_files": len(historical),
              "direct_zip_files": len(direct),
              "text_bundle_files": len(text), "text_bundle_bytes": text_bundle["bytes"],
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
