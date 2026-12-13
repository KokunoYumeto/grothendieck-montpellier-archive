"""Independent bounded-memory checkpoint24 v5 verification and exact restoration.

This new version adapts the retained v4 verifier without importing its writer
or preparer. It binds the actual CP22 baseline, one exact historical tar/XZ
transport, and one newly prepared current-text tar/XZ transport. All logical
payloads, current modes and directories, old CP22 paths, and both complete
streams are checked. Full verification requires the frozen input tree and
both supplied-source trees. No unavailable intermediate checkpoint is needed.

Root alone runs verify while the full input tree remains frozen. After
ordinary ZIP extraction, restore-extracted recreates the exact logical tree
without the original source trees; that restoration is explicitly distinct
from full frozen-tree and supplied-source verification. Preparation of this
code does not execute either mode.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import io
import json
import lzma
import os
from pathlib import Path, PurePosixPath
import stat
import tarfile
import tempfile
import zipfile


FORMAT = "tome-full-lossless-checkpoint-v5"
PREFIX = "TOME_II_B/"
MAX_ARCHIVE_BYTES = 536870912 - 1048576
BLOCK = 1024 * 1024
BASELINE = {
    "checkpoint": 22,
    "archive_bytes": 533001452,
    "archive_sha256": "2bed3458b7cf7b659fb975e9d9ed0823a3b8302e0366cfd8d1e395f732d30f24",
    "manifest_sha256": "32e055ae01186ab4b52e28be76fd4121b119083548be81c15dced4bfe86e50f5",
    "manifest_history_path": "records/history/CHECKPOINT24_CP22_BASELINE_V5_20261206/PACKAGE_MANIFEST_CHECKPOINT22.json",
    "historical_bundle_sha256": "1bca1c223bc4cf0e6f221bf80c41a5a31ee478bdbacbe7635552ce520a405a54"
}



HISTORY_PATH = "records/history/CHECKPOINT24_CP22_BASELINE_V5_20261206/PACKAGE_MANIFEST_CHECKPOINT22.json"
HISTORICAL_BUNDLE_PATH = "records/HISTORICAL_ASSETS.tar.xz"
HISTORICAL_BUNDLE_BYTES = 475161648
HISTORICAL_BUNDLE_FILES = 2438
HISTORICAL_ORIGINAL_BYTES = 946746627
SOURCE_ROOTS = (
    Path("/workspace/scratch/5bf771930fc0/source"),
    Path("/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_001/extracted"),
)
SOURCE_EXCLUSION_POLICY = "No unchanged supplied source, prior checkpoint ZIP, or raw external-paper copy is introduced. All current nonempty bytes were checked against both supplied-source trees."


TEXT_BUNDLE_PATH = "records/TEXT_ASSETS_CP24_V5.tar.xz"
TEXT_INDEX_PATH = "records/CHECKPOINT24_TEXT_ASSET_BUNDLE_INDEX_V5_20261206.json"
TEXT_INDEX_FORMAT = "tome-checkpoint24-text-assets-v5"
TEXT_PREPARER_PATH = "code/checkpoint24_text_bundle_prepare_v5_20261206.py"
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
    path = PurePosixPath(name)
    require(not path.is_absolute() and ".." not in path.parts
            and path.as_posix() == name and name != ".",
            "Unsafe or noncanonical relative path: " + repr(name))
    return name


def digest(stream):
    value = hashlib.sha256()
    size = 0
    while True:
        block = stream.read(BLOCK)
        if not block:
            return size, value.hexdigest()
        value.update(block)
        size += len(block)


def file_digest(path):
    with path.open("rb") as stream:
        return digest(stream)


def canonical_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    separators=(",", ":")).encode()).hexdigest()


class StrictXZ:
    """One XZ stream; bounded output and no silently ignored trailing data."""

    def __init__(self, raw):
        self.raw = raw
        self.decoder = lzma.LZMADecompressor(format=lzma.FORMAT_XZ,
                                          memlimit=256 * 1024 * 1024)
        self.raw_digest = hashlib.sha256()
        self.raw_bytes = 0
        self.decoded_bytes = 0
        self.finished = False

    def read(self, size):
        require(size > 0, "Bounded positive XZ read required")
        if self.finished:
            return b""
        if self.decoder.eof:
            require(not self.decoder.unused_data, "Bytes follow the XZ stream")
            extra = self.raw.read(BLOCK)
            require(not extra, "Additional data/stream after the XZ footer")
            self.finished = True
            return b""
        while True:
            if self.decoder.needs_input:
                encoded = self.raw.read(BLOCK)
                require(encoded, "XZ ended before its validated stream footer")
                self.raw_digest.update(encoded)
                self.raw_bytes += len(encoded)
            else:
                encoded = b""
            decoded = self.decoder.decompress(encoded, max_length=min(size, BLOCK))
            self.decoded_bytes += len(decoded)
            if self.decoder.eof:
                require(not self.decoder.unused_data, "Bytes follow the XZ stream")
            if decoded:
                return decoded
            if self.decoder.eof:
                return self.read(size)


def exactly(stream, size):
    blocks = []
    left = size
    while left:
        block = stream.read(min(left, BLOCK))
        require(block, "Truncated tar data")
        blocks.append(block)
        left -= len(block)
    return b"".join(blocks)


def parse_pax(data):
    fields = {}
    offset = 0
    while offset < len(data):
        space = data.find(b" ", offset)
        require(space > offset, "Malformed PAX length")
        count = int(data[offset:space])
        require(count > space - offset + 2 and offset + count <= len(data),
                "Invalid PAX record length")
        record = data[space + 1:offset + count]
        require(record.endswith(b"\n") and b"=" in record, "Malformed PAX record")
        key, value = record[:-1].split(b"=", 1)
        key = key.decode("utf-8")
        require(key not in fields and key != "linkpath", "Duplicate/unsafe PAX key")
        fields[key] = value.decode("utf-8")
        offset += count
    require(offset == len(data), "PAX bytes remain")
    return fields


def ensure_destination(root, relative):
    safe_name(relative)
    root = root.resolve()
    target = root / relative
    current = root
    for part in PurePosixPath(relative).parts[:-1]:
        current = current / part
        require(not current.is_symlink(), "Symlink parent in restore destination")
        if current.exists():
            require(current.is_dir(), "Non-directory restore parent")
        else:
            current.mkdir()
    require(not target.is_symlink(), "Symlink restore target")
    require(target.resolve().is_relative_to(root), "Escaping restore target")
    return target


def verify_bundle(raw, bundle, expected, restore_root=None, require_tar_modes=False):
    """Parse all tar blocks ourselves, so buffered tar tails cannot be skipped."""
    decoded = StrictXZ(raw)
    seen = set()
    pending = None
    restored = 0
    retained = 0
    while True:
        header = exactly(decoded, 512)
        if not header.strip(b"\0"):
            require(pending is None, "Unconsumed PAX header at tar EOF")
            require(not exactly(decoded, 512).strip(b"\0"), "Incomplete tar end marker")
            while True:
                tail = decoded.read(BLOCK)
                if not tail:
                    break
                require(not tail.strip(b"\0"), "Nonzero hidden tar data after end marker")
            require(decoded.decoded_bytes % 512 == 0, "Unaligned tar trailing padding")
            break
        member = tarfile.TarInfo.frombuf(header, "utf-8", "strict")
        require(member.size >= 0, "Negative tar member size")
        if member.type == tarfile.XHDTYPE:
            require(pending is None and member.size <= BLOCK,
                    "Repeated or oversized local PAX header")
            pending = parse_pax(exactly(decoded, member.size))
            padding = exactly(decoded, (-member.size) % 512)
            require(not padding.strip(b"\0"), "Nonzero PAX padding")
            continue
        require(member.type in (tarfile.REGTYPE, tarfile.AREGTYPE),
                "Nonregular tar member: " + member.name)
        fields = pending or {}
        pending = None
        name = safe_name(fields.get("path", member.name))
        size = int(fields.get("size", member.size))
        require(name in expected and name not in seen,
                "Unlisted or duplicate tar member: " + name)
        row = expected[name]
        if require_tar_modes:
            require(member.mode == row["mode"], "Supplemental tar mode differs: " + name)
        require(size == row["bytes"], "Tar size differs: " + name)
        require(not name.lower().endswith(".zip"), "Nested ZIP in tar")
        seen.add(name)
        target = None
        output = None
        temporary = None
        if restore_root is not None:
            target = ensure_destination(restore_root, name)
            if target.exists():
                require(target.is_file() and file_digest(target)
                        == (row["bytes"], row["sha256"]),
                        "Existing different restore file: " + name)
                retained += 1
            else:
                descriptor, temporary_name = tempfile.mkstemp(prefix=".checkpoint24-restore-", dir=target.parent)
                temporary = Path(temporary_name)
                output = os.fdopen(descriptor, "wb")
                restored += 1
        value = hashlib.sha256()
        left = size
        try:
            while left:
                block = decoded.read(min(left, BLOCK))
                require(block, "Truncated tar payload: " + name)
                left -= len(block)
                value.update(block)
                if output is not None:
                    output.write(block)
            if output is not None:
                output.flush()
                os.fsync(output.fileno())
                output.close()
                output = None
            require(value.hexdigest() == row["sha256"], "Tar SHA256 differs: " + name)
            padding = exactly(decoded, (-size) % 512)
            require(not padding.strip(b"\0"), "Nonzero tar member padding")
            if temporary is not None:
                temporary.chmod(row.get("mode", 0o644))
                # Atomic publication without replacing any pre-existing target.
                try:
                    os.link(temporary, target)
                except FileExistsError:
                    require(not target.is_symlink() and target.is_file()
                            and file_digest(target) == (row["bytes"], row["sha256"]),
                            "Different target appeared during restore: " + name)
            if target is not None:
                target.chmod(row.get("mode", 0o644))
        finally:
            if output is not None:
                output.close()
            if temporary is not None:
                temporary.unlink(missing_ok=True)
    require(seen == set(expected), "Missing historical tar members")
    require(decoded.finished and decoded.decoder.eof, "XZ stream EOF not validated")
    require(decoded.raw_bytes == bundle["bytes"]
            and decoded.raw_digest.hexdigest() == bundle["sha256"],
            "Historical compressed transport identity differs")
    require(len(seen) == bundle["files"]
            and sum(row["bytes"] for row in expected.values()) == bundle["original_bytes"],
            "Historical manifest aggregate differs")
    return {"files": len(seen), "created": restored, "retained": retained,
            "compressed_bytes": decoded.raw_bytes, "decoded_tar_bytes": decoded.decoded_bytes,
            "complete_xz_footer_and_eof": True, "all_tar_bytes_accounted_for": True}


def validate_source_summary(manifest):
    require(manifest.get("source_root_required") is True,
            "Supplied-source exclusion requirement is missing")
    check = manifest["source_exclusion_verification"]
    require(check.get("nonempty_collisions") == 0
            and check.get("required_tool_or_style_files_dropped") == 0
            and check.get("documented_exact_exceptions_applied") == []
            and check.get("policy") == SOURCE_EXCLUSION_POLICY,
            "Source-exclusion policy was weakened or broadened")
    declared = check.get("trees")
    require(isinstance(declared, list) and len(declared) == 2,
            "Both exact supplied-source census records are required")
    require({row.get("root") for row in declared}
            == {str(path.resolve()) for path in SOURCE_ROOTS},
            "Unexpected or duplicate supplied-source root")
    for row in declared:
        require(isinstance(row.get("files_checked"), int)
                and row["files_checked"] > 0
                and isinstance(row.get("ordered_path_size_sha256_census_sha256"), str)
                and len(row["ordered_path_size_sha256_census_sha256"]) == 64
                and all(c in "0123456789abcdef"
                        for c in row["ordered_path_size_sha256_census_sha256"]),
                "Invalid supplied-source census record")
    require(isinstance(check.get("distinct_source_hashes"), int)
            and check["distinct_source_hashes"] > 0,
            "Invalid distinct supplied-source hash count")
    return check

def validate_prior(prior, manifest, rows):
    require(prior.get("checkpoint") == 22
            and prior.get("format") == "tome-full-lossless-checkpoint-v2"
            and prior.get("completion_status") == "INCOMPLETE",
            "Retained baseline is not the exact CP22 manifest schema")
    old_list = prior["files"] + prior["empty_generated_auxiliaries_represented_by_metadata"]
    old = {row["path"]: row for row in old_list}
    require(len(old) == len(old_list) and set(old) <= set(rows),
            "An original CP22 logical path is missing or duplicated")
    require({row["path"] for row in prior["directories"]}
            <= {row["path"] for row in manifest["directories"]},
            "An original CP22 directory path is missing")
    expected_historical = {name: tuple(row[key] for key in ("bytes", "sha256", "mode"))
                           for name, row in old.items()
                           if row["storage"] == "historical_asset_bundle"}
    current_historical = {name: tuple(row[key] for key in ("bytes", "sha256", "mode"))
                          for name, row in rows.items()
                          if row["storage"] == "historical_asset_bundle"}
    require(current_historical == expected_historical,
            "Original historical payload bytes, hashes, or logical modes changed")
    for key in ("path", "bytes", "sha256", "files", "original_bytes"):
        require(manifest["historical_asset_bundle"][key]
                == prior["historical_asset_bundle"][key],
                "Reused historical transport metadata differs: " + key)
    retention = manifest["baseline_path_retention"]
    changed = [{"path": name, "baseline_sha256": old[name]["sha256"],
                "current_sha256": rows[name]["sha256"]}
               for name in sorted(old)
               if (rows[name]["bytes"], rows[name]["sha256"])
               != (old[name]["bytes"], old[name]["sha256"])]
    require(retention.get("all_original_nonempty_paths_present") == len(prior["files"])
            and retention.get("all_original_empty_paths_present")
            == len(prior["empty_generated_auxiliaries_represented_by_metadata"])
            and retention.get("current_changed_baseline_files") == changed,
            "CP22 path-retention counts or changed-file record differs")
    return current_historical

def source_census(trees):
    require(trees is not None, "Both supplied-source roots are required for full verification")
    trees = list(trees)
    require(len(trees) == 2 and {path.resolve() for path in trees}
            == {path.resolve() for path in SOURCE_ROOTS},
            "Both exact original and SOURCE001 overlay source trees are required")
    hashes = set()
    summaries = []
    for tree in trees:
        require(tree.is_dir() and not tree.is_symlink(),
                "Missing or symlinked supplied-source tree: " + str(tree))
        aggregate = hashlib.sha256()
        count = 0
        for path in sorted(tree.rglob("*")):
            require(not path.is_symlink(), "Symlink in supplied-source census: " + str(path))
            if path.is_dir():
                continue
            require(path.is_file(), "Nonregular supplied-source object: " + str(path))
            before = path.stat()
            size, sha = file_digest(path)
            after = path.stat()
            require((before.st_size, before.st_mtime_ns, before.st_ino)
                    == (after.st_size, after.st_mtime_ns, after.st_ino),
                    "Supplied-source file changed during independent read: " + str(path))
            hashes.add(sha)
            record = [path.relative_to(tree).as_posix(), size, sha]
            aggregate.update(json.dumps(record, ensure_ascii=False,
                                        separators=(",", ":")).encode() + b"\n")
            count += 1
        summaries.append({"root": str(tree.resolve()), "files_checked": count,
                          "ordered_path_size_sha256_census_sha256": aggregate.hexdigest()})
    return hashes, summaries

def verify_source_exclusion(manifest, rows, source_roots):
    declared = validate_source_summary(manifest)
    hashes, actual = source_census(source_roots)
    require(sorted(actual, key=lambda row: row["root"])
            == sorted(declared["trees"], key=lambda row: row["root"])
            and len(hashes) == declared["distinct_source_hashes"],
            "Independent supplied-source census differs from the writer record")
    collisions = sorted(name for name, row in rows.items()
                        if row["bytes"] and row["sha256"] in hashes)
    require(not collisions,
            "Unchanged supplied-source bytes found in logical payloads: " + repr(collisions))
    return {"trees": actual, "distinct_source_hashes": len(hashes),
            "nonempty_collisions": 0, "required_tool_or_style_files_dropped": 0,
            "documented_exact_exceptions_applied": [],
            "method": "Fresh independent reads of both exact supplied-source trees; no writer imports."}


def validate_manifest(manifest, baseline=BASELINE):
    require(manifest.get("format") == FORMAT and manifest.get("checkpoint") == 24,
            "Unexpected checkpoint manifest format or identity")
    require(manifest.get("completion_status") == "INCOMPLETE", "Unexpected completion status")
    require(manifest.get("preserved_baseline") == baseline,
            "Exact CP22 baseline provenance differs")
    require("progress_review_asset_bundle" not in manifest,
            "Unavailable intermediate transport must not be declared")
    rows = manifest["files"] + manifest["empty_generated_auxiliaries_represented_by_metadata"]
    by_path = {}
    for row in rows:
        name = safe_name(row["path"])
        require(name not in by_path and name != "PACKAGE_MANIFEST.json",
                "Duplicate or self-indexed manifest path")
        require(isinstance(row["bytes"], int) and row["bytes"] >= 0,
                "Invalid manifest file size")
        require(len(row["sha256"]) == 64
                and all(c in "0123456789abcdef" for c in row["sha256"]),
                "Invalid SHA256")
        require(row["storage"] in ("zip_member", "historical_asset_bundle", "text_asset_bundle"),
                "Unsupported storage class")
        require(not name.lower().endswith(".zip"), "Nested ZIP manifest path")
        require(isinstance(row.get("mode"), int) and 0 <= row["mode"] <= 0o7777,
                "Invalid manifest file mode")
        by_path[name] = row
    empties = manifest["empty_generated_auxiliaries_represented_by_metadata"]
    for row in empties:
        require(row["bytes"] == 0 and row["sha256"] == hashlib.sha256(b"").hexdigest()
                and row["storage"] == "zip_member", "Invalid exact empty-file representation")
    require(all(row["bytes"] > 0 for row in manifest["files"]),
            "Nonempty file census contains an empty file")
    bundle = manifest["historical_asset_bundle"]
    require(bundle["path"] == HISTORICAL_BUNDLE_PATH
            and bundle["bytes"] == HISTORICAL_BUNDLE_BYTES
            and bundle["files"] == HISTORICAL_BUNDLE_FILES
            and bundle["original_bytes"] == HISTORICAL_ORIGINAL_BYTES
            and bundle["sha256"] == baseline["historical_bundle_sha256"],
            "Historical transport CP22 identity or aggregate differs")
    require(bundle["path"] in by_path and by_path[bundle["path"]]["storage"] == "zip_member"
            and all(by_path[bundle["path"]][key] == bundle[key] for key in ("bytes", "sha256")),
            "Retained transport is not exactly indexed once")
    text = manifest["text_asset_bundle"]
    require(text["path"] == TEXT_BUNDLE_PATH and text["index_path"] == TEXT_INDEX_PATH
            and text["mode"] == 0o644 and text["path"] != bundle["path"],
            "Text transport path/mode differs or overlaps")
    require(text["path"] in by_path and by_path[text["path"]]["storage"] == "zip_member"
            and all(by_path[text["path"]][key] == text[key] for key in ("bytes", "sha256", "mode")),
            "Text transport is not exactly indexed once")
    require(text["index_path"] in by_path and by_path[text["index_path"]]["storage"] == "zip_member"
            and by_path[text["index_path"]]["sha256"] == text["index_sha256"],
            "Text index identity differs")
    history = baseline["manifest_history_path"]
    require(history == HISTORY_PATH and history in by_path
            and by_path[history]["sha256"] == baseline["manifest_sha256"]
            and by_path[history]["storage"] == "zip_member",
            "Original CP22 manifest history missing")
    exclusion = manifest["superseded_prior_transport_description"]
    require(exclusion == {"path": "PACKAGE_MANIFEST.json", "sha256": baseline["manifest_sha256"],
                          "retained_exactly_at": history,
                          "reason": "Canonical transport manifest superseded; exact prior bytes retained as history."},
            "Undeclared or broadened manifest exclusion")
    directories = manifest["directories"]
    names = [safe_name(row["path"]) for row in directories]
    require(len(names) == len(set(names)) and not (set(names) & set(by_path)),
            "Duplicate or conflicting directory identity")
    require(all(isinstance(row.get("mode"), int) and 0 <= row["mode"] <= 0o7777
                for row in directories), "Invalid directory mode")
    validate_source_summary(manifest)
    return by_path





def validate_text_index(index_raw, manifest, rows, prior):
    """Independently derive the complete eligible set and original frozen census."""
    bundle = manifest["text_asset_bundle"]
    require(hashlib.sha256(index_raw).hexdigest() == bundle["index_sha256"], "Text index SHA256 differs")
    index = json.loads(index_raw)
    require(index.get("format") == TEXT_INDEX_FORMAT and index.get("checkpoint") == 24
            and index.get("baseline_checkpoint") == 22
            and index.get("baseline_manifest_sha256") == BASELINE["manifest_sha256"],
            "Text index baseline provenance differs")
    expected = {name: row for name, row in rows.items() if row["storage"] == "text_asset_bundle"}
    indexed = {row["path"]: row for row in index["files"]}
    covered = {name for name, row in rows.items()
               if row["storage"] == "historical_asset_bundle"}
    freeze_name = manifest["snapshot"]["freeze_receipt"]
    require(freeze_name in rows and rows[freeze_name]["storage"] == "zip_member"
            and index.get("freeze_receipt") == freeze_name
            and index.get("freeze_receipt_sha256") == rows[freeze_name]["sha256"]
            == manifest["snapshot"]["freeze_receipt_sha256"], "Text freeze identity differs")
    require(index.get("preparer_path") == TEXT_PREPARER_PATH
            and TEXT_PREPARER_PATH in rows and rows[TEXT_PREPARER_PATH]["storage"] == "zip_member"
            and index.get("preparer_sha256") == rows[TEXT_PREPARER_PATH]["sha256"],
            "Text preparer identity differs")
    excluded = {"PACKAGE_MANIFEST.json", BASELINE["manifest_history_path"], TEXT_BUNDLE_PATH,
                TEXT_INDEX_PATH, prior["historical_asset_bundle"]["path"],
                freeze_name}
    eligible = {name for name, row in rows.items() if text_eligible(name, row, covered, excluded)}
    require(len(indexed) == len(index["files"]) == bundle["files"] and indexed
            and set(indexed) == set(expected) == eligible,
            "Incomplete, duplicate, or broadened text member census")
    require(index["selection_policy"] == {
                "eligible_suffixes": sorted(TEXT_SUFFIXES), "excluded_exact_paths": sorted(excluded),
                "excluded_prefixes": ["code/checkpoint24_", "records/CHECKPOINT24_"],
                "prior_covered_members_excluded": len(covered), "nonempty_only": True,
                "ordering": "suffix, descending byte count, path"}, "Text selection policy differs")
    require(index["files"] == sorted(index["files"],
                key=lambda row: (PurePosixPath(row["path"]).suffix.lower(), -row["bytes"], row["path"])),
            "Text index member order differs")
    for name, row in indexed.items():
        safe_name(name)
        require(all(row[key] == expected[name][key] for key in ("bytes", "sha256", "mode")),
                "Text index/manifest payload differs: " + name)
    require(sum(row["bytes"] for row in indexed.values()) == bundle["original_bytes"]
            and all(index["bundle"][key] == bundle[key]
                    for key in ("path", "bytes", "sha256", "mode", "files", "original_bytes")),
            "Text index aggregate/transport differs")
    before_files = [{key: row[key] for key in ("path", "bytes", "sha256", "mode")}
                    for name, row in rows.items() if name not in {TEXT_BUNDLE_PATH, TEXT_INDEX_PATH}]
    prior_file = dict(rows[BASELINE["manifest_history_path"]])
    prior_file["path"] = "PACKAGE_MANIFEST.json"
    before_files.append({key: prior_file[key] for key in ("path", "bytes", "sha256", "mode")})
    before_files.sort(key=lambda row: PurePosixPath(row["path"]))
    before = {"files": before_files, "directories": manifest["directories"]}
    require(canonical_digest(before) == index["preparation_input_census_sha256"]
            and len(before_files) == index["preparation_input_files"],
            "Reconstructed pre-preparation census differs")
    return expected


def census(root):
    files = []
    directories = []
    for target in sorted(root.rglob("*")):
        require(not target.is_symlink(), "Frozen tree contains a symlink: " + str(target))
        relative = safe_name(target.relative_to(root).as_posix())
        mode = stat.S_IMODE(target.stat().st_mode)
        if target.is_dir():
            directories.append({"path": relative, "mode": mode})
        else:
            require(target.is_file(), "Nonregular frozen-tree object")
            size, sha = file_digest(target)
            files.append({"path": relative, "bytes": size, "sha256": sha, "mode": mode})
    return {"files": files, "directories": directories}


def compare_frozen_root(root, manifest):
    actual = census(root.resolve())
    require(canonical_digest(actual) == manifest["snapshot"]["complete_input_census_sha256"],
            "Independent frozen-tree census differs from the construction input")
    expected = {row["path"]: {key: row[key] for key in ("path", "bytes", "sha256", "mode")}
                for row in manifest["files"] + manifest["empty_generated_auxiliaries_represented_by_metadata"]}
    prior = dict(expected[manifest["preserved_baseline"]["manifest_history_path"]])
    prior["path"] = "PACKAGE_MANIFEST.json"
    expected[prior["path"]] = prior
    require({row["path"]: row for row in actual["files"]} == expected,
            "Current files do not equal exact retained files plus superseded manifest")
    require(actual["directories"] == manifest["directories"], "Frozen directory census differs")
    return {"files": len(actual["files"]), "directories": len(actual["directories"]),
            "census_sha256": canonical_digest(actual), "all_paths_sizes_sha256_and_modes": "passed"}


def verify_archive(archive, expected_sha=None, frozen_root=None, baseline=BASELINE,
                   source_roots=None):
    require(frozen_root is not None and frozen_root.is_dir(),
            "A real frozen input tree is mandatory for full verification")
    require(source_roots is not None, "Both supplied-source trees are mandatory")
    before = archive.stat()
    outer_size, outer_sha = file_digest(archive)
    require(outer_size <= MAX_ARCHIVE_BYTES, "Archive lacks required 1 MiB headroom")
    require(expected_sha is not None and outer_sha == expected_sha,
            "Expected outer SHA256 is required and must match the writer result")
    with zipfile.ZipFile(archive) as package:
        infos = package.infolist()
        names = [entry.filename for entry in infos]
        require(len(names) == len(set(names)), "Duplicate ZIP members")
        for info in infos:
            require(info.filename.startswith(PREFIX), "Unexpected ZIP root")
            safe_name(info.filename[len(PREFIX):])
            mode = (info.external_attr >> 16) & 0xFFFF
            require(not info.is_dir() and not stat.S_ISLNK(mode)
                    and (stat.S_IFMT(mode) in (0, stat.S_IFREG)), "Nonregular ZIP member")
            require(not info.flag_bits & 1, "Encrypted ZIP member")
            require(info.compress_type in (zipfile.ZIP_STORED, zipfile.ZIP_LZMA),
                    "Unexpected ZIP compression")
            require(not info.filename.lower().endswith(".zip"), "Nested ZIP member")
        require(package.getinfo(PREFIX + "PACKAGE_MANIFEST.json").file_size <= 32 * BLOCK,
                "Unexpectedly large authoritative manifest")
        manifest_raw = package.read(PREFIX + "PACKAGE_MANIFEST.json")
        manifest = json.loads(manifest_raw)
        rows = validate_manifest(manifest, baseline)
        direct = {name: row for name, row in rows.items() if row["storage"] == "zip_member"}
        historical = {name: row for name, row in rows.items()
                      if row["storage"] == "historical_asset_bundle"}
        expected_names = {PREFIX + name for name in direct} | {PREFIX + "PACKAGE_MANIFEST.json"}
        require(set(names) == expected_names, "Unlisted or missing outer ZIP members")
        bundle = manifest["historical_asset_bundle"]
        text_bundle = manifest["text_asset_bundle"]
        stored_transports = {bundle["path"], text_bundle["path"]}
        require(len(stored_transports) == 2, "Exactly two distinct transports are required")
        for name, row in direct.items():
            info = package.getinfo(PREFIX + name)
            require(info.file_size == row["bytes"], "ZIP declared size differs: " + name)
            require(stat.S_IMODE(info.external_attr >> 16) == row["mode"],
                    "ZIP member mode differs: " + name)
            if name in stored_transports:
                require(info.compress_type == zipfile.ZIP_STORED,
                        "Exact transport was recompressed")
                continue
            with package.open(info) as stream:
                require(digest(stream) == (row["bytes"], row["sha256"]),
                        "ZIP payload identity differs: " + name)
        prior_raw = package.read(PREFIX + baseline["manifest_history_path"])
        require(hashlib.sha256(prior_raw).hexdigest() == baseline["manifest_sha256"],
                "Retained original CP22 manifest bytes differ")
        prior = json.loads(prior_raw)
        validate_prior(prior, manifest, rows)
        text = validate_text_index(package.read(PREFIX + text_bundle["index_path"]),
                                   manifest, rows, prior)
        with package.open(PREFIX + bundle["path"]) as raw:
            bundle_result = verify_bundle(raw, bundle, historical)
        with package.open(PREFIX + text_bundle["path"]) as raw:
            text_result = verify_bundle(raw, text_bundle, text, require_tar_modes=True)
        require(len(rows) == len(direct) + len(historical) + len(text),
                "Logical file census is incomplete")
    frozen = compare_frozen_root(frozen_root, manifest)
    sources = verify_source_exclusion(manifest, rows, source_roots)
    after = archive.stat()
    require((before.st_size, before.st_mtime_ns, before.st_ino)
            == (after.st_size, after.st_mtime_ns, after.st_ino),
            "Archive changed during independent verification")
    return {"verified_at_utc": utc(), "archive": str(archive.resolve()), "bytes": outer_size,
            "sha256": outer_sha, "manifest_sha256": hashlib.sha256(manifest_raw).hexdigest(),
            "checkpoint": 24, "completion_status": manifest["completion_status"],
            "verification_scope": "Full archive, frozen input tree, and both supplied-source trees.",
            "nonempty_logical_files": len(manifest["files"]),
            "exact_empty_files": len(manifest["empty_generated_auxiliaries_represented_by_metadata"]),
            "direct_zip_files": len(direct), "historical_files": len(historical),
            "historical_transport": bundle_result,
            "text_bundle_files": len(text), "text_transport": text_result,
            "outer_zip_crc_and_exact_member_set": "passed by complete reads",
            "nested_zip_members": 0, "unlisted_or_missing_members": 0,
            "headroom_bytes": 536870912 - outer_size,
            "independent_frozen_tree_comparison": frozen,
            "independent_supplied_source_exclusion": sources,
            "method": "Independent ZIP reader, strict complete tar/XZ reader, fresh SHA256 for every logical file and transport; no writer or preparer imports."}


def restore_extracted(root, baseline=BASELINE):
    root = root.resolve()
    require(root.is_dir(), "Extracted root does not exist")
    manifest_raw = (root / "PACKAGE_MANIFEST.json").read_bytes()
    manifest_sha = hashlib.sha256(manifest_raw).hexdigest()
    manifest = json.loads(manifest_raw)
    rows = validate_manifest(manifest, baseline)
    bundle = manifest["historical_asset_bundle"]
    historical = {name: row for name, row in rows.items()
                  if row["storage"] == "historical_asset_bundle"}
    prior_raw = (root / baseline["manifest_history_path"]).read_bytes()
    require(hashlib.sha256(prior_raw).hexdigest() == baseline["manifest_sha256"], "Retained baseline differs before restore")
    validate_prior(json.loads(prior_raw), manifest, rows)
    text_bundle = manifest["text_asset_bundle"]
    text = validate_text_index((root / text_bundle["index_path"]).read_bytes(), manifest, rows, json.loads(prior_raw))
    # Verify existing direct files before creating any packed original.
    for name, row in rows.items():
        if row["storage"] != "zip_member":
            continue
        target = ensure_destination(root, name)
        if row["bytes"] == 0 and not target.exists():
            target.touch(exist_ok=False)
        require(target.is_file() and file_digest(target) == (row["bytes"], row["sha256"]),
                "Extracted direct member differs: " + name)
        target.chmod(row.get("mode", 0o644))
    with (root / bundle["path"]).open("rb") as raw:
        result = verify_bundle(raw, bundle, historical, restore_root=root)
    with (root / text_bundle["path"]).open("rb") as raw:
        text_result = verify_bundle(raw, text_bundle, text, restore_root=root, require_tar_modes=True)
    for row in manifest["directories"]:
        target = ensure_destination(root, row["path"] + "/.directory_check")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.parent.chmod(row["mode"])
    actual = census(root)
    expected_paths = set(rows) | {"PACKAGE_MANIFEST.json"}
    require({row["path"] for row in actual["files"]} == expected_paths,
            "Restored tree has unlisted or missing files")
    require(actual["directories"] == manifest["directories"], "Restored directory census differs")
    for row in actual["files"]:
        if row["path"] == "PACKAGE_MANIFEST.json":
            require((row["bytes"], row["sha256"]) == (len(manifest_raw), manifest_sha),
                    "Canonical checkpoint24 manifest changed during restoration")
            continue
        expected = rows[row["path"]]
        require(all(row[key] == expected[key] for key in ("bytes", "sha256", "mode")),
                "Restored-file readback differs: " + row["path"])
    return {"completed_utc": utc(), "root": str(root), "all_original_paths_and_bytes_restored": True,
            "scope": "Restoration only; no current frozen-tree or supplied-source comparison is claimed.",
            "full_frozen_and_source_verification_performed": False,
            "logical_files": len(rows), "empty_files": sum(row["bytes"] == 0 for row in rows.values()),
            "historical_transport_retained_exactly": True, "historical_restore": result,
            "text_transport_retained_exactly": True, "text_restore": text_result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    verify = sub.add_parser("verify")
    verify.add_argument("archive", type=Path)
    verify.add_argument("--expected-sha256", required=True)
    verify.add_argument("--frozen-root", type=Path, required=True)
    verify.add_argument("--source", type=Path, action="append", required=True)
    verify.add_argument("--output", type=Path)
    restore = sub.add_parser("restore-extracted")
    restore.add_argument("root", type=Path)
    args = parser.parse_args()
    if args.command == "verify":
        if args.output is not None:
            require(not args.output.exists(), "Refuse to replace an existing verification record")
            require(args.output.resolve().is_relative_to(args.frozen_root.resolve()),
                    "Verification records must remain inside TOME_II_B")
        result = verify_archive(args.archive, args.expected_sha256, args.frozen_root,
                                source_roots=args.source)
        if args.output is not None:
            result["receipt_scope"] = "Created after verified frozen census; not a member of its own checkpoint ZIP."
            with args.output.open("x") as output:
                json.dump(result, output, ensure_ascii=False, indent=2)
                output.write("\n")
    else:
        result = restore_extracted(args.root)
    print(json.dumps(result, ensure_ascii=False, indent=2), flush=True)


if __name__ == "__main__":
    main()
