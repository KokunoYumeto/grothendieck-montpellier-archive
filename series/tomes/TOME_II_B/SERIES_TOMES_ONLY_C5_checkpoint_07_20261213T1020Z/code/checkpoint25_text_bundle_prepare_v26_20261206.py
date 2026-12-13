'New checkpoint25 v26 bounded-memory alias-aware external text preparer. Retains both exact CP24 transports, grounds duplicate text paths in immutable member aliases, and creates the new text encoding outside the logical tree. Root owns all execution.'
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
import json
import lzma
import os
import resource
from pathlib import Path, PurePosixPath
import stat
import tarfile

BLOCK = 1024 * 1024
BASELINE_MANIFEST_SHA = 'bba6883e446a7542c2ed561c02e5adc6b3d3af14d98322f723ba546ffa3b178f'
HISTORY_PATH = 'records/history/CHECKPOINT25_CP24_BASELINE_V25_20261206/PACKAGE_MANIFEST_CHECKPOINT24.json'
TEXT_BUNDLE_PATH = 'records/TEXT_ASSETS_CP25_V26.tar.xz'
TEXT_INDEX_PATH = 'records/CHECKPOINT25_TEXT_ASSET_BUNDLE_INDEX_V26_20261206.json'
TEXT_INDEX_FORMAT = 'tome-checkpoint25-text-assets-v26'
TEXT_SUFFIXES = frozenset({".tsv", ".json", ".jsonl", ".md", ".tex", ".bib", ".txt", ".log", ".csv", ".patch", ".py", ".sh", ".sty", ".cls", ".aux", ".toc", ".out", ".bbl", ".blg", ".fls", ".fdb_latexmk", ".yaml", ".yml", ".part", ".js", ".diff", ".bst", ".sha256", ".list", ".stderr"})

ADDRESS_SPACE_LIMIT = 128 * BLOCK
DICTIONARY_BYTES = 4 * BLOCK
ENCODER_PROFILE = {
    "id": lzma.FILTER_LZMA2,
    "dict_size": DICTIONARY_BYTES,
    "mode": lzma.MODE_NORMAL,
    "mf": lzma.MF_BT4,
    "nice_len": 128,
    "depth": 0,
    "lc": 3,
    "lp": 0,
    "pb": 2,
}


def require(value, message):
    if not value:
        raise RuntimeError(message)


def utc():
    return datetime.now(timezone.utc).isoformat()


def safe_name(name):
    require(isinstance(name, str) and name and "\\" not in name and "\0" not in name, "Invalid path")
    p = PurePosixPath(name)
    require(not p.is_absolute() and ".." not in p.parts and p.as_posix() == name and name != ".", "Unsafe path")
    return name


def identity(path):
    h = hashlib.sha256()
    count = 0
    with path.open("rb") as stream:
        before = os.fstat(stream.fileno())
        for block in iter(lambda: stream.read(BLOCK), b""):
            h.update(block)
            count += len(block)
        after = os.fstat(stream.fileno())
    require((before.st_ino, before.st_size, before.st_mtime_ns, before.st_mode) ==
            (after.st_ino, after.st_size, after.st_mtime_ns, after.st_mode) and count == after.st_size,
            "File changed during identity read: " + str(path))
    return count, h.hexdigest()


def census(root):
    files, directories = [], []
    for path in sorted(root.rglob("*")):
        require(not path.is_symlink(), "Symlink in deliverable")
        name = safe_name(path.relative_to(root).as_posix())
        mode = stat.S_IMODE(path.stat().st_mode)
        if path.is_dir():
            directories.append({"path": name, "mode": mode})
        else:
            require(path.is_file() and not name.lower().endswith(".zip"), "Nonregular or nested ZIP")
            size, sha = identity(path)
            files.append({"path": name, "bytes": size, "sha256": sha, "mode": mode})
    return {"files": files, "directories": directories}


def canonical_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    separators=(",", ":")).encode()).hexdigest()


def text_eligible(name, row, covered, excluded):
    return (row["bytes"] > 0 and name not in covered and name not in excluded
            and not name.startswith("code/checkpoint25_")
            and not name.startswith("records/CHECKPOINT25_")
            and PurePosixPath(name).suffix.lower() in TEXT_SUFFIXES)


def selection_exclusions(prior, freeze_name):
    return {"PACKAGE_MANIFEST.json", HISTORY_PATH, TEXT_BUNDLE_PATH, TEXT_INDEX_PATH,
            prior["historical_asset_bundle"]["path"], REUSED_TEXT_PATH,
            REUSED_TEXT_INDEX_PATH, freeze_name}


class CheckedReader:
    def __init__(self, stream):
        self.stream = stream
        self.sha = hashlib.sha256()
        self.count = 0

    def read(self, size):
        data = self.stream.read(size)
        self.sha.update(data)
        self.count += len(data)
        return data


def install_address_space_limit():
    """Cap this whole process; never relax an inherited soft or hard limit."""
    old_soft, old_hard = resource.getrlimit(resource.RLIMIT_AS)
    bounds = [ADDRESS_SPACE_LIMIT]
    for inherited in (old_soft, old_hard):
        if inherited != resource.RLIM_INFINITY:
            require(inherited > 0, "Inherited address-space limit leaves no usable budget")
            bounds.append(inherited)
    new_soft = min(bounds)
    resource.setrlimit(resource.RLIMIT_AS, (new_soft, old_hard))
    return {"kind": "RLIMIT_AS", "scope": "entire preparer process",
            "requested_limit_bytes": ADDRESS_SPACE_LIMIT, "soft_limit_bytes": new_soft,
            "previous_soft_limit": old_soft, "unchanged_hard_limit": old_hard,
            "excludes": "kernel caches, tmpfs pages, other processes and cgroup-wide use"}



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
    memory_guard = install_address_space_limit()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--freeze-receipt", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    freeze_path = args.freeze_receipt.resolve()
    require(root.name == "TOME_II_B" and freeze_path.is_relative_to(root) and freeze_path.is_file(),
            "Exact deliverable root and existing in-tree freeze receipt required")
    freeze_name = freeze_path.relative_to(root).as_posix()
    freeze = json.loads(freeze_path.read_bytes())
    require_packaging_time(freeze)
    require(freeze.get("checkpoint") == 25 and freeze.get("authorized_by") == "root"
            and freeze.get("workers_paused") is True
            and freeze.get("authorize_text_bundle_preparation") is True
            and freeze.get("text_bundle_outputs") == [TEXT_INDEX_PATH],
            "Root must authorize the one logical index and the exact external encoding after freezing all writers")
    archive = Path(freeze["archive"]).resolve()
    require(archive.name == "TOME_II_B_checkpoint_25.zip" and not archive.is_relative_to(root)
            and not archive.exists(), "Concrete new archive destination must be separate and absent")
    bundle_path, index_path = external_bundle_path(root, freeze), root / TEXT_INDEX_PATH
    require(not bundle_path.exists() and not index_path.exists(), "Refuse to replace any prepared output")
    require(bundle_path.parent.is_dir() and index_path.parent.is_dir(), "Output directories must preexist")
    prior_raw = (root / "PACKAGE_MANIFEST.json").read_bytes()
    require(hashlib.sha256(prior_raw).hexdigest() == BASELINE_MANIFEST_SHA
            and (root / HISTORY_PATH).read_bytes() == prior_raw, "Exact verified CP24 manifest/history required")
    prior = json.loads(prior_raw)
    require(prior["checkpoint"] == 24 and prior["format"] == "tome-full-lossless-checkpoint-v6"
            and "progress_review_asset_bundle" not in prior, "Baseline must be exact verified CP24")
    del prior_raw
    started = utc()
    initial = census(root)
    by_path = {row["path"]: row for row in initial["files"]}
    old_rows = {row["path"]: row for row in prior["files"]
                + prior["empty_generated_auxiliaries_represented_by_metadata"]}
    require(set(old_rows) <= set(by_path), "An original CP24 logical file path is missing")
    require({row["path"] for row in prior["directories"]}
            <= {row["path"] for row in initial["directories"]},
            "An original CP24 directory path is missing")
    historical = {row["path"]: row for row in prior["files"]
                  if row["storage"] == "historical_asset_bundle"}
    require(len(historical) == 2438, "Historical manifest census differs")
    for name, row in historical.items():
        require(all(by_path[name][key] == row[key] for key in ("bytes", "sha256", "mode")),
                "Historical member bytes or mode changed: " + name)
    hname = prior["historical_asset_bundle"]["path"]
    require(all(by_path[hname][key] == old_rows[hname][key]
                for key in ("bytes", "sha256", "mode")), "Historical transport changed")
    old_text, active = read_reused_text_inputs(root, prior, by_path)
    covered = set(historical) | set(active)
    excluded = selection_exclusions(prior, freeze_name)
    eligible = {row["path"] for row in initial["files"]
                if text_eligible(row["path"], row, covered, excluded)}
    aliases = derive_retained_aliases(prior, by_path, eligible)
    covered |= set(aliases)
    selected = [dict(row) for row in initial["files"]
                if text_eligible(row["path"], row, covered, excluded)]
    selected.sort(key=lambda row: (PurePosixPath(row["path"]).suffix.lower(), -row["bytes"], row["path"]))
    require(selected and len(selected) == len({row["path"] for row in selected}), "Empty/duplicate selection")
    reused = reused_text_descriptor(prior, by_path, old_text, active, {row["path"] for row in selected}, aliases)
    print(json.dumps({"phase": "frozen text selection", "files": len(selected),
                      "raw_bytes": sum(row["bytes"] for row in selected),
                      "dictionary_bytes": DICTIONARY_BYTES, "memory_guard": memory_guard,
                      "new_checkpoint_archive_created": False}), flush=True)
    with bundle_path.open("xb") as output:
        with lzma.LZMAFile(output, "w", format=lzma.FORMAT_XZ, check=lzma.CHECK_CRC64,
                           filters=[dict(ENCODER_PROFILE)]) as encoded:
            with tarfile.open(fileobj=encoded, mode="w|", format=tarfile.PAX_FORMAT) as tar:
                for number, row in enumerate(selected, 1):
                    info = tarfile.TarInfo(row["path"])
                    info.size, info.mode = row["bytes"], row["mode"]
                    info.uid = info.gid = info.mtime = 0
                    info.uname = info.gname = ""
                    with (root / row["path"]).open("rb") as source:
                        before = os.fstat(source.fileno())
                        reader = CheckedReader(source)
                        tar.addfile(info, reader)
                        after = os.fstat(source.fileno())
                    require((reader.count, reader.sha.hexdigest()) == (row["bytes"], row["sha256"])
                            and (before.st_ino, before.st_size, before.st_mtime_ns, before.st_mode) ==
                                (after.st_ino, after.st_size, after.st_mtime_ns, after.st_mode),
                            "Selected source changed while compressed: " + row["path"])
                    if number % 500 == 0:
                        print(json.dumps({"phase": "text members", "written": number, "total": len(selected)}), flush=True)
        output.flush()
        os.fsync(output.fileno())
    bundle_path.chmod(0o644)
    bundle_bytes, bundle_sha = identity(bundle_path)
    after_bundle = census(root)
    require(after_bundle == initial, "Any original path/bytes/mode changed during bundle preparation")
    del after_bundle
    index = {"format": TEXT_INDEX_FORMAT, "checkpoint": 25, "baseline_checkpoint": 24,
             "baseline_manifest_sha256": BASELINE_MANIFEST_SHA,
             "started_utc": started, "bundle_completed_utc": utc(),
             "preparer_path": Path(__file__).resolve().relative_to(root).as_posix(),
             "preparer_sha256": identity(Path(__file__).resolve())[1],
             "freeze_receipt": freeze_name, "freeze_receipt_sha256": by_path[freeze_name]["sha256"],
             "preparation_input_census_sha256": canonical_digest(initial),
             "preparation_input_files": len(initial["files"]),
             "selection_policy": {"eligible_suffixes": sorted(TEXT_SUFFIXES),
                                   "excluded_exact_paths": sorted(excluded),
                                   "excluded_prefixes": ["code/checkpoint25_", "records/CHECKPOINT25_"],
                                   "prior_covered_members_excluded": len(covered),
                                   "nonempty_only": True,
                                   "ordering": "suffix, descending byte count, path"},
             "compression": {"container": "single PAX tar in one XZ stream", "xz_check": "CRC64",
                             "filter": "LZMA2", "mode": "NORMAL", "match_finder": "BT4",
                             "dictionary_bytes": DICTIONARY_BYTES, "nice_len": 128, "depth": 0,
                             "lc": 3, "lp": 0, "pb": 2,
                             "metadata": "original regular-file paths, byte counts and modes; uid/gid/mtime normalized to zero"},
             "memory_guard": memory_guard,
             "bundle": {"path": TEXT_BUNDLE_PATH, "bytes": bundle_bytes, "sha256": bundle_sha,
                        "mode": 0o644, "files": len(selected),
                        "original_bytes": sum(row["bytes"] for row in selected)},
             "external_prepared_path": str(bundle_path),
             "transport_only": True,
             "retained_member_aliases": [aliases[name] for name in sorted(aliases)],
             "reused_text_asset_bundle": reused,
             "files": selected,
             "status": "Prepared losslessly from checked frozen bytes; independent complete three-stream verification remains required."}
    with index_path.open("x", encoding="utf-8") as output:
        json.dump(index, output, ensure_ascii=False, indent=2)
        output.write("\n")
        output.flush()
        os.fsync(output.fileno())
    index_path.chmod(0o644)
    final = census(root)
    final["files"] = [row for row in final["files"] if row["path"] != TEXT_INDEX_PATH]
    require(final == initial, "Final original census differs after the one allowed logical-index addition")
    print(json.dumps({"completed_utc": utc(), "bundle": index["bundle"],
                      "index_path": TEXT_INDEX_PATH, "index_bytes_sha256": identity(index_path),
                      "complete_original_pre_post_census_equality": True,
                      "only_new_logical_paths": [TEXT_INDEX_PATH],
                      "external_encoding_path": str(bundle_path),
                      "external_encoding_is_not_a_logical_deliverable": True,
                      "retained_member_alias_count": len(aliases),
                      "retained_member_alias_bytes": sum(row["bytes"] for row in aliases.values()),
                      "reused_prior_text_active_members": len(active),
                      "reused_prior_text_superseded_members": len(old_text) - len(active),
                      "new_checkpoint_archive_created": False,
                      "writer_and_independent_complete_three_stream_verification_required": True}, indent=2), flush=True)


if __name__ == "__main__":
    try:
        main()
    except MemoryError:
        os.write(2, b"CP25 v26 preparer failed under its address-space guard; no completed transport or archive is asserted.\n")
        raise SystemExit(75)
