"""Prepare one new current-text tar/XZ from the actual restored CP22 baseline.

Version6 preserves all retained v1-v5 bodies. The new checkpoint reuses only
the exact CP22 historical transport and this separately prepared text bundle.
Unavailable CP23/progress transports are not assumed or reused.

The explicit NORMAL/BT4/LZMA2 profile has a 4 MiB dictionary. A non-increasing
128 MiB address-space guard covers this entire preparer, including metadata
and encoding; it does not cover kernel caches, tmpfs, other processes, or
cgroup-wide memory use. This standalone preparer creates only its two new
outputs once, after root freezes all ordinary writers. It changes no original
path, byte or mode and creates no checkpoint ZIP. The final writer must census
both outputs; independent verification must decode both complete tar/XZ
streams and compare the entire frozen tree and the supplied-source exclusions.
"""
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
BASELINE_MANIFEST_SHA = "32e055ae01186ab4b52e28be76fd4121b119083548be81c15dced4bfe86e50f5"
HISTORY_PATH = "records/history/CHECKPOINT24_CP22_BASELINE_V5_20261206/PACKAGE_MANIFEST_CHECKPOINT22.json"
TEXT_BUNDLE_PATH = "records/TEXT_ASSETS_CP24_V6.tar.xz"
TEXT_INDEX_PATH = "records/CHECKPOINT24_TEXT_ASSET_BUNDLE_INDEX_V6_20261206.json"
TEXT_INDEX_FORMAT = "tome-checkpoint24-text-assets-v6"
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
            and not name.startswith("code/checkpoint24_")
            and not name.startswith("records/CHECKPOINT24_")
            and PurePosixPath(name).suffix.lower() in TEXT_SUFFIXES)


def selection_exclusions(prior, freeze_name):
    return {"PACKAGE_MANIFEST.json", HISTORY_PATH, TEXT_BUNDLE_PATH, TEXT_INDEX_PATH,
            prior["historical_asset_bundle"]["path"], freeze_name}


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
    require(freeze.get("checkpoint") == 24 and freeze.get("authorized_by") == "root"
            and freeze.get("workers_paused") is True
            and freeze.get("authorize_text_bundle_preparation") is True
            and freeze.get("text_bundle_outputs") == [TEXT_BUNDLE_PATH, TEXT_INDEX_PATH],
            "Root must authorize exactly the two one-time text-bundle outputs after freezing all writers")
    archive = Path(freeze["archive"]).resolve()
    require(archive.name == "TOME_II_B_checkpoint_24.zip" and not archive.is_relative_to(root)
            and not archive.exists(), "Concrete new archive destination must be separate and absent")
    bundle_path, index_path = root / TEXT_BUNDLE_PATH, root / TEXT_INDEX_PATH
    require(not bundle_path.exists() and not index_path.exists(), "Refuse to replace any prepared output")
    require(bundle_path.parent.is_dir() and index_path.parent.is_dir(), "Output directories must preexist")
    prior_raw = (root / "PACKAGE_MANIFEST.json").read_bytes()
    require(hashlib.sha256(prior_raw).hexdigest() == BASELINE_MANIFEST_SHA
            and (root / HISTORY_PATH).read_bytes() == prior_raw, "Exact restored CP22 manifest/history required")
    prior = json.loads(prior_raw)
    require(prior["checkpoint"] == 22 and prior["format"] == "tome-full-lossless-checkpoint-v2"
            and "progress_review_asset_bundle" not in prior, "Baseline must be exact restored CP22")
    del prior_raw
    started = utc()
    initial = census(root)
    by_path = {row["path"]: row for row in initial["files"]}
    covered = {row["path"] for row in prior["files"]
               if row["storage"] == "historical_asset_bundle"}
    excluded = selection_exclusions(prior, freeze_name)
    del prior
    selected = [dict(row) for row in initial["files"]
                if text_eligible(row["path"], row, covered, excluded)]
    selected.sort(key=lambda row: (PurePosixPath(row["path"]).suffix.lower(), -row["bytes"], row["path"]))
    require(selected and len(selected) == len({row["path"] for row in selected}), "Empty/duplicate selection")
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
    after_bundle["files"] = [row for row in after_bundle["files"] if row["path"] != TEXT_BUNDLE_PATH]
    require(after_bundle == initial, "Any original path/bytes/mode changed during bundle preparation")
    del after_bundle
    index = {"format": TEXT_INDEX_FORMAT, "checkpoint": 24, "baseline_checkpoint": 22,
             "baseline_manifest_sha256": BASELINE_MANIFEST_SHA,
             "started_utc": started, "bundle_completed_utc": utc(),
             "preparer_path": Path(__file__).resolve().relative_to(root).as_posix(),
             "preparer_sha256": identity(Path(__file__).resolve())[1],
             "freeze_receipt": freeze_name, "freeze_receipt_sha256": by_path[freeze_name]["sha256"],
             "preparation_input_census_sha256": canonical_digest(initial),
             "preparation_input_files": len(initial["files"]),
             "selection_policy": {"eligible_suffixes": sorted(TEXT_SUFFIXES),
                                   "excluded_exact_paths": sorted(excluded),
                                   "excluded_prefixes": ["code/checkpoint24_", "records/CHECKPOINT24_"],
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
             "files": selected,
             "status": "Prepared losslessly from checked frozen bytes; independent complete two-stream verification remains required."}
    with index_path.open("x", encoding="utf-8") as output:
        json.dump(index, output, ensure_ascii=False, indent=2)
        output.write("\n")
        output.flush()
        os.fsync(output.fileno())
    index_path.chmod(0o644)
    final = census(root)
    final["files"] = [row for row in final["files"] if row["path"] not in {TEXT_BUNDLE_PATH, TEXT_INDEX_PATH}]
    require(final == initial, "Final original census differs after the two allowed additions")
    print(json.dumps({"completed_utc": utc(), "bundle": index["bundle"],
                      "index_path": TEXT_INDEX_PATH, "index_bytes_sha256": identity(index_path),
                      "complete_original_pre_post_census_equality": True,
                      "only_new_paths": [TEXT_BUNDLE_PATH, TEXT_INDEX_PATH],
                      "new_checkpoint_archive_created": False,
                      "writer_and_independent_complete_two_stream_verification_required": True}, indent=2), flush=True)


if __name__ == "__main__":
    try:
        main()
    except MemoryError:
        os.write(2, b"CP24 v6 preparer failed under its address-space guard; no completed transport or archive is asserted.\n")
        raise SystemExit(75)
