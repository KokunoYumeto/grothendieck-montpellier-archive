"""One tiny format/restore fixture; never builds a production checkpoint.

Synthetic ZIPs live only in a TemporaryDirectory. The durable receipt is an
authored in-tree record. This fixture uses a toy baseline passed explicitly to
the independent verifier, leaving all production baseline constants unchanged.
"""

from datetime import datetime, timezone
import hashlib
import importlib.util
import io
import json
import lzma
from pathlib import Path
import sys
import tarfile
import tempfile
import zipfile

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]


def load(name, filename):
    specification = importlib.util.spec_from_file_location(name, ROOT / "code" / filename)
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    writer = load("cp22_fixture_writer", "checkpoint22_lossless_reuse_writer_v8_20261206.py")
    verifier = load("cp22_fixture_verifier", "checkpoint22_lossless_verify_v1_20261206.py")
    results = []
    started = datetime.now(timezone.utc).isoformat()
    with tempfile.TemporaryDirectory(prefix="cp22_tiny_format_fixture_") as temporary:
        work = Path(temporary)
        root = work / "TOME_II_B"
        root.mkdir()
        historical_payloads = {
            "records/history/short.txt": b"exact historical bytes\x00\xff\n",
            "records/layout/" + "long_path_" * 13 + "unicode_\u03b1.txt": b"PAX path payload\n" * 13,
        }
        buffer = io.BytesIO()
        with tarfile.open(fileobj=buffer, mode="w", format=tarfile.PAX_FORMAT) as tar:
            for name, raw in historical_payloads.items():
                member = tarfile.TarInfo(name)
                member.size = len(raw)
                member.mode = 0o644
                member.mtime = 0
                tar.addfile(member, io.BytesIO(raw))
        tar_raw = buffer.getvalue()
        encoded = lzma.compress(tar_raw, format=lzma.FORMAT_XZ, preset=0)
        bundle = {"path": "records/HISTORICAL_ASSETS.tar.xz", "bytes": len(encoded),
                  "sha256": sha(encoded), "files": len(historical_payloads),
                  "original_bytes": sum(map(len, historical_payloads.values()))}
        old_rows = [{"path": name, "bytes": len(raw), "sha256": sha(raw),
                     "storage": "historical_asset_bundle"} for name, raw in historical_payloads.items()]
        prior_raw = (json.dumps({"checkpoint": 21, "files": old_rows,
                                "historical_asset_bundle": bundle,
                                "empty_generated_auxiliaries_represented_by_metadata": []}, indent=2) + "\n").encode()
        baseline = {"checkpoint": 21, "archive_bytes": 123,
                    "archive_sha256": "0" * 64, "manifest_sha256": sha(prior_raw),
                    "manifest_history_path": writer.HISTORY_PATH,
                    "historical_bundle_sha256": sha(encoded)}
        payloads = {**historical_payloads, "README.txt": b"direct current file\n",
                    "records/empty.log": b"", bundle["path"]: encoded,
                    "PACKAGE_MANIFEST.json": prior_raw, writer.HISTORY_PATH: prior_raw}
        for name, raw in payloads.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
            path.chmod(0o644)
        (root / "records/empty_directory").mkdir()
        initial = writer.census(root)
        rows = []
        empties = []
        for original in initial["files"]:
            if original["path"] == "PACKAGE_MANIFEST.json":
                continue
            row = dict(original)
            row["storage"] = "historical_asset_bundle" if row["path"] in historical_payloads else "zip_member"
            (rows if row["bytes"] else empties).append(row)
        manifest = {"format": writer.FORMAT, "checkpoint": 22, "completion_status": "INCOMPLETE",
                    "preserved_baseline": baseline, "historical_asset_bundle": bundle,
                    "directories": initial["directories"], "files": rows,
                    "empty_generated_auxiliaries_represented_by_metadata": empties,
                    "snapshot": {"complete_input_census_sha256": writer.canonical_digest(initial)},
                    "superseded_prior_transport_description": {
                        "path": "PACKAGE_MANIFEST.json", "sha256": sha(prior_raw),
                        "retained_exactly_at": writer.HISTORY_PATH,
                        "reason": "Canonical transport manifest superseded; exact prior bytes retained as history."}}
        manifest_raw = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
        archive = work / "fixture.zip"
        direct = [row for row in rows + empties if row["storage"] == "zip_member"]
        projected = 22
        with archive.open("xb") as raw:
            with zipfile.ZipFile(writer.LimitedFile(raw), "w", allowZip64=False) as package:
                for row in direct:
                    compressed = writer.write_member(package, root, row, stored=row["path"] == bundle["path"])
                    independently_planned = row["bytes"] if row["path"] == bundle["path"] else writer.compressed_size(root / row["path"])
                    assert compressed == independently_planned
                    projected += compressed + 76 + 2 * len((writer.PREFIX + row["path"]).encode())
                info = writer.zip_info("PACKAGE_MANIFEST.json", len(manifest_raw), 0o644, zipfile.ZIP_LZMA)
                package.writestr(info, manifest_raw)
                projected += writer.compressed_memory_size(manifest_raw) + 76 + 2 * len((writer.PREFIX + "PACKAGE_MANIFEST.json").encode())
        assert projected == archive.stat().st_size
        result = verifier.verify_archive(archive, sha(archive.read_bytes()), root, baseline)
        assert result["historical_files"] == 2 and result["exact_empty_files"] == 1
        assert result["independent_frozen_tree_comparison"]["files"] == len(payloads)
        results.append({"case": "complete tiny archive with PAX long Unicode path, transport, prior-manifest mapping, empty file and empty directory", "result": "passed", "archive_bytes": projected})
        extracted = work / "extracted"
        with zipfile.ZipFile(archive) as package:
            package.extractall(extracted)
        restored = verifier.restore_extracted(extracted / "TOME_II_B", baseline)
        assert restored["historical_restore"]["created"] == 2
        for name, raw in payloads.items():
            assert (extracted / "TOME_II_B" / name).read_bytes() == (manifest_raw if name == "PACKAGE_MANIFEST.json" else raw)
        assert (extracted / "TOME_II_B/records/empty_directory").is_dir()
        results.append({"case": "exact restoration and complete readback", "result": "passed"})
        expected = {row["path"]: row for row in old_rows}

        def must_reject(case, data, description):
            changed = dict(bundle, bytes=len(data), sha256=sha(data))
            try:
                verifier.verify_bundle(io.BytesIO(data), changed, expected)
            except (RuntimeError, lzma.LZMAError, tarfile.TarError, EOFError) as error:
                results.append({"case": case, "result": "rejected as required", "reason": str(error)})
            else:
                raise AssertionError(description)

        must_reject("truncated XZ footer", encoded[:-4], "Truncated XZ footer was accepted")
        must_reject("trailing compressed garbage", encoded + b"JUNK", "Trailing compressed bytes were ignored")
        damaged_tar = tar_raw[:-1] + b"X"
        must_reject("hidden nonzero decoded tar tail", lzma.compress(damaged_tar, preset=0), "Nonzero hidden tar tail was ignored")
    receipt = {"started_utc": started, "completed_utc": datetime.now(timezone.utc).isoformat(),
               "scope": "One synthetic tiny format/restore fixture and three targeted corruption controls. No production checkpoint or separate full snapshot was created.",
               "production_baseline_constants_changed": False,
               "code": [{"path": "code/" + name, "sha256": sha((ROOT / "code" / name).read_bytes())}
                        for name in (Path(__file__).name, "checkpoint22_lossless_reuse_writer_v8_20261206.py", "checkpoint22_lossless_verify_v1_20261206.py")],
               "cases": results}
    destination = ROOT / "records/CHECKPOINT22_LOSSLESS_TINY_FIXTURE_V1_20261206.json"
    with destination.open("x") as output:
        json.dump(receipt, output, ensure_ascii=False, indent=2)
        output.write("\n")
    assert json.loads(destination.read_bytes()) == receipt
    print(json.dumps({"receipt": str(destination), "sha256": sha(destination.read_bytes()),
                      "cases": results}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
