"""CP27 v32 independent lossless verification and restoration.

Four physical streams, one exact logical CP24 reconstruction and one exact nonlogical CP25 stream preserve every
logical file. Original CP25 nonmaster snapshots and CP24-based master recipes
form a bounded acyclic graph below the virtual CP25 stream. Current recipes
use only checked immutable original members. Every compressed byte identity,
tar/XZ EOF, logical target hash/mode and frozen/source census remains required.
Exact CP24 and CP25 recompression are hard current-environment compatibility gates;
compatibility with arbitrary future encoder versions is not assumed.
Root owns all archive, verification, restoration and cold-replay execution.
SOURCE-ONLY SUCCESSOR: exact compact reconstruction is admitted by retained
actual receipts; production source review and execution remain root-owned.
Compact CP24 is decoded to one private raw spool and replayed from authenticated
historical bases; every temporary compact/base spool closes before old-CP24 replay.

CP26 is the exact immediate prior logical-path guard; CP25 remains the
immutable encoding baseline. All three physical supplied-source trees are
independently read. No older logical file or directory may be omitted.
"""

from __future__ import annotations

import argparse
import codecs
from contextlib import ExitStack, nullcontext, contextmanager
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
import ctypes
import sys
import _lzma


FORMAT = "tome-full-lossless-checkpoint-v32"
PREFIX = "TOME_II_B/"
MAX_ARCHIVE_BYTES = 536870912 - 1048576
BLOCK = 1024 * 1024
NOT_BEFORE = "2026-12-06T22:03:06+00:00"
HISTORY_PATH = "records/history/CHECKPOINT26_CP25_BASELINE_V29_20261206/PACKAGE_MANIFEST_CHECKPOINT25.json"
IMMEDIATE_PRIOR_HISTORY_PATH = "records/history/CHECKPOINT27_CP26_BASELINE_V30_20261206/PACKAGE_MANIFEST_CHECKPOINT26.json"
IMMEDIATE_PRIOR = {
    "checkpoint": 26,
    "format": "tome-full-lossless-checkpoint-v29",
    "archive_bytes": 534199749,
    "archive_sha256": "a232edcd585681b6235655b9ad437b6b98afd75d1fd7453d83b4c55467d42b31",
    "manifest_bytes": 2411404,
    "manifest_sha256": "21758b5eb6937f005f56b8cc1753801c8570a724666a28af26136572b5bb26c9",
    "manifest_history_path": "records/history/CHECKPOINT27_CP26_BASELINE_V30_20261206/PACKAGE_MANIFEST_CHECKPOINT26.json"
}
LEGACY_CP24_HISTORY_PATH = "records/history/CHECKPOINT25_CP24_BASELINE_V25_20261206/PACKAGE_MANIFEST_CHECKPOINT24.json"
LEGACY_CP24_MANIFEST_SHA = "bba6883e446a7542c2ed561c02e5adc6b3d3af14d98322f723ba546ffa3b178f"
LEGACY_CP24_MANIFEST_BYTES = 1601745
BASELINE = {
    "checkpoint": 25,
    "archive_bytes": 532838638,
    "archive_sha256": "b2be01077aabcbde4cabfb8b923becd89e1c92461af4ef689c167bb2a50035be",
    "manifest_sha256": "7494a53160e710f45f162f1532577bb674c6596b7294cf4ee60ab7ab8fc95305",
    "manifest_history_path": HISTORY_PATH,
    "historical_bundle_sha256": "1bca1c223bc4cf0e6f221bf80c41a5a31ee478bdbacbe7635552ce520a405a54",
    "reused_text_bundle_sha256": "a113aba39d910d40ee9ec0dffa8417c7a5a6f244537064ec34fbda072317ce0b",
    "reused_text_index_sha256": "e6fe5dbbed6ffaeb774d1239efb4ceb3dc5714a6d614a5f836abd5de10aae608",
    "reused_cp25_text_bundle_sha256": "277c9ec5e382a3cc9375aef722d738c168f2edfecdf31a1be7ef3dcd6a71d03f",
    "reused_cp25_text_index_sha256": "c42f2d3f59677fe2f370b393816cfbf47a315f79e05bab76cab6925188047ee8",
}
HISTORICAL_BUNDLE_PATH = "records/HISTORICAL_ASSETS.tar.xz"
HISTORICAL_BUNDLE_BYTES = 475161648
HISTORICAL_BUNDLE_FILES = 2438
HISTORICAL_ORIGINAL_BYTES = 946746627
REUSED_TEXT_BUNDLE_PATH = "records/TEXT_ASSETS_CP24_V6.tar.xz"
REUSED_TEXT_BUNDLE_BYTES = 44817076
REUSED_TEXT_BUNDLE_FILES = 3538
REUSED_TEXT_ORIGINAL_BYTES = 561729513
REUSED_TEXT_INDEX_PATH = "records/CHECKPOINT24_TEXT_ASSET_BUNDLE_INDEX_V6_20261206.json"
REUSED_TEXT_INDEX_BYTES = 774094
REUSED_CP25_TEXT_BUNDLE_PATH = "records/TEXT_ASSETS_CP25_V26.tar.xz"
REUSED_CP25_TEXT_BUNDLE_BYTES = 5819464
REUSED_CP25_TEXT_BUNDLE_FILES = 196
REUSED_CP25_TEXT_ORIGINAL_BYTES = 68602832
REUSED_CP25_TEXT_INDEX_PATH = "records/CHECKPOINT25_TEXT_ASSET_BUNDLE_INDEX_V26_20261206.json"
REUSED_CP25_TEXT_INDEX_BYTES = 78327
SOURCE_ROOTS = (
    Path("/tmp/tome_supplied_source_20261206T2114Z"),
    Path("/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_001/extracted"),
    Path("/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_004"),
)
SOURCE_EXCLUSION_POLICY = "No unchanged supplied source, prior checkpoint ZIP, or raw external-paper copy is introduced. All current nonempty bytes were checked against all three supplied-source trees."
TEXT_BUNDLE_PATH = "records/TEXT_ASSETS_CP27_V32.tar.xz"
TEXT_INDEX_PATH = "records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V32_20261207.json"
TEXT_INDEX_FORMAT = "tome-checkpoint27-text-assets-v32"
TEXT_PREPARER_PATH = "code/checkpoint27_text_bundle_prepare_v32_20261207.py"
DIRECT_BASE_BUNDLE_PATH = "records/DIRECT_BASE_ASSETS_CP27_V32.tar.xz"
DIRECT_BASE_ROLE = "retained_direct_asset_bundle"
DIRECT_BASE_MEMBERS = ("TOME.pdf", "TOME_WITH_HIS_TEXT.pdf")
LITERAL_NAMESPACE = "__CP27_V32_LITERAL__/"
MASTER_PATHS = ("CHECK_EVENTS.tsv", "INVENTORY.tsv", "LIBRARY_LINKS.tsv", "records/INVENTORY_AMENDMENTS.jsonl")
MASTER_BLOCK_BYTES = 16384
PDF_BLOCK_BYTES = 128
RAW_NAMESPACE = "__CP27_V32_MEMBER__/"

COMPACT_CP24_ROLE = "compact_cp24_asset_bundle"
COMPACT_CP24_PATH = "records/COMPACT_CP24_ASSETS_CP27_V32.tar.xz"
COMPACT_CP24_BYTES = 23153448
COMPACT_CP24_SHA256 = "60ad52ab35997f969331232ec2dbce36a0d175f4a1891db97352d7a09b471286"
CP24_RAW_TAR_BYTES = 564766720
CP24_RAW_TAR_SHA256 = "d1808e3fdd545913b78c4fe00da5ed469916a5f03a74f1ab4a08f6a1c8afe495"
VIRTUAL_CP24_STORAGE = "virtual_cp24_container"
VIRTUAL_LOGICAL_PATHS = [REUSED_TEXT_BUNDLE_PATH]
# Actual fresh recovery/full replay accepted 2026-12-07T03:50:24.235755+00:00.
# Binding SHA256: 2dc1a126390d88436ed8410ba9a34aa8e02c4e7d3099b5b7c735e32db24e5ea6
# This representation admission does not authorize production execution.
COMPACT_RECONSTRUCTION_ADMITTED = True
CP24_MEASUREMENT_RECEIPTS = [{'path': 'records/CHECKPOINT27_CP24_FRESH_ACTUAL_ACCEPTANCE_V1_20261207/actual_small_metadata/COMPLETE_FRESH_CP24_RECOVERY_AND_REPLAY_V4.json',
  'bytes': 50981,
  'sha256': 'b9c34dbe7336c01d15fa0b20b783dc8da81a249c908f0d69be75ef16ec3c7739',
  'mode': 420},
 {'path': 'records/CHECKPOINT27_CP24_FRESH_ACTUAL_ACCEPTANCE_V1_20261207/ROOT_ACTUAL_ACCEPTANCE_V1.json',
  'bytes': 15108,
  'sha256': 'ee105de385baec6d15bf172c7dda81404206877166ef1e0aabe45c9ff64e425a',
  'mode': 420},
 {'path': 'records/CHECKPOINT27_CP24_V4_ROOT_ACTUAL_EXECUTION_20261207/ACTUAL_ROOT_EXECUTION_V1.json',
  'bytes': 2434,
  'sha256': '60026ca7486776d6d65be88c861248912c4fa1504c528bf3725a0558100ff083',
  'mode': 420}]
COMPACT_CP24_DESCRIPTOR_BASE = {'format': 'tome-compact-cp24-original-tar-v32',
 'path': 'records/COMPACT_CP24_ASSETS_CP27_V32.tar.xz',
 'bytes': 23153448,
 'sha256': '60ad52ab35997f969331232ec2dbce36a0d175f4a1891db97352d7a09b471286',
 'mode': 420,
 'transport_only': True,
 'files': 3358,
 'original_bytes': 317439580,
 'raw_tar': {'bytes': 323512320,
             'sha256': '623d60fe7da3a0eb8edfa029ec0eb8c3550a50a44f13f9e7c529e60d24095cc7'},
 'recipe': {'path': '__CP24_STRUCTURAL_MEASUREMENT_V1__/recipe.json',
            'bytes': 3953459,
            'sha256': 'e442e67f9cfd2ecf9e0b432b0c7246f3e731561cd0c33935f18e4482849f9b60',
            'mode': 420},
 'skeleton': {'path': '__CP24_STRUCTURAL_MEASUREMENT_V1__/original_tar_skeleton.bin',
              'bytes': 3037207,
              'sha256': '5cbd93dbe1d62a6c6e41ae48611998fa6d94be0903baf6bac3f12b4d8aea494e',
              'mode': 420},
 'original_container': {'path': 'records/TEXT_ASSETS_CP24_V6.tar.xz',
                        'bytes': 44817076,
                        'sha256': 'a113aba39d910d40ee9ec0dffa8417c7a5a6f244537064ec34fbda072317ce0b',
                        'mode': 420},
 'original_raw_tar': {'bytes': 564766720,
                      'sha256': 'd1808e3fdd545913b78c4fe00da5ed469916a5f03a74f1ab4a08f6a1c8afe495'},
 'original_index': {'path': 'records/CHECKPOINT24_TEXT_ASSET_BUNDLE_INDEX_V6_20261206.json',
                    'bytes': 774094,
                    'sha256': 'e6fe5dbbed6ffaeb774d1239efb4ceb3dc5714a6d614a5f836abd5de10aae608',
                    'mode': 420},
 'reconstruction_format': 'tome-cp24-immutable-history-skeleton-measurement-v1',
 'historical_provider_role': 'historical_asset_bundle',
 'historical_provider_files': 17,
 'historical_provider_bytes': 96849748,
 'historical_providers': [{'path': 'records/history/ch03_before_author_year_suffix_fix/TOME_WITH_HIS_TEXT.tex',
                           'bytes': 49,
                           'sha256': '3ced1b93437d115bc55b965f8eadc9cd69fd3661c43a0a474bec8294701f53e2',
                           'mode': 420},
                          {'path': 'records/history/ch03_before_author_year_suffix_fix/logs/bibtex_TOME.txt',
                           'bytes': 366,
                           'sha256': '8f63ac2d804d3997202245435f6dcf002fd6eeff997e445c7526871eb12fd869',
                           'mode': 420},
                          {'path': 'records/history/ch03_before_author_year_suffix_fix/logs/bibtex_TOME_WITH_HIS_TEXT.txt',
                           'bytes': 380,
                           'sha256': 'a3ca4eb0d9827060a313ded3bf9525633a4fcd8a90185e5ed8eef96d87fd09ff',
                           'mode': 420},
                          {'path': 'records/history/ch03_scoped_application_20261205T223856Z/INVENTORY.tsv',
                           'bytes': 38211402,
                           'sha256': 'fdfb5770885586edd98406b8f96bbe5041ce32ebf1db51086a39321b4ea4a316',
                           'mode': 420},
                          {'path': 'records/history/ch03_surface_zero_cycles_pre_family_method_integration_2026-12-05_7482bff8.tex',
                           'bytes': 73689,
                           'sha256': '7482bff8c3c54589f0082d5aa47a613ec9fddb68065052e3db071958dc9b0e49',
                           'mode': 420},
                          {'path': 'records/history/ch04_axes_before_memory_integration/chapters/04_axes_geometry.tex',
                           'bytes': 23669,
                           'sha256': '3f021c09c4f899f71e2e2ec52602c2a07598031bfb2c154cc62c6043e8212e7b',
                           'mode': 420},
                          {'path': 'records/history/ch04_axes_before_memory_integration/chapters/04_axes_monodromy.tex',
                           'bytes': 30700,
                           'sha256': 'd2c4c0cdd710097cd2f1b2005144e332ff77de71c048bd5599bf7b9e9410e3d2',
                           'mode': 420},
                          {'path': 'records/history/ch04_axes_exact_placement_20261206/CHECK_EVENTS.tsv',
                           'bytes': 11677197,
                           'sha256': 'fb7aca6170dd04257ff7583805e424e4977706d9109e2a4e8b299550e93afcb0',
                           'mode': 420},
                          {'path': 'records/history/ch04_axes_exact_placement_20261206/INVENTORY.tsv',
                           'bytes': 38977732,
                           'sha256': '57456ee8c26cb3d6e91d3924c408ae53cd66910c5761ff6124505bc3a0eb874d',
                           'mode': 420},
                          {'path': 'records/history/ch04_axes_exact_placement_20261206/records/INVENTORY_AMENDMENTS.jsonl',
                           'bytes': 7401414,
                           'sha256': '3c77d7c1f1ab716cc2b53db8ff61811132109b2ef25359dcbd9d7dc24398b4db',
                           'mode': 420},
                          {'path': 'records/history/ch04_before_axes_integration_20261206/chapters/04_axes_geometry.tex',
                           'bytes': 25630,
                           'sha256': 'aedfe1d4d56e5676b3914442b043f7ca6f4711b3538056210006a7883cc0ab4a',
                           'mode': 420},
                          {'path': 'records/history/ch04_before_axes_integration_20261206/chapters/04_axes_monodromy.tex',
                           'bytes': 33291,
                           'sha256': '61b1edfcfccd9c9373d657fa98c0456f4555bde87df9285ff818dff238ed0a5a',
                           'mode': 420},
                          {'path': 'records/history/ch04_before_axes_integration_20261206/chapters/04_axes_transfer.tex',
                           'bytes': 38847,
                           'sha256': '84514d7578a33219b6ee5ba9163acaf52184b8898d71e518108a8cc88c60e9c1',
                           'mode': 420},
                          {'path': 'records/history/ch04_before_layout_and_normalization_20261206/chapters/04_surface_hilbert_alternative.tex',
                           'bytes': 36247,
                           'sha256': 'aad776c1bbd5ad3e624206d7badf39e3d7b40dca837561f444399aea940eb5d3',
                           'mode': 420},
                          {'path': 'records/history/ch04_quote_candidates_before_checkpoint19.tsv',
                           'bytes': 35,
                           'sha256': '6228a1fa21b25ff9338d4ac1909c53630f7e1715ecae70cb34f2f1b60df938b3',
                           'mode': 420},
                          {'path': 'records/layout/ch04_post20_final_20261206/TOME.aux',
                           'bytes': 159549,
                           'sha256': '469582bf09615528b62769144cc674d3591802363e6e6a3bb7f44fbd2688ad12',
                           'mode': 420},
                          {'path': 'records/layout/ch04_post20_final_20261206/TOME_WITH_HIS_TEXT.aux',
                           'bytes': 159551,
                           'sha256': '76f810c9bf398073ab49d49c8260a17b55249940c30d2045eb86fd999ea986c7',
                           'mode': 420}],
 'compression': {'container': 'single PAX tar in one XZ stream',
                 'xz_check': 'CRC64',
                 'filter': 'LZMA2',
                 'mode': 'NORMAL',
                 'match_finder': 'BT4',
                 'dictionary_bytes': 8388608,
                 'nice_len': 128,
                 'depth': 0,
                 'lc': 3,
                 'lp': 0,
                 'pb': 2,
                 'metadata': 'compact recipe, exact raw skeleton and content-addressed regular '
                             'payload blobs; uid/gid/mtime normalized to zero'},
 'original_recompression': {'container': 'single PAX tar in one XZ stream',
                            'xz_check': 'CRC64',
                            'filter': 'LZMA2',
                            'mode': 'NORMAL',
                            'match_finder': 'BT4',
                            'dictionary_bytes': 4194304,
                            'nice_len': 128,
                            'depth': 0,
                            'lc': 3,
                            'lp': 0,
                            'pb': 2,
                            'metadata': 'original regular-file paths, byte counts and modes; '
                                        'uid/gid/mtime normalized to zero'}}
ACTIVE_SOURCE_PATHS = (
    "code/checkpoint27_text_bundle_prepare_v32_20261207.py",
    "code/checkpoint27_lossless_reuse_writer_v32_20261207.py",
    "code/checkpoint27_lossless_verify_v32_20261207.py",
    "code/checkpoint27_archive_only_cold_replay_v32_20261207.py",
    "code/checkpoint27_run_external_gate_v32_v1_20261207.py",
    "code/checkpoint27_writer_with_size_receipt_v32_v1_20261207.py",
    "code/checkpoint27_freeze_v32_v1_20261207.py",
)

TRANSPORT_ONLY_PATHS = [COMPACT_CP24_PATH, DIRECT_BASE_BUNDLE_PATH, TEXT_BUNDLE_PATH]
VIRTUAL_TRANSPORT_PATHS = [REUSED_CP25_TEXT_BUNDLE_PATH]
ALL_ENCODING_PATHS = VIRTUAL_TRANSPORT_PATHS + TRANSPORT_ONLY_PATHS
VIRTUAL_FORMAT = "tome-virtual-cp25-text-v32"
REPLAY_RESERVE = 32 * BLOCK
TEXT_SUFFIXES = frozenset({".tsv", ".json", ".jsonl", ".md", ".tex", ".bib", ".txt", ".log", ".csv", ".patch", ".py", ".sh", ".sty", ".cls", ".aux", ".toc", ".out", ".bbl", ".blg", ".fls", ".fdb_latexmk", ".yaml", ".yml", ".part", ".js", ".diff", ".bst", ".sha256", ".list", ".stderr", ".png", ".stdout"})
ADDED_TEXT_COMPOUND_ENDINGS = ('.aux.interrupted', '.md.before', '.out.interrupted')
ADDED_TEXT_CONTENT_GUARD = 'strict incremental UTF-8; NUL bytes rejected; applied to .stdout and exactly the listed compound endings; invalid bytes fail, never change selection'



# Independent CP24 compact semantic/replay core, retained from the conditional draft.
# Exact representation admission is bound above; this source has not run production.
# Authorship: GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not
# separately exposed. TOME_II_B; same-model work; no human verification.
#
# The caller must first bind the exact compact/recipe identities, decode and
# authenticate the complete compact physical stream, and fully authenticate
# every captured immutable historical provider. This core never reads a
# current logical file or follows a provider chain.

import hashlib
import json
import re

_C24_FORMAT = "tome-cp24-immutable-history-skeleton-measurement-v1"
_C24_NAMESPACE = "__CP24_STRUCTURAL_MEASUREMENT_V1__/"
_C24_EMPTY_SHA = hashlib.sha256(b"").hexdigest()
_C24_BLOCK = 1024 * 1024
_C24_TOP_KEYS = {
    "format", "original_cp24_index", "original_raw_tar", "original_xz",
    "historical_bundle", "original_profile", "skeleton",
    "skeleton_tail_bytes", "members", "nodes", "blobs", "algorithm",
}
_C24_MEMBER_KEYS = {
    "path", "bytes", "sha256", "mode", "payload_offset",
    "gap_offset", "gap_bytes", "node",
}
_C24_NODE_COMMON = {"id", "bytes", "sha256", "mode", "source_member", "kind"}
_C24_NODE_EXTRA = {
    "historical": {"provider_member"},
    "blob": {"blob"},
    "patch": {
        "provider_member", "block_bytes", "literal_bytes", "literal_sha256",
        "operations", "literal_blob",
    },
}


def _c24_require(condition, message):
    if not condition:
        raise AssertionError("compact CP24: " + message)


def _c24_integer(value, minimum=0):
    return type(value) is int and value >= minimum


def _c24_path(value):
    return (
        isinstance(value, str) and value != "" and not value.startswith("/")
        and "\\" not in value and "\x00" not in value
        and all(part not in ("", ".", "..") for part in value.split("/"))
    )


def _c24_sha(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def _c24_basic(row, *, exact_keys=True, positive=True):
    _c24_require(isinstance(row, dict), "basic identity is not an object")
    if exact_keys:
        _c24_require(set(row) == {"path", "bytes", "sha256", "mode"},
                     "basic identity has unexpected fields")
    _c24_require(_c24_path(row.get("path")), "unsafe identity path")
    _c24_require(_c24_integer(row.get("bytes"), 1 if positive else 0),
                 "invalid identity byte length")
    _c24_require(_c24_sha(row.get("sha256")), "invalid identity SHA256")
    _c24_require(_c24_integer(row.get("mode")) and row["mode"] <= 0o777,
                 "invalid identity mode")
    return {key: row[key] for key in ("path", "bytes", "sha256", "mode")}


def _c24_json(payload):
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            _c24_require(key not in result, "duplicate JSON object key")
            result[key] = value
        return result

    _c24_require(type(payload) is bytes and len(payload) <= 16 * 1024 * 1024,
                 "recipe size outside bounded parser")
    return json.loads(
        payload.decode("utf-8"),
        object_pairs_hook=unique_object,
        parse_constant=lambda value: (_ for _ in ()).throw(
            AssertionError("compact CP24: nonfinite JSON number")),
    )


def _c24_validate_recipe(
    model, descriptor, original_rows, historical_catalog,
    immutable_metadata, patch_rules,
):
    """Validate semantics independently of the producer.

    original_rows is the COMPLETE original CP24 index order, already bound
    to the immutable index SHA. historical_catalog is the COMPLETE immutable
    historical member catalogue. immutable_metadata contains exact expected
    values for the five original_* / historical binding fields below,
    obtained from authenticated immutable descriptors, not from model.

    patch_rules maps each of the SIX allowed original target paths to
    {"providers": a set/tuple of exact historical member paths,
     "block_bytes": the fixed permitted block size}.
    """
    _c24_require(isinstance(model, dict) and set(model) == _C24_TOP_KEYS,
                 "unexpected recipe schema")
    _c24_require(model["format"] == _C24_FORMAT, "recipe format")
    _c24_require(model["algorithm"] ==
                 "Immutable historical bases only; exact gaps; SHA/size/mode nodes; COPY/LITERAL; no node chains",
                 "fixed recipe algorithm metadata")
    for key in (
        "original_cp24_index", "original_raw_tar", "original_xz",
        "historical_bundle", "original_profile",
    ):
        _c24_require(key in immutable_metadata and
                     model[key] == immutable_metadata[key],
                     "immutable binding mismatch: " + key)
    _c24_require(_c24_basic(model["skeleton"]) ==
                 _c24_basic(descriptor["skeleton"]), "skeleton binding")
    _c24_require(_c24_integer(model["skeleton_tail_bytes"]) and
                 model["skeleton_tail_bytes"] == 1527, "terminal skeleton tail")
    _c24_require(isinstance(original_rows, list) and
                 isinstance(model["members"], list) and
                 len(original_rows) == len(model["members"]),
                 "complete original member sequence")
    _c24_require(len(patch_rules) == 6, "six permitted patch targets")
    original_by_path = {}
    raw_cursor = skeleton_cursor = 0
    used_nodes = set()
    for expected, member in zip(original_rows, model["members"]):
        expected = _c24_basic(expected, exact_keys=False)
        _c24_require(expected["path"] not in original_by_path,
                     "duplicate original index path")
        original_by_path[expected["path"]] = expected
        _c24_require(isinstance(member, dict) and
                     set(member) == _C24_MEMBER_KEYS, "member schema")
        _c24_require(_c24_basic(member, exact_keys=False) == expected,
                     "original member order/identity")
        _c24_require(_c24_integer(member["gap_offset"]) and
                     _c24_integer(member["gap_bytes"], 1) and
                     _c24_integer(member["payload_offset"]),
                     "invalid gap/payload integers")
        _c24_require(member["gap_offset"] == skeleton_cursor,
                     "noncontiguous skeleton gap")
        _c24_require(member["payload_offset"] ==
                     raw_cursor + member["gap_bytes"],
                     "noncontiguous original TAR cover")
        _c24_require(member["payload_offset"] % 512 == 0,
                     "original payload is not TAR aligned")
        wanted_id = f'{member["sha256"]}_{member["bytes"]}_{member["mode"]}'
        _c24_require(member["node"] == wanted_id, "member node identity")
        used_nodes.add(wanted_id)
        skeleton_cursor += member["gap_bytes"]
        raw_cursor = member["payload_offset"] + member["bytes"]
    tail = model["skeleton_tail_bytes"]
    _c24_require(skeleton_cursor + tail == model["skeleton"]["bytes"],
                 "skeleton exact cover")
    _c24_require(raw_cursor + tail == descriptor["original_raw_tar"]["bytes"],
                 "original raw exact cover")

    _c24_require(isinstance(model["blobs"], list), "blob list")
    blobs = {}
    for value in model["blobs"]:
        row = _c24_basic(value)
        wanted = (_C24_NAMESPACE + "blobs/" + row["sha256"] +
                  "_" + str(row["bytes"]) + ".bin")
        _c24_require(row["path"] == wanted and row["mode"] == 0o644,
                     "blob path/mode")
        _c24_require(row["path"] not in blobs, "duplicate blob identity")
        blobs[row["path"]] = row

    _c24_require(isinstance(model["nodes"], list), "node list")
    nodes = {}
    providers = {}
    used_blobs = set()
    observed_node_order = []
    for node in model["nodes"]:
        _c24_require(isinstance(node, dict), "node is not an object")
        kind = node.get("kind")
        _c24_require(kind in _C24_NODE_EXTRA and
                     set(node) == _C24_NODE_COMMON | _C24_NODE_EXTRA[kind],
                     "node schema")
        _c24_require(_c24_integer(node["bytes"], 1) and
                     _c24_sha(node["sha256"]) and
                     _c24_integer(node["mode"]) and node["mode"] <= 0o777,
                     "node identity values")
        node_id = f'{node["sha256"]}_{node["bytes"]}_{node["mode"]}'
        _c24_require(node["id"] == node_id and node_id not in nodes,
                     "node ID/uniqueness")
        _c24_require(node_id in used_nodes, "unused node")
        source = original_by_path.get(node["source_member"])
        _c24_require(source is not None and
                     all(source[key] == node[key]
                         for key in ("bytes", "sha256", "mode")),
                     "node source must be an actual matching old member")
        nodes[node_id] = node
        observed_node_order.append(node_id)

        if kind in ("historical", "patch"):
            provider_path = node["provider_member"]
            _c24_require(provider_path in historical_catalog,
                         "provider is not immutable history")
            provider = _c24_basic(historical_catalog[provider_path],
                                  exact_keys=False)
            _c24_require(provider["path"] == provider_path,
                         "provider map/path mismatch")
            providers[provider_path] = provider
        if kind == "historical":
            _c24_require(all(provider[key] == node[key]
                             for key in ("bytes", "sha256", "mode")),
                         "historical alias identity")
        elif kind == "blob":
            blob_path = node["blob"]
            _c24_require(blob_path in blobs, "raw blob missing")
            blob = blobs[blob_path]
            _c24_require(blob["bytes"] == node["bytes"] and
                         blob["sha256"] == node["sha256"],
                         "raw blob identity")
            used_blobs.add(blob_path)
        else:
            rule = patch_rules.get(node["source_member"])
            _c24_require(rule is not None and
                         node["provider_member"] in rule["providers"] and
                         node["block_bytes"] == rule["block_bytes"],
                         "patch target/provider/block policy")
            literal_bytes = node["literal_bytes"]
            _c24_require(_c24_integer(literal_bytes) and
                         literal_bytes < node["bytes"] and
                         _c24_sha(node["literal_sha256"]),
                         "literal length/hash")
            if literal_bytes == 0:
                _c24_require(node["literal_blob"] is None and
                             node["literal_sha256"] == _C24_EMPTY_SHA,
                             "empty literal encoding")
            else:
                blob_path = node["literal_blob"]
                _c24_require(blob_path in blobs and
                             blobs[blob_path]["bytes"] == literal_bytes and
                             blobs[blob_path]["sha256"] ==
                             node["literal_sha256"], "literal blob identity")
                used_blobs.add(blob_path)
            _c24_require(isinstance(node["operations"], list) and
                         len(node["operations"]) > 0, "patch operations")
            target_cursor = literal_cursor = 0
            for operation in node["operations"]:
                _c24_require(type(operation) is list and len(operation) == 3,
                             "operation shape")
                opcode, offset, length = operation
                _c24_require(opcode in ("COPY", "LITERAL") and
                             _c24_integer(offset) and
                             _c24_integer(length, 1), "operation values")
                if opcode == "COPY":
                    _c24_require(offset + length <= provider["bytes"],
                                 "COPY exceeds historical provider")
                else:
                    _c24_require(offset == literal_cursor and
                                 offset + length <= literal_bytes,
                                 "LITERAL is not sequential/bounded")
                    literal_cursor += length
                target_cursor += length
                _c24_require(target_cursor <= node["bytes"],
                             "operation exceeds target")
            _c24_require(target_cursor == node["bytes"] and
                         literal_cursor == literal_bytes,
                         "complete target/literal coverage")

    _c24_require(observed_node_order == sorted(observed_node_order),
                 "node list order")
    _c24_require(set(nodes) == used_nodes, "missing or extra nodes")
    _c24_require(set(blobs) == used_blobs, "missing or unused blobs")
    _c24_require(len(providers) == descriptor["historical_provider_files"] == 17,
                 "actual provider count")
    _c24_require(sum(row["bytes"] for row in providers.values()) ==
                 descriptor["historical_provider_bytes"] == 96849748,
                 "actual provider aggregate")
    _c24_require(2 + len(model["blobs"]) == descriptor["files"] == 3358,
                 "compact physical member count")
    _c24_require(descriptor["recipe"]["bytes"] + model["skeleton"]["bytes"] +
                 sum(row["bytes"] for row in blobs.values()) ==
                 descriptor["original_bytes"] == 317439580,
                 "compact physical payload aggregate")
    return {"nodes": nodes, "blobs": blobs, "providers": providers}


def _c24_copy_range(source, offset, length, sink):
    _c24_require(_c24_integer(offset) and _c24_integer(length),
                 "invalid replay range")
    source.seek(offset)
    remaining = length
    while remaining:
        data = source.read(min(_C24_BLOCK, remaining))
        _c24_require(type(data) is bytes and 0 < len(data) <= remaining,
                     "short or oversized replay read")
        written = sink(data)
        _c24_require(written is None or written == len(data),
                     "partial replay sink write")
        remaining -= len(data)


def _c24_replay_original(model, validated, descriptor, compact_raw,
                         physical_offsets, provider_files, sink):
    """Replay exact old TAR into a bounded encoder sink; no old raw output."""
    _c24_require(set(provider_files) == set(validated["providers"]),
                 "captured provider set")
    expected_physical = {
        descriptor["recipe"]["path"], descriptor["skeleton"]["path"],
        *validated["blobs"],
    }
    _c24_require(set(physical_offsets) == expected_physical,
                 "authenticated compact offsets")
    raw_hash = hashlib.sha256()
    raw_bytes = payload_bytes = members = 0
    skeleton_offset = physical_offsets[descriptor["skeleton"]["path"]]

    def emit_raw(data):
        nonlocal raw_bytes
        result = sink(data)
        _c24_require(result is None or result == len(data),
                     "partial original encoder write")
        raw_hash.update(data)
        raw_bytes += len(data)
        _c24_require(raw_bytes <= descriptor["original_raw_tar"]["bytes"],
                     "replay exceeds original raw length")
        return len(data)

    for member in model["members"]:
        _c24_copy_range(
            compact_raw, skeleton_offset + member["gap_offset"],
            member["gap_bytes"], emit_raw)
        _c24_require(raw_bytes == member["payload_offset"],
                     "replay payload offset")
        member_hash = hashlib.sha256()
        member_bytes = 0

        def emit_member(data):
            nonlocal member_bytes
            member_hash.update(data)
            member_bytes += len(data)
            _c24_require(member_bytes <= member["bytes"],
                         "replay exceeds original member")
            return emit_raw(data)

        node = validated["nodes"][member["node"]]
        if node["kind"] == "historical":
            _c24_copy_range(provider_files[node["provider_member"]],
                            0, node["bytes"], emit_member)
        elif node["kind"] == "blob":
            _c24_copy_range(compact_raw, physical_offsets[node["blob"]],
                            node["bytes"], emit_member)
        else:
            provider = provider_files[node["provider_member"]]
            for opcode, offset, length in node["operations"]:
                if opcode == "COPY":
                    _c24_copy_range(provider, offset, length, emit_member)
                else:
                    _c24_copy_range(
                        compact_raw,
                        physical_offsets[node["literal_blob"]] + offset,
                        length, emit_member)
        _c24_require(member_bytes == member["bytes"] and
                     member_hash.hexdigest() == member["sha256"],
                     "reconstructed original member identity: " +
                     member["path"])
        payload_bytes += member_bytes
        members += 1

    tail = model["skeleton_tail_bytes"]
    _c24_copy_range(
        compact_raw,
        skeleton_offset + descriptor["skeleton"]["bytes"] - tail,
        tail, emit_raw)
    _c24_require(raw_bytes == descriptor["original_raw_tar"]["bytes"] and
                 raw_hash.hexdigest() ==
                 descriptor["original_raw_tar"]["sha256"],
                 "complete reconstructed original TAR identity")
    return {
        "original_members": members,
        "original_payload_bytes": payload_bytes,
        "original_raw_tar": {"bytes": raw_bytes, "sha256": raw_hash.hexdigest()},
        "all_original_members_checked": True,
        "current_logical_file_oracle_used": False,
        "original_raw_tar_file_created": False,
    }

# Conditional independent strict raw-TAR parser for the fixed compact stream.
# Requires the separately retained _c24_* semantic/replay definitions.
# Source only; not executed and not a production verification claim.

def _c24_octal(field):
    value = field.strip(b"\x00 ")
    _c24_require(not value or all(48 <= byte <= 55 for byte in value),
                 "non-octal normalized TAR number")
    return int(value or b"0", 8)


def _c24_text_field(field):
    value = field.rstrip(b"\x00")
    _c24_require(b"\x00" not in value, "embedded NUL in TAR text field")
    return value.decode("utf-8")


def _c24_pax(payload):
    result = {}
    cursor = 0
    while cursor < len(payload):
        separator = payload.find(b" ", cursor)
        _c24_require(separator > cursor, "PAX length delimiter")
        digits = payload[cursor:separator]
        _c24_require(all(48 <= byte <= 57 for byte in digits),
                     "PAX length syntax")
        length = int(digits)
        end = cursor + length
        _c24_require(length > separator - cursor + 2 and
                     end <= len(payload) and payload[end - 1:end] == b"\n",
                     "PAX record bounds/newline")
        record = payload[separator + 1:end - 1]
        split = record.find(b"=")
        _c24_require(split > 0, "PAX key/value delimiter")
        key = record[:split].decode("utf-8")
        value = record[split + 1:].decode("utf-8")
        _c24_require(key not in result, "duplicate PAX key")
        _c24_require(key in ("path", "size", "uid", "gid", "mtime",
                             "uname", "gname"), "unsupported PAX key")
        if key in ("uid", "gid"):
            _c24_require(value == "0", "nonnormalized PAX owner")
        elif key == "mtime":
            _c24_require(re.fullmatch(r"0(?:\.0+)?", value) is not None,
                         "nonnormalized PAX time")
        elif key in ("uname", "gname"):
            _c24_require(value == "", "nonnormalized PAX owner name")
        elif key == "size":
            _c24_require(re.fullmatch(r"0|[1-9][0-9]*", value) is not None,
                         "PAX size syntax")
        else:
            _c24_require(_c24_path(value), "unsafe PAX path")
        result[key] = value
        cursor = end
    _c24_require(cursor == len(payload), "PAX exact cover")
    return result


def _c24_parse_compact_raw(raw, descriptor):
    """Authenticate every raw TAR byte and return model + payload offsets."""
    raw.seek(0)
    raw_hash = hashlib.sha256()
    raw_count = 0
    payload_count = 0
    physical_count = 0
    physical_offsets = {}
    expected = [_c24_basic(descriptor["recipe"])]
    pending_pax = None
    model = None

    def take(length):
        nonlocal raw_count
        _c24_require(_c24_integer(length) and length <= _C24_BLOCK,
                     "unbounded TAR read")
        data = raw.read(length)
        _c24_require(type(data) is bytes and len(data) == length,
                     "truncated raw TAR")
        raw_hash.update(data)
        raw_count += len(data)
        _c24_require(raw_count <= descriptor["raw_tar"]["bytes"],
                     "raw TAR exceeds descriptor")
        return data

    def padding(length):
        if length:
            _c24_require(not any(take(length)), "nonzero TAR padding")

    while True:
        header = take(512)
        if not any(header):
            _c24_require(pending_pax is None, "orphan terminal PAX header")
            zero_tail_bytes = 512
            while True:
                data = raw.read(_C24_BLOCK)
                if data == b"":
                    break
                _c24_require(type(data) is bytes and not any(data),
                             "nonzero bytes after TAR terminator")
                raw_hash.update(data)
                raw_count += len(data)
                zero_tail_bytes += len(data)
                _c24_require(raw_count <= descriptor["raw_tar"]["bytes"],
                             "TAR EOF exceeds descriptor")
            _c24_require(zero_tail_bytes >= 1024 and zero_tail_bytes % 512 == 0,
                         "incomplete TAR terminator")
            break
        _c24_require(not any(header[500:512]), "nonzero reserved TAR header bytes")
        expected_checksum = _c24_octal(header[148:156])
        actual_checksum = sum(header[:148]) + 8 * 32 + sum(header[156:])
        _c24_require(expected_checksum == actual_checksum, "TAR header checksum")
        _c24_require(header[257:263] == b"ustar\x00" and
                     header[263:265] == b"00", "normalized POSIX TAR magic")
        mode = _c24_octal(header[100:108])
        uid = _c24_octal(header[108:116])
        gid = _c24_octal(header[116:124])
        size = _c24_octal(header[124:136])
        mtime = _c24_octal(header[136:148])
        _c24_require(uid == gid == mtime == 0, "nonnormalized TAR owner/time")
        _c24_require(_c24_text_field(header[157:257]) == "" and
                     _c24_text_field(header[265:297]) == "" and
                     _c24_text_field(header[297:329]) == "",
                     "TAR link/owner names")
        _c24_require(_c24_octal(header[329:337]) == 0 and
                     _c24_octal(header[337:345]) == 0,
                     "TAR device metadata")
        name = _c24_text_field(header[:100])
        prefix = _c24_text_field(header[345:500])
        if prefix:
            name = prefix + "/" + name
        typeflag = header[156:157]
        if typeflag == b"x":
            _c24_require(pending_pax is None and 0 < size <= _C24_BLOCK,
                         "PAX sequence/size")
            pending_pax = _c24_pax(take(size))
            padding((-size) % 512)
            continue
        _c24_require(typeflag in (b"0", b"\x00"),
                     "nonregular compact TAR member")
        if pending_pax is not None:
            name = pending_pax.get("path", name)
            if "size" in pending_pax:
                size = int(pending_pax["size"])
            pending_pax = None
        _c24_require(_c24_path(name), "unsafe regular TAR path")
        _c24_require(physical_count < len(expected),
                     "extra or prematurely ordered compact member")
        row = _c24_basic(expected[physical_count])
        _c24_require(name == row["path"] and size == row["bytes"] and
                     mode == row["mode"], "compact physical order/identity")
        _c24_require(name not in physical_offsets, "duplicate compact member")
        physical_offsets[name] = raw_count
        member_hash = hashlib.sha256()
        remaining = size
        recipe_chunks = [] if physical_count == 0 else None
        if recipe_chunks is not None:
            _c24_require(size <= 16 * 1024 * 1024, "bounded first recipe")
        while remaining:
            data = take(min(_C24_BLOCK, remaining))
            member_hash.update(data)
            if recipe_chunks is not None:
                recipe_chunks.append(data)
            remaining -= len(data)
        _c24_require(member_hash.hexdigest() == row["sha256"],
                     "compact payload hash: " + name)
        payload_count += size
        physical_count += 1
        padding((-size) % 512)
        if recipe_chunks is not None:
            payload = b"".join(recipe_chunks)
            model = _c24_json(payload)
            del payload, recipe_chunks
            _c24_require(isinstance(model, dict) and
                         isinstance(model.get("blobs"), list),
                         "recipe cannot declare physical sequence")
            expected.extend([_c24_basic(descriptor["skeleton"])])
            expected.extend(_c24_basic(blob) for blob in model["blobs"])
            _c24_require(len(expected) == descriptor["files"],
                         "recipe physical count binding")
    _c24_require(model is not None and physical_count == len(expected) ==
                 descriptor["files"], "complete compact member set")
    _c24_require(payload_count == descriptor["original_bytes"],
                 "compact payload byte aggregate")
    _c24_require(raw_count == descriptor["raw_tar"]["bytes"] and
                 raw_hash.hexdigest() == descriptor["raw_tar"]["sha256"],
                 "complete compact raw-TAR identity")
    return model, physical_offsets, {
        "files": physical_count,
        "original_bytes": payload_count,
        "raw_tar": {"bytes": raw_count, "sha256": raw_hash.hexdigest()},
        "all_member_hashes_checked": True,
        "all_padding_and_eof_checked": True,
        "metadata_and_payload_order_checked": True,
    }

def _c24_native_original_filter():
    return {"id": lzma.FILTER_LZMA2, "dict_size": 4 * BLOCK,
            "mode": lzma.MODE_NORMAL, "mf": lzma.MF_BT4,
            "nice_len": 128, "depth": 0, "lc": 3, "lp": 0, "pb": 2}


def _c24_bound_model_metadata(descriptor, manifest):
    pair = lambda row: {key: row[key] for key in ("bytes", "sha256")}
    return {
        "original_cp24_index": pair(descriptor["original_index"]),
        "original_raw_tar": pair(descriptor["original_raw_tar"]),
        "original_xz": pair(descriptor["original_container"]),
        "historical_bundle": pair(manifest["historical_asset_bundle"]),
        "original_profile": _c24_native_original_filter(),
    }


def _c24_patch_rules():
    axes = "records/history/ch04_axes_exact_placement_20261206/"
    ch03 = "records/history/ch03_scoped_application_20261205T223856Z/"
    return {
        "INVENTORY.tsv": {"providers": (axes + "INVENTORY.tsv",),
                          "block_bytes": 4096},
        "CHECK_EVENTS.tsv": {"providers": (axes + "CHECK_EVENTS.tsv",),
                             "block_bytes": 4096},
        "LIBRARY_LINKS.tsv": {"providers": (ch03 + "LIBRARY_LINKS.tsv",),
                              "block_bytes": 256},
        "records/INVENTORY_AMENDMENTS.jsonl": {
            "providers": (axes + "records/INVENTORY_AMENDMENTS.jsonl",),
            "block_bytes": 4096},
        "records/CH03_PROPOSED_INVENTORY.tsv": {
            "providers": (ch03 + "INVENTORY.tsv", axes + "INVENTORY.tsv"),
            "block_bytes": 4096},
        "records/INVENTORY_GENERATED.tsv": {
            "providers": (ch03 + "INVENTORY.tsv", axes + "INVENTORY.tsv"),
            "block_bytes": 4096},
    }


def ordered_logical_rows(logical):
    ordinary = [dict((key, row[key]) for key in ("path", "bytes", "sha256", "mode"))
                for row in logical.values()
                if PurePosixPath(row["path"]).suffix.lower() != ".png"]
    png = [dict((key, row[key]) for key in ("path", "bytes", "sha256", "mode"))
           for row in logical.values()
           if PurePosixPath(row["path"]).suffix.lower() == ".png"]
    return sorted(ordinary, key=lambda row: (
        PurePosixPath(row["path"]).suffix.lower(), -row["bytes"], row["path"])) + \
        sorted(png, key=lambda row: (-row["bytes"], row["path"]))


def ordered_literal_rows(literals, virtual_patches, current_patches):
    owner_keys = {}
    for virtual, patches in ((True, virtual_patches), (False, current_patches)):
        for patch in patches.values():
            name = patch["literal_member"]
            if name is None:
                continue
            require(name in literals, "Literal owner has no physical literal")
            if PurePosixPath(patch["path"]).suffix.lower() == ".pdf":
                require(not virtual, "A virtual CP25 patch is not a PDF")
                key = (1, patch["provider_member"], patch["bytes"],
                       patch["sha256"], name)
            else:
                key = (0, patch["path"], 0 if virtual else 1,
                       patch["sha256"], name)
            owner_keys.setdefault(name, []).append(key)
    require(set(owner_keys) == set(literals),
            "Every literal needs an authenticated owner")
    return [literals[name] for name in sorted(
        literals, key=lambda name: min(owner_keys[name]))]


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
    size, digest_value = file_digest(physical)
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
    """Frozen interface; production admission is a separate hard source gate."""
    value = json.loads(json.dumps(COMPACT_CP24_DESCRIPTOR_BASE))
    value["measurement_receipts"] = [dict(row) for row in CP24_MEASUREMENT_RECEIPTS]
    return value


def validate_compact_cp24(manifest, rows, index_raw=None):
    require(COMPACT_RECONSTRUCTION_ADMITTED is True,
            "Exact compact reconstruction has not been admitted")
    require(isinstance(CP24_MEASUREMENT_RECEIPTS, list) and
            len(CP24_MEASUREMENT_RECEIPTS) > 0,
            "Actual accepted compact recovery/replay receipts are required")
    descriptor = manifest.get(COMPACT_CP24_ROLE)
    require(descriptor == expected_compact_cp24(),
            "Exact accepted compact CP24 descriptor differs")
    if index_raw is not None:
        index = json.loads(index_raw)
        require(index.get("compression") == cp24_original_profile(),
                "Original CP24 encoder profile differs from its retained index")
    receipt_paths = set()
    for receipt in CP24_MEASUREMENT_RECEIPTS:
        _c24_basic(receipt)
        name = receipt["path"]
        require(name not in receipt_paths and name in rows and
                all(rows[name][key] == receipt[key]
                    for key in ("bytes", "sha256", "mode")),
                "Actual compact measurement/replay receipt not retained exactly")
        receipt_paths.add(name)
    return descriptor


def regenerate_virtual_cp24(open_physical, manifest, context, temporary_directory):
    """Independently recover exact old CP24 using compact bytes and history only.

    All compact/raw/base spools close before returning the original XZ spool;
    the caller's logical-container callback therefore cannot overlap them.
    """
    descriptor = manifest[COMPACT_CP24_ROLE]
    require(descriptor == expected_compact_cp24(),
            "Unreviewed compact CP24 descriptor")
    require(COMPACT_RECONSTRUCTION_ADMITTED is True,
            "Conditional compact replay source is not admitted")
    environment = native_encoder_record()
    output = tempfile.TemporaryFile(mode="w+b", dir=temporary_directory)
    try:
        with ExitStack() as private:
            compact_raw = private.enter_context(
                tempfile.TemporaryFile(mode="w+b", dir=temporary_directory))
            raw_hash = hashlib.sha256()
            raw_count = 0
            with open_physical(COMPACT_CP24_ROLE) as compressed:
                decoded = StrictXZ(compressed)
                while True:
                    data = decoded.read(BLOCK)
                    if not data:
                        break
                    raw_count += len(data)
                    require(raw_count <= descriptor["raw_tar"]["bytes"],
                            "Compact raw TAR exceeds fixed bound")
                    raw_hash.update(data)
                    compact_raw.write(data)
                require(decoded.finished and decoded.decoder.eof and
                        (decoded.raw_bytes, decoded.raw_digest.hexdigest()) ==
                        (descriptor["bytes"], descriptor["sha256"]),
                        "Compact compressed identity/strict EOF differs")
                physical_receipt = {
                    "bytes": decoded.raw_bytes,
                    "sha256": decoded.raw_digest.hexdigest(),
                    "decoded_tar_bytes": decoded.decoded_bytes,
                    "complete_xz_footer_and_eof": True,
                }
            del decoded
            require((raw_count, raw_hash.hexdigest()) ==
                    (descriptor["raw_tar"]["bytes"],
                     descriptor["raw_tar"]["sha256"]),
                    "Compact raw TAR identity differs")
            compact_raw.flush()
            os.fsync(compact_raw.fileno())
            model, offsets, tar_receipt = _c24_parse_compact_raw(
                compact_raw, descriptor)
            historical = immutable_catalog(
                context["prior"], context["cp24"])["historical_asset_bundle"]
            validated = _c24_validate_recipe(
                model, descriptor, context["old24_order"], historical,
                _c24_bound_model_metadata(descriptor, manifest),
                _c24_patch_rules())
            require(
                [validated["providers"][name]
                 for name in sorted(validated["providers"])] ==
                descriptor["historical_providers"],
                "Exact authenticated compact provider table differs")
            provider_files = {
                name: private.enter_context(
                    tempfile.TemporaryFile(mode="w+b", dir=temporary_directory))
                for name in sorted(validated["providers"])
            }
            with open_physical("historical_asset_bundle") as historical_stream:
                historical_receipt = verify_bundle(
                    historical_stream, manifest["historical_asset_bundle"],
                    historical, capture_streams=provider_files,
                    require_tar_modes=False)
            for name, stream in provider_files.items():
                stream.seek(0)
                require(digest(stream) ==
                        (validated["providers"][name]["bytes"],
                         validated["providers"][name]["sha256"]),
                        "Captured immutable provider readback differs: " + name)
            with lzma.LZMAFile(
                output, "w", format=lzma.FORMAT_XZ, check=lzma.CHECK_CRC64,
                filters=[_c24_native_original_filter()],
            ) as encoder:
                replay_receipt = _c24_replay_original(
                    model, validated, descriptor, compact_raw, offsets,
                    provider_files, encoder.write)
            physical_receipt.update({
                "raw_tar_identity_checked": True,
                "all_tar_bytes_accounted_for": True,
                "files": tar_receipt["files"],
                "original_bytes": tar_receipt["original_bytes"],
                "all_member_hashes_checked": True,
                "all_padding_and_eof_checked": True,
                "recipe_sha256": descriptor["recipe"]["sha256"],
                "historical_provider_files": len(provider_files),
                "historical_provider_bytes": sum(
                    row["bytes"] for row in validated["providers"].values()),
                "independent_complete_historical_provider_stream":
                    historical_receipt,
            })
        # No compact raw or captured-provider temporary survives this point.
        output.flush()
        os.fsync(output.fileno())
        os.fchmod(output.fileno(), 0o644)
        output.seek(0)
        require(digest(output) ==
                (REUSED_TEXT_BUNDLE_BYTES, BASELINE["reused_text_bundle_sha256"]),
                "Original CP24 compressed bytes were not exactly regenerated")
        output.seek(0)
        checked = verify_bundle(
            output, manifest["reused_text_asset_bundle"], context["old24"],
            require_tar_modes=True)
        output.seek(0)
        return output, {
            "format": "tome-original-cp24-reconstruction-v32",
            "logical_path": REUSED_TEXT_BUNDLE_PATH,
            "logical_mode": 0o644,
            "bytes": REUSED_TEXT_BUNDLE_BYTES,
            "sha256": BASELINE["reused_text_bundle_sha256"],
            "raw_tar_bytes": replay_receipt["original_raw_tar"]["bytes"],
            "raw_tar_sha256": replay_receipt["original_raw_tar"]["sha256"],
            "original_members": replay_receipt["original_members"],
            "encoding_environment": environment,
            "exact_original_compressed_bytes_reproduced": True,
            "future_encoder_compatibility_assumed": False,
            "physical_compact_stream": physical_receipt,
            "independent_complete_regenerated_stream": checked,
            "compact_and_base_spools_closed_before_logical_replay": True,
            "original_raw_tar_file_created": False,
            "current_logical_file_oracle_used": False,
            "typed_dependency_depth": 1,
        }
    except BaseException:
        output.close()
        raise



@contextmanager
def regenerated_original_bundles(physical_open, manifest, context, temporary_directory,
                                  cp24_ready=None):
    """Fixed acyclic CP24-before-CP25 dependency, with optional early logical replay."""
    with ExitStack() as guard:
        original24, receipt24 = regenerate_virtual_cp24(
            physical_open, manifest, context, temporary_directory)
        guard.callback(original24.close)
        if cp24_ready is not None:
            cp24_ready(original24, receipt24)
        def cp24_open(role):
            if role == "reused_text_asset_bundle":
                original24.seek(0)
                return nullcontext(original24)
            return physical_open(role)
        original25, receipt25 = regenerate_virtual_cp25(
            cp24_open, manifest, context["virtual"], context["fresh"], temporary_directory)
        guard.callback(original25.close)
        def open_bundle(role):
            if role == "reused_cp25_text_asset_bundle":
                original25.seek(0)
                return nullcontext(original25)
            return cp24_open(role)
        yield open_bundle, receipt24, receipt25


def text_eligible(name, row, covered, excluded):
    return (row["bytes"] > 0 and name not in covered and name not in excluded
            and (PurePosixPath(name).suffix.lower() in TEXT_SUFFIXES
                 or any(name.lower().endswith(ending)
                        for ending in ADDED_TEXT_COMPOUND_ENDINGS)))


def added_text_class(name):
    lowered = name.lower()
    if PurePosixPath(lowered).suffix == ".stdout":
        return ".stdout"
    return next((ending for ending in ADDED_TEXT_COMPOUND_ENDINGS
                 if lowered.endswith(ending)), None)


class CheckedFreshTextPayload:
    """Bounded payload reader; never consumes the following TAR padding/header.

    Only explicitly selected fresh logical members use this guard. Immutable
    historical members, virtual raw leaves and recipe literals are unaffected.
    UTF-8 is finalized before the final payload block is returned to its caller.
    """
    def __init__(self, source, name, size):
        require(added_text_class(name) is not None, "Not an added-text logical class")
        require(type(size) is int and size >= 0, "Invalid guarded payload length")
        self.source = source
        self.name = name
        self.left = size
        self.decoder = codecs.getincrementaldecoder("utf-8")("strict")
        self.finished = False

    def read(self, count):
        require(type(count) is int and 0 <= count <= BLOCK,
                "Added-text payload read exceeds the bounded block")
        if not count or not self.left:
            return b""
        wanted = min(count, self.left)
        data = self.source.read(wanted)
        require(data and len(data) <= wanted, "Truncated or oversized added-text payload")
        require(b"\0" not in data, "NUL in added-text logical member: " + self.name)
        remaining = self.left - len(data)
        try:
            self.decoder.decode(data, final=(remaining == 0))
        except UnicodeDecodeError as error:
            raise RuntimeError("Invalid UTF-8 in added-text logical member: " + self.name) from error
        self.left = remaining
        self.finished = remaining == 0
        return data

    def finish(self):
        require(self.left == 0, "Added-text payload was not completely consumed")
        if not self.finished:
            try:
                self.decoder.decode(b"", final=True)
            except UnicodeDecodeError as error:
                raise RuntimeError("Incomplete UTF-8 in added-text logical member: " + self.name) from error
            self.finished = True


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


def publish_verified_spool(root, row, spool):
    """Copy only checked immutable-member bytes, never a current logical source."""
    target = ensure_destination(root, row["path"])
    if target.exists():
        require(target.is_file() and file_digest(target)
                == (row["bytes"], row["sha256"]),
                "Existing different restore file: " + row["path"])
        target.chmod(row["mode"])
        return False
    descriptor, temporary_name = tempfile.mkstemp(prefix=".checkpoint27-restore-", dir=target.parent)
    temporary = Path(temporary_name)
    try:
        spool.seek(0)
        value = hashlib.sha256()
        count = 0
        with os.fdopen(descriptor, "wb") as output:
            while True:
                block = spool.read(BLOCK)
                if not block:
                    break
                output.write(block)
                value.update(block)
                count += len(block)
            output.flush()
            os.fsync(output.fileno())
        require((count, value.hexdigest()) == (row["bytes"], row["sha256"]),
                "Immutable restore spool differs: " + row["path"])
        temporary.chmod(row["mode"])
        try:
            os.link(temporary, target)
        except FileExistsError:
            require(not target.is_symlink() and target.is_file()
                    and file_digest(target) == (row["bytes"], row["sha256"]),
                    "Different target appeared during restore: " + row["path"])
        target.chmod(row["mode"])
    finally:
        temporary.unlink(missing_ok=True)
    return True


def verify_bundle(raw, bundle, expected, restore_root=None, require_tar_modes=False,
                  restore_members=None, restore_aliases=None, capture_streams=None,
                  callback_members=None, checked_member_callback=None, temporary_directory=None,
                  added_text_members=None):
    """Validate all tar/XZ bytes; current and alias publication uses one checked spool."""
    guarded_text = set(added_text_members or ())
    require(guarded_text <= set(expected)
            and all(added_text_class(name) is not None for name in guarded_text),
            "Added-text guards must name exact selected logical classes")
    require(not guarded_text or bundle["path"] == TEXT_BUNDLE_PATH,
            "Added-text guards apply only to the fresh logical stream")
    restore_set = set(expected) if restore_members is None else set(restore_members)
    require(restore_set <= set(expected), "Unlisted restoration member")
    require(restore_members is None or restore_root is not None,
            "A restoration subset requires an actual restoration root")
    captures = capture_streams or {}
    callbacks = set(callback_members or ())
    require(set(captures) <= set(expected) and callbacks <= set(expected),
            "Capture or callback member is outside the immutable stream")
    require(not callbacks or checked_member_callback is not None,
            "A checked callback is required for every requested base")
    for captured in captures.values():
        captured.seek(0, os.SEEK_END)
        require(captured.tell() == 0, "Capture spool must initially be empty")
        captured.seek(0)
    aliases = restore_aliases or {}
    require(not aliases or restore_root is not None,
            "Alias publication requires a restoration root")
    require(set(aliases) <= set(expected), "Alias source is not an immutable member")
    targets = set(restore_set)
    for source, alias_rows in aliases.items():
        for row in alias_rows:
            safe_name(row["path"])
            require(row["path"] not in targets and row["path"] != source
                    and all(row[key] == expected[source][key]
                            for key in ("bytes", "sha256", "mode")),
                    "Duplicate, self-referential, or nonidentical immutable alias")
            targets.add(row["path"])
    decoded = StrictXZ(raw)
    seen = set()
    pending = None
    restored = retained = alias_publications = callback_count = 0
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
        publications = []
        if restore_root is not None:
            if name in restore_set:
                publications.append(row)
            publications.extend(aliases.get(name, []))
        spool = captures.get(name)
        owns_spool = spool is None
        if spool is None and (publications or name in callbacks):
            spool = tempfile.TemporaryFile(
                mode="w+b", dir=temporary_directory if temporary_directory is not None else restore_root)
        value = hashlib.sha256()
        left = size
        payload = CheckedFreshTextPayload(decoded, name, size) if name in guarded_text else decoded
        try:
            while left:
                block = payload.read(min(left, BLOCK))
                require(block, "Truncated tar payload: " + name)
                left -= len(block)
                value.update(block)
                if spool is not None:
                    spool.write(block)
            if name in guarded_text:
                payload.finish()
            require(value.hexdigest() == row["sha256"], "Tar SHA256 differs: " + name)
            padding = exactly(decoded, (-size) % 512)
            require(not padding.strip(b"\0"), "Nonzero tar member padding")
            if spool is not None:
                spool.flush()
                os.fsync(spool.fileno())
                for publication in publications:
                    created = publish_verified_spool(restore_root, publication, spool)
                    restored += int(created)
                    retained += int(not created)
                alias_publications += len(aliases.get(name, []))
                if name in callbacks:
                    spool.seek(0)
                    checked_member_callback(name, row, spool)
                    callback_count += 1
        finally:
            if spool is not None and owns_spool:
                spool.close()
    require(seen == set(expected), "Missing historical tar members")
    require(callback_count == len(callbacks), "A requested immutable-base callback was not completed")
    require(decoded.finished and decoded.decoder.eof, "XZ stream EOF not validated")
    require(decoded.raw_bytes == bundle["bytes"]
            and decoded.raw_digest.hexdigest() == bundle["sha256"],
            "Historical compressed transport identity differs")
    require(len(seen) == bundle["files"]
            and sum(row["bytes"] for row in expected.values()) == bundle["original_bytes"],
            "Historical manifest aggregate differs")
    return {"files": len(seen), "created": restored, "retained": retained,
            "added_text_logical_members_validated": len(guarded_text),
            "captured_members": len(captures), "checked_base_callbacks": callback_count,
            "immutable_member_alias_publications": alias_publications,
            "encoded_members_validated_without_current_path_restoration":
                len(expected) - len(restore_set) if restore_root is not None else 0,
            "compressed_bytes": decoded.raw_bytes, "decoded_tar_bytes": decoded.decoded_bytes,
            "complete_xz_footer_and_eof": True, "all_tar_bytes_accounted_for": True}



def validate_patch_operations(patch, expected, base, expected_block_bytes):
    """Validate a typed lossless recipe; return its exact literal-member row or None."""
    fields = {"path", "bytes", "sha256", "mode", "provider_bundle", "provider_member",
              "base_bytes", "base_sha256", "base_mode", "block_bytes", "literal_member",
              "literal_bytes", "literal_sha256", "operations"}
    require(isinstance(patch, dict) and set(patch) == fields, "Unexpected recipe fields")
    require(all(patch[key] == expected[key] for key in ("path", "bytes", "sha256", "mode")),
            "Recipe target identity differs from its logical row")
    require((patch["base_bytes"], patch["base_sha256"], patch["base_mode"])
            == tuple(base[key] for key in ("bytes", "sha256", "mode")),
            "Recipe immutable base identity differs")
    require(type(patch["block_bytes"]) is int and patch["block_bytes"] == expected_block_bytes,
            "Recipe block profile differs")
    literal_bytes = patch["literal_bytes"]
    literal_sha = patch["literal_sha256"]
    require(type(literal_bytes) is int and literal_bytes >= 0
            and isinstance(literal_sha, str) and len(literal_sha) == 64
            and all(c in "0123456789abcdef" for c in literal_sha),
            "Invalid literal identity")
    if literal_bytes == 0:
        require(patch["literal_member"] is None
                and literal_sha == hashlib.sha256(b"").hexdigest(),
                "Empty literals must use the exact null/empty identity")
        literal = None
    else:
        member = LITERAL_NAMESPACE + literal_sha + ".bin"
        require(patch["literal_member"] == member, "Literal member namespace or SHA differs")
        safe_name(member)
        literal = {"path": member, "bytes": literal_bytes, "sha256": literal_sha, "mode": 0o644}
    operations = patch["operations"]
    require(isinstance(operations, list) and operations, "A nonempty target requires operations")
    total = literal_cursor = 0
    previous = None
    for operation in operations:
        require(isinstance(operation, list) and len(operation) == 3
                and operation[0] in ("COPY", "LITERAL")
                and type(operation[1]) is int and operation[1] >= 0
                and type(operation[2]) is int and operation[2] > 0,
                "Invalid COPY/LITERAL operation")
        kind, offset, length = operation
        if previous is not None:
            require(not (previous[0] == kind and previous[1] + previous[2] == offset),
                    "Adjacent contiguous operations must be merged")
        if kind == "COPY":
            require(offset + length <= base["bytes"], "COPY exceeds its immutable base")
        else:
            require(offset == literal_cursor and offset + length <= literal_bytes,
                    "Literal ranges must cover the blob once, in order, without gaps")
            literal_cursor += length
        total += length
        require(total <= expected["bytes"], "Recipe output exceeds target size")
        previous = operation
    require(total == expected["bytes"] and literal_cursor == literal_bytes,
            "Recipe output or complete literal coverage differs")
    return literal


def copy_literal_replay(patch, base_stream, literal_stream, output=None):
    """Hash a whole reconstructed target; optionally emit it without using mutable paths."""
    base_stream.seek(0)
    require(digest(base_stream) == (patch["base_bytes"], patch["base_sha256"]),
            "Private immutable base spool differs before recipe replay")
    literal_stream.seek(0)
    require(digest(literal_stream) == (patch["literal_bytes"], patch["literal_sha256"]),
            "Private literal spool differs before recipe replay")
    value = hashlib.sha256()
    total = copied = literals = 0
    for kind, offset, length in patch["operations"]:
        source = base_stream if kind == "COPY" else literal_stream
        source.seek(offset)
        left = length
        while left:
            block = source.read(min(left, BLOCK))
            require(block and len(block) <= left, "Truncated recipe input range")
            value.update(block)
            if output is not None:
                output.write(block)
            total += len(block)
            left -= len(block)
        if kind == "COPY":
            copied += length
        else:
            literals += length
    require((total, value.hexdigest()) == (patch["bytes"], patch["sha256"]),
            "Complete reconstructed target identity differs")
    return {"path": patch["path"], "bytes": total, "sha256": value.hexdigest(),
            "mode": patch["mode"], "copy_bytes": copied, "literal_bytes": literals,
            "operations": len(patch["operations"]), "complete_target_sha256": True}


def capture_bundle_member(raw, bundle, encoded_members, member_name, destination_file):
    """Capture one exact member while validating the whole fresh stream through EOF."""
    require(member_name in encoded_members, "Requested literal is not in the exact encoded table")
    destination_file.seek(0, os.SEEK_END)
    require(destination_file.tell() == 0, "Literal capture requires an empty private spool")
    destination_file.seek(0)
    result = verify_bundle(raw, bundle, encoded_members, require_tar_modes=True,
                           capture_streams={member_name: destination_file})
    destination_file.seek(0)
    require(digest(destination_file) == (encoded_members[member_name]["bytes"],
                                        encoded_members[member_name]["sha256"]),
            "Captured literal readback differs")
    destination_file.seek(0)
    return result


def publish_recipe_target(root, patch, base_stream, literal_stream):
    """Publish one checked target without treating any reconstructed file as a base."""
    target = ensure_destination(root, patch["path"])
    if target.exists():
        require(target.is_file() and file_digest(target)
                == (patch["bytes"], patch["sha256"]),
                "Existing different recipe target: " + patch["path"])
        result = copy_literal_replay(patch, base_stream, literal_stream)
        target.chmod(patch["mode"])
        result["created"] = False
        return result
    descriptor, temporary_name = tempfile.mkstemp(prefix=".checkpoint27-recipe-", dir=target.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "wb") as output:
            result = copy_literal_replay(patch, base_stream, literal_stream, output)
            output.flush()
            os.fsync(output.fileno())
        require(file_digest(temporary) == (patch["bytes"], patch["sha256"]),
                "Recipe temporary-file readback differs")
        temporary.chmod(patch["mode"])
        try:
            os.link(temporary, target)
        except FileExistsError:
            require(not target.is_symlink() and target.is_file()
                    and file_digest(target) == (patch["bytes"], patch["sha256"]),
                    "A different recipe target appeared during publication")
        target.chmod(patch["mode"])
        result["created"] = True
        return result
    finally:
        temporary.unlink(missing_ok=True)



def selection_exclusions(freeze_name):
    return {
        "PACKAGE_MANIFEST.json", HISTORY_PATH, IMMEDIATE_PRIOR_HISTORY_PATH,
        LEGACY_CP24_HISTORY_PATH, HISTORICAL_BUNDLE_PATH,
        REUSED_TEXT_BUNDLE_PATH, REUSED_TEXT_INDEX_PATH,
        REUSED_CP25_TEXT_BUNDLE_PATH, REUSED_CP25_TEXT_INDEX_PATH,
        COMPACT_CP24_PATH, DIRECT_BASE_BUNDLE_PATH, TEXT_BUNDLE_PATH,
        TEXT_INDEX_PATH, freeze_name,
    } | set(ACTIVE_SOURCE_PATHS)


def patch_policy():
    return {"master_paths": sorted(MASTER_PATHS), "master_block_bytes": MASTER_BLOCK_BYTES,
            "pdf_suffix": ".pdf", "pdf_block_bytes": PDF_BLOCK_BYTES,
            "literal_namespace": LITERAL_NAMESPACE,
            "operation_encoding": "COPY/LITERAL offset length; complete sequential literal coverage",
            "virtual_master_base": "exact original CP24 text member"}


def alias_eligible(name, row, covered, excluded):
    return (row["bytes"] > 0 and name not in covered and name not in excluded
            and (text_eligible(name, row, covered, excluded)
                 or PurePosixPath(name).suffix.lower() == ".pdf"))


def immutable_catalog(prior, cp24):
    prior_rows = {r["path"]: r for r in prior["files"]}
    require(all(name in prior_rows and prior_rows[name]["storage"] == "zip_member"
                for name in DIRECT_BASE_MEMBERS), "Original direct PDF bases differ")
    return {
        "historical_asset_bundle": {r["path"]: r for r in prior["files"]
                                    if r["storage"] == "historical_asset_bundle"},
        "reused_text_asset_bundle": {r["path"]: r for r in cp24["files"]
                                     if r["storage"] == "text_asset_bundle"},
        "reused_cp25_text_asset_bundle": {r["path"]: r for r in prior["files"]
                                          if r["storage"] == "text_asset_bundle"},
        DIRECT_BASE_ROLE: {name: prior_rows[name] for name in DIRECT_BASE_MEMBERS},
    }


def active_provider_sets(rows, catalog):
    active = {}
    seen = set()
    for role, members in catalog.items():
        names = {name for name, old in members.items()
                 if name in rows and all(rows[name][k] == old[k] for k in ("bytes", "sha256", "mode"))}
        require(not seen & names, "Same-path immutable provider sets overlap")
        seen |= names
        active[role] = names
    return active


def merge_literal_maps(*maps):
    merged = {}
    for items in maps:
        for name, row in items.items():
            require(name not in merged or merged[name] == row,
                    "Equal literal names have different complete identities")
            merged[name] = row
    return merged


def validate_direct_base_descriptor(manifest, rows, prior):
    bundle = manifest[DIRECT_BASE_ROLE]
    expected_fields = {"path", "bytes", "sha256", "mode", "files", "original_bytes",
                       "transport_only", "source_archive_sha256", "source_archive_bytes",
                       "source_manifest_sha256", "members"}
    require(set(bundle) == expected_fields and bundle["path"] == DIRECT_BASE_BUNDLE_PATH
            and bundle["mode"] == 0o644 and bundle["files"] == 2
            and bundle["transport_only"] is True
            and bundle["source_archive_sha256"] == BASELINE["archive_sha256"]
            and bundle["source_archive_bytes"] == BASELINE["archive_bytes"]
            and bundle["source_manifest_sha256"] == BASELINE["manifest_sha256"],
            "Direct-base transport source or schema differs")
    originals = {r["path"]: r for r in prior["files"] if r["path"] in DIRECT_BASE_MEMBERS}
    require(set(originals) == set(DIRECT_BASE_MEMBERS)
            and all(r["storage"] == "zip_member" for r in originals.values()),
            "PDF bases are not the two original CP25 direct members")
    expected = [{**{k: originals[name][k] for k in ("path", "bytes", "sha256", "mode")},
                 "source_zip_member": PREFIX + name} for name in sorted(originals)]
    require(bundle["members"] == expected
            and bundle["original_bytes"] == sum(r["bytes"] for r in originals.values()),
            "Exact original direct-member table differs")
    active = {name: rows[name] for name, old in originals.items()
              if name in rows and all(rows[name][k] == old[k] for k in ("bytes", "sha256", "mode"))}
    declared = {name: row for name, row in rows.items() if row["storage"] == DIRECT_BASE_ROLE}
    require(active == declared, "Direct same-path providers are not the exact identity intersection")
    return originals


def validate_member_patches(manifest, rows, prior, cp24):
    catalog = immutable_catalog(prior, cp24)
    active = active_provider_sets(rows, catalog)
    covered = set().union(*active.values())
    aliases = derive_retained_aliases(rows, prior, cp24, manifest["snapshot"]["freeze_receipt"])
    covered |= set(aliases)
    excluded = selection_exclusions(manifest["snapshot"]["freeze_receipt"])
    targets = {name for name, row in rows.items()
               if alias_eligible(name, row, covered, excluded)
               and (name in MASTER_PATHS or PurePosixPath(name).suffix.lower() == ".pdf")}
    declared = {name: row for name, row in rows.items() if row["storage"] == "retained_member_patch"}
    recipes = manifest.get("retained_member_patches")
    require(isinstance(recipes, list), "Missing exact current recipe list")
    patches = {r["path"]: r for r in recipes}
    require(len(patches) == len(recipes) and recipes == [patches[n] for n in sorted(patches)]
            and set(patches) == set(declared) == targets,
            "Current recipe target set is missing, duplicated or broadened")
    literals = {}
    for name in sorted(patches):
        patch, row = patches[name], rows[name]
        role, member = patch["provider_bundle"], patch["provider_member"]
        if name in MASTER_PATHS:
            require(role == "reused_cp25_text_asset_bundle" and member == name,
                    "A current master must use its exact original CP25 text member")
            block_bytes = MASTER_BLOCK_BYTES
        else:
            require(PurePosixPath(name).suffix.lower() == ".pdf"
                    and role == DIRECT_BASE_ROLE and member in DIRECT_BASE_MEMBERS,
                    "A current PDF must use one of the two immutable original direct bases")
            block_bytes = PDF_BLOCK_BYTES
        require(row.get("provider_bundle") == role and row.get("provider_member") == member
                and member in catalog[role], "Current recipe row/base binding differs")
        literal = validate_patch_operations(patch, row, catalog[role][member], block_bytes)
        if literal is not None:
            literals = merge_literal_maps(literals, {literal["path"]: literal})
    return patches, literals


def validate_virtual_reconstruction(manifest, rows, prior, cp24, original_index_raw):
    require(hashlib.sha256(original_index_raw).hexdigest() == BASELINE["reused_cp25_text_index_sha256"],
            "Original CP25 index differs before virtual reconstruction")
    original_index = json.loads(original_index_raw)
    original_order = original_index["files"]
    original = {r["path"]: r for r in original_order}
    require(len(original) == len(original_order) == REUSED_CP25_TEXT_BUNDLE_FILES
            and set(MASTER_PATHS) <= set(original), "Virtual CP25 original table differs")
    rec = manifest["reused_cp25_text_asset_bundle"].get("reconstruction")
    fields = {"format", "original_index_sha256", "raw_members", "patches", "max_dependency_depth",
              "tar_order", "compression", "regeneration_requires_exact_bytes", "encoder_compatibility"}
    require(isinstance(rec, dict) and set(rec) == fields
            and rec["format"] == VIRTUAL_FORMAT
            and rec["original_index_sha256"] == BASELINE["reused_cp25_text_index_sha256"]
            and rec["max_dependency_depth"] == 3
            and rec["tar_order"] == "exact retained CP25 index.files order"
            and rec["compression"] == original_index["compression"]
            and rec["regeneration_requires_exact_bytes"] is True
            and rec["encoder_compatibility"]
                == "Exact original compressed bytes are mandatory; compatibility with other encoder versions is not assumed.",
            "Virtual CP25 reconstruction protocol differs")
    expected_raw = []
    raw_files = []
    seen_payloads = {}
    for row in original_order:
        if row["path"] in MASTER_PATHS:
            continue
        member = RAW_NAMESPACE + row["sha256"] + "_" + str(row["mode"]) + ".bin"
        expected_raw.append({**{k: row[k] for k in ("path", "bytes", "sha256", "mode")},
                             "payload_member": member})
        leaf = {"path": member, "bytes": row["bytes"], "sha256": row["sha256"], "mode": row["mode"]}
        require(member not in seen_payloads or seen_payloads[member] == leaf,
                "Virtual raw payload identity collision")
        if member not in seen_payloads:
            seen_payloads[member] = leaf
            raw_files.append(leaf)
    require(rec["raw_members"] == expected_raw and len(expected_raw) == 192,
            "Exact original CP25 nonmaster snapshot map differs")
    patches = {r["path"]: r for r in rec["patches"]}
    require(len(patches) == len(rec["patches"]) == len(MASTER_PATHS)
            and rec["patches"] == [patches[n] for n in sorted(patches)]
            and set(patches) == set(MASTER_PATHS), "Virtual master recipe set differs")
    old24 = {r["path"]: r for r in cp24["files"] if r["storage"] == "text_asset_bundle"}
    literals = {}
    for name in sorted(patches):
        patch = patches[name]
        require(patch["provider_bundle"] == "reused_text_asset_bundle"
                and patch["provider_member"] == name and name in old24,
                "Virtual CP25 master must depend only on its original CP24 member")
        literal = validate_patch_operations(patch, original[name], old24[name], MASTER_BLOCK_BYTES)
        if literal is not None:
            literals = merge_literal_maps(literals, {literal["path"]: literal})
    require(not any(name.startswith((RAW_NAMESPACE, LITERAL_NAMESPACE)) for name in rows),
            "Internal raw/literal namespace collides with a logical file")
    return {"original_order": original_order, "original_members": original,
            "raw_members": {r["path"]: r for r in expected_raw},
            "raw_files": raw_files, "patches": patches, "literal_members": literals,
            "cp24_original_members": old24, "compression": original_index["compression"],
            "typed_dependency_depth": 3}


def replay_disk_bound(rows, aliases, patches, virtual_context, canonical_bytes=0):
    ordinary = max([canonical_bytes, BLOCK] + [r["bytes"] for n, r in rows.items()
                     if n not in (HISTORICAL_BUNDLE_PATH, REUSED_TEXT_BUNDLE_PATH)])
    alias_bound = 2 * max([0] + [r["bytes"] for r in aliases.values()])
    raw_sum = sum(r["bytes"] for r in virtual_context["raw_files"])
    virtual_literal_sum = sum(r["bytes"] for r in
                              virtual_context["literal_members"].values())
    virtual_base_target = max([0] + [r["base_bytes"] + r["bytes"]
                                    for r in virtual_context["patches"].values()])
    current_recipe = max([0] + [
        r["base_bytes"] + r["literal_bytes"] + r["bytes"]
        for r in patches.values()])
    virtual_phase = raw_sum + virtual_literal_sum + virtual_base_target
    later_payload = REUSED_TEXT_BUNDLE_BYTES + max(
        REUSED_TEXT_BUNDLE_BYTES,
        REUSED_CP25_TEXT_BUNDLE_BYTES + max(
            virtual_phase, ordinary, alias_bound, current_recipe, BLOCK))
    descriptor = expected_compact_cp24()
    compact_phase = (descriptor["raw_tar"]["bytes"] +
                     descriptor["historical_provider_bytes"] +
                     REUSED_TEXT_BUNDLE_BYTES)
    payload = max(compact_phase, later_payload)
    return {
        "compact_raw_tar_spool_bytes": descriptor["raw_tar"]["bytes"],
        "compact_historical_provider_spool_bytes":
            descriptor["historical_provider_bytes"],
        "compact_regeneration_payload_bytes": compact_phase,
        "compact_spools_closed_before_later_phases": True,
        "original_raw_tar_file_created": False,
        "virtual_logical_cp24_compressed_bytes": REUSED_TEXT_BUNDLE_BYTES,
        "virtual_logical_cp24_disk_target_bytes": REUSED_TEXT_BUNDLE_BYTES,
        "virtual_compressed_bytes": REUSED_CP25_TEXT_BUNDLE_BYTES,
        "unique_virtual_raw_bytes": raw_sum,
        "unique_virtual_literal_bytes": virtual_literal_sum,
        "virtual_master_base_plus_target_maximum_bytes": virtual_base_target,
        "virtual_regeneration_payload_bytes": virtual_phase,
        "ordinary_file_maximum_bytes": ordinary,
        "alias_base_plus_target_maximum_bytes": alias_bound,
        "current_recipe_base_literal_target_maximum_bytes": current_recipe,
        "later_replay_payload_bound_bytes": later_payload,
        "payload_disk_bound_bytes": payload,
        "reserve_bytes": REPLAY_RESERVE,
        "required_available_bytes": payload + REPLAY_RESERVE,
    }


class CheckedTarInput:
    def __init__(self, source):
        self.source = source
        self.sha = hashlib.sha256()
        self.count = 0

    def read(self, size):
        data = self.source.read(size)
        self.sha.update(data)
        self.count += len(data)
        return data


def regenerate_virtual_cp25(open_bundle, manifest, virtual_context, fresh_context,
                            temporary_directory):
    """Return one private exact CP25 compressed spool and its complete reconstruction receipt."""
    virtual = tempfile.TemporaryFile(mode="w+b", dir=temporary_directory)
    try:
        with ExitStack() as stack:
            leaf_rows = {r["path"]: r for r in virtual_context["raw_files"]}
            leaf_rows.update(virtual_context["literal_members"])
            spools = {name: stack.enter_context(tempfile.TemporaryFile(mode="w+b", dir=temporary_directory))
                      for name in leaf_rows}
            with open_bundle("text_asset_bundle") as raw:
                capture_result = verify_bundle(
                    raw, manifest["text_asset_bundle"], fresh_context["encoded_members"],
                    require_tar_modes=True, capture_streams=spools)
            for name, spool in spools.items():
                spool.seek(0)
                require(digest(spool) == (leaf_rows[name]["bytes"], leaf_rows[name]["sha256"]),
                        "Virtual input spool readback differs")
                os.fchmod(spool.fileno(), leaf_rows[name]["mode"])
                require(stat.S_IMODE(os.fstat(spool.fileno()).st_mode) == leaf_rows[name]["mode"],
                        "Virtual input spool mode differs")
            profile = virtual_context["compression"]
            require(profile["filter"] == "LZMA2" and profile["mode"] == "NORMAL"
                    and profile["match_finder"] == "BT4" and profile["xz_check"] == "CRC64"
                    and profile["dictionary_bytes"] == 4 * BLOCK,
                    "Exact original encoder profile is unavailable")
            filters = [{"id": lzma.FILTER_LZMA2, "dict_size": profile["dictionary_bytes"],
                        "mode": lzma.MODE_NORMAL, "mf": lzma.MF_BT4,
                        "nice_len": profile["nice_len"], "depth": profile["depth"],
                        "lc": profile["lc"], "lp": profile["lp"], "pb": profile["pb"]}]
            base_retrievals = []
            reconstructed_masters = []
            with lzma.LZMAFile(virtual, "w", format=lzma.FORMAT_XZ, check=lzma.CHECK_CRC64,
                               filters=filters) as encoded:
                with tarfile.open(fileobj=encoded, mode="w|", format=tarfile.PAX_FORMAT) as tar:
                    for original in virtual_context["original_order"]:
                        name = original["path"]
                        with ExitStack() as member_stack:
                            if name in virtual_context["patches"]:
                                patch = virtual_context["patches"][name]
                                base = member_stack.enter_context(
                                    tempfile.TemporaryFile(mode="w+b", dir=temporary_directory))
                                with open_bundle("reused_text_asset_bundle") as raw:
                                    retrieval = capture_bundle_member(
                                        raw, manifest["reused_text_asset_bundle"],
                                        virtual_context["cp24_original_members"], name, base)
                                base_retrievals.append({"member": name, "complete_stream": retrieval})
                                source = member_stack.enter_context(
                                    tempfile.TemporaryFile(mode="w+b", dir=temporary_directory))
                                literal = spools[patch["literal_member"]] if patch["literal_member"] else io.BytesIO(b"")
                                result = copy_literal_replay(patch, base, literal, source)
                                source.flush()
                                os.fsync(source.fileno())
                                source.seek(0)
                                require(digest(source) == (original["bytes"], original["sha256"]),
                                        "Virtual master target disk readback differs")
                                reconstructed_masters.append(result)
                                base.close()
                            else:
                                source = spools[virtual_context["raw_members"][name]["payload_member"]]
                            source.seek(0)
                            os.fchmod(source.fileno(), original["mode"])
                            require(stat.S_IMODE(os.fstat(source.fileno()).st_mode) == original["mode"],
                                    "Original CP25 member mode differs before tar publication")
                            info = tarfile.TarInfo(name)
                            info.size, info.mode = original["bytes"], original["mode"]
                            info.uid = info.gid = info.mtime = 0
                            info.uname = info.gname = ""
                            reader = CheckedTarInput(source)
                            tar.addfile(info, reader)
                            require((reader.count, reader.sha.hexdigest())
                                    == (original["bytes"], original["sha256"])
                                    and not source.read(1),
                                    "Original CP25 member bytes or complete source EOF differ")
            virtual.flush()
            os.fsync(virtual.fileno())
            os.fchmod(virtual.fileno(), 0o644)
            virtual.seek(0)
            require(digest(virtual) == (REUSED_CP25_TEXT_BUNDLE_BYTES,
                                        BASELINE["reused_cp25_text_bundle_sha256"]),
                    "Exact original CP25 compressed bytes were not reproduced; encoder compatibility failed")
            virtual.seek(0)
            independent_decode = verify_bundle(
                virtual, manifest["reused_cp25_text_asset_bundle"],
                virtual_context["original_members"], require_tar_modes=True)
        virtual.seek(0)
        return virtual, {
            "format": VIRTUAL_FORMAT, "original_members": REUSED_CP25_TEXT_BUNDLE_FILES,
            "bytes": REUSED_CP25_TEXT_BUNDLE_BYTES,
            "sha256": BASELINE["reused_cp25_text_bundle_sha256"],
            "exact_original_compressed_bytes_reproduced": True,
            "original_index_order_and_pax_normalization": True,
            "typed_dependency_depth": 3,
            "raw_snapshot_members": len(virtual_context["raw_members"]),
            "unique_raw_payload_members": len(virtual_context["raw_files"]),
            "virtual_master_reconstructions": reconstructed_masters,
            "complete_fresh_input_capture": capture_result,
            "complete_cp24_base_retrievals": base_retrievals,
            "independent_complete_regenerated_stream": independent_decode,
            "raw_and_virtual_literal_spools_closed": True,
            "future_encoder_compatibility_assumed": False,
            "encoding_environment": native_encoder_record(),
        }
    except BaseException:
        virtual.close()
        raise


def reconstruct_current_patch(patch, checked_base, open_bundle, manifest, fresh_context,
                              temporary_directory, restore_root=None):
    """Use one checked immutable base, one exact literal spool and at most one target."""
    with tempfile.TemporaryFile(mode="w+b", dir=temporary_directory) as literal:
        retrieval = None
        if patch["literal_member"] is not None:
            with open_bundle("text_asset_bundle") as raw:
                retrieval = capture_bundle_member(
                    raw, manifest["text_asset_bundle"], fresh_context["encoded_members"],
                    patch["literal_member"], literal)
        result = (copy_literal_replay(patch, checked_base, literal) if restore_root is None else
                  publish_recipe_target(restore_root, patch, checked_base, literal))
        result["immutable_source_bundle"] = patch["provider_bundle"]
        result["immutable_source_member"] = patch["provider_member"]
        result["literal_retrieval_complete_stream"] = retrieval
        return result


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
    require(isinstance(declared, list) and len(declared) == 3,
            "All three exact supplied-source census records are required")
    require({row.get("root") for row in declared}
            == {str(path) for path in SOURCE_ROOTS},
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
    require(prior.get("checkpoint") == 25
            and prior.get("format") == "tome-full-lossless-checkpoint-v26"
            and prior.get("completion_status") == "INCOMPLETE"
            and prior.get("transport_only_members") == [REUSED_CP25_TEXT_BUNDLE_PATH],
            "Retained baseline is not the exact CP25 manifest schema")
    require(prior["preserved_baseline"]["manifest_history_path"] == LEGACY_CP24_HISTORY_PATH
            and prior["preserved_baseline"]["manifest_sha256"] == LEGACY_CP24_MANIFEST_SHA,
            "Retained CP25-to-CP24 ancestor binding differs")
    old_list = prior["files"] + prior["empty_generated_auxiliaries_represented_by_metadata"]
    old = {row["path"]: row for row in old_list}
    require(len(old) == len(old_list) and set(old) <= set(rows),
            "An original CP25 logical path is missing or duplicated")
    require({row["path"] for row in prior["directories"]}
            <= {row["path"] for row in manifest["directories"]},
            "An original CP25 directory path is missing")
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
    for name in (HISTORICAL_BUNDLE_PATH, REUSED_TEXT_BUNDLE_PATH, REUSED_TEXT_INDEX_PATH,
                 REUSED_CP25_TEXT_INDEX_PATH, LEGACY_CP24_HISTORY_PATH):
        expected_storage = VIRTUAL_CP24_STORAGE if name == REUSED_TEXT_BUNDLE_PATH else "zip_member"
        require(name in old and name in rows and rows[name]["storage"] == expected_storage
                and all(rows[name][key] == old[name][key]
                        for key in ("bytes", "sha256", "mode")),
                "Original retained transport/index/ancestor changed: " + name)
    require(REUSED_CP25_TEXT_BUNDLE_PATH not in old
            and not (set(ALL_ENCODING_PATHS) & set(rows)),
            "A declared nonlogical encoding became a logical file")
    retention = manifest["baseline_path_retention"]
    changed = [{"path": name,
                "baseline": {key: old[name][key] for key in ("bytes", "sha256", "mode")},
                "current": {key: rows[name][key] for key in ("bytes", "sha256", "mode")}}
               for name in sorted(old)
               if any(rows[name][key] != old[name][key]
                      for key in ("bytes", "sha256", "mode"))]
    require(retention.get("all_original_nonempty_paths_present") == len(prior["files"])
            and retention.get("all_original_empty_paths_present")
            == len(prior["empty_generated_auxiliaries_represented_by_metadata"])
            and retention.get("current_changed_baseline_files") == changed,
            "CP25 path-retention counts or changed size/hash/mode record differs")
    return current_historical


def validate_immediate_prior(prior_raw, manifest, rows):
    require(len(prior_raw) == IMMEDIATE_PRIOR["manifest_bytes"]
            and hashlib.sha256(prior_raw).hexdigest() == IMMEDIATE_PRIOR["manifest_sha256"],
            "Retained exact immediate-prior CP26 canonical bytes differ")
    prior = json.loads(prior_raw)
    require(prior.get("checkpoint") == IMMEDIATE_PRIOR["checkpoint"]
            and prior.get("format") == IMMEDIATE_PRIOR["format"]
            and prior.get("completion_status") == "INCOMPLETE"
            and prior.get("preserved_baseline") == BASELINE
            and prior.get("transport_only_members") == [
                "records/DIRECT_BASE_ASSETS_CP26_V29.tar.xz",
                "records/TEXT_ASSETS_CP26_V29.tar.xz"]
            and prior.get("virtual_transport_members") == [REUSED_CP25_TEXT_BUNDLE_PATH],
            "Immediate-prior CP26 schema or immutable CP25 provenance differs")
    old_list = prior["files"] + prior["empty_generated_auxiliaries_represented_by_metadata"]
    old = {row["path"]: row for row in old_list}
    require(len(old) == len(old_list) and set(old) <= set(rows),
            "An immediate-prior CP26 logical file path is missing or duplicated")
    old_directories = [row["path"] for row in prior["directories"]]
    require(len(old_directories) == len(set(old_directories))
            and set(old_directories) <= {row["path"] for row in manifest["directories"]},
            "An immediate-prior CP26 directory path is missing or duplicated")
    require(not (set(prior["transport_only_members"] + prior["virtual_transport_members"]) & set(old)),
            "A CP26 nonlogical encoding was misclassified as a prior logical file")
    changed = [{"path": name,
                "baseline": {key: old[name][key] for key in ("bytes", "sha256", "mode")},
                "current": {key: rows[name][key] for key in ("bytes", "sha256", "mode")}}
               for name in sorted(old)
               if any(rows[name][key] != old[name][key]
                      for key in ("bytes", "sha256", "mode"))]
    expected = {
        "all_original_nonempty_paths_present": len(prior["files"]),
        "all_original_empty_paths_present":
            len(prior["empty_generated_auxiliaries_represented_by_metadata"]),
        "current_changed_baseline_files": changed}
    require(manifest.get("immediate_prior_path_retention") == expected,
            "CP26 immediate-prior path-retention counts or changed size/hash/mode record differs")
    return {"checkpoint": prior["checkpoint"], "format": prior["format"],
            "manifest_bytes": len(prior_raw),
            "manifest_sha256": IMMEDIATE_PRIOR["manifest_sha256"],
            "logical_nonempty_paths": len(prior["files"]),
            "logical_empty_paths": len(prior["empty_generated_auxiliaries_represented_by_metadata"]),
            "directory_paths": len(old_directories)}

def validate_reused_text_indexes(ancestor_raw, cp24_index_raw, cp25_index_raw,
                                 prior, manifest, rows):
    """Return CP24 manifest and both original/active maps from exact archived metadata."""
    require(len(ancestor_raw) == LEGACY_CP24_MANIFEST_BYTES
            and hashlib.sha256(ancestor_raw).hexdigest() == LEGACY_CP24_MANIFEST_SHA,
            "Exact retained CP24 ancestor bytes differ")
    cp24 = json.loads(ancestor_raw)
    require(cp24.get("checkpoint") == 24
            and cp24.get("format") == "tome-full-lossless-checkpoint-v6",
            "Retained ancestor is not the exact CP24 schema")
    require(prior.get("checkpoint") == 25
            and prior.get("format") == "tome-full-lossless-checkpoint-v26",
            "Newest retained manifest is not CP25")
    specs = (
        (cp24_index_raw, cp24, "reused_text_asset_bundle", 24, 22,
         "tome-checkpoint24-text-assets-v6", REUSED_TEXT_INDEX_BYTES,
         BASELINE["reused_text_index_sha256"], REUSED_TEXT_BUNDLE_FILES, REUSED_TEXT_ORIGINAL_BYTES),
        (cp25_index_raw, prior, "reused_cp25_text_asset_bundle", 25, 24,
         "tome-checkpoint25-text-assets-v26", REUSED_CP25_TEXT_INDEX_BYTES,
         BASELINE["reused_cp25_text_index_sha256"], REUSED_CP25_TEXT_BUNDLE_FILES,
         REUSED_CP25_TEXT_ORIGINAL_BYTES),
    )
    maps = []
    active_sets = []
    for raw, original, role, checkpoint, index_baseline, fmt, nbytes, sha, count, raw_bytes in specs:
        require(len(raw) == nbytes and hashlib.sha256(raw).hexdigest() == sha,
                "Exact retained text index bytes differ: " + role)
        index = json.loads(raw)
        require(index.get("format") == fmt and index.get("checkpoint") == checkpoint
                and index.get("baseline_checkpoint") == index_baseline
                and index.get("baseline_manifest_sha256")
                    == original["preserved_baseline"]["manifest_sha256"],
                "Retained original text-index provenance differs: " + role)
        old_text = {r["path"]: r for r in original["files"] if r["storage"] == "text_asset_bundle"}
        indexed = {r["path"]: r for r in index["files"]}
        require(len(indexed) == len(index["files"]) == len(old_text) == count
                and set(indexed) == set(old_text),
                "Complete original text membership differs: " + role)
        for name, row in indexed.items():
            safe_name(name)
            require(all(row[key] == old_text[name][key]
                        for key in ("path", "bytes", "sha256", "mode")),
                    "Original index/member tuple differs: " + name)
        original_bundle = original["text_asset_bundle"]
        descriptor = manifest[role]
        require(original_bundle["index_sha256"] == sha
                and original_bundle["index_path"] in rows
                and all(index["bundle"][key] == original_bundle[key] == descriptor[key]
                        for key in ("path", "bytes", "sha256", "mode", "files", "original_bytes"))
                and sum(r["bytes"] for r in indexed.values()) == raw_bytes,
                "Original bundle/index/descriptor identity differs: " + role)
        require(set(old_text) <= set(rows), "An original text-member path was omitted")
        active = {name: rows[name] for name, old in old_text.items()
                  if all(rows[name][key] == old[key] for key in ("bytes", "sha256", "mode"))}
        declared_active = {name: row for name, row in rows.items() if row["storage"] == role}
        require(declared_active == active,
                "Same-path current text providers are not the exact identity intersection: " + role)
        superseded = []
        for name in sorted(set(old_text) - set(active)):
            current = rows[name]
            require(current["storage"] in ("historical_asset_bundle", "reused_text_asset_bundle",
                    "reused_cp25_text_asset_bundle", "retained_direct_asset_bundle", "retained_member_patch",
                    "retained_member_alias", "text_asset_bundle", "zip_member"),
                    "Superseded member has an unsupported current provider")
            superseded.append({
                "path": name,
                "prior": {key: old_text[name][key] for key in ("bytes", "sha256", "mode")},
                "current": {key: current[key] for key in ("bytes", "sha256", "mode")},
                "current_storage": current["storage"],
            })
        expected = dict(original_bundle)
        expected.update({
            "baseline_checkpoint": checkpoint, "active_files": len(active),
            "active_original_bytes": sum(r["bytes"] for r in active.values()),
            "active_member_paths_sha256": canonical_digest(sorted(active)),
            "reuse_policy": "Only exact same-path size/SHA256/mode members provide current contents; every prior member remains fully validated.",
            "superseded_members": superseded,
        })
        if role == "reused_cp25_text_asset_bundle":
            expected["virtual_transport"] = True
            expected["reconstruction"] = descriptor.get("reconstruction")
        require(descriptor == expected, "Exact retained text descriptor differs: " + role)
        maps.extend([old_text, active])
        active_sets.append(set(active))
    historical = {name for name, row in rows.items() if row["storage"] == "historical_asset_bundle"}
    require(not (active_sets[0] & active_sets[1])
            and not (historical & (active_sets[0] | active_sets[1])),
            "Historical/CP24/CP25 same-path providers overlap")
    return (cp24, *maps)

def validate_freeze(freeze_raw, manifest, text_index_raw):
    require(hashlib.sha256(freeze_raw).hexdigest() == manifest["snapshot"]["freeze_receipt_sha256"],
            "Exact root freeze bytes differ")
    freeze, index = json.loads(freeze_raw), json.loads(text_index_raw)
    require(freeze.get("checkpoint") == 27 and freeze.get("authorized_by") == "root"
            and freeze.get("workers_paused") is True
            and freeze.get("authorize_text_bundle_preparation") is True
            and freeze.get("not_before_utc") == NOT_BEFORE,
            "Missing concrete checkpoint27 root freeze or exact time bound")
    created = datetime.fromisoformat(manifest["created_utc"])
    require(created.tzinfo is not None and created >= datetime.fromisoformat(NOT_BEFORE),
            "Checkpoint creation precedes its explicit not-before bound")
    text_path = freeze.get("external_text_bundle_path")
    base_path = freeze.get("external_direct_base_bundle_path")
    archive = freeze.get("archive")
    compact_path = freeze.get("external_compact_cp24_bundle_path")
    values = (text_path, base_path, compact_path, archive)
    require(all(isinstance(value, str) and value.startswith("/") and not value.startswith("//")
                and chr(0) not in value and chr(92) not in value
                and ".." not in PurePosixPath(value).parts
                and PurePosixPath(value).as_posix() == value for value in values)
            and len(set(values)) == 4, "Producer paths are not distinct canonical absolute POSIX strings")
    require(PurePosixPath(text_path).name == PurePosixPath(TEXT_BUNDLE_PATH).name
            and PurePosixPath(base_path).name == PurePosixPath(DIRECT_BASE_BUNDLE_PATH).name
            and freeze.get("transport_only_archive_path") == TEXT_BUNDLE_PATH
            and freeze.get("direct_base_transport_only_archive_path") == DIRECT_BASE_BUNDLE_PATH
            and freeze.get("text_bundle_outputs") == [TEXT_INDEX_PATH]
            and index.get("external_prepared_path") == text_path
            and index.get("external_direct_base_prepared_path") == base_path
            and index.get("transport_only") is True,
            "External encoding or sole canonical index-output binding differs")
    require(freeze.get("compact_cp24_transport_only_archive_path") == COMPACT_CP24_PATH
            and freeze.get("immutable_compact_cp24_input") == {
                "bytes": COMPACT_CP24_BYTES, "sha256": COMPACT_CP24_SHA256, "mode": 0o644}
            and index.get("external_compact_cp24_input_path") == compact_path
            and index.get(COMPACT_CP24_ROLE) == manifest[COMPACT_CP24_ROLE]
            and freeze.get("external_child_address_space_caps_mib", {}).get("prepare") == 192,
            "Immutable external CP24 input or explicit new preparer cap differs")
    return {"text": Path(text_path), "direct_base": Path(base_path), "compact_cp24": Path(compact_path)}


def derive_retained_aliases(rows, prior, cp24, freeze_name):
    catalog = immutable_catalog(prior, cp24)
    active = active_provider_sets(rows, catalog)
    covered = set().union(*active.values())
    excluded = selection_exclusions(freeze_name)
    immutable = {}
    for role, members in catalog.items():
        for name, row in members.items():
            key = tuple(row[k] for k in ("bytes", "sha256", "mode"))
            immutable.setdefault(key, []).append((role, name))
    expected = {}
    for name in sorted(rows):
        row = rows[name]
        if not alias_eligible(name, row, covered, excluded):
            continue
        options = immutable.get(tuple(row[k] for k in ("bytes", "sha256", "mode")), [])
        if options:
            role, member = min(options)
            require(name != member, "Alias target equals its immutable source member")
            expected[name] = {**{k: row[k] for k in ("path", "bytes", "sha256", "mode")},
                              "provider_bundle": role, "provider_member": member}
    declared = {name: {k: row[k] for k in
                ("path", "bytes", "sha256", "mode", "provider_bundle", "provider_member")}
                for name, row in rows.items() if row["storage"] == "retained_member_alias"}
    require(declared == expected, "Exact deterministic four-provider immutable alias set differs")
    return expected

def source_census(trees):
    require(trees is not None, "All three supplied-source roots are required for full verification")
    trees = list(trees)
    require(len(trees) == 3 and {path.resolve() for path in trees}
            == {path.resolve() for path in SOURCE_ROOTS},
            "The exact physical original, SOURCE001 and SOURCE004 source trees are required")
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

def verify_source_exclusion(manifest, rows, source_roots, retained_prior_text=None,
                            retained_cp25_text=None, direct_bases=None, fresh_context=None):
    declared = validate_source_summary(manifest)
    hashes, actual = source_census(source_roots)
    require(sorted(actual, key=lambda row: row["root"]) == sorted(declared["trees"], key=lambda row: row["root"])
            and len(hashes) == declared["distinct_source_hashes"],
            "Fresh supplied-source census differs from the writer record")
    tables = (("logical", rows), ("CP24", retained_prior_text or {}),
              ("CP25", retained_cp25_text or {}), ("direct-base", direct_bases or {}),
              ("virtual-raw", (fresh_context or {}).get("virtual_raw_members", {})),
              ("literal", (fresh_context or {}).get("literal_members", {})))
    for label, members in tables:
        collisions = sorted(name for name, row in members.items()
                            if row["bytes"] and row["sha256"] in hashes)
        require(not collisions, "Supplied-source collision in " + label + ": " + repr(collisions))
    for role in ("reused_cp25_text_asset_bundle", COMPACT_CP24_ROLE, DIRECT_BASE_ROLE, "text_asset_bundle"):
        require(manifest[role]["sha256"] not in hashes,
                "A physical or virtual nonlogical encoding equals unchanged supplied-source bytes")
    return {"trees": actual, "distinct_source_hashes": len(hashes),
            "nonempty_collisions": 0, "required_tool_or_style_files_dropped": 0,
            "retained_prior_text_members_checked": len(retained_prior_text or {}),
            "retained_prior_text_source_collisions": 0,
            "retained_cp25_text_members_checked": len(retained_cp25_text or {}),
            "retained_cp25_text_source_collisions": 0,
            "retained_direct_base_members_checked": len(direct_bases or {}),
            "retained_direct_base_source_collisions": 0,
            "virtual_raw_members_checked": len((fresh_context or {}).get("virtual_raw_members", {})),
            "virtual_raw_source_collisions": 0,
            "literal_members_checked": len((fresh_context or {}).get("literal_members", {})),
            "literal_member_source_collisions": 0,
            "transport_only_encodings_checked": 4,
            "physical_transport_only_encodings_checked": 3,
            "virtual_transport_only_encodings_checked": 1,
            "transport_only_encoding_source_collisions": 0,
            "documented_exact_exceptions_applied": [],
            "method": "Fresh independent reads of all three supplied-source trees; all current logical, original CP24/CP25, exact direct-base, raw/literal and four nonlogical encoding identities checked; no producer imports."}


def validate_manifest(manifest, baseline=BASELINE):
    require(manifest.get("format") == FORMAT and manifest.get("checkpoint") == 27
            and manifest.get("completion_status") == "INCOMPLETE",
            "Unexpected checkpoint identity or completion status")
    require(manifest.get("preserved_baseline") == baseline,
            "Exact CP25 baseline provenance differs")
    require(manifest.get("immediate_prior_checkpoint") == IMMEDIATE_PRIOR,
            "Exact immediate-prior CP26 provenance differs")
    require("progress_review_asset_bundle" not in manifest,
            "Unavailable intermediate transport must not be declared")
    rows = manifest["files"] + manifest["empty_generated_auxiliaries_represented_by_metadata"]
    by_path = {}
    storage_classes = {"zip_member", "historical_asset_bundle", "reused_text_asset_bundle",
                       "reused_cp25_text_asset_bundle", DIRECT_BASE_ROLE,
                       "retained_member_alias", "retained_member_patch", "text_asset_bundle", VIRTUAL_CP24_STORAGE}
    alias_providers = {"historical_asset_bundle", "reused_text_asset_bundle",
                       "reused_cp25_text_asset_bundle", DIRECT_BASE_ROLE}
    for row in rows:
        name = safe_name(row["path"])
        require(name not in by_path and name != "PACKAGE_MANIFEST.json"
                and not name.startswith((RAW_NAMESPACE, LITERAL_NAMESPACE)),
                "Duplicate, self-indexed or internal-namespace logical path")
        require(type(row["bytes"]) is int and row["bytes"] >= 0
                and isinstance(row["sha256"], str) and len(row["sha256"]) == 64
                and all(c in "0123456789abcdef" for c in row["sha256"]),
                "Invalid logical size or SHA256")
        require(row["storage"] in storage_classes and not name.lower().endswith(".zip"),
                "Unsupported storage class or nested ZIP")
        require(type(row.get("mode")) is int and 0 <= row["mode"] <= 0o7777,
                "Invalid logical file mode")
        if row["storage"] in ("retained_member_alias", "retained_member_patch"):
            require(row.get("provider_bundle") in alias_providers,
                    "Provider is not an immutable original stream")
            safe_name(row["provider_member"])
            if row["storage"] == "retained_member_alias":
                require(row["provider_member"] != name, "Self-referential alias")
            else:
                require(set(row) == {"path", "bytes", "sha256", "mode", "storage",
                                     "provider_bundle", "provider_member"},
                        "Recipe logical row contains unapproved fields")
        else:
            require("provider_bundle" not in row and "provider_member" not in row,
                    "Provider metadata on an ordinary logical row")
        require(row["storage"] != VIRTUAL_CP24_STORAGE or name == REUSED_TEXT_BUNDLE_PATH,
                "Virtual logical storage is reserved for the exact original CP24 container")
        by_path[name] = row
    for row in manifest["empty_generated_auxiliaries_represented_by_metadata"]:
        require(row["bytes"] == 0 and row["sha256"] == hashlib.sha256(b"").hexdigest()
                and row["storage"] == "zip_member", "Invalid exact empty-file representation")
    require(all(row["bytes"] > 0 for row in manifest["files"]),
            "Nonempty logical census contains an empty file")
    historical = manifest["historical_asset_bundle"]
    require(historical["path"] == HISTORICAL_BUNDLE_PATH
            and historical["bytes"] == HISTORICAL_BUNDLE_BYTES
            and historical["files"] == HISTORICAL_BUNDLE_FILES
            and historical["original_bytes"] == HISTORICAL_ORIGINAL_BYTES
            and historical["sha256"] == baseline["historical_bundle_sha256"],
            "Historical compressed transport identity differs")
    require(HISTORICAL_BUNDLE_PATH in by_path
            and by_path[HISTORICAL_BUNDLE_PATH]["storage"] == "zip_member"
            and all(by_path[HISTORICAL_BUNDLE_PATH][k] == historical[k] for k in ("bytes", "sha256")),
            "Historical logical container is not exactly indexed")
    old24 = manifest["reused_text_asset_bundle"]
    require((old24["path"], old24["bytes"], old24["sha256"], old24["mode"],
             old24["files"], old24["original_bytes"], old24["index_path"], old24["index_sha256"])
            == (REUSED_TEXT_BUNDLE_PATH, REUSED_TEXT_BUNDLE_BYTES,
                baseline["reused_text_bundle_sha256"], 0o644, REUSED_TEXT_BUNDLE_FILES,
                REUSED_TEXT_ORIGINAL_BYTES, REUSED_TEXT_INDEX_PATH, baseline["reused_text_index_sha256"]),
            "Original CP24 text transport identity differs")
    require(REUSED_TEXT_BUNDLE_PATH in by_path
            and by_path[REUSED_TEXT_BUNDLE_PATH]["storage"] == VIRTUAL_CP24_STORAGE
            and all(by_path[REUSED_TEXT_BUNDLE_PATH][k] == old24[k] for k in ("bytes", "sha256", "mode")),
            "CP24 logical container is not exactly indexed")
    validate_compact_cp24(manifest, by_path)
    require(manifest.get("virtual_logical_members") == VIRTUAL_LOGICAL_PATHS,
            "Original CP24 must remain the unique virtual logical container")
    old25 = manifest["reused_cp25_text_asset_bundle"]
    require((old25["path"], old25["bytes"], old25["sha256"], old25["mode"],
             old25["files"], old25["original_bytes"], old25["index_path"], old25["index_sha256"])
            == (REUSED_CP25_TEXT_BUNDLE_PATH, REUSED_CP25_TEXT_BUNDLE_BYTES,
                baseline["reused_cp25_text_bundle_sha256"], 0o644, REUSED_CP25_TEXT_BUNDLE_FILES,
                REUSED_CP25_TEXT_ORIGINAL_BYTES, REUSED_CP25_TEXT_INDEX_PATH,
                baseline["reused_cp25_text_index_sha256"])
            and old25.get("transport_only") is True and old25.get("virtual_transport") is True,
            "Exact virtual CP25 identity or declaration differs")
    for name, count, sha in (
            (REUSED_TEXT_INDEX_PATH, REUSED_TEXT_INDEX_BYTES, baseline["reused_text_index_sha256"]),
            (REUSED_CP25_TEXT_INDEX_PATH, REUSED_CP25_TEXT_INDEX_BYTES, baseline["reused_cp25_text_index_sha256"]),
            (LEGACY_CP24_HISTORY_PATH, LEGACY_CP24_MANIFEST_BYTES, LEGACY_CP24_MANIFEST_SHA)):
        require(name in by_path and by_path[name]["storage"] == "zip_member"
                and by_path[name]["bytes"] == count and by_path[name]["sha256"] == sha,
                "Exact retained index or ancestor differs: " + name)
    direct = manifest[DIRECT_BASE_ROLE]
    fresh = manifest["text_asset_bundle"]
    for bundle, path in ((manifest[COMPACT_CP24_ROLE], COMPACT_CP24_PATH),
                         (direct, DIRECT_BASE_BUNDLE_PATH), (fresh, TEXT_BUNDLE_PATH)):
        require(bundle["path"] == path and bundle["mode"] == 0o644
                and bundle.get("transport_only") is True
                and type(bundle["bytes"]) is int and bundle["bytes"] > 0
                and type(bundle["files"]) is int and bundle["files"] > 0
                and type(bundle["original_bytes"]) is int and bundle["original_bytes"] > 0
                and isinstance(bundle["sha256"], str) and len(bundle["sha256"]) == 64
                and all(c in "0123456789abcdef" for c in bundle["sha256"]),
                "Invalid physical nonlogical transport identity")
    require(len({historical["path"], old24["path"], old25["path"], direct["path"], fresh["path"], COMPACT_CP24_PATH}) == 6,
            "Physical and virtual transport roles overlap")
    require(manifest.get("transport_only_members") == TRANSPORT_ONLY_PATHS
            and manifest.get("virtual_transport_members") == VIRTUAL_TRANSPORT_PATHS
            and not (set(ALL_ENCODING_PATHS) & set(by_path)),
            "Exact physical/virtual encodings must remain outside logical rows")
    require(fresh["index_path"] == TEXT_INDEX_PATH and TEXT_INDEX_PATH in by_path
            and by_path[TEXT_INDEX_PATH]["storage"] == "zip_member"
            and by_path[TEXT_INDEX_PATH]["sha256"] == fresh["index_sha256"]
            and type(fresh["logical_files"]) is int and 0 <= fresh["logical_files"] <= fresh["files"]
            and type(fresh["logical_original_bytes"]) is int and fresh["logical_original_bytes"] >= 0,
            "Fresh index or encoded/logical aggregate binding differs")
    require(HISTORY_PATH in by_path and by_path[HISTORY_PATH]["storage"] == "zip_member"
            and by_path[HISTORY_PATH]["sha256"] == baseline["manifest_sha256"],
            "Exact prior canonical manifest history is missing")
    require(IMMEDIATE_PRIOR_HISTORY_PATH in by_path
            and by_path[IMMEDIATE_PRIOR_HISTORY_PATH]["storage"] == "zip_member"
            and by_path[IMMEDIATE_PRIOR_HISTORY_PATH]["bytes"] == IMMEDIATE_PRIOR["manifest_bytes"]
            and by_path[IMMEDIATE_PRIOR_HISTORY_PATH]["sha256"] == IMMEDIATE_PRIOR["manifest_sha256"],
            "Exact immediate-prior CP26 canonical manifest history is missing")
    require(manifest["superseded_prior_transport_description"] == {
                "path": "PACKAGE_MANIFEST.json", "sha256": IMMEDIATE_PRIOR["manifest_sha256"],
                "retained_exactly_at": IMMEDIATE_PRIOR_HISTORY_PATH,
                "reason": "Canonical transport manifest superseded; exact prior bytes retained as history."},
            "Undeclared or broadened canonical-manifest replacement")
    names = [safe_name(row["path"]) for row in manifest["directories"]]
    require(len(names) == len(set(names)) and not (set(names) & set(by_path))
            and all(type(r.get("mode")) is int and 0 <= r["mode"] <= 0o7777
                    for r in manifest["directories"]), "Invalid directory census")
    validate_native_encoder_record(manifest.get("writer_encoding_environment"))
    validate_source_summary(manifest)
    return by_path


def validate_text_index(index_raw, manifest, rows, prior, cp24, virtual_context):
    bundle = manifest["text_asset_bundle"]
    require(hashlib.sha256(index_raw).hexdigest() == bundle["index_sha256"], "Fresh index SHA256 differs")
    index = json.loads(index_raw)
    require(index.get("format") == TEXT_INDEX_FORMAT and index.get("checkpoint") == 27
            and index.get("baseline_checkpoint") == 25
            and index.get("baseline_manifest_sha256") == BASELINE["manifest_sha256"]
            and index.get("immediate_prior_checkpoint") == IMMEDIATE_PRIOR["checkpoint"]
            and index.get("immediate_prior_manifest_sha256") == IMMEDIATE_PRIOR["manifest_sha256"]
            and index.get("transport_only") is True,
            "Fresh index provenance or transport-only flag differs")
    require(index.get(COMPACT_CP24_ROLE) == manifest[COMPACT_CP24_ROLE],
            "Prepared compact CP24 descriptor differs")
    validate_native_encoder_record(index.get("encoding_environment"))
    compression = dict(index.get("compression", {}))
    require(compression.get("dictionary_bytes") == 8 * BLOCK
            and compression.get("filter") == "LZMA2" and compression.get("mode") == "NORMAL"
            and compression.get("match_finder") == "BT4" and compression.get("xz_check") == "CRC64"
            and all(compression.get(k) == v for k, v in
                    {"nice_len": 128, "depth": 0, "lc": 3, "lp": 0, "pb": 2}.items()),
            "Fresh8 encoder profile is not the reviewed explicit profile")
    aliases = derive_retained_aliases(rows, prior, cp24, manifest["snapshot"]["freeze_receipt"])
    patches, current_literals = validate_member_patches(manifest, rows, prior, cp24)
    literals = merge_literal_maps(virtual_context["literal_members"], current_literals)
    logical = {name: row for name, row in rows.items() if row["storage"] == "text_asset_bundle"}
    covered = {name for name, row in rows.items() if row["storage"] in
               ("historical_asset_bundle", "reused_text_asset_bundle", "reused_cp25_text_asset_bundle",
                DIRECT_BASE_ROLE, "retained_member_alias", "retained_member_patch")}
    freeze_name = manifest["snapshot"]["freeze_receipt"]
    excluded = selection_exclusions(freeze_name)
    eligible = {name for name, row in rows.items() if text_eligible(name, row, covered, excluded)}
    require(set(logical) == eligible, "Ordinary fresh logical selection is incomplete or broadened")
    require(index.get("retained_member_aliases") == [aliases[n] for n in sorted(aliases)]
            and index.get("retained_member_patches") == manifest["retained_member_patches"],
            "Fresh index alias or recipe list differs")
    for role in ("reused_text_asset_bundle", "reused_cp25_text_asset_bundle", DIRECT_BASE_ROLE):
        require(index.get(role) == manifest[role], "Fresh index provider descriptor differs: " + role)
    require(freeze_name in rows and rows[freeze_name]["storage"] == "zip_member"
            and index.get("freeze_receipt") == freeze_name
            and index.get("freeze_receipt_sha256") == rows[freeze_name]["sha256"]
                == manifest["snapshot"]["freeze_receipt_sha256"], "Fresh freeze binding differs")
    require(index.get("preparer_path") == TEXT_PREPARER_PATH and TEXT_PREPARER_PATH in rows
            and rows[TEXT_PREPARER_PATH]["storage"] == "zip_member"
            and index.get("preparer_sha256") == rows[TEXT_PREPARER_PATH]["sha256"],
            "Exact preparer source binding differs")
    require(all(name in rows and rows[name]["storage"] == "zip_member"
                for name in ACTIVE_SOURCE_PATHS),
            "All seven exact active v32 bootstrap sources must remain direct")
    logical_rows = ordered_logical_rows(logical)
    literal_rows = ordered_literal_rows(literals, virtual_context["patches"], patches)
    raw_rows = virtual_context["raw_files"]
    require(index.get("logical_files") == logical_rows and index.get("literal_files") == literal_rows
            and index.get("virtual_raw_files") == raw_rows,
            "Exact logical/literal/virtual-raw subset tables differ")
    all_rows = raw_rows + logical_rows + literal_rows
    encoded = {row["path"]: row for row in all_rows}
    require(len(encoded) == len(all_rows) == bundle["files"] and encoded
            and index["files"] == all_rows
            and all(set(row) == {"path", "bytes", "sha256", "mode"} for row in all_rows),
            "Complete fresh tar table is duplicated, incomplete or in the wrong order")
    require(index["selection_policy"] == {
                "eligible_suffixes": sorted(TEXT_SUFFIXES), "excluded_exact_paths": sorted(excluded),
                "added_text_compound_endings": list(ADDED_TEXT_COMPOUND_ENDINGS),
                "added_text_content_guard": ADDED_TEXT_CONTENT_GUARD,
                "excluded_prefixes": [],
                "prior_covered_members_excluded": len(covered), "nonempty_only": True,
                "ordering": 'virtual raw leaves in original CP25 order; non-PNG logical suffix, descending byte count, path; PNG descending byte count, path; literals by minimum authenticated owner locality key',
                "patch_policy": patch_policy()}, "Fresh selection or typed patch policy differs")
    require(bundle["original_bytes"] == sum(r["bytes"] for r in all_rows)
            and bundle["logical_files"] == len(logical)
            and bundle["logical_original_bytes"] == sum(r["bytes"] for r in logical.values())
            and all(index["bundle"][k] == bundle[k] for k in
                    ("path", "bytes", "sha256", "mode", "files", "original_bytes",
                     "logical_files", "logical_original_bytes")), "Fresh encoded/logical aggregates differ")
    before_files = [{k: row[k] for k in ("path", "bytes", "sha256", "mode")}
                    for name, row in rows.items() if name != TEXT_INDEX_PATH]
    prior_file = {k: rows[IMMEDIATE_PRIOR_HISTORY_PATH][k]
                  for k in ("path", "bytes", "sha256", "mode")}
    prior_file["path"] = "PACKAGE_MANIFEST.json"
    before_files.append(prior_file)
    before_files.sort(key=lambda row: PurePosixPath(row["path"]))
    before = {"files": before_files, "directories": manifest["directories"]}
    require(canonical_digest(before) == index["preparation_input_census_sha256"]
            and len(before_files) == index["preparation_input_files"],
            "Exact pre-preparation census reconstruction differs")
    return {"encoded_members": encoded, "logical_members": logical,
            "literal_members": literals, "patches": patches,
            "virtual_raw_members": {row["path"]: row for row in raw_rows}}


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
    prior = dict(expected[IMMEDIATE_PRIOR_HISTORY_PATH])
    prior["path"] = "PACKAGE_MANIFEST.json"
    expected[prior["path"]] = prior
    require({row["path"]: row for row in actual["files"]} == expected,
            "Current files do not equal exact retained files plus superseded manifest")
    require(actual["directories"] == manifest["directories"], "Frozen directory census differs")
    return {"files": len(actual["files"]), "directories": len(actual["directories"]),
            "census_sha256": canonical_digest(actual), "all_paths_sizes_sha256_and_modes": "passed"}


def read_snapshot_metadata(manifest_raw, read_direct, baseline=BASELINE):
    manifest = json.loads(manifest_raw)
    rows = validate_manifest(manifest, baseline)
    prior_raw = read_direct(HISTORY_PATH)
    require(hashlib.sha256(prior_raw).hexdigest() == baseline["manifest_sha256"],
            "Retained exact CP25 canonical bytes differ")
    prior = json.loads(prior_raw)
    validate_prior(prior, manifest, rows)
    immediate_prior = validate_immediate_prior(
        read_direct(IMMEDIATE_PRIOR_HISTORY_PATH), manifest, rows)
    index24_raw = read_direct(REUSED_TEXT_INDEX_PATH)
    index25_raw = read_direct(REUSED_CP25_TEXT_INDEX_PATH)
    cp24, old24, active24, old25, active25 = validate_reused_text_indexes(
        read_direct(LEGACY_CP24_HISTORY_PATH), index24_raw,
        index25_raw, prior, manifest, rows)
    validate_compact_cp24(manifest, rows, index24_raw)
    direct_bases = validate_direct_base_descriptor(manifest, rows, prior)
    virtual = validate_virtual_reconstruction(manifest, rows, prior, cp24, index25_raw)
    fresh_raw = read_direct(TEXT_INDEX_PATH)
    fresh = validate_text_index(fresh_raw, manifest, rows, prior, cp24, virtual)
    external = validate_freeze(read_direct(manifest["snapshot"]["freeze_receipt"]), manifest, fresh_raw)
    aliases = {n: r for n, r in rows.items() if r["storage"] == "retained_member_alias"}
    historical = {n: r for n, r in rows.items() if r["storage"] == "historical_asset_bundle"}
    active_direct = {n: r for n, r in rows.items() if r["storage"] == DIRECT_BASE_ROLE}
    direct = {n: r for n, r in rows.items() if r["storage"] == "zip_member"}
    require(len(rows) == len(direct) + len(historical) + len(active24) + len(active25)
            + len(active_direct) + len(aliases) + len(fresh["patches"]) + len(fresh["logical_members"]) + len(VIRTUAL_LOGICAL_PATHS),
            "Complete current logical provider partition differs")
    return {"manifest": manifest, "rows": rows, "prior": prior, "cp24": cp24,
            "immediate_prior": immediate_prior,
            "old24": old24, "old24_order": json.loads(index24_raw)["files"], "active24": active24, "old25": old25, "active25": active25,
            "direct_bases": direct_bases, "active_direct": active_direct,
            "virtual": virtual, "fresh": fresh, "external_paths": external,
            "aliases": aliases, "historical": historical, "direct": direct,
            "virtual_logical": {REUSED_TEXT_BUNDLE_PATH: rows[REUSED_TEXT_BUNDLE_PATH]}}


def current_patch_routes(patches):
    routes = {role: {} for role in ("historical_asset_bundle", "reused_text_asset_bundle",
                                    "reused_cp25_text_asset_bundle", DIRECT_BASE_ROLE)}
    for name in sorted(patches):
        patch = patches[name]
        routes[patch["provider_bundle"]].setdefault(patch["provider_member"], []).append(patch)
    return routes


def verify_archive(archive, expected_sha=None, frozen_root=None, baseline=BASELINE,
                   source_roots=None):
    require(frozen_root is not None and frozen_root.is_dir() and source_roots is not None,
            "Actual frozen input and all three supplied-source trees are mandatory")
    archive, frozen_root = archive.resolve(), frozen_root.resolve()
    require(not archive.is_relative_to(frozen_root),
            "Private verification spools and archive must remain outside the frozen tree")
    before = archive.stat()
    outer_size, outer_sha = file_digest(archive)
    require(outer_size <= MAX_ARCHIVE_BYTES and expected_sha is not None and outer_sha == expected_sha,
            "Outer size/headroom or required archive SHA differs")
    with zipfile.ZipFile(archive) as package:
        infos = package.infolist()
        names = [entry.filename for entry in infos]
        require(len(names) == len(set(names)), "Duplicate ZIP members")
        for info in infos:
            require(info.filename.startswith(PREFIX), "Unexpected ZIP root")
            safe_name(info.filename[len(PREFIX):])
            mode = (info.external_attr >> 16) & 0xFFFF
            require(not info.is_dir() and not stat.S_ISLNK(mode)
                    and stat.S_IFMT(mode) in (0, stat.S_IFREG)
                    and not info.flag_bits & 1
                    and info.compress_type in (zipfile.ZIP_STORED, zipfile.ZIP_LZMA)
                    and not info.filename.lower().endswith(".zip"),
                    "Unsafe ZIP member")
        require(package.getinfo(PREFIX + "PACKAGE_MANIFEST.json").file_size <= 32 * BLOCK,
                "Unexpected authoritative manifest size")
        manifest_raw = package.read(PREFIX + "PACKAGE_MANIFEST.json")
        ctx = read_snapshot_metadata(manifest_raw, lambda n: package.read(PREFIX + n), baseline)
        manifest, rows = ctx["manifest"], ctx["rows"]
        expected_names = ({PREFIX + n for n in ctx["direct"]}
                          | {PREFIX + "PACKAGE_MANIFEST.json"}
                          | {PREFIX + n for n in TRANSPORT_ONLY_PATHS})
        require(set(names) == expected_names
                and all(PREFIX + n not in names for n in VIRTUAL_TRANSPORT_PATHS + VIRTUAL_LOGICAL_PATHS),
                "Exact physical ZIP set or virtual absence differs")
        physical_roles = ("historical_asset_bundle", COMPACT_CP24_ROLE,
                          DIRECT_BASE_ROLE, "text_asset_bundle")
        physical_paths = {manifest[role]["path"] for role in physical_roles}
        require(len(physical_paths) == 4, "Exactly four physical streams are required")
        for role in physical_roles:
            bundle = manifest[role]
            info = package.getinfo(PREFIX + bundle["path"])
            expected_mode = bundle.get("mode", rows[bundle["path"]]["mode"]
                                       if bundle["path"] in rows else None)
            require(info.file_size == bundle["bytes"]
                    and stat.S_IMODE(info.external_attr >> 16) == expected_mode
                    and info.compress_type == zipfile.ZIP_STORED,
                    "Physical transport header, mode or unchanged storage differs")
        for name, row in ctx["direct"].items():
            info = package.getinfo(PREFIX + name)
            require(info.file_size == row["bytes"]
                    and stat.S_IMODE(info.external_attr >> 16) == row["mode"],
                    "Direct ZIP member size or mode differs: " + name)
            if name in physical_paths:
                continue
            with package.open(info) as raw:
                require(digest(raw) == (row["bytes"], row["sha256"]),
                        "Direct ZIP member payload differs: " + name)
        require(all(not path.resolve().is_relative_to(frozen_root)
                    for path in ctx["external_paths"].values())
                and all(not (frozen_root / n).exists() and not (frozen_root / n).is_symlink()
                        for n in ALL_ENCODING_PATHS),
                "A physical or virtual encoding collides with the frozen logical tree")
        bound = replay_disk_bound(rows, ctx["aliases"], ctx["fresh"]["patches"], ctx["virtual"],
                                  len(manifest_raw))
        space = os.statvfs(archive.parent)
        require(space.f_bavail * space.f_frsize >= bound["required_available_bytes"],
                "Insufficient external disk for the exact bounded reconstruction preflight")
        with tempfile.TemporaryDirectory(prefix="tome_cp27_verify_v32_", dir=archive.parent) as temp_name:
            temporary_directory = Path(temp_name)
            def physical_open(role):
                return package.open(PREFIX + manifest[role]["path"])
            with regenerated_original_bundles(physical_open, manifest, ctx, temporary_directory) as (
                    open_bundle, cp24_regeneration, regeneration):
                routes = current_patch_routes(ctx["fresh"]["patches"])
                reconstructed = {}
                stream_results = {}
                specs = (
                    ("historical_asset_bundle", ctx["historical"], False),
                    ("reused_text_asset_bundle", ctx["old24"], True),
                    ("reused_cp25_text_asset_bundle", ctx["old25"], True),
                    (DIRECT_BASE_ROLE, ctx["direct_bases"], True),
                )
                for role, members, tar_modes in specs:
                    def checked(name, row, spool, role=role):
                        for patch in routes[role].get(name, []):
                            require(patch["path"] not in reconstructed, "Duplicate current recipe replay")
                            reconstructed[patch["path"]] = reconstruct_current_patch(
                                patch, spool, open_bundle, manifest, ctx["fresh"], temporary_directory)
                    with open_bundle(role) as raw:
                        stream_results[role] = verify_bundle(
                            raw, manifest[role], members, require_tar_modes=tar_modes,
                            callback_members=set(routes[role]), checked_member_callback=checked,
                            temporary_directory=temporary_directory)
                with open_bundle("text_asset_bundle") as raw:
                    stream_results["text_asset_bundle"] = verify_bundle(
                        raw, manifest["text_asset_bundle"], ctx["fresh"]["encoded_members"],
                        require_tar_modes=True,
                        added_text_members={name for name in ctx["fresh"]["logical_members"]
                                            if added_text_class(name) is not None})
                require(set(reconstructed) == set(ctx["fresh"]["patches"]),
                        "A current logical recipe target was not reconstructed")
    frozen = compare_frozen_root(frozen_root, manifest)
    sources = verify_source_exclusion(manifest, rows, source_roots, ctx["old24"], ctx["old25"],
                                      ctx["direct_bases"], ctx["fresh"])
    after = archive.stat()
    require((before.st_size, before.st_mtime_ns, before.st_ino)
            == (after.st_size, after.st_mtime_ns, after.st_ino),
            "Archive changed during independent verification")
    return {"verified_at_utc": utc(), "archive": str(archive), "bytes": outer_size,
            "sha256": outer_sha, "manifest_sha256": hashlib.sha256(manifest_raw).hexdigest(),
            "checkpoint": 27, "completion_status": manifest["completion_status"],
            "immediate_prior_checkpoint": IMMEDIATE_PRIOR,
            "immediate_prior_path_retention": manifest["immediate_prior_path_retention"],
            "verification_scope": "Full archive, frozen input tree, and all three supplied-source trees.",
            "nonempty_logical_files": len(manifest["files"]),
            "exact_empty_files": len(manifest["empty_generated_auxiliaries_represented_by_metadata"]),
            "direct_zip_files": len(ctx["direct"]), "historical_files": len(ctx["historical"]),
            "historical_transport": stream_results["historical_asset_bundle"],
            "reused_text_active_files": len(ctx["active24"]),
            "reused_text_superseded_files": len(ctx["old24"]) - len(ctx["active24"]),
            "reused_text_complete_transport": stream_results["reused_text_asset_bundle"],
            "reused_cp25_text_active_files": len(ctx["active25"]),
            "reused_cp25_text_superseded_files": len(ctx["old25"]) - len(ctx["active25"]),
            "reused_cp25_text_complete_transport": stream_results["reused_cp25_text_asset_bundle"],
            "virtual_cp25_reconstruction": regeneration,
            "virtual_cp24_reconstruction": cp24_regeneration,
            "compact_cp24_complete_transport": cp24_regeneration["physical_compact_stream"],
            "retained_direct_base_complete_transport": stream_results[DIRECT_BASE_ROLE],
            "retained_direct_base_files": len(ctx["direct_bases"]),
            "retained_direct_active_files": len(ctx["active_direct"]),
            "retained_member_alias_files": len(ctx["aliases"]),
            "retained_member_patch_files": len(reconstructed),
            "current_patch_reconstructions": [reconstructed[n] for n in sorted(reconstructed)],
            "transport_only_members": list(TRANSPORT_ONLY_PATHS),
            "virtual_transport_members": list(VIRTUAL_TRANSPORT_PATHS),
            "physical_transport_containers": 4, "virtual_transport_containers": 1,
            "virtual_logical_containers": 1, "complete_physical_plus_regenerated_streams": 6,
            "virtual_logical_members": list(VIRTUAL_LOGICAL_PATHS),
            "text_bundle_files": len(ctx["fresh"]["encoded_members"]),
            "ordinary_text_logical_files": len(ctx["fresh"]["logical_members"]),
            "literal_members": len(ctx["fresh"]["literal_members"]),
            "virtual_raw_members": len(ctx["fresh"]["virtual_raw_members"]),
            "text_transport": stream_results["text_asset_bundle"],
            "bounded_reconstruction_disk_preflight": bound,
            "outer_zip_crc_and_exact_member_set": "passed by complete reads",
            "nested_zip_members": 0, "unlisted_or_missing_members": 0,
            "headroom_bytes": 536870912 - outer_size,
            "independent_frozen_tree_comparison": frozen,
            "independent_supplied_source_exclusion": sources,
            "method": "Independent ZIP reader, four physical and two typed exact regenerated complete tar/XZ streams, immutable COPY/LITERAL target hashes, complete frozen/source reads; no producer imports."}


def restore_extracted(root, baseline=BASELINE):
    root = root.resolve()
    require(root.is_dir(), "Extracted root does not exist")
    def read_direct(name):
        target = ensure_destination(root, name)
        require(target.is_file(), "Missing required extracted metadata: " + name)
        return target.read_bytes()
    manifest_raw = read_direct("PACKAGE_MANIFEST.json")
    manifest_sha = hashlib.sha256(manifest_raw).hexdigest()
    ctx = read_snapshot_metadata(manifest_raw, read_direct, baseline)
    manifest, rows = ctx["manifest"], ctx["rows"]
    require(all(not (root / n).exists() and not (root / n).is_symlink()
                for n in VIRTUAL_TRANSPORT_PATHS),
            "A virtual encoding must not be a published extracted file")
    encoding_rows = {manifest[r]["path"]: manifest[r] for r in (COMPACT_CP24_ROLE, DIRECT_BASE_ROLE, "text_asset_bundle")}
    for name, expected in encoding_rows.items():
        target = ensure_destination(root, name)
        require(target.is_file() and file_digest(target) == (expected["bytes"], expected["sha256"])
                and stat.S_IMODE(target.stat().st_mode) == expected["mode"],
                "Extracted nonlogical encoding differs")
    for name, row in ctx["direct"].items():
        target = ensure_destination(root, name)
        if row["bytes"] == 0 and not target.exists():
            target.touch(exist_ok=False)
        require(target.is_file() and file_digest(target) == (row["bytes"], row["sha256"]),
                "Extracted direct logical member differs: " + name)
        target.chmod(row["mode"])
    bound = replay_disk_bound(rows, ctx["aliases"], ctx["fresh"]["patches"], ctx["virtual"], len(manifest_raw))
    space = os.statvfs(root)
    require(space.f_bavail * space.f_frsize >= bound["required_available_bytes"],
            "Insufficient reconstruction scratch before ordinary full-tree restoration")
    alias_routes = {r: {} for r in ("historical_asset_bundle", "reused_text_asset_bundle",
                                    "reused_cp25_text_asset_bundle", DIRECT_BASE_ROLE)}
    for name in sorted(ctx["aliases"]):
        row = ctx["aliases"][name]
        alias_routes[row["provider_bundle"]].setdefault(row["provider_member"], []).append(row)
    routes = current_patch_routes(ctx["fresh"]["patches"])
    reconstructed, stream_results = {}, {}
    with tempfile.TemporaryDirectory(prefix=".checkpoint27-private-v32-", dir=root) as temp_name:
        temporary_directory = Path(temp_name)
        def physical_open(role):
            return ensure_destination(root, manifest[role]["path"]).open("rb")
        def publish_cp24(spool, receipt):
            publish_verified_spool(root, rows[REUSED_TEXT_BUNDLE_PATH], spool)
        with regenerated_original_bundles(physical_open, manifest, ctx, temporary_directory,
                                          cp24_ready=publish_cp24) as (
                open_bundle, cp24_regeneration, regeneration):
            specs = (
                ("historical_asset_bundle", ctx["historical"], set(ctx["historical"]), False),
                ("reused_text_asset_bundle", ctx["old24"], set(ctx["active24"]), True),
                ("reused_cp25_text_asset_bundle", ctx["old25"], set(ctx["active25"]), True),
                (DIRECT_BASE_ROLE, ctx["direct_bases"], set(ctx["active_direct"]), True),
            )
            for role, all_members, current_members, tar_modes in specs:
                def checked(name, row, spool, role=role):
                    for patch in routes[role].get(name, []):
                        require(patch["path"] not in reconstructed, "Duplicate current recipe publication")
                        reconstructed[patch["path"]] = reconstruct_current_patch(
                            patch, spool, open_bundle, manifest, ctx["fresh"],
                            temporary_directory, restore_root=root)
                with open_bundle(role) as raw:
                    stream_results[role] = verify_bundle(
                        raw, manifest[role], all_members, restore_root=root,
                        require_tar_modes=tar_modes, restore_members=current_members,
                        restore_aliases=alias_routes[role], callback_members=set(routes[role]),
                        checked_member_callback=checked, temporary_directory=temporary_directory)
            with open_bundle("text_asset_bundle") as raw:
                stream_results["text_asset_bundle"] = verify_bundle(
                    raw, manifest["text_asset_bundle"], ctx["fresh"]["encoded_members"],
                    restore_root=root, require_tar_modes=True,
                    restore_members=set(ctx["fresh"]["logical_members"]),
                    temporary_directory=temporary_directory,
                    added_text_members={name for name in ctx["fresh"]["logical_members"]
                                        if added_text_class(name) is not None})
            require(set(reconstructed) == set(ctx["fresh"]["patches"]),
                    "A current recipe target was not published")
    for row in manifest["directories"]:
        target = ensure_destination(root, row["path"] + "/.directory_check")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.parent.chmod(row["mode"])
    expected_paths = set(rows) | {"PACKAGE_MANIFEST.json"}
    def check_current(allow_encodings):
        actual = census(root)
        expected = expected_paths | (set(TRANSPORT_ONLY_PATHS) if allow_encodings else set())
        require({r["path"] for r in actual["files"]} == expected
                and actual["directories"] == manifest["directories"],
                "Exact restored file/directory census differs")
        for row in actual["files"]:
            if row["path"] == "PACKAGE_MANIFEST.json":
                require((row["bytes"], row["sha256"]) == (len(manifest_raw), manifest_sha),
                        "Canonical checkpoint manifest changed during restoration")
            else:
                expected_row = encoding_rows[row["path"]] if row["path"] in encoding_rows else rows[row["path"]]
                require(all(row[k] == expected_row[k] for k in ("bytes", "sha256", "mode")),
                        "Restored payload/mode readback differs: " + row["path"])
    check_current(True)
    require(not (set(ALL_ENCODING_PATHS) & set(rows))
            and manifest["transport_only_members"] == TRANSPORT_ONLY_PATHS,
            "Refuse to remove any logical work file")
    for name in TRANSPORT_ONLY_PATHS:
        ensure_destination(root, name).unlink()
    check_current(False)
    return {"completed_utc": utc(), "root": str(root),
            "all_original_paths_and_bytes_restored": True,
            "scope": "Restoration only; no current frozen-tree or supplied-source comparison is claimed. Full-tree output requires ordinary payload capacity in addition to the stated temporary reconstruction bound.",
            "full_frozen_and_source_verification_performed": False,
            "logical_files": len(rows), "empty_files": sum(r["bytes"] == 0 for r in rows.values()),
            "historical_transport_retained_exactly": True,
            "reused_text_transport_retained_exactly": True,
            "complete_stream_results": stream_results,
            "virtual_cp25_reconstruction": regeneration,
            "virtual_cp24_reconstruction": cp24_regeneration,
            "virtual_logical_members_restored": list(VIRTUAL_LOGICAL_PATHS),
            "physical_streams": 4, "regenerated_logical_streams": 1,
            "regenerated_nonlogical_streams": 1, "complete_stream_count": 6,
            "virtual_encoding_was_private_and_closed": True,
            "retained_member_alias_files": len(ctx["aliases"]),
            "retained_member_patch_files": len(reconstructed),
            "current_patch_reconstructions": [reconstructed[n] for n in sorted(reconstructed)],
            "bounded_temporary_reconstruction_disk_preflight": bound,
            "transport_only_encodings_removed_after_complete_readback": list(TRANSPORT_ONLY_PATHS),
            "logical_files_removed": 0, "archive_encoding_bytes_unmodified_by_restore": True}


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

