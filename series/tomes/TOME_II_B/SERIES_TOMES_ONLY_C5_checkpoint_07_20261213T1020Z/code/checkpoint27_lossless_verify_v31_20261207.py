"""CP27 v31 independent lossless verification and restoration.

Four physical streams, one exact logical CP24 reconstruction and one exact nonlogical CP25 stream preserve every
logical file. Original CP25 nonmaster snapshots and CP24-based master recipes
form a bounded acyclic graph below the virtual CP25 stream. Current recipes
use only checked immutable original members. Every compressed byte identity,
tar/XZ EOF, logical target hash/mode and frozen/source census remains required.
Exact CP24 and CP25 recompression are hard current-environment compatibility gates;
compatibility with arbitrary future encoder versions is not assumed.
Root owns all archive, verification, restoration and cold-replay execution.

CP26 is the exact immediate prior logical-path guard; CP25 remains the
immutable encoding baseline. All three physical supplied-source trees are
independently read. No older logical file or directory may be omitted.
"""

from __future__ import annotations

import argparse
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


FORMAT = "tome-full-lossless-checkpoint-v31"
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
TEXT_BUNDLE_PATH = "records/TEXT_ASSETS_CP27_V31.tar.xz"
TEXT_INDEX_PATH = "records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V31_20261207.json"
TEXT_INDEX_FORMAT = "tome-checkpoint27-text-assets-v31"
TEXT_PREPARER_PATH = "code/checkpoint27_text_bundle_prepare_v31_20261207.py"
DIRECT_BASE_BUNDLE_PATH = "records/DIRECT_BASE_ASSETS_CP27_V31.tar.xz"
DIRECT_BASE_ROLE = "retained_direct_asset_bundle"
DIRECT_BASE_MEMBERS = ("TOME.pdf", "TOME_WITH_HIS_TEXT.pdf")
LITERAL_NAMESPACE = "__CP27_V31_LITERAL__/"
MASTER_PATHS = ("CHECK_EVENTS.tsv", "INVENTORY.tsv", "LIBRARY_LINKS.tsv", "records/INVENTORY_AMENDMENTS.jsonl")
MASTER_BLOCK_BYTES = 16384
PDF_BLOCK_BYTES = 128
RAW_NAMESPACE = "__CP27_V31_MEMBER__/"

REENCODED_CP24_ROLE = "reencoded_cp24_asset_bundle"
REENCODED_CP24_PATH = "records/REENCODED_CP24_ASSETS_CP27_V31.tar.xz"
REENCODED_CP24_BYTES = 31430420
REENCODED_CP24_SHA256 = "01b083e33d1447439904b8e555fd79b1963188a9d52ad987f930ece2a3359ec7"
CP24_RAW_TAR_BYTES = 564766720
CP24_RAW_TAR_SHA256 = "d1808e3fdd545913b78c4fe00da5ed469916a5f03a74f1ab4a08f6a1c8afe495"
VIRTUAL_CP24_STORAGE = "virtual_cp24_container"
VIRTUAL_LOGICAL_PATHS = [REUSED_TEXT_BUNDLE_PATH]
CP24_MEASUREMENT_RECEIPTS = [
    {"role": "both_exact_original_reproductions", "bytes": 3157, "sha256": "48516699de95a9fe7b48d1b1dc8814aac04780921aa4c794f8f25ff5b56a3c0b"},
    {"role": "complete_original_cp24_decode", "bytes": 1238, "sha256": "de7d1e92e056a0bed673203de3723de628b272e1f094616023a7e68eb2f38b8c"},
    {"role": "cp24_16_encode", "bytes": 1285, "sha256": "9d5101e97d015e40b5d4ce6843cb8b80a03740b1c4b05c40614222213d23d813"},
    {"role": "cp24_16_independent_decode", "bytes": 1102, "sha256": "98696e093673a34b9a3bb90cad1ab4ade9c16019e9d9059b849a15db4520a317"},
]

TRANSPORT_ONLY_PATHS = [REENCODED_CP24_PATH, DIRECT_BASE_BUNDLE_PATH, TEXT_BUNDLE_PATH]
VIRTUAL_TRANSPORT_PATHS = [REUSED_CP25_TEXT_BUNDLE_PATH]
ALL_ENCODING_PATHS = VIRTUAL_TRANSPORT_PATHS + TRANSPORT_ONLY_PATHS
VIRTUAL_FORMAT = "tome-virtual-cp25-text-v31"
REPLAY_RESERVE = 32 * BLOCK
TEXT_SUFFIXES = frozenset({".tsv", ".json", ".jsonl", ".md", ".tex", ".bib", ".txt", ".log", ".csv", ".patch", ".py", ".sh", ".sty", ".cls", ".aux", ".toc", ".out", ".bbl", ".blg", ".fls", ".fdb_latexmk", ".yaml", ".yml", ".part", ".js", ".diff", ".bst", ".sha256", ".list", ".stderr"})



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


def expected_cp24_reencoding():
    original = cp24_original_profile()
    recoded = dict(original, dictionary_bytes=16 * BLOCK)
    return {"format": "tome-original-cp24-reencoding-v31",
            "path": REENCODED_CP24_PATH, "bytes": REENCODED_CP24_BYTES,
            "sha256": REENCODED_CP24_SHA256, "mode": 0o644, "transport_only": True,
            "files": REUSED_TEXT_BUNDLE_FILES, "original_bytes": REUSED_TEXT_ORIGINAL_BYTES,
            "original_logical_path": REUSED_TEXT_BUNDLE_PATH,
            "original_compressed_bytes": REUSED_TEXT_BUNDLE_BYTES,
            "original_compressed_sha256": BASELINE["reused_text_bundle_sha256"],
            "original_index_path": REUSED_TEXT_INDEX_PATH,
            "original_index_sha256": BASELINE["reused_text_index_sha256"],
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


def regenerate_virtual_cp24(open_physical, manifest, original_members, temporary_directory):
    """Recover one existing logical compressed file, with six-stream obligations intact."""
    descriptor = manifest[REENCODED_CP24_ROLE]
    require(descriptor == expected_cp24_reencoding(), "Unreviewed CP24 reencoding")
    environment = native_encoder_record()
    output = tempfile.TemporaryFile(mode="w+b", dir=temporary_directory)
    try:
        raw_count = 0
        raw_hash = hashlib.sha256()
        filters = [{"id": lzma.FILTER_LZMA2, "dict_size": 4 * BLOCK,
                    "mode": lzma.MODE_NORMAL, "mf": lzma.MF_BT4,
                    "nice_len": 128, "depth": 0, "lc": 3, "lp": 0, "pb": 2}]
        with open_physical(REENCODED_CP24_ROLE) as compressed:
            decoded = StrictXZ(compressed)
            with lzma.LZMAFile(output, "w", format=lzma.FORMAT_XZ,
                               check=lzma.CHECK_CRC64, filters=filters) as encoder:
                while True:
                    block = decoded.read(BLOCK)
                    if not block:
                        break
                    raw_count += len(block)
                    require(raw_count <= CP24_RAW_TAR_BYTES, "Reencoded CP24 raw size exceeded")
                    raw_hash.update(block)
                    encoder.write(block)
            require(decoded.finished and decoded.decoder.eof
                    and (decoded.raw_bytes, decoded.raw_digest.hexdigest())
                        == (REENCODED_CP24_BYTES, REENCODED_CP24_SHA256),
                    "Reencoded CP24 compressed identity or complete strict EOF differs")
        require((raw_count, raw_hash.hexdigest()) == (CP24_RAW_TAR_BYTES, CP24_RAW_TAR_SHA256),
                "Exact original CP24 raw TAR identity differs")
        output.flush()
        os.fsync(output.fileno())
        os.fchmod(output.fileno(), 0o644)
        output.seek(0)
        require(digest(output) == (REUSED_TEXT_BUNDLE_BYTES, BASELINE["reused_text_bundle_sha256"]),
                "Original logical CP24 compressed bytes were not exactly regenerated")
        output.seek(0)
        checked = verify_bundle(output, manifest["reused_text_asset_bundle"], original_members,
                                require_tar_modes=True)
        output.seek(0)
        return output, {
            "format": "tome-original-cp24-reconstruction-v31",
            "logical_path": REUSED_TEXT_BUNDLE_PATH, "logical_mode": 0o644,
            "bytes": REUSED_TEXT_BUNDLE_BYTES, "sha256": BASELINE["reused_text_bundle_sha256"],
            "raw_tar_bytes": raw_count, "raw_tar_sha256": raw_hash.hexdigest(),
            "original_members": len(original_members), "encoding_environment": environment,
            "exact_original_compressed_bytes_reproduced": True,
            "future_encoder_compatibility_assumed": False,
            "physical_reencoded_stream": {
                "bytes": decoded.raw_bytes, "sha256": decoded.raw_digest.hexdigest(),
                "decoded_tar_bytes": decoded.decoded_bytes,
                "complete_xz_footer_and_eof": True, "raw_tar_identity_checked": True,
                "all_tar_bytes_accounted_for": checked["all_tar_bytes_accounted_for"]},
            "independent_complete_regenerated_stream": checked,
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
            physical_open, manifest, context["old24"], temporary_directory)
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
            and not name.startswith("code/checkpoint27_")
            and not name.startswith("records/CHECKPOINT27_")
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
                  callback_members=None, checked_member_callback=None, temporary_directory=None):
    """Validate all tar/XZ bytes; current and alias publication uses one checked spool."""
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
        try:
            while left:
                block = decoded.read(min(left, BLOCK))
                require(block, "Truncated tar payload: " + name)
                left -= len(block)
                value.update(block)
                if spool is not None:
                    spool.write(block)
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
    return {"PACKAGE_MANIFEST.json", HISTORY_PATH, IMMEDIATE_PRIOR_HISTORY_PATH, LEGACY_CP24_HISTORY_PATH,
            HISTORICAL_BUNDLE_PATH, REUSED_TEXT_BUNDLE_PATH, REUSED_TEXT_INDEX_PATH,
            REUSED_CP25_TEXT_BUNDLE_PATH, REUSED_CP25_TEXT_INDEX_PATH,
            DIRECT_BASE_BUNDLE_PATH, TEXT_BUNDLE_PATH, TEXT_INDEX_PATH, freeze_name}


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
    virtual_literal_sum = sum(r["bytes"] for r in virtual_context["literal_members"].values())
    virtual_base_target = max([0] + [r["base_bytes"] + r["bytes"]
                                    for r in virtual_context["patches"].values()])
    current_recipe = max([0] + [r["base_bytes"] + r["literal_bytes"] + r["bytes"]
                               for r in patches.values()])
    virtual_phase = raw_sum + virtual_literal_sum + virtual_base_target
    payload = REUSED_TEXT_BUNDLE_BYTES + max(REUSED_TEXT_BUNDLE_BYTES,
        REUSED_CP25_TEXT_BUNDLE_BYTES + max(virtual_phase, ordinary, alias_bound, current_recipe, BLOCK))
    return {"virtual_logical_cp24_compressed_bytes": REUSED_TEXT_BUNDLE_BYTES,
            "virtual_logical_cp24_disk_target_bytes": REUSED_TEXT_BUNDLE_BYTES,
            "virtual_compressed_bytes": REUSED_CP25_TEXT_BUNDLE_BYTES,
            "unique_virtual_raw_bytes": raw_sum, "unique_virtual_literal_bytes": virtual_literal_sum,
            "virtual_master_base_plus_target_maximum_bytes": virtual_base_target,
            "virtual_regeneration_payload_bytes": virtual_phase,
            "ordinary_file_maximum_bytes": ordinary, "alias_base_plus_target_maximum_bytes": alias_bound,
            "current_recipe_base_literal_target_maximum_bytes": current_recipe,
            "payload_disk_bound_bytes": payload, "reserve_bytes": REPLAY_RESERVE,
            "required_available_bytes": payload + REPLAY_RESERVE}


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
    recoded_path = freeze.get("external_reencoded_cp24_bundle_path")
    values = (text_path, base_path, recoded_path, archive)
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
    require(freeze.get("reencoded_cp24_transport_only_archive_path") == REENCODED_CP24_PATH
            and freeze.get("immutable_reencoded_cp24_input") == {
                "bytes": REENCODED_CP24_BYTES, "sha256": REENCODED_CP24_SHA256, "mode": 0o644}
            and index.get("external_reencoded_cp24_input_path") == recoded_path
            and index.get(REENCODED_CP24_ROLE) == manifest[REENCODED_CP24_ROLE]
            and freeze.get("external_child_address_space_caps_mib", {}).get("prepare") == 192,
            "Immutable external CP24 input or explicit new preparer cap differs")
    return {"text": Path(text_path), "direct_base": Path(base_path), "reencoded_cp24": Path(recoded_path)}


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
    for role in ("reused_cp25_text_asset_bundle", REENCODED_CP24_ROLE, DIRECT_BASE_ROLE, "text_asset_bundle"):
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
    validate_cp24_reencoding(manifest, by_path)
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
    for bundle, path in ((manifest[REENCODED_CP24_ROLE], REENCODED_CP24_PATH),
                         (direct, DIRECT_BASE_BUNDLE_PATH), (fresh, TEXT_BUNDLE_PATH)):
        require(bundle["path"] == path and bundle["mode"] == 0o644
                and bundle.get("transport_only") is True
                and type(bundle["bytes"]) is int and bundle["bytes"] > 0
                and type(bundle["files"]) is int and bundle["files"] > 0
                and type(bundle["original_bytes"]) is int and bundle["original_bytes"] > 0
                and isinstance(bundle["sha256"], str) and len(bundle["sha256"]) == 64
                and all(c in "0123456789abcdef" for c in bundle["sha256"]),
                "Invalid physical nonlogical transport identity")
    require(len({historical["path"], old24["path"], old25["path"], direct["path"], fresh["path"], REENCODED_CP24_PATH}) == 6,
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
    require(index.get(REENCODED_CP24_ROLE) == manifest[REENCODED_CP24_ROLE],
            "Prepared reencoded CP24 descriptor differs")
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
    sort_key = lambda row: (PurePosixPath(row["path"]).suffix.lower(), -row["bytes"], row["path"])
    logical_rows = sorted([{k: row[k] for k in ("path", "bytes", "sha256", "mode")}
                           for row in logical.values()], key=sort_key)
    literal_rows = [literals[n] for n in sorted(literals)]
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
                "excluded_prefixes": ["code/checkpoint27_", "records/CHECKPOINT27_"],
                "prior_covered_members_excluded": len(covered), "nonempty_only": True,
                "ordering": "virtual raw leaves in original CP25 order; logical suffix, descending byte count, path; literals by path",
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
    index25_raw = read_direct(REUSED_CP25_TEXT_INDEX_PATH)
    cp24, old24, active24, old25, active25 = validate_reused_text_indexes(
        read_direct(LEGACY_CP24_HISTORY_PATH), read_direct(REUSED_TEXT_INDEX_PATH),
        index25_raw, prior, manifest, rows)
    validate_cp24_reencoding(manifest, rows, read_direct(REUSED_TEXT_INDEX_PATH))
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
            "old24": old24, "active24": active24, "old25": old25, "active25": active25,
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
        physical_roles = ("historical_asset_bundle", REENCODED_CP24_ROLE,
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
        with tempfile.TemporaryDirectory(prefix="tome_cp27_verify_v31_", dir=archive.parent) as temp_name:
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
                        require_tar_modes=True)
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
            "reencoded_cp24_complete_transport": cp24_regeneration["physical_reencoded_stream"],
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
    encoding_rows = {manifest[r]["path"]: manifest[r] for r in (REENCODED_CP24_ROLE, DIRECT_BASE_ROLE, "text_asset_bundle")}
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
    with tempfile.TemporaryDirectory(prefix=".checkpoint27-private-v31-", dir=root) as temp_name:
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
                    temporary_directory=temporary_directory)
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

