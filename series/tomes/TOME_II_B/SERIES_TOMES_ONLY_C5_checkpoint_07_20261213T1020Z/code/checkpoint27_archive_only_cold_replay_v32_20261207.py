"""CP27 v32 archive-only bounded disk replay after full mandatory verification.

All current logical files are fully written, fsynced, independently reopened,
hashed, mode-checked and unlinked sequentially. Four physical transports and
two typed regenerated streams are checked: logical original CP24 and nonlogical
original CP25. Physical/nonlogical transports use ordered disk-buffer replay;
the original CP24 logical file receives complete ordinary-file disk replay.
Every physical and virtual tar/XZ stream reaches complete EOF. Immutable
aliases and COPY/LITERAL targets use only checked private member/literal spools.
The exact bound includes virtual raw leaves, old-master reconstruction, the
private compressed CP25 encoding, and one current base/literal/target phase.
The compact raw/base/original-XZ phase closes its compact/base spools before
ordinary original-CP24 replay; the bound is the maximum of exclusive phases.
No live original tree or old ZIP supplies bytes. The exact prerequisite full
verification receipt must be an external SHA-checked copy.
The exact CP26 logical-path history is revalidated by the bound verifier;
CP25 remains the immutable encoding base. No simultaneous full restoration,
hardware cache eviction or new source audit is claimed. Authoring this source does not execute its replay mode.
"""

from __future__ import annotations

import argparse
from contextlib import nullcontext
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
VERIFIER_PATH = "code/checkpoint27_lossless_verify_v32_20261207.py"
VERIFIER_BYTES = 166219
VERIFIER_SHA256 = '61620a6e6dbfcf72bd565f86675a1f0a3f334fc03fcf87fb3ccc208643302273'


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
    require(receipt.get("checkpoint") == 27
            and receipt.get("bytes") == archive_size
            and receipt.get("sha256") == archive_sha
            and receipt.get("manifest_sha256") == manifest_sha,
            "The prior full verification does not bind this exact archive/manifest")
    require(receipt.get("verification_scope")
            == "Full archive, frozen input tree, and all three supplied-source trees."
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
            and sources.get("retained_cp25_text_members_checked") == 196
            and sources.get("retained_cp25_text_source_collisions") == 0
            and sources.get("transport_only_encodings_checked") == 4
            and sources.get("physical_transport_only_encodings_checked") == 3
            and sources.get("virtual_transport_only_encodings_checked") == 1
            and sources.get("retained_direct_base_members_checked") == 2
            and sources.get("retained_direct_base_source_collisions") == 0
            and sources.get("virtual_raw_source_collisions") == 0
            and sources.get("literal_member_source_collisions") == 0
            and len(sources.get("trees", [])) == 3,
            "Full frozen-tree and current/superseded source checks were not completed")
    for key in ("historical_transport", "reused_text_complete_transport",
                "reused_cp25_text_complete_transport", "retained_direct_base_complete_transport",
                "text_transport", "compact_cp24_complete_transport"):
        item = receipt[key]
        require(item.get("complete_xz_footer_and_eof") is True
                and item.get("all_tar_bytes_accounted_for") is True,
                "The full verification did not finish one required stream")
    virtual = receipt.get("virtual_cp25_reconstruction", {})
    require(receipt.get("physical_transport_containers") == 4
            and receipt.get("virtual_transport_containers") == 1
            and virtual.get("original_members") == 196
            and virtual.get("bytes") == 5819464
            and virtual.get("sha256") == "277c9ec5e382a3cc9375aef722d738c168f2edfecdf31a1be7ef3dcd6a71d03f"
            and virtual.get("exact_original_compressed_bytes_reproduced") is True
            and virtual.get("original_index_order_and_pax_normalization") is True
            and virtual.get("independent_complete_regenerated_stream", {}).get("complete_xz_footer_and_eof") is True
            and virtual.get("independent_complete_regenerated_stream", {}).get("all_tar_bytes_accounted_for") is True,
            "Mandatory exact virtual CP25 reconstruction was not completed")
    original24 = receipt.get("virtual_cp24_reconstruction", {})
    require(receipt.get("virtual_logical_containers") == 1
            and receipt.get("complete_physical_plus_regenerated_streams") == 6
            and receipt.get("virtual_logical_members") == ["records/TEXT_ASSETS_CP24_V6.tar.xz"]
            and original24.get("logical_path") == "records/TEXT_ASSETS_CP24_V6.tar.xz"
            and original24.get("logical_mode") == 0o644
            and original24.get("original_members") == 3538
            and original24.get("bytes") == 44817076
            and original24.get("sha256") == "a113aba39d910d40ee9ec0dffa8417c7a5a6f244537064ec34fbda072317ce0b"
            and original24.get("raw_tar_bytes") == 564766720
            and original24.get("raw_tar_sha256") == "d1808e3fdd545913b78c4fe00da5ed469916a5f03a74f1ab4a08f6a1c8afe495"
            and original24.get("exact_original_compressed_bytes_reproduced") is True
            and original24.get("independent_complete_regenerated_stream", {}).get("complete_xz_footer_and_eof") is True
            and original24.get("independent_complete_regenerated_stream", {}).get("all_tar_bytes_accounted_for") is True
            and original24.get("physical_compact_stream", {}).get("raw_tar_identity_checked") is True
            and original24.get("physical_compact_stream", {}).get("bytes") == 23153448
            and original24.get("physical_compact_stream", {}).get("sha256") ==
                "60ad52ab35997f969331232ec2dbce36a0d175f4a1891db97352d7a09b471286"
            and original24.get("physical_compact_stream", {}).get("files") == 3358
            and original24.get("physical_compact_stream", {}).get("historical_provider_files") == 17
            and original24.get("physical_compact_stream", {}).get("historical_provider_bytes") == 96849748
            and original24.get("physical_compact_stream", {}).get("all_member_hashes_checked") is True
            and original24.get("physical_compact_stream", {}).get("all_padding_and_eof_checked") is True
            and original24.get("compact_and_base_spools_closed_before_logical_replay") is True
            and original24.get("original_raw_tar_file_created") is False
            and original24.get("current_logical_file_oracle_used") is False,
            "Mandatory exact original logical CP24 reconstruction and sixth stream are missing")
    return receipt


def load_bound_verifier(package):
    raw = package.read(PREFIX + VERIFIER_PATH)
    require(len(raw) == VERIFIER_BYTES
            and hashlib.sha256(raw).hexdigest() == VERIFIER_SHA256,
            "The exact reviewed independent verifier source is missing or changed")
    namespace = {"__name__": "checkpoint27_bound_verifier_for_disk_replay",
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
                  rows, replayed, v, require_tar_modes, alias_members, patch_members,
                  open_bundle, manifest, fresh_context):
    """Check all immutable bytes and replay each current target separately."""
    require(set(alias_members) <= set(all_members),
            "Alias routes contain a source outside this immutable stream")
    require(set(patch_members) <= set(all_members), "Recipe base outside immutable stream")
    patch_files = 0
    decoded = v["StrictXZ"](raw)
    seen = set()
    pending = None
    disk_files = 0
    superseded = 0
    alias_files = 0
    spooled_sources = 0
    guarded_text_files = 0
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
            require(provider in ("reused_text_asset_bundle", "reused_cp25_text_asset_bundle",
                                 v["DIRECT_BASE_ROLE"], "text_asset_bundle"),
                    "An immutable historical member lacks its required current publication")
            superseded += 1
        aliases = alias_members.get(name, [])
        patch_list = patch_members.get(name, [])
        for patch in patch_list:
            require(patch["path"] not in replayed
                    and rows[patch["path"]]["storage"] == "retained_member_patch"
                    and patch["provider_bundle"] == provider and patch["provider_member"] == name
                    and (patch["base_bytes"], patch["base_sha256"], patch["base_mode"])
                        == tuple(expected[k] for k in ("bytes", "sha256", "mode")),
                    "Recipe route is not the exact immutable original member")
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
        guard_text = (provider == "text_asset_bundle" and name in current_members
                      and v["added_text_class"](name) is not None)
        payload = v["CheckedFreshTextPayload"](decoded, name, size) if guard_text else decoded
        if aliases or patch_list:
            # One verified immutable base, one exact literal spool if needed, and one target coexist.
            # No current logical path is ever reopened as an alias byte source.
            with tempfile.TemporaryFile(mode="w+b", dir=root) as spool:
                value = hashlib.sha256()
                left = size
                while left:
                    block = payload.read(min(left, BLOCK))
                    require(block and len(block) <= left, "Truncated alias source")
                    spool.write(block)
                    value.update(block)
                    left -= len(block)
                if guard_text:
                    payload.finish()
                    guarded_text_files += 1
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
                for patch in patch_list:
                    require(patch["path"] not in replayed, "Duplicate recipe target publication")
                    replayed[patch["path"]] = disk_recipe_replay(
                        root, patch, spool, v, open_bundle, manifest, fresh_context)
                    disk_files += 1
                    patch_files += 1
            spooled_sources += 1
        else:
            if publications:
                current = publications[0]
                replayed[current["path"]] = disk_file_replay(root, current, payload, v["safe_name"])
                disk_files += 1
            else:
                value = hashlib.sha256()
                left = size
                while left:
                    block = payload.read(min(left, BLOCK))
                    require(block and len(block) <= left, "Truncated superseded prior text")
                    value.update(block)
                    left -= len(block)
                require(value.hexdigest() == expected["sha256"],
                        "Superseded prior text hash differs")
            if guard_text:
                payload.finish()
                guarded_text_files += 1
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
            "added_text_logical_members_validated": guarded_text_files,
            "immutable_member_aliases_fully_disk_replayed": alias_files,
            "copy_literal_targets_fully_disk_replayed": patch_files,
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


def disk_recipe_replay(root, patch, checked_base, v, open_bundle, manifest, fresh_context):
    """Write, fsync, independently read back, mode-check and unlink one recipe target."""
    target = ensure_parent(root, patch["path"], v["safe_name"])
    with tempfile.TemporaryFile(mode="w+b", dir=root) as literal:
        retrieval = None
        if patch["literal_member"] is not None:
            with open_bundle("text_asset_bundle") as raw:
                retrieval = v["capture_bundle_member"](
                    raw, manifest["text_asset_bundle"], fresh_context["encoded_members"],
                    patch["literal_member"], literal)
        with target.open("xb") as output:
            replay = v["copy_literal_replay"](patch, checked_base, literal, output)
            output.flush()
            os.fsync(output.fileno())
        with target.open("rb") as readback:
            target.chmod(patch["mode"])
            os.fsync(readback.fileno())
            actual_size, actual_sha = stream_digest(readback)
        actual_mode = stat.S_IMODE(target.stat().st_mode)
        require((actual_size, actual_sha, actual_mode)
                == (patch["bytes"], patch["sha256"], patch["mode"]),
                "Complete recipe target disk readback differs")
        target.unlink()
    return {
        "path": patch["path"], "bytes": actual_size, "sha256": actual_sha, "mode": actual_mode,
        "method": "complete_recipe_file_fsync_reopen_readback_unlink",
        "immutable_source_bundle": patch["provider_bundle"],
        "immutable_source_member": patch["provider_member"],
        "complete_recipe_replay": replay,
        "literal_retrieval_complete_stream": retrieval,
        "immutable_base_and_literal_spools_used": True,
    }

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
        output_path = args.output.resolve()
        require(not output_path.exists() and output_path.parent.is_dir()
                and "TOME_II_B" not in output_path.parts and not output_path.is_relative_to(root),
                "A new receipt path outside TOME and disposable replay root is required")
    started = utc()
    before = archive.stat()
    archive_size, archive_sha = file_digest(archive)
    require(archive_sha == args.expected_sha256, "Expected archive SHA differs")
    receipt_path = args.full_verification_receipt.resolve()
    require(receipt_path.is_file() and "TOME_II_B" not in receipt_path.parts
            and not receipt_path.is_relative_to(root),
            "The exact prerequisite receipt must be an external copy outside TOME and replay scratch")
    with zipfile.ZipFile(archive) as package:
        infos = package.infolist()
        names = [entry.filename for entry in infos]
        require(len(names) == len(set(names)), "Duplicate ZIP member")
        v = load_bound_verifier(package)
        require(all(not receipt_path.is_relative_to(path) and not root.is_relative_to(path)
                    and (args.output is None or not output_path.is_relative_to(path))
                    for path in v["SOURCE_ROOTS"]),
                "Receipt, disposable replay and output must be outside all three supplied-source trees")
        receipt_raw = receipt_path.read_bytes()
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
        ctx = v["read_snapshot_metadata"](manifest_raw, lambda name: package.read(PREFIX + name))
        manifest, rows = ctx["manifest"], ctx["rows"]
        require(full_receipt.get("immediate_prior_checkpoint") == v["IMMEDIATE_PRIOR"]
                and full_receipt.get("immediate_prior_path_retention")
                    == manifest["immediate_prior_path_retention"],
                "Full-verification immediate-prior CP26 retention binding differs")
        direct, aliases, patches = ctx["direct"], ctx["aliases"], ctx["fresh"]["patches"]
        encoding_paths = list(v["TRANSPORT_ONLY_PATHS"])
        virtual_paths = list(v["VIRTUAL_TRANSPORT_PATHS"])
        virtual_logical_paths = list(v["VIRTUAL_LOGICAL_PATHS"])
        require(set(names) == ({PREFIX + n for n in direct} | {PREFIX + "PACKAGE_MANIFEST.json"}
                              | {PREFIX + n for n in encoding_paths})
                and not (set(names) & {PREFIX + n for n in virtual_paths + virtual_logical_paths}),
                "Exact outer provider set or virtual absence differs")
        require(full_receipt.get("retained_member_alias_files") == len(aliases)
                and full_receipt.get("retained_member_patch_files") == len(patches)
                and full_receipt.get("transport_only_members") == encoding_paths
                and full_receipt.get("virtual_transport_members") == virtual_paths
                and full_receipt.get("virtual_logical_members") == virtual_logical_paths,
                "Full-verification provider/encoding accounting differs")
        physical_roles = ("historical_asset_bundle", v["COMPACT_CP24_ROLE"],
                          v["DIRECT_BASE_ROLE"], "text_asset_bundle")
        physical_paths = {manifest[role]["path"] for role in physical_roles}
        require(len(physical_paths) == 4, "Exactly four physical transport containers required")
        canonical = {"path": "PACKAGE_MANIFEST.json", "bytes": len(manifest_raw),
                     "sha256": manifest_sha, "mode": 0o644, "storage": "zip_member"}
        expected = dict(rows)
        expected[canonical["path"]] = canonical
        logical_transports = physical_paths & set(rows)
        require(logical_transports == {v["HISTORICAL_BUNDLE_PATH"]}
                and set(virtual_logical_paths) == {v["REUSED_TEXT_BUNDLE_PATH"]}
                and rows[v["REUSED_TEXT_BUNDLE_PATH"]]["storage"] == v["VIRTUAL_CP24_STORAGE"]
                and not (set(encoding_paths + virtual_paths) & set(rows)),
                "Both old logical containers must remain: one physical, one exactly regenerated")
        encoding_rows = [{**{k: manifest[role][k] for k in ("path", "bytes", "sha256", "mode")},
                          "storage": "transport_only_archive_encoding"}
                         for role in (v["COMPACT_CP24_ROLE"], v["DIRECT_BASE_ROLE"], "text_asset_bundle")]
        virtual_encoding_row = {**{k: manifest["reused_cp25_text_asset_bundle"][k]
                                   for k in ("path", "bytes", "sha256", "mode")},
                                "storage": "private_regenerated_nonlogical_encoding"}
        bound = v["replay_disk_bound"](rows, aliases, patches, ctx["virtual"], len(manifest_raw))
        space = os.statvfs(root.parent)
        require(space.f_bavail * space.f_frsize >= bound["required_available_bytes"],
                "Insufficient actual scratch filesystem capacity for all virtual/raw/literal/base/target phases")
        provider_rows = []
        for name, row in sorted(expected.items()):
            record = {k: row[k] for k in ("path", "bytes", "sha256", "mode", "storage")}
            if row["storage"] in ("retained_member_alias", "retained_member_patch"):
                record.update({k: row[k] for k in ("provider_bundle", "provider_member")})
            provider_rows.append(record)
        provider_sha = canonical_digest(provider_rows)
        alias_routes = {role: {} for role in ("historical_asset_bundle", "reused_text_asset_bundle",
                                             "reused_cp25_text_asset_bundle", v["DIRECT_BASE_ROLE"],
                                             "text_asset_bundle")}
        for name in sorted(aliases):
            row = aliases[name]
            alias_routes[row["provider_bundle"]].setdefault(row["provider_member"], []).append(row)
        patch_routes = v["current_patch_routes"](patches)
        patch_routes["text_asset_bundle"] = {}
        prepare_directories(root, manifest["directories"], v["safe_name"])
        replayed = {}
        for name, row in sorted({**direct, canonical["path"]: canonical}.items()):
            info = package.getinfo(PREFIX + name)
            require(info.file_size == row["bytes"]
                    and stat.S_IMODE(info.external_attr >> 16) == row["mode"],
                    "Direct ZIP size or mode differs")
            with package.open(info) as raw:
                if name in physical_paths:
                    require(info.compress_type == zipfile.ZIP_STORED, "Physical transport storage differs")
                    replayed[name] = disk_transport_replay(root, row, raw, v["safe_name"])
                else:
                    replayed[name] = disk_file_replay(root, row, raw, v["safe_name"], source_eof=True)
        encoding_replays = []
        for row in encoding_rows:
            info = package.getinfo(PREFIX + row["path"])
            require(info.file_size == row["bytes"]
                    and stat.S_IMODE(info.external_attr >> 16) == row["mode"]
                    and info.compress_type == zipfile.ZIP_STORED,
                    "Nonlogical physical encoding header/mode/storage differs")
            with package.open(info) as raw:
                encoding_replays.append(disk_transport_replay(root, row, raw, v["safe_name"]))
        def physical_open(role):
            return package.open(PREFIX + manifest[role]["path"])
        def replay_original_cp24(spool, receipt):
            name = v["REUSED_TEXT_BUNDLE_PATH"]
            require(name not in replayed, "Original CP24 logical replay is duplicated")
            spool.seek(0)
            replayed[name] = disk_file_replay(root, rows[name], spool, v["safe_name"], source_eof=True)
        with v["regenerated_original_bundles"](physical_open, manifest, ctx, root,
                                               cp24_ready=replay_original_cp24) as (
                open_bundle, cp24_regeneration, regeneration):
            with open_bundle("reused_cp25_text_asset_bundle") as virtual_file:
                virtual_encoding_replay = disk_transport_replay(
                    root, virtual_encoding_row, virtual_file, v["safe_name"])
            stream_results = {}
            specifications = (
                ("historical_asset_bundle", ctx["historical"], set(ctx["historical"]), False),
                ("reused_text_asset_bundle", ctx["old24"], set(ctx["active24"]), True),
                ("reused_cp25_text_asset_bundle", ctx["old25"], set(ctx["active25"]), True),
                (v["DIRECT_BASE_ROLE"], ctx["direct_bases"], set(ctx["active_direct"]), True),
                ("text_asset_bundle", ctx["fresh"]["encoded_members"],
                 set(ctx["fresh"]["logical_members"]), True),
            )
            for role, all_members, current_members, tar_modes in specifications:
                with open_bundle(role) as raw:
                    stream_results[role] = replay_bundle(
                        raw, manifest[role], all_members, current_members, role, root,
                        rows, replayed, v, tar_modes, alias_routes[role], patch_routes[role],
                        open_bundle, manifest, ctx["fresh"])
        require(sum(r["immutable_member_aliases_fully_disk_replayed"] for r in stream_results.values())
                == len(aliases), "Alias publication census differs")
        require(sum(r["copy_literal_targets_fully_disk_replayed"] for r in stream_results.values())
                == len(patches), "Recipe publication census differs")
        stream_results[v["COMPACT_CP24_ROLE"]] = cp24_regeneration["physical_compact_stream"]
        require(set(replayed) == set(expected), "Missing or duplicate current disk replay")
        actual_rows = []
        for name, row in sorted(expected.items()):
            actual = replayed[name]
            require(all(actual[k] == row[k] for k in ("path", "bytes", "sha256", "mode")),
                    "Final complete logical readback map differs")
            actual_rows.append({k: actual[k] for k in ("path", "bytes", "sha256", "mode")})
        directories = check_directories_and_remove(root, manifest["directories"])
    after = archive.stat()
    require((before.st_size, before.st_mtime_ns, before.st_ino)
            == (after.st_size, after.st_mtime_ns, after.st_ino), "Archive changed during cold replay")
    result = {
        "started_utc": started, "completed_utc": utc(),
        "archive": str(archive), "bytes": archive_size, "sha256": archive_sha,
        "manifest_sha256": manifest_sha, "checkpoint": 27,
        "immediate_prior_checkpoint": v["IMMEDIATE_PRIOR"],
        "immediate_prior_path_retention": manifest["immediate_prior_path_retention"],
        "scope": "Archive-only bounded disk replay after mandatory full verification. Four physical streams plus exact original logical CP24 and nonlogical CP25 streams; immutable aliases and COPY/LITERAL targets use private checked spools. No whole-tree restoration, cache eviction, or fresh frozen/source census.",
        "full_verification_receipt_sha256": hashlib.sha256(receipt_raw).hexdigest(),
        "external_full_verification_receipt_path": str(receipt_path),
        "external_receipt_scope_enforced": True,
        "full_verification_completed_utc": full_receipt["verified_at_utc"],
        "archived_verifier_path": VERIFIER_PATH, "archived_verifier_bytes": VERIFIER_BYTES,
        "archived_verifier_sha256": VERIFIER_SHA256,
        "provider_map_sha256": provider_sha,
        "readback_path_size_sha256_mode_map_sha256": canonical_digest(actual_rows),
        "noncanonical_current_logical_files": len(rows),
        "canonical_manifest_fully_disk_replayed": True,
        "ordinary_complete_files_replayed": len(expected) - len(logical_transports),
        "physical_transport_containers_chunkwise_replayed": 4,
        "virtual_transport_containers_regenerated_and_chunkwise_replayed": 1,
        "virtual_logical_containers_regenerated_and_fully_disk_replayed": 1,
        "complete_physical_plus_regenerated_streams": 6,
        "transport_disk_buffer_maximum_bytes": BLOCK,
        "bounded_reconstruction_disk_preflight": bound,
        "alias_current_logical_files_fully_replayed": len(aliases),
        "copy_literal_current_logical_files_fully_replayed": len(patches),
        "immutable_sources": "Checked original archive/private regenerated member spools; never current logical paths.",
        "transport_only_encoding_replays": encoding_replays,
        "virtual_encoding_replay": virtual_encoding_replay,
        "virtual_cp25_reconstruction": regeneration,
        "virtual_cp24_reconstruction": cp24_regeneration,
        "virtual_logical_members": virtual_logical_paths,
        "original_cp24_logical_file_fully_disk_replayed": True,
        "physical_nonlogical_encodings_excluded_from_logical_file_map": True,
        "virtual_encoding_absent_from_archive_and_logical_file_map": True,
        "complete_stream_results": stream_results, "directories": directories,
        "current_provider_map_and_readback_match": True,
        "superseded_versions_validated_without_old_same_path_publication": True,
        "temporary_payloads_unlinked": True, "private_virtual_encoding_closed": True,
        "archive_unchanged": True, "no_full_tree_clone_created": True,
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
