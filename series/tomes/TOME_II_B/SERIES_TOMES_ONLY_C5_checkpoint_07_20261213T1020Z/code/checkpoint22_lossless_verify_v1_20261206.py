"""Independent, bounded-memory checkpoint22 verification and exact restoration.

This is newly authored after the second outage. It does not claim to recover the
lost checkpoint22 writer. It imports no checkpoint writer implementation.

Verify an archive while the tree remains frozen::

  python code/checkpoint22_lossless_verify_v1_20261206.py verify ARCHIVE \
      --frozen-root ROOT --expected-sha256 SHA --output RECORD

Restore after ordinary ZIP extraction::

  python TOME_II_B/code/checkpoint22_lossless_verify_v1_20261206.py \
      restore-extracted TOME_II_B

The verifier checks every logical file, the entire compressed historical
transport, all tar headers/payloads/padding, the XZ footer and actual EOF, the
outer ZIP member set/CRCs, the authoritative manifest and the outer SHA256.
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


FORMAT = "tome-full-lossless-checkpoint-v2"
PREFIX = "TOME_II_B/"
MAX_ARCHIVE_BYTES = 536870912 - 1048576
BLOCK = 1024 * 1024
BASELINE = {
    "checkpoint": 21,
    "archive_bytes": 530615752,
    "archive_sha256": "d033927951f730c5f59eb74025b28303035a9b1e2cad6d8f19baf63dcf5af794",
    "manifest_sha256": "2d41a18322dab3c1ef838c22853f6e56857cbdaf9b1b34fda9c60b8e322aa1b5",
    "manifest_history_path": "records/history/CHECKPOINT21_PACKAGE_MANIFEST_RETAINED_AFTER_SECOND_OUTAGE_20261206.json",
    "historical_bundle_sha256": "1bca1c223bc4cf0e6f221bf80c41a5a31ee478bdbacbe7635552ce520a405a54",
}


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


def verify_bundle(raw, bundle, expected, restore_root=None):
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
                descriptor, temporary_name = tempfile.mkstemp(prefix=".checkpoint22-restore-", dir=target.parent)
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


def validate_manifest(manifest, baseline=BASELINE):
    require(manifest.get("format") == FORMAT and manifest.get("checkpoint") == 22,
            "Unexpected checkpoint manifest format or identity")
    require(manifest.get("completion_status") == "INCOMPLETE", "Unexpected completion status")
    for key, value in baseline.items():
        require(manifest["preserved_baseline"].get(key) == value,
                "Baseline provenance differs: " + key)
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
        require(row["storage"] in ("zip_member", "historical_asset_bundle"),
                "Unsupported storage class")
        require(not name.lower().endswith(".zip"), "Nested ZIP manifest path")
        by_path[name] = row
    empties = manifest["empty_generated_auxiliaries_represented_by_metadata"]
    for row in empties:
        require(row["bytes"] == 0 and row["sha256"] == hashlib.sha256(b"").hexdigest()
                and row["storage"] == "zip_member", "Invalid exact empty-file representation")
    require(all(row["bytes"] > 0 for row in manifest["files"]),
            "Nonempty file census contains an empty file")
    bundle = manifest["historical_asset_bundle"]
    safe_name(bundle["path"])
    require(bundle["sha256"] == baseline["historical_bundle_sha256"],
            "Historical transport baseline differs")
    require(bundle["path"] in by_path and by_path[bundle["path"]]["storage"] == "zip_member"
            and all(by_path[bundle["path"]][key] == bundle[key] for key in ("bytes", "sha256")),
            "Retained transport is not exactly indexed once")
    history = baseline["manifest_history_path"]
    require(history in by_path and by_path[history]["sha256"] == baseline["manifest_sha256"]
            and by_path[history]["storage"] == "zip_member", "Original manifest history missing")
    exclusion = manifest["superseded_prior_transport_description"]
    require(exclusion == {"path": "PACKAGE_MANIFEST.json", "sha256": baseline["manifest_sha256"],
                          "retained_exactly_at": history,
                          "reason": "Canonical transport manifest superseded; exact prior bytes retained as history."},
            "Undeclared or broadened manifest exclusion")
    directories = manifest["directories"]
    names = [safe_name(row["path"]) for row in directories]
    require(len(names) == len(set(names)) and not (set(names) & set(by_path)),
            "Duplicate or conflicting directory identity")
    return by_path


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


def verify_archive(archive, expected_sha=None, frozen_root=None, baseline=BASELINE):
    before = archive.stat()
    outer_size, outer_sha = file_digest(archive)
    require(outer_size <= MAX_ARCHIVE_BYTES, "Archive lacks required 1 MiB headroom")
    if expected_sha is not None:
        require(outer_sha == expected_sha, "Outer SHA256 differs from writer result")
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
        for name, row in direct.items():
            info = package.getinfo(PREFIX + name)
            require(info.file_size == row["bytes"], "ZIP declared size differs: " + name)
            if name == bundle["path"]:
                require(info.compress_type == zipfile.ZIP_STORED,
                        "Reused historical transport was recompressed")
                continue
            with package.open(info) as stream:
                require(digest(stream) == (row["bytes"], row["sha256"]),
                        "ZIP payload identity differs: " + name)
        prior_raw = package.read(PREFIX + baseline["manifest_history_path"])
        require(hashlib.sha256(prior_raw).hexdigest() == baseline["manifest_sha256"],
                "Retained original manifest bytes differ")
        prior = json.loads(prior_raw)
        prior_historical = {row["path"]: (row["bytes"], row["sha256"])
                            for row in prior["files"] if row["storage"] == "historical_asset_bundle"}
        require({name: (row["bytes"], row["sha256"]) for name, row in historical.items()}
                == prior_historical, "Original historical manifest identities changed")
        with package.open(PREFIX + bundle["path"]) as raw:
            bundle_result = verify_bundle(raw, bundle, historical)
        require(len(rows) == len(direct) + len(historical), "Logical file census is incomplete")
    frozen = compare_frozen_root(frozen_root, manifest) if frozen_root is not None else None
    after = archive.stat()
    require((before.st_size, before.st_mtime_ns, before.st_ino)
            == (after.st_size, after.st_mtime_ns, after.st_ino),
            "Archive changed during independent verification")
    return {"verified_at_utc": utc(), "archive": str(archive.resolve()), "bytes": outer_size,
            "sha256": outer_sha, "manifest_sha256": hashlib.sha256(manifest_raw).hexdigest(),
            "checkpoint": 22, "completion_status": manifest["completion_status"],
            "nonempty_logical_files": len(manifest["files"]),
            "exact_empty_files": len(manifest["empty_generated_auxiliaries_represented_by_metadata"]),
            "direct_zip_files": len(direct), "historical_files": len(historical),
            "historical_transport": bundle_result,
            "outer_zip_crc_and_exact_member_set": "passed by complete reads",
            "nested_zip_members": 0, "unlisted_or_missing_members": 0,
            "headroom_bytes": 536870912 - outer_size,
            "independent_frozen_tree_comparison": frozen,
            "method": "Independent ZIP reader, strict complete tar/XZ reader, fresh SHA256 for every logical file and transport; no writer imports."}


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
    # Verify existing direct files before creating any historical original.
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
                    "Canonical checkpoint22 manifest changed during restoration")
            continue
        expected = rows[row["path"]]
        require(all(row[key] == expected[key] for key in ("bytes", "sha256", "mode")),
                "Restored-file readback differs: " + row["path"])
    return {"completed_utc": utc(), "root": str(root), "all_original_paths_and_bytes_restored": True,
            "logical_files": len(rows), "empty_files": sum(row["bytes"] == 0 for row in rows.values()),
            "historical_transport_retained_exactly": True, "historical_restore": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    verify = sub.add_parser("verify")
    verify.add_argument("archive", type=Path)
    verify.add_argument("--expected-sha256", required=True)
    verify.add_argument("--frozen-root", type=Path, required=True)
    verify.add_argument("--output", type=Path)
    restore = sub.add_parser("restore-extracted")
    restore.add_argument("root", type=Path)
    args = parser.parse_args()
    if args.command == "verify":
        if args.output is not None:
            require(not args.output.exists(), "Refuse to replace an existing verification record")
            require(args.output.resolve().is_relative_to(args.frozen_root.resolve()),
                    "Verification records must remain inside TOME_II_B")
        result = verify_archive(args.archive, args.expected_sha256, args.frozen_root)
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
