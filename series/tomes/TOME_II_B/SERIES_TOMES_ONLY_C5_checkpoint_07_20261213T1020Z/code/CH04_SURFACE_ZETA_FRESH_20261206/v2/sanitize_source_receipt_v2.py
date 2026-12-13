#!/usr/bin/env python3
"""Create a closed-whitelist citation receipt and an explicit V2 retention census.

Reads the frozen V1 only. Writes exclusively in this fresh V2 directory.
No raw sourceMetadata string or unverified search-result title is copied.
"""
import datetime
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[1]
V1 = WORKSPACE / "offline_exact_20261206/fresh_surface_zeta_20261206T2319Z"
BAD = V1 / "receipts/source_opening_receipts.json"
EXPECTED_BAD_BYTES = 140491
EXPECTED_BAD_SHA256 = "4846af0b4b73ec2929b2e37a3bca6fbd8842681465c96a9c61eaefe04d42ff39"
EXPECTED_V1_CENSUS_SHA256 = "3883f357f1577873c73d893abcffaab9f578be869b2d9ac62c5d4443354c208c"
SAFE_FILE = HERE / "source_opening_receipts_sanitized_v2.json"
CORRECTION_FILE = HERE / "retention_correction_v2.json"
CENSUS_FILE = HERE / "intended_retention_census_v2.json"
CHECKSUM_FILE = HERE / "intended_retention_census_v2.sha256"
for output in (SAFE_FILE, CORRECTION_FILE, CENSUS_FILE, CHECKSUM_FILE):
    if output.exists():
        raise RuntimeError("Refusing to overwrite an existing V2 output: " + str(output))

def sha(data):
    return hashlib.sha256(data).hexdigest()

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def write_json_exclusive(path, value):
    with path.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

started = now()
raw = BAD.read_bytes()
if len(raw) != EXPECTED_BAD_BYTES or sha(raw) != EXPECTED_BAD_SHA256:
    raise AssertionError("The frozen excluded V1 source receipt changed")
original = json.loads(raw)
v1_manifest_raw = (V1 / "receipts/staging_census.json").read_bytes()
if sha(v1_manifest_raw) != EXPECTED_V1_CENSUS_SHA256:
    raise AssertionError("The original V1 census changed")
v1_manifest = json.loads(v1_manifest_raw)
for entry in v1_manifest["files"]:
    data = (V1 / entry["path"]).read_bytes()
    if len(data) != entry["bytes"] or sha(data) != entry["sha256"]:
        raise AssertionError("V1 payload mismatch: " + entry["path"])

TIME_VALUE = (
    r"(?:\d{4}-\d{2}-\d{2}(?:[ T]\d{2}:\d{2}:\d{2}(?:\.\d+)?"
    r"(?:Z| UTC|[+-]\d{2}:?\d{2})?)?"
    r"|today|yesterday|\d+(?:\.\d+)? "
    r"(?:seconds?|minutes?|hours?|days?|weeks?|months?|years?) ago)"
)
MIME_WHITELIST = {
    "text/html", "application/pdf", "text/plain", "application/json",
    "application/xml", "text/xml", "application/xhtml+xml",
    "application/octet-stream"
}
OPERATION_WHITELIST = {"open", "click", "find", "screenshot"}
ENTRY_FIELDS = {
    "title", "url", "reference", "publicationTimestamp",
    "crawlTimestamp", "contentType", "directOperation"
}
OPERATION_FIELDS = {"name", "ref_id", "lineno", "id", "pageno"}
KNOWN_PAPER_TITLES = {
    "https://www.numdam.org/item/10.5802/jtnb.810.pdf":
        "The probability that a complete intersection is smooth",
    "https://arxiv.org/pdf/1003.5222":
        "The probability that a complete intersection is smooth",
    "https://arxiv.org/abs/1003.5222":
        "The probability that a complete intersection is smooth",
    "https://math.mit.edu/~poonen/papers/bertini.pdf":
        "Bertini theorems over finite fields",
}
def valid_url(value):
    if not isinstance(value, str) or len(value) > 2048 or re.search(r"\s", value):
        return None
    parsed = urlparse(value)
    return value if parsed.scheme in {"http", "https"} and parsed.netloc else None

def valid_reference(value):
    if isinstance(value, str) and re.fullmatch(r"turn[A-Za-z0-9]+", value):
        return value
    return None

def parse_time(label, metadata):
    found = re.search(
        r"\b" + re.escape(label) + r":\s*(" + TIME_VALUE + r")(?=[;\]\s]|$)",
        metadata
    )
    return found.group(1) if found else None

def parse_content_type(metadata):
    found = re.search(r"\bContent type:\s*([A-Za-z0-9.+-]+/[A-Za-z0-9.+-]+)(?=[;\]\s]|$)", metadata)
    value = found.group(1) if found else None
    return value if value in MIME_WHITELIST else None

def parse_operation(metadata, fallback):
    found = re.search(r"\bSource:\s*(open|click|find|screenshot)\(", metadata)
    args = {}
    name = None
    if found:
        name = found.group(1)
        try:
            candidate, end = json.JSONDecoder().raw_decode(metadata[found.end():])
            suffix = metadata[found.end() + end:]
            if not isinstance(candidate, dict) or not suffix.startswith(")"):
                raise ValueError("Invalid closed Source call")
            args = candidate
        except (ValueError, json.JSONDecodeError):
            args = {}
    elif fallback in OPERATION_WHITELIST:
        name = fallback
    if name is None:
        return None
    clean = {"name": name}
    ref = args.get("ref_id")
    if valid_reference(ref) or valid_url(ref):
        clean["ref_id"] = ref
    for key in ("lineno", "id", "pageno"):
        value = args.get(key)
        if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
            clean[key] = value
        elif key in args and value is None:
            clean[key] = None
    if set(clean) - OPERATION_FIELDS:
        raise AssertionError("Unexpected operation field")
    return clean

def trusted_title(header, url):
    if url in KNOWN_PAPER_TITLES:
        return KNOWN_PAPER_TITLES[url]
    if not url or urlparse(url).netloc != "stacks.math.columbia.edu":
        return None
    value = header.get("titleAndURL")
    if not isinstance(value, str):
        return None
    suffix = " (" + url + ")"
    if not value.endswith(suffix):
        return None
    title = value[:-len(suffix)]
    # Only recognized Stacks heading forms qualify. Search excerpts, formulas,
    # and all ambiguous external headings receive a null title.
    if len(title) > 240 or any(ch in title for ch in ("\n", "\r", "\\", "$", "<", ">")):
        return None
    if not re.fullmatch(
        r"(?:Section|Lemma|Proposition|Definition|Remark|Theorem|Example|Exercise|Situation|"
        r"Remark|Notation) \d+(?:\.\d+)* \([0-9A-Z]{4}\)"
        r"(?:: [A-Za-z0-9 ,.'’/()–—:-]+)?[–—-]The Stacks project",
        title
    ):
        return None
    return title

def sanitize_header(header):
    metadata = header.get("sourceMetadata")
    metadata = metadata if isinstance(metadata, str) else ""
    url = valid_url(header.get("url"))
    result = {
        "title": trusted_title(header, url),
        "url": url,
        "reference": valid_reference(header.get("reference")),
        "publicationTimestamp": parse_time("Published", metadata),
        "crawlTimestamp": parse_time("Crawled", metadata),
        "contentType": parse_content_type(metadata),
        "directOperation": parse_operation(metadata, header.get("directOperation")),
    }
    if set(result) != ENTRY_FIELDS:
        raise AssertionError("Citation entry escaped the closed field whitelist")
    return result

# A concrete regression control: trailing source prose cannot enter metadata.
synthetic = {
    "titleAndURL": "A source passage containing unverified mathematics",
    "url": "https://example.invalid/a.pdf",
    "reference": "turn1search0",
    "sourceMetadata": (
        'Published: 2012-01-02; Crawled: today; Content type: application/pdf; '
        'Source: open({"ref_id":"https://example.invalid/a.pdf","lineno":7}); '
        'EXTERNAL_SENTINEL prose and a formula c_2=17.'
    ),
    "directOperation": "open",
}
synthetic_clean = sanitize_header(synthetic)
if "EXTERNAL_SENTINEL" in json.dumps(synthetic_clean) or synthetic_clean["title"] is not None:
    raise AssertionError("Synthetic source prose was retained")
if synthetic_clean["publicationTimestamp"] != "2012-01-02":
    raise AssertionError("Publication timestamp parsing failed")
if synthetic_clean["directOperation"] != {"name": "open", "ref_id": "https://example.invalid/a.pdf", "lineno": 7}:
    raise AssertionError("Closed operation parsing failed")

groups = []
for response in original["rawResponses"]:
    groups.append({
        "originalMemoryKey": response["memoryKey"],
        "citations": [sanitize_header(header) for header in response["sourceHeaders"]]
    })
all_entries = [entry for group in groups for entry in group["citations"]]
if len(groups) != 23 or len(all_entries) != 196:
    raise AssertionError("Original source/header counts changed")
if any(set(entry) != ENTRY_FIELDS for entry in all_entries):
    raise AssertionError("Unexpected citation field")
metadata_fields_removed = sum(
    "sourceMetadata" in header
    for response in original["rawResponses"]
    for header in response["sourceHeaders"]
)
safe = {
    "version": 2,
    "createdUTC": now(),
    "scope": "Closed-whitelist citation metadata only. Unverified or excerpt-like titles are null.",
    "originalReceipt": {
        "workspaceRelativePath": BAD.relative_to(WORKSPACE).as_posix(),
        "bytes": len(raw),
        "sha256": sha(raw),
        "sourceResponseCount": len(groups),
        "sourceHeaderCount": len(all_entries),
        "retentionStatus": "EXCLUDED_EXTERNAL_SOURCE_EXTRACTS"
    },
    "allowedCitationFields": sorted(ENTRY_FIELDS),
    "timestampSemantics": "Publication/crawl values are parsed source metadata, including relative ages; they are not invented retrieval clocks.",
    "directOperationSemantics": "Only operation name, ref_id, lineno, id and pageno are allowed. Search text, find patterns and source prose are omitted.",
    "recognizedTitlesRetained": sum(entry["title"] is not None for entry in all_entries),
    "ambiguousTitlesOmitted": sum(entry["title"] is None for entry in all_entries),
    "removedMetadataFieldCount": metadata_fields_removed,
    "groups": groups
}
write_json_exclusive(SAFE_FILE, safe)
correction = {
    "version": 2,
    "createdUTC": now(),
    "classification": "Source-copy retention correction; no mathematical alteration.",
    "fault": "The original source receipt's metadata fields, and several apparent title fields, retained external search snippets or formulas.",
    "action": "Remove all free-form metadata fields; retain only parsed closed-whitelist metadata and recognized citation titles.",
    "immutableV1Status": "All original V1 files remain byte-for-byte unchanged, including the excluded receipt and prior census.",
    "packageRule": "Do not copy the V1 source receipt into any ZIP. Use the V2 intended-retention allowlist; do not copy the complete V1 directory recursively.",
    "excludedSourceReceipt": {
        "workspaceRelativePath": BAD.relative_to(WORKSPACE).as_posix(),
        "bytes": EXPECTED_BAD_BYTES,
        "sha256": EXPECTED_BAD_SHA256,
        "reason": "Contains external source extracts; retained on disk solely as immutable V1 provenance, excluded from intended retained deliverables."
    },
    "originalV1CensusSHA256": EXPECTED_V1_CENSUS_SHA256,
    "originalResponseCount": len(groups),
    "originalHeaderCount": len(all_entries),
    "sanitizedReceipt": {
        "workspaceRelativePath": SAFE_FILE.relative_to(WORKSPACE).as_posix(),
        "bytes": SAFE_FILE.stat().st_size,
        "sha256": sha(SAFE_FILE.read_bytes())
    },
    "sanitizer": {
        "workspaceRelativePath": Path(__file__).resolve().relative_to(WORKSPACE).as_posix(),
        "sha256": sha(Path(__file__).read_bytes())
    },
    "regressionControl": "PASS: synthetic trailing prose and formula absent; publication timestamp and closed operation metadata retained."
}
write_json_exclusive(CORRECTION_FILE, correction)

retained = []
v1_files = sorted(p for p in V1.rglob("*") if p.is_file())
if len(v1_files) != 43:
    raise AssertionError("Unexpected V1 file inventory")
for path in v1_files + sorted(p for p in HERE.rglob("*") if p.is_file()):
    if path == BAD:
        continue
    if path.is_symlink():
        raise AssertionError("Unexpected symlink")
    data = path.read_bytes()
    retained.append({
        "workspaceRelativePath": path.relative_to(WORKSPACE).as_posix(),
        "bytes": len(data),
        "sha256": sha(data),
        "provenance": "unchanged V1 own-work/provenance artifact" if path.is_relative_to(V1) else "new V2 source-retention correction artifact"
    })
retained.sort(key=lambda entry: entry["workspaceRelativePath"])
census = {
    "version": 2,
    "status": "FROZEN_INTENDED_RETENTION_ALLOWLIST",
    "createdUTC": now(),
    "workspaceRoot": str(WORKSPACE),
    "v1Root": str(V1),
    "v2Root": str(HERE),
    "retentionRule": "Only listed payload files plus this census and its checksum are intended for retention. The excluded source receipt must not be copied into a ZIP or delivery package.",
    "allEarlierOwnWorkFilesAndCensusesRetained": True,
    "retainedV1FileCount": sum(entry["provenance"].startswith("unchanged V1") for entry in retained),
    "retainedV1Bytes": sum(entry["bytes"] for entry in retained if entry["provenance"].startswith("unchanged V1")),
    "retainedPayloadFileCount": len(retained),
    "retainedPayloadBytes": sum(entry["bytes"] for entry in retained),
    "excluded": [{
        "workspaceRelativePath": BAD.relative_to(WORKSPACE).as_posix(),
        "bytes": EXPECTED_BAD_BYTES,
        "sha256": EXPECTED_BAD_SHA256,
        "classification": "external source extracts",
        "originalResponseCount": len(groups),
        "originalHeaderCount": len(all_entries),
        "packageStatus": "DO_NOT_COPY_INTO_ANY_ZIP"
    }],
    "selfExcludedButIntendedToRetain": [
        CENSUS_FILE.relative_to(WORKSPACE).as_posix(),
        CHECKSUM_FILE.relative_to(WORKSPACE).as_posix()
    ],
    "files": retained
}
write_json_exclusive(CENSUS_FILE, census)
census_hash = sha(CENSUS_FILE.read_bytes())
with CHECKSUM_FILE.open("x", encoding="ascii") as handle:
    handle.write(census_hash + "  " + CENSUS_FILE.name + "\n")
# Prove the fault correction did not mutate the frozen original.
if sha(BAD.read_bytes()) != EXPECTED_BAD_SHA256:
    raise AssertionError("Excluded V1 receipt changed during correction")
if sha((V1 / "receipts/staging_census.json").read_bytes()) != EXPECTED_V1_CENSUS_SHA256:
    raise AssertionError("V1 census changed during correction")

summary = {
    "status": "PASS",
    "startedUTC": started,
    "completedUTC": now(),
    "v2Root": str(HERE),
    "removedFreeFormMetadataFields": metadata_fields_removed,
    "recognizedTitlesRetained": safe["recognizedTitlesRetained"],
    "ambiguousTitlesOmitted": safe["ambiguousTitlesOmitted"],
    "retainedV1FileCount": census["retainedV1FileCount"],
    "retainedV1Bytes": census["retainedV1Bytes"],
    "retainedPayloadFileCount": len(retained),
    "retainedPayloadBytes": census["retainedPayloadBytes"],
    "completeIntendedRetentionFileCount": len(retained) + 2,
    "completeIntendedRetentionBytes": census["retainedPayloadBytes"] + CENSUS_FILE.stat().st_size + CHECKSUM_FILE.stat().st_size,
    "excluded": census["excluded"],
    "newFiles": [{
        "path": str(path),
        "bytes": path.stat().st_size,
        "sha256": sha(path.read_bytes())
    } for path in (Path(__file__).resolve(), SAFE_FILE, CORRECTION_FILE, CENSUS_FILE, CHECKSUM_FILE)]
}
print(json.dumps(summary, ensure_ascii=False, indent=2))
