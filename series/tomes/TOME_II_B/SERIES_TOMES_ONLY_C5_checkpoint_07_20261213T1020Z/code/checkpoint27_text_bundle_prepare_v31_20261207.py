'New CP27 v31 bounded preparer. Captures immutable raw leaves, exact CP24-to-CP25 and current COPY/LITERAL recipes, and two external encodings. Exact virtual CP25 regeneration and independent verification are mandatory; root owns all execution.'
from __future__ import annotations
import argparse
import contextlib
import gc
import mmap
import re
import shutil
import tempfile
import zipfile
import ctypes
import sys
import _lzma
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

REENCODED_CP24_ROLE = "reencoded_cp24_asset_bundle"
REENCODED_CP24_PATH = "records/REENCODED_CP24_ASSETS_CP27_V31.tar.xz"
REENCODED_CP24_BYTES = 31430420
REENCODED_CP24_SHA256 = "01b083e33d1447439904b8e555fd79b1963188a9d52ad987f930ece2a3359ec7"
CP24_RAW_TAR_BYTES = 564766720
CP24_RAW_TAR_SHA256 = "d1808e3fdd545913b78c4fe00da5ed469916a5f03a74f1ab4a08f6a1c8afe495"
VIRTUAL_CP24_STORAGE = "virtual_cp24_container"
VIRTUAL_LOGICAL_PATHS = ["records/TEXT_ASSETS_CP24_V6.tar.xz"]
CP24_MEASUREMENT_RECEIPTS = [
    {"role": "both_exact_original_reproductions", "bytes": 3157, "sha256": "48516699de95a9fe7b48d1b1dc8814aac04780921aa4c794f8f25ff5b56a3c0b"},
    {"role": "complete_original_cp24_decode", "bytes": 1238, "sha256": "de7d1e92e056a0bed673203de3723de628b272e1f094616023a7e68eb2f38b8c"},
    {"role": "cp24_16_encode", "bytes": 1285, "sha256": "9d5101e97d015e40b5d4ce6843cb8b80a03740b1c4b05c40614222213d23d813"},
    {"role": "cp24_16_independent_decode", "bytes": 1102, "sha256": "98696e093673a34b9a3bb90cad1ab4ade9c16019e9d9059b849a15db4520a317"},
]

BASELINE_MANIFEST_SHA = '7494a53160e710f45f162f1532577bb674c6596b7294cf4ee60ab7ab8fc95305'
HISTORY_PATH = 'records/history/CHECKPOINT26_CP25_BASELINE_V29_20261206/PACKAGE_MANIFEST_CHECKPOINT25.json'
TEXT_BUNDLE_PATH = 'records/TEXT_ASSETS_CP27_V31.tar.xz'
TEXT_INDEX_PATH = 'records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V31_20261207.json'
TEXT_INDEX_FORMAT = 'tome-checkpoint27-text-assets-v31'
TEXT_SUFFIXES = frozenset({".tsv", ".json", ".jsonl", ".md", ".tex", ".bib", ".txt", ".log", ".csv", ".patch", ".py", ".sh", ".sty", ".cls", ".aux", ".toc", ".out", ".bbl", ".blg", ".fls", ".fdb_latexmk", ".yaml", ".yml", ".part", ".js", ".diff", ".bst", ".sha256", ".list", ".stderr"})

ADDRESS_SPACE_LIMIT = 192 * BLOCK
DICTIONARY_BYTES = 8 * BLOCK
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
DIRECT_ENCODER_PROFILE = dict(ENCODER_PROFILE, dict_size=4 * BLOCK)



def native_encoder_record():
    """Identify the physical extension and its own linked liblzma dependency."""
    extension = getattr(_lzma, "__file__", None)
    require(isinstance(extension, str) and Path(extension).is_file(),
            "Use an interpreter with an identifiable physical _lzma extension")
    physical = Path(extension).resolve()
    library = ctypes.CDLL(str(physical))
    version = library.lzma_version_string
    version.restype = ctypes.c_char_p
    native = version().decode("ascii")
    size, digest_value = identity(physical)
    return {"python": sys.version, "executable": sys.executable,
            "lzma_extension_path": str(physical), "lzma_extension_bytes": size,
            "lzma_extension_sha256": digest_value, "native_liblzma_version": native,
            "native_version_source": "lzma_version_string resolved through the physical _lzma extension handle"}


def validate_native_encoder_record(value):
    required = {"python", "executable", "lzma_extension_path", "lzma_extension_bytes",
                "lzma_extension_sha256", "native_liblzma_version", "native_version_source"}
    require(isinstance(value, dict) and set(value) == required
            and all(isinstance(value[k], str) and value[k] for k in required - {"lzma_extension_bytes"})
            and type(value["lzma_extension_bytes"]) is int and value["lzma_extension_bytes"] > 0
            and len(value["lzma_extension_sha256"]) == 64
            and all(c in "0123456789abcdef" for c in value["lzma_extension_sha256"])
            and value["native_version_source"] == "lzma_version_string resolved through the physical _lzma extension handle",
            "Actual physical/native encoder identity record is missing or malformed")
    return value


def cp24_original_profile():
    return {"container": "single PAX tar in one XZ stream", "xz_check": "CRC64",
            "filter": "LZMA2", "mode": "NORMAL", "match_finder": "BT4",
            "dictionary_bytes": 4 * BLOCK, "nice_len": 128, "depth": 0,
            "lc": 3, "lp": 0, "pb": 2,
            "metadata": "original regular-file paths, byte counts and modes; uid/gid/mtime normalized to zero"}


def expected_cp24_reencoding():
    original = cp24_original_profile()
    recoded = dict(original, dictionary_bytes=16 * BLOCK)
    return {"format": "tome-original-cp24-reencoding-v31",
            "path": REENCODED_CP24_PATH, "bytes": REENCODED_CP24_BYTES,
            "sha256": REENCODED_CP24_SHA256, "mode": 0o644, "transport_only": True,
            "files": REUSED_TEXT_FILES, "original_bytes": REUSED_TEXT_ORIGINAL_BYTES,
            "original_logical_path": REUSED_TEXT_PATH,
            "original_compressed_bytes": REUSED_TEXT_BYTES,
            "original_compressed_sha256": REUSED_TEXT_SHA,
            "original_index_path": REUSED_TEXT_INDEX_PATH,
            "original_index_sha256": REUSED_TEXT_INDEX_SHA,
            "raw_tar_bytes": CP24_RAW_TAR_BYTES, "raw_tar_sha256": CP24_RAW_TAR_SHA256,
            "compression": recoded, "original_compression": original,
            "raw_tar_policy": "Exact original decoded TAR bytes; no member reserialization",
            "exact_original_regeneration_and_full_eof_required": True,
            "measurement_receipts": CP24_MEASUREMENT_RECEIPTS}


def validate_cp24_reencoding(manifest, rows, index_raw=None):
    descriptor = manifest.get(REENCODED_CP24_ROLE)
    require(descriptor == expected_cp24_reencoding(),
            "Exact measured CP24 reencoding descriptor differs")
    if index_raw is not None:
        index = json.loads(index_raw)
        require(index.get("compression") == cp24_original_profile(),
                "Original CP24 encoder profile differs from its exact retained index")
    identities = {(r["bytes"], r["sha256"]) for r in rows.values()}
    require(all((r["bytes"], r["sha256"]) in identities for r in CP24_MEASUREMENT_RECEIPTS),
            "An exact CP24 measurement/reproduction receipt was not retained logically")
    return descriptor



def external_reencoded_cp24_path(root, freeze):
    value = freeze.get("external_reencoded_cp24_bundle_path")
    require(isinstance(value, str) and Path(value).is_absolute(),
            "Exact immutable external CP24 encoding input required")
    result = Path(value).resolve()
    others = {Path(freeze[key]).resolve() for key in
              ("archive", "external_text_bundle_path", "external_direct_base_bundle_path")}
    require(value == str(result) and not result.is_relative_to(root) and result not in others
            and result.is_file() and not result.is_symlink()
            and freeze.get("reencoded_cp24_transport_only_archive_path") == REENCODED_CP24_PATH
            and freeze.get("immutable_reencoded_cp24_input") == {
                "bytes": REENCODED_CP24_BYTES, "sha256": REENCODED_CP24_SHA256, "mode": 0o644}
            and freeze.get("external_child_address_space_caps_mib", {}).get("prepare") == 192,
            "Immutable CP24 external input/freeze/profile binding differs")
    require(not (root / REENCODED_CP24_PATH).exists()
            and not (root / REENCODED_CP24_PATH).is_symlink(),
            "Nonlogical CP24 reencoding collides with the frozen logical tree")
    require(identity(result) == (REENCODED_CP24_BYTES, REENCODED_CP24_SHA256)
            and stat.S_IMODE(result.stat().st_mode) == 0o644,
            "Measured immutable CP24 external bytes or mode differ")
    return result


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
            and not name.startswith("code/checkpoint27_")
            and not name.startswith("records/CHECKPOINT27_")
            and PurePosixPath(name).suffix.lower() in TEXT_SUFFIXES)



def selection_exclusions(prior, freeze_name):
    return {"PACKAGE_MANIFEST.json", HISTORY_PATH, IMMEDIATE_PRIOR_HISTORY_PATH, LEGACY_CP24_HISTORY_PATH,
            TEXT_BUNDLE_PATH, TEXT_INDEX_PATH, DIRECT_BASE_BUNDLE_PATH, prior["historical_asset_bundle"]["path"],
            REUSED_TEXT_PATH, REUSED_TEXT_INDEX_PATH,
            REUSED_CP25_TEXT_PATH, REUSED_CP25_TEXT_INDEX_PATH, freeze_name}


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
    """Install both reviewed 192 MiB limits without raising either inherited limit."""
    old_soft, old_hard = resource.getrlimit(resource.RLIMIT_AS)
    require(all(v == resource.RLIM_INFINITY or v >= ADDRESS_SPACE_LIMIT
                for v in (old_soft, old_hard)),
            "Inherited AS limit is below the reviewed fresh8 preparer budget; never raise it")
    resource.setrlimit(resource.RLIMIT_AS, (ADDRESS_SPACE_LIMIT, ADDRESS_SPACE_LIMIT))
    return {"kind": "RLIMIT_AS", "scope": "entire preparer process",
            "requested_limit_bytes": ADDRESS_SPACE_LIMIT, "soft_limit_bytes": ADDRESS_SPACE_LIMIT,
            "hard_limit_bytes": ADDRESS_SPACE_LIMIT, "previous_soft_limit": old_soft,
            "previous_hard_limit": old_hard,
            "excludes": "kernel caches, tmpfs pages, other processes and cgroup-wide use"}


NOT_BEFORE = '2026-12-06T22:03:06+00:00'
REUSED_TEXT_PATH = "records/TEXT_ASSETS_CP24_V6.tar.xz"
REUSED_TEXT_INDEX_PATH = "records/CHECKPOINT24_TEXT_ASSET_BUNDLE_INDEX_V6_20261206.json"
REUSED_TEXT_SHA = "a113aba39d910d40ee9ec0dffa8417c7a5a6f244537064ec34fbda072317ce0b"
REUSED_TEXT_INDEX_SHA = "e6fe5dbbed6ffaeb774d1239efb4ceb3dc5714a6d614a5f836abd5de10aae608"
REUSED_TEXT_BYTES = 44817076
REUSED_TEXT_FILES = 3538
REUSED_TEXT_ORIGINAL_BYTES = 561729513
REUSE_POLICY = "Only exact same-path size/SHA256/mode members provide current contents; every prior member remains fully validated."




LEGACY_CP24_HISTORY_PATH = "records/history/CHECKPOINT25_CP24_BASELINE_V25_20261206/PACKAGE_MANIFEST_CHECKPOINT24.json"
LEGACY_CP24_MANIFEST_SHA = "bba6883e446a7542c2ed561c02e5adc6b3d3af14d98322f723ba546ffa3b178f"
REUSED_TEXT_INDEX_BYTES = 774094
REUSED_CP25_TEXT_PATH = "records/TEXT_ASSETS_CP25_V26.tar.xz"
REUSED_CP25_TEXT_INDEX_PATH = "records/CHECKPOINT25_TEXT_ASSET_BUNDLE_INDEX_V26_20261206.json"
REUSED_CP25_TEXT_SHA = "277c9ec5e382a3cc9375aef722d738c168f2edfecdf31a1be7ef3dcd6a71d03f"
REUSED_CP25_TEXT_INDEX_SHA = "c42f2d3f59677fe2f370b393816cfbf47a315f79e05bab76cab6925188047ee8"
REUSED_CP25_TEXT_BYTES = 5819464
REUSED_CP25_TEXT_INDEX_BYTES = 78327
REUSED_CP25_TEXT_FILES = 196
REUSED_CP25_TEXT_ORIGINAL_BYTES = 68602832


def read_reused_text_inputs(root, prior, by_path):
    """Recover both immutable original text sets, not updated current-row views."""
    old_raw = (root / LEGACY_CP24_HISTORY_PATH).read_bytes()
    require(hashlib.sha256(old_raw).hexdigest() == LEGACY_CP24_MANIFEST_SHA
            and by_path[LEGACY_CP24_HISTORY_PATH]["sha256"] == LEGACY_CP24_MANIFEST_SHA,
            "Exact retained CP24 ancestor manifest differs")
    cp24 = json.loads(old_raw)
    require(cp24.get("checkpoint") == 24
            and cp24.get("format") == "tome-full-lossless-checkpoint-v6",
            "Retained ancestor is not exact CP24 v6")
    require(prior.get("checkpoint") == 25
            and prior.get("format") == "tome-full-lossless-checkpoint-v26"
            and prior.get("transport_only_members") == [REUSED_CP25_TEXT_PATH],
            "Newest retained baseline is not exact CP25 v26")
    metadata = cp24["text_asset_bundle"]
    recent_metadata = prior["text_asset_bundle"]
    require(metadata["path"] == REUSED_TEXT_PATH
            and metadata["bytes"] == REUSED_TEXT_BYTES
            and metadata["sha256"] == REUSED_TEXT_SHA
            and metadata["mode"] == 0o644
            and metadata["files"] == REUSED_TEXT_FILES
            and metadata["original_bytes"] == REUSED_TEXT_ORIGINAL_BYTES
            and metadata["index_path"] == REUSED_TEXT_INDEX_PATH
            and metadata["index_sha256"] == REUSED_TEXT_INDEX_SHA,
            "Exact CP24 immutable text metadata differs")
    require(recent_metadata["path"] == REUSED_CP25_TEXT_PATH
            and recent_metadata["bytes"] == REUSED_CP25_TEXT_BYTES
            and recent_metadata["sha256"] == REUSED_CP25_TEXT_SHA
            and recent_metadata["mode"] == 0o644
            and recent_metadata["files"] == REUSED_CP25_TEXT_FILES
            and recent_metadata["original_bytes"] == REUSED_CP25_TEXT_ORIGINAL_BYTES
            and recent_metadata["index_path"] == REUSED_CP25_TEXT_INDEX_PATH
            and recent_metadata["index_sha256"] == REUSED_CP25_TEXT_INDEX_SHA
            and recent_metadata.get("transport_only") is True,
            "Exact successful CP25 nonlogical encoding metadata differs")
    require(all(by_path[REUSED_TEXT_PATH][key] == metadata[key]
                for key in ("bytes", "sha256", "mode")),
            "Logical CP24 transport changed")
    require(REUSED_CP25_TEXT_PATH not in by_path,
            "Successful CP25 encoding must remain outside the logical tree")

    def checked_index(source_manifest, bundle, index_bytes, checkpoint, index_baseline, index_format):
        raw = (root / bundle["index_path"]).read_bytes()
        require(len(raw) == index_bytes
                and hashlib.sha256(raw).hexdigest() == bundle["index_sha256"]
                and by_path[bundle["index_path"]]["bytes"] == index_bytes
                and by_path[bundle["index_path"]]["sha256"] == bundle["index_sha256"]
                and by_path[bundle["index_path"]]["mode"] == 0o644,
                "Exact retained text index bytes or mode differ")
        index = json.loads(raw)
        require(index.get("format") == index_format
                and index.get("checkpoint") == checkpoint
                and index.get("baseline_checkpoint") == index_baseline
                and index.get("baseline_manifest_sha256")
                    == source_manifest["preserved_baseline"]["manifest_sha256"],
                "Original retained text-index provenance differs")
        members = {row["path"]: row for row in source_manifest["files"]
                   if row["storage"] == "text_asset_bundle"}
        indexed = {row["path"]: row for row in index["files"]}
        require(len(indexed) == len(index["files"]) == len(members) == bundle["files"]
                and set(indexed) == set(members), "Complete immutable member set differs")
        for name, row in members.items():
            safe_name(name)
            require(name in by_path and all(indexed[name][key] == row[key]
                        for key in ("path", "bytes", "sha256", "mode")),
                    "Missing original path or differing original member identity: " + name)
        require(sum(row["bytes"] for row in members.values()) == bundle["original_bytes"]
                and all(index["bundle"][key] == bundle[key]
                        for key in ("path", "bytes", "sha256", "mode", "files", "original_bytes")),
                "Original text index/transport aggregate differs")
        active = {name: row for name, row in members.items()
                  if all(by_path[name][key] == row[key] for key in ("bytes", "sha256", "mode"))}
        return members, active

    old_text, active = checked_index(cp24, metadata, REUSED_TEXT_INDEX_BYTES, 24, 22,
                                     "tome-checkpoint24-text-assets-v6")
    recent_text, recent_active = checked_index(prior, recent_metadata, REUSED_CP25_TEXT_INDEX_BYTES,
                                              25, 24, "tome-checkpoint25-text-assets-v26")
    require(not (set(active) & set(recent_active)), "Original text same-path providers overlap")
    return cp24, old_text, active, recent_text, recent_active



def reused_text_descriptor(metadata, by_path, old_text, active, selected, aliases,
                           same_path_providers, baseline_checkpoint):
    result = dict(metadata)
    result.update({
        "baseline_checkpoint": baseline_checkpoint,
        "active_files": len(active),
        "active_original_bytes": sum(row["bytes"] for row in active.values()),
        "active_member_paths_sha256": canonical_digest(sorted(active)),
        "reuse_policy": REUSE_POLICY,
        "superseded_members": [
            {"path": name,
             "prior": {key: old_text[name][key] for key in ("bytes", "sha256", "mode")},
             "current": {key: by_path[name][key] for key in ("bytes", "sha256", "mode")},
             "current_storage": (same_path_providers[name] if name in same_path_providers else
                                 "retained_member_alias" if name in aliases else
                                 "text_asset_bundle" if name in selected else "zip_member")}
            for name in sorted(set(old_text) - set(active))],
    })
    return result


def require_packaging_time(freeze):
    require(freeze.get("not_before_utc") == NOT_BEFORE,
            "Root freeze must retain the exact earliest packaging time")
    require(datetime.now(timezone.utc) >= datetime.fromisoformat(NOT_BEFORE),
            "Checkpoint26 packaging is not authorized before " + NOT_BEFORE)







def external_bundle_path(root, freeze):
    value = freeze.get("external_text_bundle_path")
    require(isinstance(value, str) and Path(value).is_absolute(),
            "Root must bind one absolute external encoding path")
    path = Path(value).resolve()
    archive = Path(freeze["archive"]).resolve()
    require(value == str(path) and freeze["archive"] == str(archive),
            "Producer provenance must use canonical resolved absolute path strings")
    require(not path.is_relative_to(root) and path != archive
            and path.parent.is_dir() and path.name == PurePosixPath(TEXT_BUNDLE_PATH).name
            and freeze.get("transport_only_archive_path") == TEXT_BUNDLE_PATH,
            "External encoding path must be separate, concrete, and exactly declared")
    for name in (REUSED_CP25_TEXT_PATH, TEXT_BUNDLE_PATH):
        require(not (root / name).exists() and not (root / name).is_symlink(),
                "Transport-only archive path collides with logical TOME: " + name)
    return path






CP25_ARCHIVE_BYTES = 532838638
CP25_ARCHIVE_SHA = "b2be01077aabcbde4cabfb8b923becd89e1c92461af4ef689c167bb2a50035be"
DIRECT_BASE_BUNDLE_PATH = "records/DIRECT_BASE_ASSETS_CP27_V31.tar.xz"
DIRECT_BASE_ROLE = "retained_direct_asset_bundle"
PDF_NAMES = ("TOME.pdf", "TOME_WITH_HIS_TEXT.pdf")
MASTER_PATHS = ("CHECK_EVENTS.tsv", "INVENTORY.tsv", "LIBRARY_LINKS.tsv",
                "records/INVENTORY_AMENDMENTS.jsonl")
MASTER_BLOCK_BYTES = 16384
PDF_BLOCK_BYTES = 128
LITERAL_NAMESPACE = "__CP27_V31_LITERAL__/"
RAW_NAMESPACE = "__CP27_V31_MEMBER__/"
EMPTY_SHA = hashlib.sha256(b"").hexdigest()



IMMEDIATE_PRIOR = {'checkpoint': 26, 'format': 'tome-full-lossless-checkpoint-v29', 'archive_bytes': 534199749, 'archive_sha256': 'a232edcd585681b6235655b9ad437b6b98afd75d1fd7453d83b4c55467d42b31', 'manifest_bytes': 2411404, 'manifest_sha256': '21758b5eb6937f005f56b8cc1753801c8570a724666a28af26136572b5bb26c9', 'manifest_history_path': 'records/history/CHECKPOINT27_CP26_BASELINE_V30_20261206/PACKAGE_MANIFEST_CHECKPOINT26.json'}
IMMEDIATE_PRIOR_HISTORY_PATH = IMMEDIATE_PRIOR["manifest_history_path"]


def read_immediate_prior(root):
    """The CP26 logical baseline is separate from the immutable CP25 providers."""
    raw = (root / "PACKAGE_MANIFEST.json").read_bytes()
    require(len(raw) == IMMEDIATE_PRIOR["manifest_bytes"]
            and hashlib.sha256(raw).hexdigest() == IMMEDIATE_PRIOR["manifest_sha256"]
            and (root / IMMEDIATE_PRIOR_HISTORY_PATH).read_bytes() == raw,
            "Exact immediate-prior CP26 canonical manifest/history required")
    prior = json.loads(raw)
    require(prior.get("checkpoint") == 26
            and prior.get("format") == IMMEDIATE_PRIOR["format"]
            and prior.get("completion_status") == "INCOMPLETE"
            and prior.get("transport_only_members") == [
                "records/DIRECT_BASE_ASSETS_CP26_V29.tar.xz",
                "records/TEXT_ASSETS_CP26_V29.tar.xz"]
            and prior.get("virtual_transport_members") == [REUSED_CP25_TEXT_PATH],
            "Immediate-prior CP26 schema differs")
    return prior


def basic(row):
    return {key: row[key] for key in ("path", "bytes", "sha256", "mode")}


def identity_key(row):
    return tuple(row[key] for key in ("bytes", "sha256", "mode"))


def direct_originals(prior):
    rows = {r["path"]: r for r in prior["files"]}
    result = {}
    for name in PDF_NAMES:
        require(name in rows and rows[name]["storage"] == "zip_member",
                "Exact original direct PDF base is missing")
        result[name] = basic(rows[name])
    return result


def original_catalogs(prior, cp24):
    return {
        "historical_asset_bundle": {r["path"]: basic(r) for r in prior["files"]
                                    if r["storage"] == "historical_asset_bundle"},
        "reused_text_asset_bundle": {r["path"]: basic(r) for r in cp24["files"]
                                     if r["storage"] == "text_asset_bundle"},
        "reused_cp25_text_asset_bundle": {r["path"]: basic(r) for r in prior["files"]
                                          if r["storage"] == "text_asset_bundle"},
        DIRECT_BASE_ROLE: direct_originals(prior),
    }


def candidate_eligible(name, row, covered, excluded):
    return (row["bytes"] > 0 and name not in covered and name not in excluded
            and (text_eligible(name, row, covered, excluded)
                 or PurePosixPath(name).suffix.lower() == ".pdf"))


def patch_policy():
    return {
        "master_paths": list(MASTER_PATHS), "master_block_bytes": MASTER_BLOCK_BYTES,
        "pdf_suffix": ".pdf", "pdf_block_bytes": PDF_BLOCK_BYTES,
        "literal_namespace": LITERAL_NAMESPACE,
        "operation_encoding": "COPY/LITERAL offset length; complete sequential literal coverage",
        "virtual_master_base": "exact original CP24 text member",
    }


def derive_retained_aliases(prior, cp24, by_path, eligible):
    providers = {}
    for role, members in original_catalogs(prior, cp24).items():
        for member, row in members.items():
            providers.setdefault(identity_key(row), []).append((role, member))
    result = {}
    for name in sorted(eligible):
        options = providers.get(identity_key(by_path[name]))
        if options:
            role, member = sorted(options)[0]
            require(member != name, "Same-path immutable identity needs its direct provider")
            result[name] = basic(by_path[name])
            result[name].update(provider_bundle=role, provider_member=member)
    return result


def derive_layout(prior, cp24, rows, freeze_name):
    require(not any(name.startswith((LITERAL_NAMESPACE, RAW_NAMESPACE)) for name in rows),
            "Virtual payload namespace collides with a logical file")
    catalogs = original_catalogs(prior, cp24)
    active, providers = {}, {}
    for role, members in catalogs.items():
        active[role] = {name: row for name, row in members.items()
                        if name in rows and identity_key(rows[name]) == identity_key(row)}
        for name in active[role]:
            require(name not in providers, "Immutable same-path provider overlap")
            providers[name] = role
    require(set(active["historical_asset_bundle"]) == set(catalogs["historical_asset_bundle"]),
            "Historical immutable membership changed")
    excluded = selection_exclusions(prior, freeze_name)
    eligible = {name for name, row in rows.items()
                if candidate_eligible(name, row, providers, excluded)}
    aliases = derive_retained_aliases(prior, cp24, rows, eligible)
    covered = set(providers) | set(aliases)
    patches = {name for name in eligible - covered
               if name in MASTER_PATHS or PurePosixPath(name).suffix.lower() == ".pdf"}
    covered |= patches
    logical = [basic(row) for name, row in rows.items()
               if text_eligible(name, row, covered, excluded)]
    logical.sort(key=lambda r: (PurePosixPath(r["path"]).suffix.lower(), -r["bytes"], r["path"]))
    return {"catalogs": catalogs, "active": active, "providers": providers,
            "aliases": aliases, "patch_targets": patches, "covered": covered,
            "logical": logical, "excluded": excluded}


def selection_policy(layout):
    return {
        "eligible_suffixes": sorted(TEXT_SUFFIXES),
        "excluded_exact_paths": sorted(layout["excluded"]),
        "excluded_prefixes": ["code/checkpoint27_", "records/CHECKPOINT27_"],
        "prior_covered_members_excluded": len(layout["covered"]),
        "nonempty_only": True,
        "ordering": "virtual raw leaves in original CP25 order; logical suffix, descending byte count, path; literals by path",
        "patch_policy": patch_policy(),
    }


def external_direct_base_path(root, freeze):
    value = freeze.get("external_direct_base_bundle_path")
    require(isinstance(value, str) and Path(value).is_absolute(),
            "Exact external direct-base encoding path required")
    result = Path(value).resolve()
    require(value == str(result) and not result.is_relative_to(root)
            and result.parent.is_dir()
            and result.name == PurePosixPath(DIRECT_BASE_BUNDLE_PATH).name
            and result != Path(freeze["archive"]).resolve()
            and result != Path(freeze["external_text_bundle_path"]).resolve()
            and freeze.get("direct_base_transport_only_archive_path") == DIRECT_BASE_BUNDLE_PATH,
            "Direct-base encoding path is not a distinct declared external path")
    require(not (root / DIRECT_BASE_BUNDLE_PATH).exists()
            and not (root / DIRECT_BASE_BUNDLE_PATH).is_symlink(),
            "Nonlogical direct-base path collides with TOME")
    return result


def raw_payload_name(row):
    return RAW_NAMESPACE + row["sha256"] + "_" + str(row["mode"]) + ".bin"


def virtual_raw_members(old_index):
    members, leaves, seen = [], [], set()
    for original in old_index["files"]:
        if original["path"] in MASTER_PATHS:
            continue
        member = basic(original)
        member["payload_member"] = raw_payload_name(original)
        members.append(member)
        if member["payload_member"] not in seen:
            leaf = basic(original)
            leaf["path"] = member["payload_member"]
            leaves.append(leaf)
            seen.add(leaf["path"])
    require(len(members) == 192, "Virtual CP25 nonmaster count differs")
    return members, leaves


def validate_recipe(recipe, target, base, allowed_role, block_bytes):
    fields = {"path", "bytes", "sha256", "mode", "provider_bundle", "provider_member",
              "base_bytes", "base_sha256", "base_mode", "block_bytes",
              "literal_member", "literal_bytes", "literal_sha256", "operations"}
    require(isinstance(recipe, dict) and set(recipe) == fields
            and basic(recipe) == basic(target)
            and recipe["provider_bundle"] == allowed_role
            and recipe["provider_member"] == base["path"]
            and (recipe["base_bytes"], recipe["base_sha256"], recipe["base_mode"])
                == identity_key(base)
            and recipe["block_bytes"] == block_bytes,
            "Recipe target/base/schema identity differs")
    require(type(recipe["literal_bytes"]) is int and recipe["literal_bytes"] >= 0
            and isinstance(recipe["literal_sha256"], str)
            and re.fullmatch(r"[0-9a-f]{64}", recipe["literal_sha256"]),
            "Invalid recipe literal identity")
    literal_name = (LITERAL_NAMESPACE + recipe["literal_sha256"] + ".bin"
                    if recipe["literal_bytes"] else None)
    require(recipe["literal_member"] == literal_name
            and (recipe["literal_bytes"] or recipe["literal_sha256"] == EMPTY_SHA),
            "Literal namespace or empty identity differs")
    require(isinstance(recipe["operations"], list) and recipe["operations"],
            "Nonempty target requires operations")
    position = literal_position = 0
    previous = None
    for operation in recipe["operations"]:
        require(isinstance(operation, list) and len(operation) == 3,
                "Malformed COPY/LITERAL operation")
        kind, offset, length = operation
        require(kind in ("COPY", "LITERAL") and type(offset) is int and offset >= 0
                and type(length) is int and length > 0,
                "Invalid COPY/LITERAL operation")
        require(not (previous and previous[0] == kind
                     and previous[1] + previous[2] == offset),
                "Adjacent contiguous operations were not merged")
        if kind == "COPY":
            require(offset + length <= base["bytes"], "COPY exceeds immutable base")
        else:
            require(offset == literal_position
                    and offset + length <= recipe["literal_bytes"],
                    "LITERAL coverage has a gap, overlap or excess")
            literal_position += length
        position += length
        require(position <= target["bytes"], "Recipe output length exceeds target")
        previous = operation
    require(position == target["bytes"] and literal_position == recipe["literal_bytes"],
            "Recipe output or literal coverage is incomplete")


def literal_table(recipes):
    result = {}
    for recipe in recipes:
        if recipe["literal_bytes"]:
            row = {"path": recipe["literal_member"], "bytes": recipe["literal_bytes"],
                   "sha256": recipe["literal_sha256"], "mode": 0o644}
            require(row["path"] not in result or result[row["path"]] == row,
                    "Conflicting literal payload identities")
            result[row["path"]] = row
    return [result[name] for name in sorted(result)]


def virtual_descriptor(old_index, patches):
    members, leaves = virtual_raw_members(old_index)
    value = {
        "format": "tome-virtual-cp25-text-v31",
        "original_index_sha256": REUSED_CP25_TEXT_INDEX_SHA,
        "raw_members": members, "patches": patches, "max_dependency_depth": 3,
        "tar_order": "exact retained CP25 index.files order",
        "compression": old_index["compression"],
        "regeneration_requires_exact_bytes": True,
        "encoder_compatibility": "Exact original compressed bytes are mandatory; compatibility with other encoder versions is not assumed.",
    }
    return value, leaves


def validate_virtual(value, old_index, prior, cp24):
    catalogs = original_catalogs(prior, cp24)
    targets = catalogs["reused_cp25_text_asset_bundle"]
    bases = catalogs["reused_text_asset_bundle"]
    require(isinstance(value, dict) and isinstance(value.get("patches"), list)
            and [r.get("path") for r in value["patches"]] == list(MASTER_PATHS),
            "Virtual CP25 needs exactly four ordered master recipes")
    for recipe in value["patches"]:
        name = recipe["path"]
        require(name in targets and name in bases, "Virtual master/base missing")
        validate_recipe(recipe, targets[name], bases[name],
                        "reused_text_asset_bundle", MASTER_BLOCK_BYTES)
    expected, leaves = virtual_descriptor(old_index, value["patches"])
    require(value == expected, "Virtual CP25 reconstruction descriptor differs")
    return leaves


def validate_current_recipes(recipes, layout, rows):
    require(isinstance(recipes, list)
            and [r.get("path") for r in recipes] == sorted(layout["patch_targets"]),
            "Current recipe set differs from exact uncovered master/PDF targets")
    for recipe in recipes:
        name = recipe["path"]
        if name in MASTER_PATHS:
            role = "reused_cp25_text_asset_bundle"
            base = layout["catalogs"][role][name]
            block = MASTER_BLOCK_BYTES
        else:
            role = DIRECT_BASE_ROLE
            require(recipe["provider_member"] in PDF_NAMES, "Unapproved PDF base")
            base = layout["catalogs"][role][recipe["provider_member"]]
            block = PDF_BLOCK_BYTES
        validate_recipe(recipe, rows[name], base, role, block)


def direct_descriptor(prior, encoded):
    originals = direct_originals(prior)
    return {
        **encoded, "transport_only": True,
        "source_archive_sha256": CP25_ARCHIVE_SHA, "source_archive_bytes": CP25_ARCHIVE_BYTES,
        "source_manifest_sha256": BASELINE_MANIFEST_SHA,
        "members": [{**originals[name], "source_zip_member": "TOME_II_B/" + name}
                    for name in sorted(originals)],
    }


def validate_prepared_metadata(index, prior, cp24, rows, freeze_name, old_index):
    validate_cp24_reencoding(index, rows)
    validate_native_encoder_record(index.get("encoding_environment"))
    compression = index.get("compression", {})
    require(compression.get("dictionary_bytes") == 8 * BLOCK
            and all(compression.get(k) == v for k, v in
                    {"filter": "LZMA2", "mode": "NORMAL", "match_finder": "BT4",
                     "xz_check": "CRC64", "nice_len": 128, "depth": 0,
                     "lc": 3, "lp": 0, "pb": 2}.items()),
            "Prepared fresh8 profile differs")
    layout = derive_layout(prior, cp24, rows, freeze_name)
    require(index["selection_policy"] == selection_policy(layout),
            "Exact deterministic selection policy differs")
    require(index.get("retained_member_aliases")
            == [layout["aliases"][name] for name in sorted(layout["aliases"])],
            "Alias map differs")
    require(index.get("logical_files") == layout["logical"], "Ordinary fresh logical set differs")
    validate_current_recipes(index.get("retained_member_patches"), layout, rows)
    virtual = index["reused_cp25_text_asset_bundle"].get("reconstruction")
    raw_leaves = validate_virtual(virtual, old_index, prior, cp24)
    require(index.get("virtual_raw_files") == raw_leaves, "Virtual raw leaf table differs")
    literals = literal_table(virtual["patches"] + index["retained_member_patches"])
    require(index.get("literal_files") == literals, "Complete literal table differs")
    encoded = raw_leaves + layout["logical"] + literals
    require(index.get("files") == encoded
            and len({r["path"] for r in encoded}) == len(encoded),
            "Complete fresh physical membership/order differs")
    bundle = index["bundle"]
    require(bundle["files"] == len(encoded)
            and bundle["original_bytes"] == sum(r["bytes"] for r in encoded)
            and bundle["logical_files"] == len(layout["logical"])
            and bundle["logical_original_bytes"] == sum(r["bytes"] for r in layout["logical"]),
            "Fresh physical/logical aggregates differ")
    direct = index["retained_direct_asset_bundle"]
    require(direct == direct_descriptor(prior, {key: direct[key] for key in
            ("path", "bytes", "sha256", "mode", "files", "original_bytes")})
            and direct["path"] == DIRECT_BASE_BUNDLE_PATH and direct["mode"] == 0o644
            and direct["files"] == 2
            and direct["original_bytes"] == sum(r["bytes"] for r in direct_originals(prior).values()),
            "Exact original direct-base stream descriptor differs")
    return layout, virtual, literals, raw_leaves



@contextlib.contextmanager


def immutable_spool(baseline_archive, role, name, expected, scratch):
    """Capture one exact immutable original member, never a current logical alias."""
    spool = tempfile.TemporaryFile(dir=scratch)
    try:
        found = False
        with zipfile.ZipFile(baseline_archive) as package:
            if role == DIRECT_BASE_ROLE:
                info = package.getinfo("TOME_II_B/" + name)
                require(info.file_size == expected["bytes"]
                        and stat.S_IMODE(info.external_attr >> 16) == expected["mode"],
                        "Original direct base ZIP metadata differs")
                with package.open(info) as source:
                    shutil.copyfileobj(source, spool, BLOCK)
                found = True
            else:
                bundles = {
                    "historical_asset_bundle": "records/HISTORICAL_ASSETS.tar.xz",
                    "reused_text_asset_bundle": REUSED_TEXT_PATH,
                    "reused_cp25_text_asset_bundle": REUSED_CP25_TEXT_PATH,
                }
                require(role in bundles, "Unapproved immutable spool role")
                with package.open("TOME_II_B/" + bundles[role]) as compressed:
                    with lzma.LZMAFile(compressed, "r") as decoded:
                        with tarfile.open(fileobj=decoded, mode="r|") as archive:
                            for info in archive:
                                if info.name != name:
                                    continue
                                require(not found and info.isfile()
                                        and (info.size, info.mode)
                                            == (expected["bytes"], expected["mode"]),
                                        "Original immutable member header differs")
                                with archive.extractfile(info) as source:
                                    shutil.copyfileobj(source, spool, BLOCK)
                                found = True
                        for padding in iter(lambda: decoded.read(BLOCK), b""):
                            require(not any(padding), "Nonzero trailing original tar padding")
                    require(compressed.read(1) == b"", "Original compressed source not at EOF")
        require(found, "Original immutable member absent")
        spool.flush()
        os.fchmod(spool.fileno(), expected["mode"])
        spool.seek(0)
        digest, count = hashlib.sha256(), 0
        for data in iter(lambda: spool.read(BLOCK), b""):
            digest.update(data)
            count += len(data)
        require((count, digest.hexdigest()) == (expected["bytes"], expected["sha256"]),
                "Captured immutable base bytes differ")
        spool.seek(0)
        yield spool
    finally:
        spool.close()


def build_recipe(base_stream, target_stream, target, base, role, block_bytes):
    """Bounded blocks, native byte search, exact target/literal hashes; no difflib."""
    before = os.fstat(target_stream.fileno())
    target_stream.seek(0)
    operations = []
    literal_hash, target_hash = hashlib.sha256(), hashlib.sha256()
    literal_bytes = target_bytes = hint = 0
    require(base["bytes"] > 0, "Empty immutable base is not permitted")
    with mmap.mmap(base_stream.fileno(), 0, access=mmap.ACCESS_READ) as mapped:
        for piece in iter(lambda: target_stream.read(block_bytes), b""):
            target_hash.update(piece)
            target_bytes += len(piece)
            found = mapped.find(piece, hint)
            if found < 0 and hint:
                found = mapped.find(piece)
            if found >= 0:
                operation = ["COPY", found, len(piece)]
                hint = found + len(piece)
            else:
                operation = ["LITERAL", literal_bytes, len(piece)]
                literal_hash.update(piece)
                literal_bytes += len(piece)
            if (operations and operations[-1][0] == operation[0]
                    and operations[-1][1] + operations[-1][2] == operation[1]):
                operations[-1][2] += operation[2]
            else:
                operations.append(operation)
    after = os.fstat(target_stream.fileno())
    require((before.st_ino, before.st_size, before.st_mtime_ns, before.st_mode)
            == (after.st_ino, after.st_size, after.st_mtime_ns, after.st_mode)
            and (target_bytes, target_hash.hexdigest(), stat.S_IMODE(after.st_mode))
                == identity_key(target), "Target changed while deriving recipe")
    literal_sha = literal_hash.hexdigest()
    result = {
        **basic(target), "provider_bundle": role, "provider_member": base["path"],
        "base_bytes": base["bytes"], "base_sha256": base["sha256"], "base_mode": base["mode"],
        "block_bytes": block_bytes,
        "literal_member": LITERAL_NAMESPACE + literal_sha + ".bin" if literal_bytes else None,
        "literal_bytes": literal_bytes, "literal_sha256": literal_sha, "operations": operations,
    }
    validate_recipe(result, target, base, role, block_bytes)
    return result


class LiteralRanges:
    def __init__(self, source, recipe):
        self.source = source
        self.ranges = []
        position = 0
        for kind, offset, length in recipe["operations"]:
            if kind == "LITERAL":
                self.ranges.append([position, length])
            position += length
        self.cursor = 0

    def read(self, size):
        result = bytearray()
        while len(result) < size and self.cursor < len(self.ranges):
            offset, remaining = self.ranges[self.cursor]
            amount = min(size - len(result), remaining)
            self.source.seek(offset)
            data = self.source.read(amount)
            require(len(data) == amount, "Frozen literal source shortened")
            result.extend(data)
            self.ranges[self.cursor][0] += amount
            self.ranges[self.cursor][1] -= amount
            if self.ranges[self.cursor][1] == 0:
                self.cursor += 1
        return bytes(result)


def tar_info(row):
    info = tarfile.TarInfo(row["path"])
    info.size, info.mode = row["bytes"], row["mode"]
    info.uid = info.gid = info.mtime = 0
    info.uname = info.gname = ""
    return info


def checked_tar_add(archive, row, source):
    reader = CheckedReader(source)
    archive.addfile(tar_info(row), reader)
    require((reader.count, reader.sha.hexdigest()) == (row["bytes"], row["sha256"]),
            "Encoded member bytes differ: " + row["path"])


def encode_direct_bases(output_path, baseline_archive, prior):
    originals = direct_originals(prior)
    with output_path.open("xb") as output:
        with lzma.LZMAFile(output, "w", format=lzma.FORMAT_XZ, check=lzma.CHECK_CRC64,
                          filters=[dict(DIRECT_ENCODER_PROFILE)]) as encoded:
            with tarfile.open(fileobj=encoded, mode="w|", format=tarfile.PAX_FORMAT) as archive:
                with zipfile.ZipFile(baseline_archive) as package:
                    for name in sorted(originals):
                        row = originals[name]
                        info = package.getinfo("TOME_II_B/" + name)
                        require(info.file_size == row["bytes"]
                                and stat.S_IMODE(info.external_attr >> 16) == row["mode"],
                                "Original direct PDF ZIP metadata differs")
                        with package.open(info) as source:
                            checked_tar_add(archive, row, source)
                            require(source.read(1) == b"", "Original direct base has trailing bytes")
        output.flush()
        os.fsync(output.fileno())
    output_path.chmod(0o644)
    size, digest = identity(output_path)
    return direct_descriptor(prior, {
        "path": DIRECT_BASE_BUNDLE_PATH, "bytes": size, "sha256": digest, "mode": 0o644,
        "files": 2, "original_bytes": sum(row["bytes"] for row in originals.values()),
    })


def emit_virtual_raw_leaves(archive, baseline_archive, old_index, expected_leaves):
    """One old-stream pass; exact originals are captured as new immutable payload leaves."""
    emitted = set()
    expected_order = [row["path"] for row in expected_leaves]
    actual_order = []
    with zipfile.ZipFile(baseline_archive) as package:
        with package.open("TOME_II_B/" + REUSED_CP25_TEXT_PATH) as compressed:
            with lzma.LZMAFile(compressed, "r") as decoded:
                with tarfile.open(fileobj=decoded, mode="r|") as original:
                    for row in old_index["files"]:
                        info = original.next()
                        require(info is not None and info.isfile()
                                and (info.name, info.size, info.mode)
                                    == (row["path"], row["bytes"], row["mode"]),
                                "Exact original CP25 member order/header differs")
                        with original.extractfile(info) as source:
                            checked = CheckedReader(source)
                            leaf_name = raw_payload_name(row)
                            if row["path"] not in MASTER_PATHS and leaf_name not in emitted:
                                leaf = basic(row)
                                leaf["path"] = leaf_name
                                archive.addfile(tar_info(leaf), checked)
                                emitted.add(leaf_name)
                                actual_order.append(leaf_name)
                            for data in iter(lambda: checked.read(BLOCK), b""):
                                pass
                            require((checked.count, checked.sha.hexdigest())
                                    == (row["bytes"], row["sha256"]),
                                    "Original CP25 member payload differs")
                    require(original.next() is None, "Undeclared original CP25 member")
                for padding in iter(lambda: decoded.read(BLOCK), b""):
                    require(not any(padding), "Nonzero original CP25 tar padding")
            require(compressed.read(1) == b"", "Original CP25 compressed input not exhausted")
    require(actual_order == expected_order, "Virtual raw leaf emission order differs")


def prepare_recipes(root, baseline_archive, prior, cp24, layout, rows, scratch):
    catalogs = layout["catalogs"]
    virtual_patches, current_patches, literal_sources = [], [], {}
    for name in MASTER_PATHS:
        base = catalogs["reused_text_asset_bundle"][name]
        target = catalogs["reused_cp25_text_asset_bundle"][name]
        with immutable_spool(baseline_archive, "reused_text_asset_bundle", name, base, scratch) as source:
            with immutable_spool(baseline_archive, "reused_cp25_text_asset_bundle", name, target, scratch) as destination:
                recipe = build_recipe(source, destination, target, base,
                                      "reused_text_asset_bundle", MASTER_BLOCK_BYTES)
        virtual_patches.append(recipe)
        if recipe["literal_bytes"]:
            literal_sources.setdefault(recipe["literal_member"], ("original_cp25", recipe))
    for name in sorted(layout["patch_targets"]):
        target = rows[name]
        if name in MASTER_PATHS:
            candidates = [("reused_cp25_text_asset_bundle",
                           catalogs["reused_cp25_text_asset_bundle"][name], MASTER_BLOCK_BYTES)]
        else:
            candidates = [(DIRECT_BASE_ROLE, catalogs[DIRECT_BASE_ROLE][member], PDF_BLOCK_BYTES)
                          for member in PDF_NAMES]
        options = []
        for role, base, block in candidates:
            with immutable_spool(baseline_archive, role, base["path"], base, scratch) as source:
                with (root / name).open("rb") as destination:
                    options.append(build_recipe(source, destination, target, base, role, block))
        recipe = min(options, key=lambda r: (r["literal_bytes"], len(r["operations"]), r["provider_member"]))
        current_patches.append(recipe)
        if recipe["literal_bytes"]:
            literal_sources.setdefault(recipe["literal_member"], ("current", recipe))
    validate_current_recipes(current_patches, layout, rows)
    return virtual_patches, current_patches, literal_sources


def encode_fresh(output_path, root, baseline_archive, old_index, raw_leaves,
                 logical, literals, literal_sources, scratch):
    with output_path.open("xb") as output:
        with lzma.LZMAFile(output, "w", format=lzma.FORMAT_XZ, check=lzma.CHECK_CRC64,
                          filters=[dict(ENCODER_PROFILE)]) as encoded:
            with tarfile.open(fileobj=encoded, mode="w|", format=tarfile.PAX_FORMAT) as archive:
                emit_virtual_raw_leaves(archive, baseline_archive, old_index, raw_leaves)
                for row in logical:
                    with (root / row["path"]).open("rb") as source:
                        before = os.fstat(source.fileno())
                        checked_tar_add(archive, row, source)
                        after = os.fstat(source.fileno())
                    require((before.st_ino, before.st_size, before.st_mtime_ns, before.st_mode)
                            == (after.st_ino, after.st_size, after.st_mtime_ns, after.st_mode),
                            "Frozen logical payload changed during encoding")
                for row in literals:
                    kind, recipe = literal_sources[row["path"]]
                    if kind == "original_cp25":
                        with immutable_spool(baseline_archive, "reused_cp25_text_asset_bundle",
                                             recipe["path"], basic(recipe), scratch) as source:
                            checked_tar_add(archive, row, LiteralRanges(source, recipe))
                    else:
                        with (root / recipe["path"]).open("rb") as source:
                            before = os.fstat(source.fileno())
                            checked_tar_add(archive, row, LiteralRanges(source, recipe))
                            after = os.fstat(source.fileno())
                        require((before.st_ino, before.st_size, before.st_mtime_ns, before.st_mode)
                                == (after.st_ino, after.st_size, after.st_mtime_ns, after.st_mode),
                                "Frozen literal target changed during encoding")
        output.flush()
        os.fsync(output.fileno())
    output_path.chmod(0o644)
    return identity(output_path)

def main():
    memory_guard = install_address_space_limit()
    environment = native_encoder_record()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--baseline-archive", type=Path, required=True)
    parser.add_argument("--freeze-receipt", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    baseline_archive = args.baseline_archive.resolve()
    freeze_path = args.freeze_receipt.resolve()
    require(root.name == "TOME_II_B" and freeze_path.is_relative_to(root) and freeze_path.is_file(),
            "Exact deliverable root and existing in-tree freeze receipt required")
    freeze_name = freeze_path.relative_to(root).as_posix()
    freeze = json.loads(freeze_path.read_bytes())
    require_packaging_time(freeze)
    require(freeze.get("checkpoint") == 27 and freeze.get("authorized_by") == "root"
            and freeze.get("workers_paused") is True
            and freeze.get("authorize_text_bundle_preparation") is True
            and freeze.get("text_bundle_outputs") == [TEXT_INDEX_PATH],
            "Root must authorize the one logical index and both external encodings")
    archive = Path(freeze["archive"]).resolve()
    require(archive.name == "TOME_II_B_checkpoint_27.zip" and not archive.is_relative_to(root)
            and archive != baseline_archive and not archive.exists(),
            "Concrete new archive destination must be separate and absent")
    bundle_path = external_bundle_path(root, freeze)
    direct_path = external_direct_base_path(root, freeze)
    recoded_path = external_reencoded_cp24_path(root, freeze)
    recoded = expected_cp24_reencoding()
    index_path = root / TEXT_INDEX_PATH
    require(not bundle_path.exists() and not direct_path.exists() and not index_path.exists(),
            "Refuse to replace any prepared output")
    require(index_path.parent.is_dir(), "Logical index parent must preexist")
    require(identity(baseline_archive) == (CP25_ARCHIVE_BYTES, CP25_ARCHIVE_SHA),
            "Exact original CP25 archive identity differs")
    immediate_prior = read_immediate_prior(root)
    prior_raw = (root / HISTORY_PATH).read_bytes()
    require(hashlib.sha256(prior_raw).hexdigest() == BASELINE_MANIFEST_SHA,
            "Exact immutable CP25 provider manifest required")
    with zipfile.ZipFile(baseline_archive) as package:
        require(package.read("TOME_II_B/PACKAGE_MANIFEST.json") == prior_raw,
                "Original archive manifest differs from exact retained baseline")
    prior = json.loads(prior_raw)
    del prior_raw
    started = utc()
    initial = census(root)
    rows = {r["path"]: r for r in initial["files"]}
    validate_cp24_reencoding({REENCODED_CP24_ROLE: recoded}, rows,
                             (root / REUSED_TEXT_INDEX_PATH).read_bytes())
    old_rows = {r["path"]: r for r in prior["files"]
                + prior["empty_generated_auxiliaries_represented_by_metadata"]}
    require(set(old_rows) <= set(rows)
            and {r["path"] for r in prior["directories"]}
                <= {r["path"] for r in initial["directories"]},
            "An original CP25 logical file/directory path is missing")
    immediate_rows = {r["path"]: r for r in immediate_prior["files"]
                      + immediate_prior["empty_generated_auxiliaries_represented_by_metadata"]}
    require(set(immediate_rows) <= set(rows)
            and {r["path"] for r in immediate_prior["directories"]}
                <= {r["path"] for r in initial["directories"]},
            "An immediate-prior CP26 logical file/directory path is missing")
    require(rows["PACKAGE_MANIFEST.json"]["mode"]
            == rows[IMMEDIATE_PRIOR_HISTORY_PATH]["mode"],
            "Immediate-prior manifest history mode differs")
    del immediate_prior, immediate_rows
    gc.collect()
    cp24, old_text, active, recent_text, recent_active = read_reused_text_inputs(root, prior, rows)
    old_index = json.loads((root / REUSED_CP25_TEXT_INDEX_PATH).read_bytes())
    layout = derive_layout(prior, cp24, rows, freeze_name)
    require(len(layout["catalogs"]["historical_asset_bundle"]) == 2438,
            "Historical member count differs")
    hname = prior["historical_asset_bundle"]["path"]
    require(identity_key(rows[hname]) == identity_key(old_rows[hname]),
            "Historical transport bytes/mode changed")
    print(json.dumps({"phase": "frozen recipe selection", "current_patch_targets": len(layout["patch_targets"]),
                      "virtual_cp25_original_members": 196,
                      "ordinary_fresh_files": len(layout["logical"]),
                      "memory_guard": memory_guard, "new_checkpoint_archive_created": False}), flush=True)
    with tempfile.TemporaryDirectory(prefix="cp27_v31_prepare_", dir=bundle_path.parent) as scratch:
        # All scratch data are private immutable-source spools, never a full tree snapshot.
        maximum_pair = max(layout["catalogs"]["reused_text_asset_bundle"][n]["bytes"]
                           + layout["catalogs"]["reused_cp25_text_asset_bundle"][n]["bytes"]
                           for n in MASTER_PATHS)
        space = os.statvfs(scratch)
        require(space.f_bavail * space.f_frsize >= maximum_pair + 32 * BLOCK,
                "Insufficient actual scratch filesystem capacity for one master base/target pair")
        virtual_patches, patches, literal_sources = prepare_recipes(
            root, baseline_archive, prior, cp24, layout, rows, scratch)
        virtual, raw_leaves = virtual_descriptor(old_index, virtual_patches)
        validate_virtual(virtual, old_index, prior, cp24)
        literals = literal_table(virtual_patches + patches)
        encoded_rows = raw_leaves + layout["logical"] + literals
        require(len({r["path"] for r in encoded_rows}) == len(encoded_rows),
                "Fresh encoded namespaces overlap")
        direct = encode_direct_bases(direct_path, baseline_archive, prior)
        gc.collect()  # No base mmap remains before the explicitly capped fresh8 encoder is allocated.
        bundle_bytes, bundle_sha = encode_fresh(
            bundle_path, root, baseline_archive, old_index, raw_leaves,
            layout["logical"], literals, literal_sources, scratch)
    require(census(root) == initial, "Any original path/bytes/mode changed during preparation")
    current_providers = dict(layout["providers"])
    current_providers.update({name: "retained_member_patch" for name in layout["patch_targets"]})
    selected = {r["path"] for r in layout["logical"]}
    reused = reused_text_descriptor(cp24["text_asset_bundle"], rows, old_text, active,
                                    selected, layout["aliases"], current_providers, 24)
    reused_cp25 = reused_text_descriptor(prior["text_asset_bundle"], rows, recent_text, recent_active,
                                         selected, layout["aliases"], current_providers, 25)
    reused_cp25.update(virtual_transport=True, reconstruction=virtual)
    index = {
        "format": TEXT_INDEX_FORMAT, "checkpoint": 27, "baseline_checkpoint": 25,
        "baseline_manifest_sha256": BASELINE_MANIFEST_SHA,
        "immediate_prior_checkpoint": IMMEDIATE_PRIOR["checkpoint"],
        "immediate_prior_manifest_sha256": IMMEDIATE_PRIOR["manifest_sha256"],
        "started_utc": started, "bundle_completed_utc": utc(),
        "preparer_path": Path(__file__).resolve().relative_to(root).as_posix(),
        "preparer_sha256": identity(Path(__file__).resolve())[1],
        "freeze_receipt": freeze_name, "freeze_receipt_sha256": rows[freeze_name]["sha256"],
        "preparation_input_census_sha256": canonical_digest(initial),
        "preparation_input_files": len(initial["files"]),
        "selection_policy": selection_policy(layout),
        "compression": {
            "container": "single PAX tar in one XZ stream", "xz_check": "CRC64",
            "filter": "LZMA2", "mode": "NORMAL", "match_finder": "BT4",
            "dictionary_bytes": DICTIONARY_BYTES, "nice_len": 128, "depth": 0,
            "lc": 3, "lp": 0, "pb": 2,
            "metadata": "regular-file member identities and modes; uid/gid/mtime normalized to zero",
        },
        "memory_guard": memory_guard,
        "encoding_environment": environment,
        REENCODED_CP24_ROLE: recoded,
        "external_reencoded_cp24_input_path": str(recoded_path),
        "bundle": {
            "path": TEXT_BUNDLE_PATH, "bytes": bundle_bytes, "sha256": bundle_sha, "mode": 0o644,
            "files": len(encoded_rows), "original_bytes": sum(r["bytes"] for r in encoded_rows),
            "logical_files": len(layout["logical"]),
            "logical_original_bytes": sum(r["bytes"] for r in layout["logical"]),
        },
        "external_prepared_path": str(bundle_path),
        "external_direct_base_prepared_path": str(direct_path),
        "transport_only": True,
        "retained_member_aliases": [layout["aliases"][n] for n in sorted(layout["aliases"])],
        "retained_member_patches": patches,
        "retained_direct_asset_bundle": direct,
        "reused_text_asset_bundle": reused,
        "reused_cp25_text_asset_bundle": reused_cp25,
        "virtual_raw_files": raw_leaves,
        "logical_files": layout["logical"],
        "literal_files": literals,
        "files": encoded_rows,
        "status": "Prepared exact immutable leaves and recipes; independent reconstruction of original CP24/CP25 compressed bytes and complete six-stream verification remain required.",
    }
    validate_prepared_metadata(index, prior, cp24, rows, freeze_name, old_index)
    require(identity(baseline_archive) == (CP25_ARCHIVE_BYTES, CP25_ARCHIVE_SHA),
            "Original CP25 archive changed during preparation")
    require(external_reencoded_cp24_path(root, freeze) == recoded_path,
            "Immutable CP24 input changed during preparation")
    with index_path.open("x", encoding="utf-8") as output:
        json.dump(index, output, ensure_ascii=False, indent=2)
        output.write("\n")
        output.flush()
        os.fsync(output.fileno())
    index_path.chmod(0o644)
    final = census(root)
    final["files"] = [r for r in final["files"] if r["path"] != TEXT_INDEX_PATH]
    require(final == initial, "Final original census differs after the one allowed logical-index addition")
    print(json.dumps({
        "completed_utc": utc(), "bundle": index["bundle"], "direct_base_bundle": direct,
        "index_path": TEXT_INDEX_PATH, "index_bytes_sha256": identity(index_path),
        "complete_original_pre_post_census_equality": True,
        "only_new_logical_paths": [TEXT_INDEX_PATH],
        "external_encoding_paths": [str(direct_path), str(bundle_path)],
        "virtual_cp25_transport_requires_exact_regeneration": True,
        "virtual_raw_payload_members": len(raw_leaves), "virtual_master_recipes": 4,
        "current_recipes": len(patches), "retained_member_alias_count": len(layout["aliases"]),
        "new_checkpoint_archive_created": False,
        "independent_complete_six_stream_verification_required": True,
        "original_cp24_logical_container_requires_exact_regeneration": True,
        "immutable_reencoded_cp24_input_path": str(recoded_path),
    }, indent=2), flush=True)


if __name__ == "__main__":
    try:
        main()
    except MemoryError:
        raise SystemExit("CP27 v31 preparer reached its explicit address-space guard; partial external outputs remain for root review.")
