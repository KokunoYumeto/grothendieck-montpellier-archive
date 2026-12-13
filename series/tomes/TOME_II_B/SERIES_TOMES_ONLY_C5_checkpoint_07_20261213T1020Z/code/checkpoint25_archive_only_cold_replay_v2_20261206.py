"""CP25 v26 archive-only bounded disk replay after full mandatory verification.

This helper does not replace full archive/frozen-tree/source verification.
It requires that completed verification's exact receipt. Payload bytes are
read only from the archive. Every ordinary current logical file is written
in full, fsynced, independently reopened and hashed, chmod/stat checked, and
removed before the next file. Only the three transport containers use ordered
one-MiB disk-buffer replay instead of a simultaneously complete disk copy.
Immutable aliases replay from one checked private source-member spool, with one
target copy at a time. The sole external encoding is replayed separately from
the complete logical provider map. All three tar/XZ streams are independently
consumed through complete EOF.
No whole restored tree, hardware cache eviction, or fresh source audit is claimed.
Preparing this program does not execute its replay mode.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import tarfile
import tempfile
import zipfile

BLOCK = 1024 * 1024
RESERVE = 32 * BLOCK
PREFIX = "TOME_II_B/"
VERIFIER_PATH = "code/checkpoint25_lossless_verify_v26_20261206.py"
VERIFIER_BYTES = 59205
VERIFIER_SHA256 = "f7b046d43168cdb8911329dbba93e21cc8673fcf1394212b9a1c5bb65a3e8921"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def utc():
    return datetime.now(timezone.utc).isoformat()


def stream_digest(stream):
    size = 0
    value = hashlib.sha256()
    while True:
        block = stream.read(BLOCK)
        if not block:
            return size, value.hexdigest()
        size += len(block)
        value.update(block)


def file_digest(path):
    with path.open("rb") as stream:
        return stream_digest(stream)


def canonical_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    separators=(",", ":")).encode()).hexdigest()


def validate_full_receipt(raw, expected_sha, archive_size, archive_sha, manifest_sha):
    require(hashlib.sha256(raw).hexdigest() == expected_sha,
            "The exact mandatory full-verification receipt differs")
    receipt = json.loads(raw)
    require(receipt.get("checkpoint") == 25
            and receipt.get("bytes") == archive_size
            and receipt.get("sha256") == archive_sha
            and receipt.get("manifest_sha256") == manifest_sha,
            "The prior full verification does not bind this exact archive/manifest")
    require(receipt.get("verification_scope")
            == "Full archive, frozen input tree, and both supplied-source trees."
            and receipt.get("outer_zip_crc_and_exact_member_set")
            == "passed by complete reads"
            and receipt.get("unlisted_or_missing_members") == 0
            and receipt.get("nested_zip_members") == 0,
            "A successful full verification is mandatory before bounded replay")
    frozen = receipt["independent_frozen_tree_comparison"]
    sources = receipt["independent_supplied_source_exclusion"]
    require(frozen.get("all_paths_sizes_sha256_and_modes") == "passed"
            and sources.get("nonempty_collisions") == 0
            and sources.get("retained_prior_text_source_collisions") == 0
            and sources.get("retained_prior_text_members_checked") == 3538
            and sources.get("transport_only_encoding_source_collisions") == 0
            and len(sources.get("trees", [])) == 2,
            "Full frozen-tree and current/superseded source checks were not completed")
    for key in ("historical_transport", "reused_text_complete_transport", "text_transport"):
        item = receipt[key]
        require(item.get("complete_xz_footer_and_eof") is True
                and item.get("all_tar_bytes_accounted_for") is True,
                "The full verification did not finish one required stream")
    return receipt


def load_bound_verifier(package):
    raw = package.read(PREFIX + VERIFIER_PATH)
    require(len(raw) == VERIFIER_BYTES
            and hashlib.sha256(raw).hexdigest() == VERIFIER_SHA256,
            "The exact reviewed independent verifier source is missing or changed")
    namespace = {"__name__": "checkpoint25_bound_verifier_for_disk_replay",
                 "__file__": "<exact archived " + VERIFIER_PATH + ">"}
    # Hash approval is checked before executing definitions; main is not invoked.
    exec(compile(raw, namespace["__file__"], "exec"), namespace)
    return namespace


def ensure_parent(root, name, safe_name):
    safe_name(name)
    current = root
    for part in PurePosixPath(name).parts[:-1]:
        current = current / part
        require(current.is_dir() and not current.is_symlink(),
                "Missing or unsafe declared replay parent")
    target = root / name
    require(not target.exists() and not target.is_symlink(),
            "Replay refuses any existing target")
    require(target.resolve().is_relative_to(root), "Escaping replay path")
    return target


def disk_file_replay(root, row, source, safe_name, source_eof=False):
    """Complete one ordinary current file; only this file occupies payload disk."""
    target = ensure_parent(root, row["path"], safe_name)
    value = hashlib.sha256()
    left = row["bytes"]
    with target.open("xb") as output:
        while left:
            block = source.read(min(left, BLOCK))
            require(block and len(block) <= left, "Truncated or oversized member read")
            output.write(block)
            value.update(block)
            left -= len(block)
        output.flush()
        os.fsync(output.fileno())
    if source_eof:
        require(not source.read(1), "Additional bytes after direct ZIP member")
    require(value.hexdigest() == row["sha256"], "Archive payload SHA differs")
    # Open a new read descriptor before restrictive archived modes are installed.
    # This still independently rereads the complete on-disk file.
    with target.open("rb") as readback:
        target.chmod(row["mode"])
        os.fsync(readback.fileno())
        actual_size, actual_sha = stream_digest(readback)
    actual_mode = stat.S_IMODE(target.stat().st_mode)
    require((actual_size, actual_sha, actual_mode)
            == (row["bytes"], row["sha256"], row["mode"]),
            "Ordinary disk readback bytes/hash/mode differ")
    target.unlink()
    return {"path": row["path"], "bytes": actual_size, "sha256": actual_sha,
            "mode": actual_mode, "method": "complete_file_fsync_reopen_readback_unlink"}


def disk_transport_replay(root, row, source, safe_name):
    """Replay only a transport container through ordered one-MiB disk buffers."""
    source_hash = hashlib.sha256()
    readback_hash = hashlib.sha256()
    offset = 0
    chunks = 0
    while offset < row["bytes"]:
        size = min(BLOCK, row["bytes"] - offset)
        parts = []
        left = size
        while left:
            part = source.read(left)
            require(part and len(part) <= left, "Truncated transport container")
            parts.append(part)
            left -= len(part)
        data = b"".join(parts)
        source_hash.update(data)
        target = ensure_parent(root, row["path"], safe_name)
        with target.open("xb") as output:
            output.write(data)
            output.flush()
            os.fsync(output.fileno())
        with target.open("rb") as readback:
            target.chmod(row["mode"])
            os.fsync(readback.fileno())
            recovered = readback.read(BLOCK + 1)
        require(recovered == data
                and stat.S_IMODE(target.stat().st_mode) == row["mode"],
                "Ordered transport disk-buffer readback or mode differs")
        readback_hash.update(recovered)
        target.unlink()
        offset += size
        chunks += 1
    require(not source.read(1), "Additional bytes after transport ZIP member")
    require(offset == row["bytes"]
            and source_hash.hexdigest() == row["sha256"]
            and readback_hash.hexdigest() == row["sha256"],
            "Complete ordered transport input/readback hash differs")
    return {"path": row["path"], "bytes": offset, "sha256": readback_hash.hexdigest(),
            "mode": row["mode"], "method": "ordered_transport_disk_buffer_replay",
            "chunk_bytes_maximum": BLOCK, "chunks": chunks,
            "complete_transport_instantiated_on_disk": False}


def replay_bundle(raw, bundle, all_members, current_members, provider, root,
                  rows, replayed, v, require_tar_modes, alias_members):
    """Check all immutable bytes and replay each current target separately."""
    require(set(alias_members) <= set(all_members),
            "Alias routes contain a source outside this immutable stream")
    decoded = v["StrictXZ"](raw)
    seen = set()
    pending = None
    disk_files = 0
    superseded = 0
    alias_files = 0
    spooled_sources = 0
    while True:
        header = v["exactly"](decoded, 512)
        if not header.strip(b"\0"):
            require(pending is None, "Unconsumed PAX header at tar EOF")
            require(not v["exactly"](decoded, 512).strip(b"\0"),
                    "Incomplete tar end marker")
            while True:
                tail = decoded.read(BLOCK)
                if not tail:
                    break
                require(not tail.strip(b"\0"), "Nonzero hidden tar tail")
            require(decoded.decoded_bytes % 512 == 0, "Unaligned tar trailing padding")
            break
        member = tarfile.TarInfo.frombuf(header, "utf-8", "strict")
        require(member.size >= 0, "Negative tar member size")
        if member.type == tarfile.XHDTYPE:
            require(pending is None and member.size <= BLOCK,
                    "Repeated or oversized local PAX header")
            pending = v["parse_pax"](v["exactly"](decoded, member.size))
            require(not v["exactly"](decoded, (-member.size) % 512).strip(b"\0"),
                    "Nonzero PAX padding")
            continue
        require(member.type in (tarfile.REGTYPE, tarfile.AREGTYPE),
                "Nonregular tar member")
        fields = pending or {}
        pending = None
        name = v["safe_name"](fields.get("path", member.name))
        size = int(fields.get("size", member.size))
        require(name in all_members and name not in seen,
                "Unlisted or duplicate tar member")
        expected = all_members[name]
        require(size == expected["bytes"] and not name.lower().endswith(".zip"),
                "Wrong tar size or nested ZIP")
        if require_tar_modes:
            require(member.mode == expected["mode"], "Text tar mode differs")
        seen.add(name)
        publications = []
        if name in current_members:
            current = rows[name]
            require(name not in replayed and current["storage"] == provider
                    and all(current[k] == expected[k] for k in ("bytes", "sha256", "mode")),
                    "Current provider is duplicate, wrong, or not an exact member")
            publications.append(current)
        else:
            require(provider == "reused_text_asset_bundle",
                    "Only superseded old text may lack a current same-path publication")
            superseded += 1
        aliases = alias_members.get(name, [])
        for target in aliases:
            require(target["path"] not in replayed and target["path"] != name
                    and target["storage"] == "retained_member_alias"
                    and target["provider_bundle"] == provider
                    and target["provider_member"] == name
                    and all(target[k] == expected[k] for k in ("bytes", "sha256", "mode")),
                    "Alias route is not an exact immutable source member")
            publications.append(target)
        require(len({r["path"] for r in publications}) == len(publications),
                "Duplicate current/alias publication")
        if aliases:
            # At most this one verified immutable member and one target copy coexist.
            # No current logical path is ever reopened as an alias byte source.
            with tempfile.TemporaryFile(mode="w+b", dir=root) as spool:
                value = hashlib.sha256()
                left = size
                while left:
                    block = decoded.read(min(left, BLOCK))
                    require(block and len(block) <= left, "Truncated alias source")
                    spool.write(block)
                    value.update(block)
                    left -= len(block)
                require(value.hexdigest() == expected["sha256"],
                        "Immutable alias source hash differs")
                require(not v["exactly"](decoded, (-size) % 512).strip(b"\0"),
                        "Nonzero alias source padding")
                spool.flush()
                os.fsync(spool.fileno())
                for target in publications:
                    spool.seek(0)
                    replayed[target["path"]] = disk_file_replay(
                        root, target, spool, v["safe_name"], source_eof=True)
                    replayed[target["path"]].update({
                        "immutable_source_bundle": provider,
                        "immutable_source_member": name,
                        "source_method": "validated_private_immutable_member_spool",
                    })
                    disk_files += 1
                    alias_files += int(target["storage"] == "retained_member_alias")
            spooled_sources += 1
        else:
            if publications:
                current = publications[0]
                replayed[current["path"]] = disk_file_replay(root, current, decoded, v["safe_name"])
                disk_files += 1
            else:
                value = hashlib.sha256()
                left = size
                while left:
                    block = decoded.read(min(left, BLOCK))
                    require(block and len(block) <= left, "Truncated superseded prior text")
                    value.update(block)
                    left -= len(block)
                require(value.hexdigest() == expected["sha256"],
                        "Superseded prior text hash differs")
            require(not v["exactly"](decoded, (-size) % 512).strip(b"\0"),
                    "Nonzero tar member padding")
    require(seen == set(all_members), "Missing tar members")
    require(decoded.finished and decoded.decoder.eof, "XZ EOF not validated")
    require(decoded.raw_bytes == bundle["bytes"]
            and decoded.raw_digest.hexdigest() == bundle["sha256"],
            "Compressed transport identity differs")
    require(len(seen) == bundle["files"]
            and sum(r["bytes"] for r in all_members.values()) == bundle["original_bytes"],
            "Transport member aggregate differs")
    return {"files": len(seen), "current_files_fully_disk_replayed": disk_files,
            "immutable_member_aliases_fully_disk_replayed": alias_files,
            "immutable_member_spools_created_and_closed": spooled_sources,
            "superseded_versions_validated_without_same_path_publication": superseded,
            "compressed_bytes": decoded.raw_bytes,
            "decoded_tar_bytes": decoded.decoded_bytes,
            "complete_xz_footer_and_eof": True, "all_tar_bytes_accounted_for": True}

def prepare_directories(root, directories, safe_name):
    root.mkdir(mode=0o700)
    for row in sorted(directories, key=lambda x: (len(PurePosixPath(x["path"]).parts), x["path"])):
        name = safe_name(row["path"])
        target = root / name
        require(target.parent.is_dir() and not target.parent.is_symlink(),
                "Missing declared directory parent")
        require(not target.exists(), "Duplicate replay directory")
        target.mkdir(mode=0o700)


def check_directories_and_remove(root, directories):
    actual = {}
    for row in sorted(directories,
                      key=lambda x: (len(PurePosixPath(x["path"]).parts), x["path"]),
                      reverse=True):
        target = root / row["path"]
        require(target.is_dir() and not target.is_symlink(),
                "Replay directory disappeared or changed type")
        target.chmod(row["mode"])
        mode = stat.S_IMODE(target.stat().st_mode)
        require(mode == row["mode"], "Directory mode readback differs")
        actual[row["path"]] = mode
    require(actual == {r["path"]: r["mode"] for r in directories},
            "Directory path/mode set differs")
    # Reopen only this fresh disposable tree for cleanup, after exact mode checks.
    for row in sorted(directories, key=lambda x: (len(PurePosixPath(x["path"]).parts), x["path"])):
        (root / row["path"]).chmod(row["mode"] | 0o700)
    for row in sorted(directories,
                      key=lambda x: (len(PurePosixPath(x["path"]).parts), x["path"]),
                      reverse=True):
        (root / row["path"]).rmdir()
    root.rmdir()
    return {"directories": len(actual),
            "exact_directory_paths_and_actual_modes_checked": True,
            "temporary_directory_tree_removed_after_checks": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--expected-sha256", required=True)
    parser.add_argument("--full-verification-receipt", type=Path, required=True)
    parser.add_argument("--expected-verification-receipt-sha256", required=True)
    parser.add_argument("--scratch-root", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    archive = args.archive.resolve()
    root = args.scratch_root.resolve()
    require(not root.exists() and root.parent.is_dir()
            and "TOME_II_B" not in root.parts and not archive.is_relative_to(root),
            "A fresh replay root outside TOME and outside the archive is required")
    if args.output is not None:
        output = args.output.resolve()
        require(not output.exists() and output.parent.is_dir()
                and "TOME_II_B" not in output.parts
                and not output.is_relative_to(root),
                "A new receipt path outside TOME and the disposable replay root is required")
    started = utc()
    before = archive.stat()
    archive_size, archive_sha = file_digest(archive)
    require(archive_sha == args.expected_sha256, "Expected archive SHA differs")
    receipt_raw = args.full_verification_receipt.read_bytes()
    with zipfile.ZipFile(archive) as package:
        infos = package.infolist()
        names = [i.filename for i in infos]
        require(len(names) == len(set(names)), "Duplicate ZIP member")
        v = load_bound_verifier(package)
        require(archive_size <= v["MAX_ARCHIVE_BYTES"], "Archive exceeds unchanged limit")
        for info in infos:
            require(info.filename.startswith(PREFIX), "Unexpected ZIP root")
            v["safe_name"](info.filename[len(PREFIX):])
            mode = (info.external_attr >> 16) & 0xFFFF
            require(not info.is_dir() and not stat.S_ISLNK(mode)
                    and stat.S_IFMT(mode) in (0, stat.S_IFREG)
                    and not info.flag_bits & 1
                    and info.compress_type in (zipfile.ZIP_STORED, zipfile.ZIP_LZMA)
                    and not info.filename.lower().endswith(".zip"),
                    "Unsafe ZIP member")
        require(package.getinfo(PREFIX + "PACKAGE_MANIFEST.json").file_size <= 32 * BLOCK,
                "Unexpected manifest size")
        manifest_raw = package.read(PREFIX + "PACKAGE_MANIFEST.json")
        manifest_sha = hashlib.sha256(manifest_raw).hexdigest()
        full_receipt = validate_full_receipt(
            receipt_raw, args.expected_verification_receipt_sha256,
            archive_size, archive_sha, manifest_sha)
        manifest = json.loads(manifest_raw)
        rows = v["validate_manifest"](manifest)
        prior_raw = package.read(PREFIX + v["HISTORY_PATH"])
        require(hashlib.sha256(prior_raw).hexdigest() == v["BASELINE"]["manifest_sha256"],
                "Exact prior manifest differs")
        prior = json.loads(prior_raw)
        v["validate_prior"](prior, manifest, rows)
        prior_text, reused = v["validate_reused_text_index"](
            package.read(PREFIX + v["REUSED_TEXT_INDEX_PATH"]), prior, manifest, rows)
        text_bundle = manifest["text_asset_bundle"]
        text_index_raw = package.read(PREFIX + text_bundle["index_path"])
        text = v["validate_text_index"](text_index_raw, manifest, rows, prior)
        v["validate_freeze"](
            package.read(PREFIX + manifest["snapshot"]["freeze_receipt"]), manifest, text_index_raw)
        historical = {n: r for n, r in rows.items()
                      if r["storage"] == "historical_asset_bundle"}
        direct = {n: r for n, r in rows.items() if r["storage"] == "zip_member"}
        aliases = {n: r for n, r in rows.items() if r["storage"] == "retained_member_alias"}
        alias_routes = {"historical_asset_bundle": {}, "reused_text_asset_bundle": {}, "text_asset_bundle": {}}
        for name in sorted(aliases):
            row = aliases[name]
            alias_routes[row["provider_bundle"]].setdefault(row["provider_member"], []).append(row)
        encoding_path = v["TEXT_BUNDLE_PATH"]
        require(set(names) == {PREFIX + n for n in direct}
                | {PREFIX + "PACKAGE_MANIFEST.json", PREFIX + encoding_path},
                "Exact outer provider/member set differs")
        require(len(rows) == len(direct) + len(historical) + len(reused) + len(aliases) + len(text),
                "Current logical provider census is incomplete")
        require(full_receipt.get("retained_member_alias_files") == len(aliases)
                and full_receipt.get("transport_only_members") == [encoding_path],
                "Full-verification alias/encoding accounting differs")
        transports = {manifest[k]["path"] for k in (
            "historical_asset_bundle", "reused_text_asset_bundle", "text_asset_bundle")}
        require(len(transports) == 3, "Exactly three transport containers required")
        canonical = {"path": "PACKAGE_MANIFEST.json", "bytes": len(manifest_raw),
                     "sha256": manifest_sha, "mode": 0o644, "storage": "zip_member"}
        expected = dict(rows)
        expected[canonical["path"]] = canonical
        logical_transports = transports & set(rows)
        require(len(logical_transports) == 2 and encoding_path not in rows,
                "Only the new encoding is outside the logical file map")
        encoding_row = {k: text_bundle[k] for k in ("path", "bytes", "sha256", "mode")}
        encoding_row["storage"] = "transport_only_archive_encoding"
        ordinary_max = max(r["bytes"] for n, r in expected.items() if n not in logical_transports)
        alias_spool_max = max((r["bytes"] for r in aliases.values()), default=0)
        payload_bound = max(ordinary_max, 2 * alias_spool_max, BLOCK)
        space = os.statvfs(root.parent)
        required = payload_bound + RESERVE
        require(space.f_bavail * space.f_frsize >= required,
                "Insufficient disk for exact ordinary/spool-plus-target bound and unchanged reserve; nothing replayed")
        provider_rows = []
        for _, row in sorted(expected.items()):
            record = {k: row[k] for k in ("path", "bytes", "sha256", "mode", "storage")}
            if row["storage"] == "retained_member_alias":
                record.update({k: row[k] for k in ("provider_bundle", "provider_member")})
            provider_rows.append(record)
        provider_sha = canonical_digest(provider_rows)
        prepare_directories(root, manifest["directories"], v["safe_name"])
        replayed = {}
        for name, row in sorted({**direct, canonical["path"]: canonical}.items()):
            info = package.getinfo(PREFIX + name)
            require(info.file_size == row["bytes"]
                    and stat.S_IMODE(info.external_attr >> 16) == row["mode"],
                    "Direct ZIP size or mode differs")
            with package.open(info) as raw:
                if name in transports:
                    require(info.compress_type == zipfile.ZIP_STORED,
                            "Transport is not stored unchanged")
                    replayed[name] = disk_transport_replay(root, row, raw, v["safe_name"])
                else:
                    replayed[name] = disk_file_replay(root, row, raw, v["safe_name"], source_eof=True)
        encoding_info = package.getinfo(PREFIX + encoding_path)
        require(encoding_info.file_size == encoding_row["bytes"]
                and stat.S_IMODE(encoding_info.external_attr >> 16) == encoding_row["mode"]
                and encoding_info.compress_type == zipfile.ZIP_STORED,
                "Sole archive-only encoding header/mode/storage differs")
        with package.open(encoding_info) as raw:
            encoding_replay = disk_transport_replay(root, encoding_row, raw, v["safe_name"])
        stream_results = {}
        stream_specs = (
            ("historical_asset_bundle", historical, set(historical), False),
            ("reused_text_asset_bundle", prior_text, set(reused), True),
            ("text_asset_bundle", text, set(text), True),
        )
        for provider, all_members, current_members, tar_modes in stream_specs:
            bundle = manifest[provider]
            with package.open(PREFIX + bundle["path"]) as raw:
                stream_results[provider] = replay_bundle(
                    raw, bundle, all_members, current_members, provider, root,
                    rows, replayed, v, tar_modes, alias_routes[provider])
        require(sum(item["immutable_member_aliases_fully_disk_replayed"] for item in stream_results.values())
                == len(aliases), "Alias publication census differs")
        require(set(replayed) == set(expected), "Missing or duplicate current disk replay")
        actual_rows = []
        for name, row in sorted(expected.items()):
            actual = replayed[name]
            require(all(actual[k] == row[k] for k in ("path", "bytes", "sha256", "mode")),
                    "Final disk replay map differs")
            actual_rows.append({k: actual[k] for k in ("path", "bytes", "sha256", "mode")})
        directories = check_directories_and_remove(root, manifest["directories"])
    after = archive.stat()
    require((before.st_size, before.st_mtime_ns, before.st_ino)
            == (after.st_size, after.st_mtime_ns, after.st_ino),
            "Archive changed during cold replay")
    result = {
        "started_utc": started, "completed_utc": utc(),
        "archive": str(archive), "bytes": archive_size, "sha256": archive_sha,
        "manifest_sha256": manifest_sha, "checkpoint": 25,
        "scope": "Archive-only bounded disk replay after mandatory full verification; aliases use one checked immutable source spool plus one target copy. No simultaneous whole-tree restoration, cache eviction, or new frozen/source census.",
        "full_verification_receipt_sha256": hashlib.sha256(receipt_raw).hexdigest(),
        "full_verification_completed_utc": full_receipt["verified_at_utc"],
        "archived_verifier_path": VERIFIER_PATH,
        "archived_verifier_bytes": VERIFIER_BYTES,
        "archived_verifier_sha256": VERIFIER_SHA256,
        "provider_map_sha256": provider_sha,
        "readback_path_size_sha256_mode_map_sha256": canonical_digest(actual_rows),
        "noncanonical_current_logical_files": len(rows),
        "canonical_manifest_fully_disk_replayed": True,
        "ordinary_complete_files_replayed": len(expected) - len(logical_transports),
        "ordinary_file_maximum_bytes": ordinary_max,
        "transport_containers_chunkwise_replayed": len(transports),
        "transport_disk_buffer_maximum_bytes": BLOCK,
        "payload_disk_bound_bytes": payload_bound,
        "immutable_alias_source_spool_maximum_bytes": alias_spool_max,
        "immutable_alias_spool_and_target_bound_bytes": 2 * alias_spool_max,
        "alias_current_logical_files_fully_replayed": len(aliases),
        "alias_sources": "Verified private immutable-member spools; never mutable current logical files.",
        "transport_only_encoding_replay": encoding_replay,
        "transport_only_encoding_identity_sha256": canonical_digest(encoding_row),
        "transport_only_encoding_excluded_from_logical_file_map": True,
        "preflight_additional_reserve_bytes": RESERVE,
        "complete_stream_results": stream_results,
        "directories": directories,
        "current_provider_map_and_readback_match": True,
        "all_transport_containers_retained_in_archive": True,
        "superseded_prior_versions_validated_without_old_same_path_publication": True,
        "temporary_payloads_unlinked": True,
        "archive_unchanged": True,
        "no_full_tree_clone_created": True,
        "no_original_input_or_supplied_source_tree_read": True,
        "readback_files": [replayed[n] for n in sorted(replayed)],
    }
    encoded = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output is not None:
        with args.output.open("x", encoding="utf-8") as output:
            output.write(encoded)
            output.flush()
            os.fsync(output.fileno())
    print(encoded, end="", flush=True)


if __name__ == "__main__":
    main()
