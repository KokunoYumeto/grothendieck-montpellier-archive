'New CP27 v32 lossless writer. Four physical streams plus mandatory exact virtual CP25 reconstruction preserve every logical file, mode, directory and original member. Root owns all execution and independent verification before publication.'

from __future__ import annotations

import argparse
import re
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import zipfile
import ctypes
import sys
import _lzma


BLOCK = 1024 * 1024

COMPACT_CP24_ROLE = "compact_cp24_asset_bundle"
COMPACT_CP24_PATH = "records/COMPACT_CP24_ASSETS_CP27_V32.tar.xz"
COMPACT_CP24_BYTES = 23153448
COMPACT_CP24_SHA256 = "60ad52ab35997f969331232ec2dbce36a0d175f4a1891db97352d7a09b471286"
CP24_RAW_TAR_BYTES = 564766720
CP24_RAW_TAR_SHA256 = "d1808e3fdd545913b78c4fe00da5ed469916a5f03a74f1ab4a08f6a1c8afe495"
VIRTUAL_CP24_STORAGE = "virtual_cp24_container"
VIRTUAL_LOGICAL_PATHS = ["records/TEXT_ASSETS_CP24_V6.tar.xz"]
# Root's actual seven-phase acceptance is retained as exact logical receipt rows.
COMPACT_RECONSTRUCTION_ADMITTED = True
CP24_MEASUREMENT_RECEIPTS = json.loads(r'''[
  {
    "path": "records/CHECKPOINT27_CP24_FRESH_ACTUAL_ACCEPTANCE_V1_20261207/actual_small_metadata/COMPLETE_FRESH_CP24_RECOVERY_AND_REPLAY_V4.json",
    "bytes": 50981,
    "sha256": "b9c34dbe7336c01d15fa0b20b783dc8da81a249c908f0d69be75ef16ec3c7739",
    "mode": 420
  },
  {
    "path": "records/CHECKPOINT27_CP24_FRESH_ACTUAL_ACCEPTANCE_V1_20261207/ROOT_ACTUAL_ACCEPTANCE_V1.json",
    "bytes": 15108,
    "sha256": "ee105de385baec6d15bf172c7dda81404206877166ef1e0aabe45c9ff64e425a",
    "mode": 420
  },
  {
    "path": "records/CHECKPOINT27_CP24_V4_ROOT_ACTUAL_EXECUTION_20261207/ACTUAL_ROOT_EXECUTION_V1.json",
    "bytes": 2434,
    "sha256": "60026ca7486776d6d65be88c861248912c4fa1504c528bf3725a0558100ff083",
    "mode": 420
  }
]''')
COMPACT_CP24_DESCRIPTOR_BASE = json.loads(r'''{
  "format": "tome-compact-cp24-original-tar-v32",
  "path": "records/COMPACT_CP24_ASSETS_CP27_V32.tar.xz",
  "bytes": 23153448,
  "sha256": "60ad52ab35997f969331232ec2dbce36a0d175f4a1891db97352d7a09b471286",
  "mode": 420,
  "transport_only": true,
  "files": 3358,
  "original_bytes": 317439580,
  "raw_tar": {
    "bytes": 323512320,
    "sha256": "623d60fe7da3a0eb8edfa029ec0eb8c3550a50a44f13f9e7c529e60d24095cc7"
  },
  "recipe": {
    "path": "__CP24_STRUCTURAL_MEASUREMENT_V1__/recipe.json",
    "bytes": 3953459,
    "sha256": "e442e67f9cfd2ecf9e0b432b0c7246f3e731561cd0c33935f18e4482849f9b60",
    "mode": 420
  },
  "skeleton": {
    "path": "__CP24_STRUCTURAL_MEASUREMENT_V1__/original_tar_skeleton.bin",
    "bytes": 3037207,
    "sha256": "5cbd93dbe1d62a6c6e41ae48611998fa6d94be0903baf6bac3f12b4d8aea494e",
    "mode": 420
  },
  "original_container": {
    "path": "records/TEXT_ASSETS_CP24_V6.tar.xz",
    "bytes": 44817076,
    "sha256": "a113aba39d910d40ee9ec0dffa8417c7a5a6f244537064ec34fbda072317ce0b",
    "mode": 420
  },
  "original_raw_tar": {
    "bytes": 564766720,
    "sha256": "d1808e3fdd545913b78c4fe00da5ed469916a5f03a74f1ab4a08f6a1c8afe495"
  },
  "original_index": {
    "path": "records/CHECKPOINT24_TEXT_ASSET_BUNDLE_INDEX_V6_20261206.json",
    "bytes": 774094,
    "sha256": "e6fe5dbbed6ffaeb774d1239efb4ceb3dc5714a6d614a5f836abd5de10aae608",
    "mode": 420
  },
  "reconstruction_format": "tome-cp24-immutable-history-skeleton-measurement-v1",
  "historical_provider_role": "historical_asset_bundle",
  "historical_provider_files": 17,
  "historical_provider_bytes": 96849748,
  "historical_providers": [
    {
      "path": "records/history/ch03_before_author_year_suffix_fix/TOME_WITH_HIS_TEXT.tex",
      "bytes": 49,
      "sha256": "3ced1b93437d115bc55b965f8eadc9cd69fd3661c43a0a474bec8294701f53e2",
      "mode": 420
    },
    {
      "path": "records/history/ch03_before_author_year_suffix_fix/logs/bibtex_TOME.txt",
      "bytes": 366,
      "sha256": "8f63ac2d804d3997202245435f6dcf002fd6eeff997e445c7526871eb12fd869",
      "mode": 420
    },
    {
      "path": "records/history/ch03_before_author_year_suffix_fix/logs/bibtex_TOME_WITH_HIS_TEXT.txt",
      "bytes": 380,
      "sha256": "a3ca4eb0d9827060a313ded3bf9525633a4fcd8a90185e5ed8eef96d87fd09ff",
      "mode": 420
    },
    {
      "path": "records/history/ch03_scoped_application_20261205T223856Z/INVENTORY.tsv",
      "bytes": 38211402,
      "sha256": "fdfb5770885586edd98406b8f96bbe5041ce32ebf1db51086a39321b4ea4a316",
      "mode": 420
    },
    {
      "path": "records/history/ch03_surface_zero_cycles_pre_family_method_integration_2026-12-05_7482bff8.tex",
      "bytes": 73689,
      "sha256": "7482bff8c3c54589f0082d5aa47a613ec9fddb68065052e3db071958dc9b0e49",
      "mode": 420
    },
    {
      "path": "records/history/ch04_axes_before_memory_integration/chapters/04_axes_geometry.tex",
      "bytes": 23669,
      "sha256": "3f021c09c4f899f71e2e2ec52602c2a07598031bfb2c154cc62c6043e8212e7b",
      "mode": 420
    },
    {
      "path": "records/history/ch04_axes_before_memory_integration/chapters/04_axes_monodromy.tex",
      "bytes": 30700,
      "sha256": "d2c4c0cdd710097cd2f1b2005144e332ff77de71c048bd5599bf7b9e9410e3d2",
      "mode": 420
    },
    {
      "path": "records/history/ch04_axes_exact_placement_20261206/CHECK_EVENTS.tsv",
      "bytes": 11677197,
      "sha256": "fb7aca6170dd04257ff7583805e424e4977706d9109e2a4e8b299550e93afcb0",
      "mode": 420
    },
    {
      "path": "records/history/ch04_axes_exact_placement_20261206/INVENTORY.tsv",
      "bytes": 38977732,
      "sha256": "57456ee8c26cb3d6e91d3924c408ae53cd66910c5761ff6124505bc3a0eb874d",
      "mode": 420
    },
    {
      "path": "records/history/ch04_axes_exact_placement_20261206/records/INVENTORY_AMENDMENTS.jsonl",
      "bytes": 7401414,
      "sha256": "3c77d7c1f1ab716cc2b53db8ff61811132109b2ef25359dcbd9d7dc24398b4db",
      "mode": 420
    },
    {
      "path": "records/history/ch04_before_axes_integration_20261206/chapters/04_axes_geometry.tex",
      "bytes": 25630,
      "sha256": "aedfe1d4d56e5676b3914442b043f7ca6f4711b3538056210006a7883cc0ab4a",
      "mode": 420
    },
    {
      "path": "records/history/ch04_before_axes_integration_20261206/chapters/04_axes_monodromy.tex",
      "bytes": 33291,
      "sha256": "61b1edfcfccd9c9373d657fa98c0456f4555bde87df9285ff818dff238ed0a5a",
      "mode": 420
    },
    {
      "path": "records/history/ch04_before_axes_integration_20261206/chapters/04_axes_transfer.tex",
      "bytes": 38847,
      "sha256": "84514d7578a33219b6ee5ba9163acaf52184b8898d71e518108a8cc88c60e9c1",
      "mode": 420
    },
    {
      "path": "records/history/ch04_before_layout_and_normalization_20261206/chapters/04_surface_hilbert_alternative.tex",
      "bytes": 36247,
      "sha256": "aad776c1bbd5ad3e624206d7badf39e3d7b40dca837561f444399aea940eb5d3",
      "mode": 420
    },
    {
      "path": "records/history/ch04_quote_candidates_before_checkpoint19.tsv",
      "bytes": 35,
      "sha256": "6228a1fa21b25ff9338d4ac1909c53630f7e1715ecae70cb34f2f1b60df938b3",
      "mode": 420
    },
    {
      "path": "records/layout/ch04_post20_final_20261206/TOME.aux",
      "bytes": 159549,
      "sha256": "469582bf09615528b62769144cc674d3591802363e6e6a3bb7f44fbd2688ad12",
      "mode": 420
    },
    {
      "path": "records/layout/ch04_post20_final_20261206/TOME_WITH_HIS_TEXT.aux",
      "bytes": 159551,
      "sha256": "76f810c9bf398073ab49d49c8260a17b55249940c30d2045eb86fd999ea986c7",
      "mode": 420
    }
  ],
  "compression": {
    "container": "single PAX tar in one XZ stream",
    "xz_check": "CRC64",
    "filter": "LZMA2",
    "mode": "NORMAL",
    "match_finder": "BT4",
    "dictionary_bytes": 8388608,
    "nice_len": 128,
    "depth": 0,
    "lc": 3,
    "lp": 0,
    "pb": 2,
    "metadata": "compact recipe, exact raw skeleton and content-addressed regular payload blobs; uid/gid/mtime normalized to zero"
  },
  "original_recompression": {
    "container": "single PAX tar in one XZ stream",
    "xz_check": "CRC64",
    "filter": "LZMA2",
    "mode": "NORMAL",
    "match_finder": "BT4",
    "dictionary_bytes": 4194304,
    "nice_len": 128,
    "depth": 0,
    "lc": 3,
    "lp": 0,
    "pb": 2,
    "metadata": "original regular-file paths, byte counts and modes; uid/gid/mtime normalized to zero"
  }
}''')

LIMIT = 536870912 - 1048576
PREFIX = "TOME_II_B/"
FORMAT = 'tome-full-lossless-checkpoint-v32'
SOURCE_ROOTS = (
    Path("/tmp/tome_supplied_source_20261206T2114Z"),
    Path("/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_001/extracted"),
    Path("/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_004"),
)
HISTORY_PATH = 'records/history/CHECKPOINT26_CP25_BASELINE_V29_20261206/PACKAGE_MANIFEST_CHECKPOINT25.json'
BASELINE = {'checkpoint': 25, 'archive_bytes': 532838638, 'archive_sha256': 'b2be01077aabcbde4cabfb8b923becd89e1c92461af4ef689c167bb2a50035be', 'manifest_sha256': '7494a53160e710f45f162f1532577bb674c6596b7294cf4ee60ab7ab8fc95305', 'manifest_history_path': 'records/history/CHECKPOINT26_CP25_BASELINE_V29_20261206/PACKAGE_MANIFEST_CHECKPOINT25.json', 'historical_bundle_sha256': '1bca1c223bc4cf0e6f221bf80c41a5a31ee478bdbacbe7635552ce520a405a54', 'reused_text_bundle_sha256': 'a113aba39d910d40ee9ec0dffa8417c7a5a6f244537064ec34fbda072317ce0b', 'reused_text_index_sha256': 'e6fe5dbbed6ffaeb774d1239efb4ceb3dc5714a6d614a5f836abd5de10aae608', 'reused_cp25_text_bundle_sha256': '277c9ec5e382a3cc9375aef722d738c168f2edfecdf31a1be7ef3dcd6a71d03f', 'reused_cp25_text_index_sha256': 'c42f2d3f59677fe2f370b393816cfbf47a315f79e05bab76cab6925188047ee8'}


TEXT_BUNDLE_PATH = 'records/TEXT_ASSETS_CP27_V32.tar.xz'
TEXT_INDEX_PATH = 'records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V32_20261207.json'
TEXT_INDEX_FORMAT = 'tome-checkpoint27-text-assets-v32'
TEXT_PREPARER_PATH = 'code/checkpoint27_text_bundle_prepare_v32_20261207.py'
TEXT_SUFFIXES = frozenset({".tsv", ".json", ".jsonl", ".md", ".tex", ".bib", ".txt", ".log", ".csv", ".patch", ".py", ".sh", ".sty", ".cls", ".aux", ".toc", ".out", ".bbl", ".blg", ".fls", ".fdb_latexmk", ".yaml", ".yml", ".part", ".js", ".diff", ".bst", ".sha256", ".list", ".stderr", ".stdout", ".png"})
ADDED_TEXT_COMPOUND_ENDINGS = (".aux.interrupted", ".md.before", ".out.interrupted")
ADDED_TEXT_CONTENT_GUARD = "strict incremental UTF-8; NUL bytes rejected; applied to .stdout and exactly the listed compound endings; invalid bytes fail, never change selection"
ACTIVE_SOURCE_PATHS = (
    "code/checkpoint27_text_bundle_prepare_v32_20261207.py",
    "code/checkpoint27_lossless_reuse_writer_v32_20261207.py",
    "code/checkpoint27_lossless_verify_v32_20261207.py",
    "code/checkpoint27_archive_only_cold_replay_v32_20261207.py",
    "code/checkpoint27_run_external_gate_v32_v1_20261207.py",
    "code/checkpoint27_writer_with_size_receipt_v32_v1_20261207.py",
    "code/checkpoint27_freeze_v32_v1_20261207.py",
)



def text_eligible(name, row, covered, excluded):
    return (row["bytes"] > 0 and name not in covered and name not in excluded
            and (PurePosixPath(name).suffix.lower() in TEXT_SUFFIXES
                 or any(name.lower().endswith(ending) for ending in ADDED_TEXT_COMPOUND_ENDINGS)))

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
    size, digest_value = file_identity(physical)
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


def expected_compact_cp24():
    value = json.loads(json.dumps(COMPACT_CP24_DESCRIPTOR_BASE))
    value["measurement_receipts"] = [dict(row) for row in CP24_MEASUREMENT_RECEIPTS]
    return value

def validate_compact_cp24(manifest, rows, index_raw=None):
    require(COMPACT_RECONSTRUCTION_ADMITTED is True and CP24_MEASUREMENT_RECEIPTS,
            "Actual compact CP24 reconstruction acceptance is required")
    descriptor = manifest.get(COMPACT_CP24_ROLE)
    require(descriptor == expected_compact_cp24(),
            "Exact accepted compact CP24 descriptor differs")
    if index_raw is not None:
        index = json.loads(index_raw)
        require(index.get("compression") == cp24_original_profile(),
                "Original CP24 encoder profile differs from its exact retained index")
    paths = set()
    for receipt in CP24_MEASUREMENT_RECEIPTS:
        name = safe_name(receipt["path"])
        require(set(receipt) == {"path", "bytes", "sha256", "mode"}
                and name not in paths and name in rows
                and all(rows[name][key] == receipt[key] for key in ("bytes", "sha256", "mode")),
                "Actual compact recovery/replay receipt not retained exactly")
        paths.add(name)
    return descriptor

def external_compact_cp24_path(root, freeze):
    value = freeze.get("external_compact_cp24_bundle_path")
    require(isinstance(value, str) and Path(value).is_absolute(),
            "Exact immutable external CP24 encoding input required")
    result = Path(value).resolve()
    others = {Path(freeze[key]).resolve() for key in
              ("archive", "external_text_bundle_path", "external_direct_base_bundle_path")}
    require(value == str(result) and not result.is_relative_to(root) and result not in others
            and result.is_file() and not result.is_symlink()
            and freeze.get("compact_cp24_transport_only_archive_path") == COMPACT_CP24_PATH
            and freeze.get("immutable_compact_cp24_input") == {
                "bytes": COMPACT_CP24_BYTES, "sha256": COMPACT_CP24_SHA256, "mode": 0o644}
            and freeze.get("external_child_address_space_caps_mib", {}).get("prepare") == 192,
            "Immutable CP24 external input/freeze/profile binding differs")
    require(not (root / COMPACT_CP24_PATH).exists()
            and not (root / COMPACT_CP24_PATH).is_symlink(),
            "Nonlogical compact CP24 representation collides with the frozen logical tree")
    require(file_identity(result) == (COMPACT_CP24_BYTES, COMPACT_CP24_SHA256)
            and stat.S_IMODE(result.stat().st_mode) == 0o644,
            "Accepted immutable compact CP24 external bytes or mode differ")
    return result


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
        require(tree.is_dir() and not tree.is_symlink() and tree.resolve() == tree,
                "Missing or nonphysical required supplied-source tree: " + str(tree))
        count = 0
        aggregate = hashlib.sha256()
        for path in sorted(tree.rglob("*")):
            require(not path.is_symlink(), "Symlink inside supplied-source tree: " + str(path))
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
            and path.parent == archive.parent and archive.parent.parent == Path("/tmp")
            and path.parent.is_dir() and path.name == PurePosixPath(TEXT_BUNDLE_PATH).name
            and freeze.get("transport_only_archive_path") == TEXT_BUNDLE_PATH,
            "External encoding path must be separate, concrete, and exactly declared")
    for name in (REUSED_CP25_TEXT_PATH, TEXT_BUNDLE_PATH):
        require(not (root / name).exists() and not (root / name).is_symlink(),
                "Transport-only archive path collides with logical TOME: " + name)
    return path



def selection_exclusions(prior, freeze_name):
    return {"PACKAGE_MANIFEST.json", HISTORY_PATH, IMMEDIATE_PRIOR_HISTORY_PATH, LEGACY_CP24_HISTORY_PATH,
            TEXT_BUNDLE_PATH, TEXT_INDEX_PATH, DIRECT_BASE_BUNDLE_PATH, COMPACT_CP24_PATH,
            prior["historical_asset_bundle"]["path"], REUSED_TEXT_PATH, REUSED_TEXT_INDEX_PATH,
            REUSED_CP25_TEXT_PATH, REUSED_CP25_TEXT_INDEX_PATH, freeze_name} | set(ACTIVE_SOURCE_PATHS)

BASELINE_MANIFEST_SHA = BASELINE['manifest_sha256']


CP25_ARCHIVE_BYTES = 532838638
CP25_ARCHIVE_SHA = "b2be01077aabcbde4cabfb8b923becd89e1c92461af4ef689c167bb2a50035be"
DIRECT_BASE_BUNDLE_PATH = "records/DIRECT_BASE_ASSETS_CP27_V32.tar.xz"
DIRECT_BASE_ROLE = "retained_direct_asset_bundle"
PDF_NAMES = ("TOME.pdf", "TOME_WITH_HIS_TEXT.pdf")
MASTER_PATHS = ("CHECK_EVENTS.tsv", "INVENTORY.tsv", "LIBRARY_LINKS.tsv",
                "records/INVENTORY_AMENDMENTS.jsonl")
MASTER_BLOCK_BYTES = 16384
PDF_BLOCK_BYTES = 128
LITERAL_NAMESPACE = "__CP27_V32_LITERAL__/"
RAW_NAMESPACE = "__CP27_V32_MEMBER__/"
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
    logical.sort(key=lambda r: (1, "", -r["bytes"], r["path"]) if PurePosixPath(r["path"]).suffix.lower() == ".png"
                 else (0, PurePosixPath(r["path"]).suffix.lower(), -r["bytes"], r["path"]))
    return {"catalogs": catalogs, "active": active, "providers": providers,
            "aliases": aliases, "patch_targets": patches, "covered": covered,
            "logical": logical, "excluded": excluded}


def selection_policy(layout):
    return {
        "eligible_suffixes": sorted(TEXT_SUFFIXES),
        "added_text_compound_endings": list(ADDED_TEXT_COMPOUND_ENDINGS),
        "added_text_content_guard": ADDED_TEXT_CONTENT_GUARD,
        "excluded_exact_paths": sorted(layout["excluded"]),
        "excluded_prefixes": [],
        "prior_covered_members_excluded": len(layout["covered"]),
        "nonempty_only": True,
        "ordering": "virtual raw leaves in original CP25 order; non-PNG logical suffix, descending byte count, path; PNG descending byte count, path; literals by minimum authenticated owner locality key",
        "patch_policy": patch_policy(),
    }

def external_direct_base_path(root, freeze):
    value = freeze.get("external_direct_base_bundle_path")
    require(isinstance(value, str) and Path(value).is_absolute(),
            "Exact external direct-base encoding path required")
    result = Path(value).resolve()
    require(value == str(result) and not result.is_relative_to(root)
            and result.parent.is_dir() and result.parent == Path(freeze["archive"]).resolve().parent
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


def literal_table(virtual_recipes, current_recipes=()):
    result, owner_keys = {}, {}
    for virtual, recipes in ((True, virtual_recipes), (False, current_recipes)):
        for recipe in recipes:
            if not recipe["literal_bytes"]:
                continue
            row = {"path": recipe["literal_member"], "bytes": recipe["literal_bytes"],
                   "sha256": recipe["literal_sha256"], "mode": 0o644}
            name = row["path"]
            require(name not in result or result[name] == row,
                    "Conflicting literal payload identities")
            result[name] = row
            if PurePosixPath(recipe["path"]).suffix.lower() == ".pdf":
                require(not virtual, "A virtual CP25 master recipe cannot be a PDF")
                key = (1, recipe["provider_member"], recipe["bytes"], recipe["sha256"], name)
            else:
                key = (0, recipe["path"], 0 if virtual else 1, recipe["sha256"], name)
            owner_keys.setdefault(name, []).append(key)
    require(set(result) == set(owner_keys), "Every literal needs an authenticated owner")
    return [result[name] for name in sorted(result, key=lambda name: min(owner_keys[name]))]

def virtual_descriptor(old_index, patches):
    members, leaves = virtual_raw_members(old_index)
    value = {
        "format": "tome-virtual-cp25-text-v32",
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
    validate_compact_cp24(index, rows)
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
    literals = literal_table(virtual["patches"], index["retained_member_patches"])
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


def reconstruction_capacity(rows, aliases, patches, virtual, raw_leaves, canonical_bytes):
    """Reserve independent verification scratch on the actual archive filesystem."""
    excluded = {"records/HISTORICAL_ASSETS.tar.xz", REUSED_TEXT_PATH}
    ordinary = max([BLOCK, canonical_bytes] + [r["bytes"] for n, r in rows.items() if n not in excluded])
    alias_pair = 2 * max([0] + [r["bytes"] for r in aliases.values()])
    virtual_literals = literal_table(virtual["patches"])
    virtual_phase = (sum(r["bytes"] for r in raw_leaves)
                     + sum(r["bytes"] for r in virtual_literals)
                     + max(r["base_bytes"] + r["bytes"] for r in virtual["patches"]))
    current_pair = max([0] + [r["base_bytes"] + r["literal_bytes"] + r["bytes"] for r in patches])
    later_phase = REUSED_TEXT_BYTES + max(REUSED_TEXT_BYTES,
        REUSED_CP25_TEXT_BYTES + max(ordinary, alias_pair, virtual_phase, current_pair, BLOCK))
    compact = expected_compact_cp24()
    compact_phase = (compact["raw_tar"]["bytes"]
                     + compact["historical_provider_bytes"] + REUSED_TEXT_BYTES)
    payload = max(later_phase, compact_phase)
    return {"virtual_logical_cp24_compressed_bytes": REUSED_TEXT_BYTES,
            "virtual_logical_cp24_disk_target_bytes": REUSED_TEXT_BYTES,
            "compact_cp24_reconstruction_phase_bytes": compact_phase,
            "later_virtual_and_logical_replay_phase_bytes": later_phase,
            "compact_base_spools_closed_before_old_cp24_callback": True,
            "payload_disk_bound_bytes": payload, "reserve_bytes": 32 * BLOCK,
            "required_available_bytes": payload + 32 * BLOCK}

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
    require(len(supplied_roots) == 3 and set(supplied_roots) == set(SOURCE_ROOTS),
            "All three exact physical original, SOURCE001 and SOURCE004 trees are required")
    require(root.name == "TOME_II_B", "Unexpected deliverable root name")
    require(archive.name == "TOME_II_B_checkpoint_27.zip", "Unexpected checkpoint archive name")
    require(not archive.is_relative_to(root) and archive != baseline_archive,
            "Archive must be outside the frozen deliverables and distinct from prior ZIP")
    require(not archive.exists(), "Refuse to replace an existing ZIP")
    require(archive.parent.is_dir(), "Concrete destination directory must already exist")
    require(freeze_path.is_relative_to(root) and freeze_path.is_file(),
            "Freeze receipt must already be an in-tree authored record")
    freeze = json.loads(freeze_path.read_bytes())
    require_packaging_time(freeze)
    require(freeze.get("checkpoint") == 27 and freeze.get("authorized_by") == "root"
            and freeze.get("workers_paused") is True
            and Path(freeze["archive"]).resolve() == archive, "Missing concrete root freeze authorization")
    started = utc()
    environment = native_encoder_record()
    require(file_identity(baseline_archive)
            == (BASELINE["archive_bytes"], BASELINE["archive_sha256"]),
            "Exact verified CP25 archive identity differs")
    immediate_prior = read_immediate_prior(root)
    prior_raw = (root / HISTORY_PATH).read_bytes()
    require(hashlib.sha256(prior_raw).hexdigest() == BASELINE["manifest_sha256"],
            "Exact immutable CP25 provider manifest/history differs")
    prior = json.loads(prior_raw)
    require(prior["checkpoint"] == 25 and prior["format"] == "tome-full-lossless-checkpoint-v26"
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
    require(by_path["PACKAGE_MANIFEST.json"]["mode"] == by_path[IMMEDIATE_PRIOR_HISTORY_PATH]["mode"],
            "Retained immediate-prior manifest must preserve the canonical prior mode")
    immediate_rows = {row["path"]: row for row in immediate_prior["files"]
                      + immediate_prior["empty_generated_auxiliaries_represented_by_metadata"]}
    require(set(immediate_rows) <= set(by_path)
            and {row["path"] for row in immediate_prior["directories"]}
                <= {row["path"] for row in initial["directories"]},
            "An immediate-prior CP26 logical file/directory path is missing")
    require(set(old_rows) <= set(by_path), "An original CP25 file path is missing")
    require({row["path"] for row in prior["directories"]} <= {row["path"] for row in initial["directories"]},
            "An original CP25 directory path is missing")
    for name, row in historical.items():
        require(all(by_path[name][key] == row[key] for key in ("bytes", "sha256", "mode")),
                "Historical member bytes or mode changed; exact transport reuse forbidden: " + name)
    bundle = dict(prior["historical_asset_bundle"])
    require(bundle["sha256"] == BASELINE["historical_bundle_sha256"]
            and all(by_path[bundle["path"]][key] == bundle[key] for key in ("bytes", "sha256")),
            "Historical transport identity differs")
    bundle["reuse"] = "Exact CP22 historical compressed bytes retained once as ZIP_STORED; every covered current path/size/SHA256/mode checked before reuse."

    cp24, old_text, active, recent_text, recent_active = read_reused_text_inputs(root, prior, by_path)
    require(freeze.get("authorize_text_bundle_preparation") is True
            and freeze.get("text_bundle_outputs") == [TEXT_INDEX_PATH],
            "Frozen authorization does not cover the exact new logical index")
    external_encoding = external_bundle_path(root, freeze)
    external_direct = external_direct_base_path(root, freeze)
    external_cp24 = external_compact_cp24_path(root, freeze)
    recoded = expected_compact_cp24()
    require(external_encoding.is_file() and external_direct.is_file(), "External encodings missing")
    text_index_raw = (root / TEXT_INDEX_PATH).read_bytes()
    text_index = json.loads(text_index_raw)
    require(text_index.get("external_compact_cp24_input_path") == str(external_cp24)
            and text_index.get(COMPACT_CP24_ROLE) == recoded,
            "Prepared immutable CP24 input binding differs")
    validate_compact_cp24(text_index, by_path, (root / REUSED_TEXT_INDEX_PATH).read_bytes())
    require(text_index.get("encoding_environment") == environment,
            "Writer and new preparer native implementation identities differ")
    require(text_index.get("format") == TEXT_INDEX_FORMAT and text_index.get("checkpoint") == 27
            and text_index.get("baseline_checkpoint") == 25
            and text_index.get("baseline_manifest_sha256") == BASELINE["manifest_sha256"]
            and text_index.get("immediate_prior_checkpoint") == IMMEDIATE_PRIOR["checkpoint"]
            and text_index.get("immediate_prior_manifest_sha256") == IMMEDIATE_PRIOR["manifest_sha256"],
            "New index provenance differs")
    freeze_name = freeze_path.relative_to(root).as_posix()
    require(text_index.get("freeze_receipt") == freeze_name
            and text_index.get("freeze_receipt_sha256") == by_path[freeze_name]["sha256"]
            and text_index.get("preparer_path") == TEXT_PREPARER_PATH
            and text_index.get("preparer_sha256") == by_path[TEXT_PREPARER_PATH]["sha256"],
            "Prepared source/freeze binding differs")
    old_index = json.loads((root / REUSED_CP25_TEXT_INDEX_PATH).read_bytes())
    layout, virtual, literals, raw_leaves = validate_prepared_metadata(
        text_index, prior, cp24, by_path, freeze_name, old_index)
    aliases = layout["aliases"]
    patches = {r["path"]: r for r in text_index["retained_member_patches"]}
    text = {r["path"]: r for r in layout["logical"]}
    direct_active = layout["active"][DIRECT_BASE_ROLE]
    text_bundle = dict(text_index["bundle"])
    text_bundle.update(index_path=TEXT_INDEX_PATH, index_sha256=hashlib.sha256(text_index_raw).hexdigest(),
                       transport_only=True)
    direct_bundle = text_index["retained_direct_asset_bundle"]
    require(text_bundle["path"] == TEXT_BUNDLE_PATH and text_bundle["mode"] == 0o644
            and text_index.get("transport_only") is True
            and text_index.get("external_prepared_path") == str(external_encoding)
            and text_index.get("external_direct_base_prepared_path") == str(external_direct),
            "External encoding provenance differs")
    for path, metadata in ((external_encoding, text_bundle), (external_direct, direct_bundle), (external_cp24, recoded)):
        require(file_identity(path) == (metadata["bytes"], metadata["sha256"])
                and stat.S_IMODE(path.stat().st_mode) == metadata["mode"],
                "External encoding bytes/mode differ")
    preparation_input = {"files": [r for r in initial["files"] if r["path"] != TEXT_INDEX_PATH],
                         "directories": initial["directories"]}
    require(canonical_digest(preparation_input) == text_index["preparation_input_census_sha256"]
            and len(preparation_input["files"]) == text_index["preparation_input_files"],
            "Frozen original tree changed beyond the one new logical index")
    current_providers = dict(layout["providers"])
    current_providers.update({name: "retained_member_patch" for name in patches})
    reused = reused_text_descriptor(cp24["text_asset_bundle"], by_path, old_text, active,
                                    set(text), aliases, current_providers, 24)
    reused_cp25 = reused_text_descriptor(prior["text_asset_bundle"], by_path, recent_text, recent_active,
                                         set(text), aliases, current_providers, 25)
    reused_cp25.update(virtual_transport=True, reconstruction=virtual)
    require(text_index.get("reused_text_asset_bundle") == reused
            and text_index.get("reused_cp25_text_asset_bundle") == reused_cp25,
            "Original transport membership/supersession/virtual accounting differs")
    stored_transports = {bundle["path"], COMPACT_CP24_PATH, DIRECT_BASE_BUNDLE_PATH, TEXT_BUNDLE_PATH}
    require(len(stored_transports) == 4, "Physical transport paths overlap")
    source_hashes, sources = source_census(supplied_roots)
    collisions = [row["path"] for row in initial["files"]
                  if row["bytes"] and row["sha256"] in source_hashes]
    require(not collisions, "Unchanged supplied-source bytes require a documented exact exception; refusing silent omission: " + repr(collisions))
    retained_collisions = [(role, name) for role, members in
                           (("CP24", old_text), ("CP25", recent_text))
                           for name, row in members.items() if row["sha256"] in source_hashes]
    require(not retained_collisions, "Supplied-source bytes in retained text members: " + repr(retained_collisions))
    extra_payloads = list(direct_originals(prior).values()) + literals + raw_leaves
    require(not any(r["sha256"] in source_hashes for r in extra_payloads),
            "A direct base or declared raw/literal leaf equals unchanged supplied-source bytes")
    require(not any(r["sha256"] in source_hashes for r in (reused_cp25, recoded, direct_bundle, text_bundle)),
            "A physical or virtual nonlogical encoding equals unchanged supplied-source bytes")
    files = []
    empties = []
    for original in initial["files"]:
        if original["path"] == "PACKAGE_MANIFEST.json":
            continue
        row = dict(original)
        row["storage"] = (VIRTUAL_CP24_STORAGE if row["path"] == REUSED_TEXT_PATH else
                          "historical_asset_bundle" if row["path"] in historical else
                          "reused_text_asset_bundle" if row["path"] in active else
                          "reused_cp25_text_asset_bundle" if row["path"] in recent_active else
                          DIRECT_BASE_ROLE if row["path"] in direct_active else
                          "retained_member_alias" if row["path"] in aliases else
                          "retained_member_patch" if row["path"] in patches else
                          "text_asset_bundle" if row["path"] in text else "zip_member")
        if row["path"] in aliases:
            row.update({key: aliases[row["path"]][key]
                        for key in ("provider_bundle", "provider_member")})
        if row["path"] in patches:
            row.update({key: patches[row["path"]][key] for key in ("provider_bundle", "provider_member")})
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
    immediate_changed = [{"path": name,
                          "baseline": {key: immediate_rows[name][key] for key in ("bytes", "sha256", "mode")},
                          "current": {key: by_path[name][key] for key in ("bytes", "sha256", "mode")}}
                         for name in sorted(immediate_rows)
                         if any(by_path[name][key] != immediate_rows[name][key]
                                for key in ("bytes", "sha256", "mode"))]
    manifest = {
        "format": FORMAT, "created_utc": utc(), "checkpoint": 27,
        "completion_status": completion, "source_root_required": True,
        "preserved_baseline": BASELINE,
        "immediate_prior_checkpoint": IMMEDIATE_PRIOR,
        "superseded_prior_transport_description": {
            "path": "PACKAGE_MANIFEST.json", "sha256": IMMEDIATE_PRIOR["manifest_sha256"],
            "retained_exactly_at": IMMEDIATE_PRIOR_HISTORY_PATH,
            "reason": "Canonical transport manifest superseded; exact prior bytes retained as history."},
        "historical_asset_bundle": bundle,
        "reused_text_asset_bundle": reused,
        "reused_cp25_text_asset_bundle": reused_cp25,
        "text_asset_bundle": text_bundle,
        "retained_direct_asset_bundle": direct_bundle,
        COMPACT_CP24_ROLE: recoded,
        "writer_encoding_environment": environment,
        "retained_member_patches": text_index["retained_member_patches"],
        "transport_only_members": [COMPACT_CP24_PATH, DIRECT_BASE_BUNDLE_PATH, TEXT_BUNDLE_PATH],
        "virtual_transport_members": [REUSED_CP25_TEXT_PATH],
        "virtual_logical_members": list(VIRTUAL_LOGICAL_PATHS),
        "compression": "Direct logical bytes use ZIP/LZMA. Historical physical and CP24 virtual logical transports remain byte-exact. The CP24 original compressed bytes are regenerated from the accepted compact recipe, exact raw skeleton, immutable historical providers and literal blobs. Its complete original raw TAR identity and original compressed bytes remain mandatory checks. Two other new external streams store original PDF bases and immutable raw/literal leaves. The successful nonlogical CP25 transport must be regenerated to its exact original compressed hash from all 196 original member representations. No logical path is omitted.",
        "restoration": "Extract the outer ZIP, then run python code/checkpoint27_lossless_verify_v32_20261207.py restore-extracted .; existing different logical files are refused. Only the three exactly declared physical nonlogical encodings are removed after complete logical restoration and readback; both older logical transports remain. CP24 is published as the exact original logical file. CP25 reconstruction uses a private checked spool and is never published as a logical path.",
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
            "policy": "No unchanged supplied source, prior checkpoint ZIP, or raw external-paper copy is introduced. All current nonempty bytes were checked against all three supplied-source trees."},
        "baseline_path_retention": {"all_original_nonempty_paths_present": len(prior["files"]),
                                    "all_original_empty_paths_present": len(prior["empty_generated_auxiliaries_represented_by_metadata"]),
                                    "current_changed_baseline_files": changed},
        "immediate_prior_path_retention": {"all_original_nonempty_paths_present": len(immediate_prior["files"]),
                                           "all_original_empty_paths_present": len(immediate_prior["empty_generated_auxiliaries_represented_by_metadata"]),
                                           "current_changed_baseline_files": immediate_changed},
        "writer_provenance": "New CP27 v32 preserves every immediate-prior CP26 logical path with exact manifest-history binding and explicit current changes. Its immutable encoding providers remain exact verified and saved CP25 v26. All original CP25 member bytes, modes and order remain represented. Its nonlogical encoding is virtual only under mandatory exact compressed regeneration and complete EOF checks. CP24 supplies four old-master bases; fresh immutable payload leaves preserve all other originals. Current recipes may reference those verified immutable originals. Both older logical transports and every current logical path remain; CP24 is a mandatory exact virtual logical reconstruction, not an omitted container. No old archive is modified.",
        "directories": initial["directories"],
        "empty_generated_auxiliaries_represented_by_metadata": empties,
        "files": files,
    }
    manifest_raw = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    direct = [row for row in files + empties if row["storage"] == "zip_member"]
    direct.append({key: recoded[key] for key in ("path", "bytes", "sha256", "mode")})
    direct.append({key: direct_bundle[key] for key in ("path", "bytes", "sha256", "mode")})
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
    reconstruction_space = reconstruction_capacity(
        by_path, aliases, list(patches.values()), virtual, raw_leaves, len(manifest_raw))
    required_parent_space = predicted + max(16 * BLOCK, reconstruction_space["required_available_bytes"])
    space = os.statvfs(archive.parent)
    require(space.f_bavail * space.f_frsize >= required_parent_space,
            "Insufficient actual archive-parent capacity for the ZIP plus independent reconstruction scratch")
    print(json.dumps({"phase": "frozen size plan passed", "predicted_archive_bytes": predicted,
                      "required_maximum_bytes": LIMIT,
                      "archive_parent_required_available_bytes": required_parent_space,
                      "post_archive_reconstruction_capacity": reconstruction_space,
                      "input_files": len(initial["files"]),
                      "historical_files_verified_before_reuse": len(historical),
                      "unchanged_direct_compressed_sizes_reused_for_planning": reused_size_estimates,
                      "new_snapshot_or_bundle_file_created_by_writer": False,
                      "prepared_text_bundle_files": len(text),
                      "reused_text_active_files": len(active),
                      "reused_text_superseded_files": len(old_text) - len(active)}), flush=True)
    with archive.open("xb") as output:
        with zipfile.ZipFile(LimitedFile(output), "w", allowZip64=False) as package:
            for number, row in enumerate(direct, 1):
                external_source = (external_encoding if row["path"] == TEXT_BUNDLE_PATH else
                                   external_direct if row["path"] == DIRECT_BASE_BUNDLE_PATH else
                                   external_cp24 if row["path"] == COMPACT_CP24_PATH else None)
                amount = write_member(package, root, row, stored=row["path"] in stored_transports,
                                      external_source=external_source)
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
            "Preserved CP25 archive changed during construction")
    for path, metadata in ((external_encoding, text_bundle), (external_direct, direct_bundle), (external_cp24, recoded)):
        require(file_identity(path) == (metadata["bytes"], metadata["sha256"])
                and stat.S_IMODE(path.stat().st_mode) == metadata["mode"],
                "External encoding changed during construction")
    size, sha = file_identity(archive)
    result = {"construction_started_utc": started, "construction_completed_utc": utc(),
              "archive": str(archive), "bytes": size, "sha256": sha,
              "manifest_sha256": hashlib.sha256(manifest_raw).hexdigest(),
              "headroom_bytes": 536870912 - size, "required_headroom_bytes": 1048576,
              "completion_status": completion,
              "post_archive_reconstruction_capacity": reconstruction_space,
              "archive_parent_required_available_bytes_before_creation": required_parent_space,
              "nonempty_logical_files": len(files),
              "empty_files": len(empties), "historical_files": len(historical),
              "direct_zip_files": len(direct),
              "logical_direct_zip_files": len(direct) - 3,
              "transport_only_files": 3,
              "virtual_logical_container_files": 1,
              "retained_member_alias_count": len(aliases),
              "retained_member_alias_bytes": sum(row["bytes"] for row in aliases.values()),
              "text_bundle_files": len(text), "text_bundle_bytes": text_bundle["bytes"],
              "reused_text_active_files": len(active),
              "reused_text_superseded_files": len(old_text) - len(active),
              "reused_cp25_text_active_files": len(recent_active),
              "reused_cp25_text_superseded_files": len(recent_text) - len(recent_active),
              "four_physical_transport_files_retained_exactly": True,
              "virtual_cp25_exact_regeneration_required": True,
              "virtual_cp24_exact_regeneration_required": True,
              "complete_physical_plus_regenerated_streams_required": 6,
              "virtual_cp25_original_members": 196,
              "current_copy_literal_recipes": len(patches),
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
