#!/usr/bin/env python3
"""Verify already written local ZIP64 members against the live source files.

This is a read-only audit of a stream waiting for its final records. It makes
no claim about a central directory or the eventual completed archive.
"""
import argparse
import hashlib
import json
import struct
import zlib
from datetime import datetime, timezone
from pathlib import Path

STATE = Path(__file__).resolve().parents[2]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--number", type=int, required=True)
    ns = ap.parse_args()
    archive = STATE.parent / f"{STATE.name}_checkpoint_{ns.number:02d}.zip"
    rows = []
    with archive.open("rb") as stream:
        while True:
            header = stream.read(30)
            if not header:
                stop = "end of currently written local members"
                break
            assert len(header) == 30, "incomplete local header"
            fields = struct.unpack("<IHHHHHIIIHH", header)
            sig, version, flags, method, tm, dt, crc, csize, usize, nl, el = fields
            assert sig == 0x04034B50, "expected an open local-member stream"
            assert not flags & 8, "data descriptors are outside this audit scope"
            name = stream.read(nl).decode("utf-8" if flags & 0x800 else "cp437")
            extra = stream.read(el)
            assert len(extra) == el
            pos = 0
            while pos < len(extra):
                kind, length = struct.unpack_from("<HH", extra, pos)
                pos += 4
                data = extra[pos:pos + length]
                pos += length
                if kind == 1:
                    q = 0
                    if usize == 0xffffffff:
                        usize = struct.unpack_from("<Q", data, q)[0]
                        q += 8
                    if csize == 0xffffffff:
                        csize = struct.unpack_from("<Q", data, q)[0]
            encoded = stream.read(csize)
            assert len(encoded) == csize, name
            assert method in (0, 8), method
            decoded = zlib.decompress(encoded, -15) if method == 8 else encoded
            assert len(decoded) == usize, name
            assert zlib.crc32(decoded) & 0xffffffff == crc, name
            parts = Path(name).parts
            assert parts[0] == STATE.name and ".." not in parts, name
            relative = Path(*parts[1:])
            live = STATE / relative
            captured_hash = hashlib.sha256(decoded).hexdigest()
            live_hash = hashlib.sha256(live.read_bytes()).hexdigest() if live.is_file() else None
            rows.append({"path": relative.as_posix(), "bytes": usize,
                         "captured_sha256": captured_hash, "current_sha256": live_hash,
                         "matches": captured_hash == live_hash})
    mismatches = [r for r in rows if not r["matches"]]
    report = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "archive": str(archive),
        "archive_state": "open stream; complete initial local members only",
        "method": "Decode local ZIP64 headers; decompress each complete member; verify CRC, byte size and SHA256 against the current file. No central-directory or final archive claim.",
        "complete_local_member_count": len(rows), "stop": stop,
        "captured_code_members": sum("code" in Path(r["path"]).parts or "tools" in Path(r["path"]).parts for r in rows),
        "mismatches": mismatches, "member_hashes": rows,
        "auditor_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    out = STATE / "TOME_VI_B/records" / f"checkpoint{ns.number:02d}_source_code_audit.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "member_hashes"}, indent=2))
    assert not mismatches, "streamed source or code changed"


if __name__ == "__main__":
    main()
