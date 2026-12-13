#!/usr/bin/env python3
"""Recover previously opened primary files, without any search-engine access."""
import concurrent.futures
import datetime
import hashlib
import json
from pathlib import Path
import urllib.parse
import urllib.request

CACHE = Path("/tmp/ch04_surface_primaryonly_sources")
RECORDS = Path("/tmp/tome_ch04_post_checkpoint18/surface/records/derivations")
TARGETS = [
 ("yuan_hodge_author.pdf", "https://faculty.bicmr.pku.edu.cn/~yxy/preprints/positivity_hodge_bundle.pdf", "a016c0da5c3b0620fe93736bcacaa158dbc22575069ba1d7f775e381f7f055c1"),
 ("poonen_bertini.pdf", "https://math.mit.edu/~poonen/papers/bertini.pdf", "52bbee7fc56a181b5c745d729a9125e4bfd702a5a860058043874bfba0d17e9d"),
 ("tate_bourbaki_306.pdf", "https://www.numdam.org/item/SB_1964-1966__9__415_0.pdf", "dcc5e2dfbf2ec6d8d9766a018d7789bba76eed26db731929239b73d425a55093"),
 ("ulmer_crm.pdf", "https://arxiv.org/pdf/1203.5573v2", "b88e2916cb28c88e027cac08939cb37cd5efbd5a84bba8b6a9b277e456a199f7"),
 ("yuan_hodge.pdf", "https://arxiv.org/pdf/1808.03960v1", "1115cd76d697893ca62b84b6a814f4cf25de9506600b7322c2cbba138fb211bc"),
 ("gordon_1979.pdf", "https://www.numdam.org/item/CM_1979__38_2_163_0.pdf", "ef85816dd0964aa5a22deb466a4b622a3f88b9f13950238ccb993197e9c95e48"),
 ("milne_2007e.pdf", "https://www.jmilne.org/math/articles/2007e.pdf", "11e61ab4b03bc0f430a1dc884883360d3260b3ec958bbdb8e4eac6469ee574e6"),
 ("yuan_pku_author.html", "https://faculty.bicmr.pku.edu.cn/~yxy/", "981415ccae8b3a2e03ccfe5c3f4c1ab8ad7324ff52a77b51156c29b500a9f7ca"),
 ("yuan_publications.html", "https://faculty.bicmr.pku.edu.cn/~yxy/publications.html", "1353fa42f9436a51275726fd3f17c05670e1423328bcde501a4946879c28be5a"),
 ("yuan_arxiv_abs.html", "https://arxiv.org/abs/1808.03960", "00779593942069fd7c91fba5fb8b20c983b2fee6e04e06d21a79df412c06912a"),
 ("poonen_students.html", "https://math.mit.edu/~poonen/students.html", "1ab25383ba65c517c40b348d6b4ce14c155681e0744901b281ad4efd904235be"),
 ("milne_articles.html", "https://www.jmilne.org/math/articles/index.html", None),
]

class SameHostRedirect(urllib.request.HTTPRedirectHandler):
    def __init__(self, host):
        super().__init__()
        self.host = host
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urllib.parse.urlparse(newurl)
        if parsed.scheme != "https" or parsed.hostname != self.host:
            raise RuntimeError("Cross-host or non-HTTPS redirect rejected before reading: " + newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def fetch(target):
    name, url, expected = target
    record = {"name": name, "url": url, "expected_sha256": expected,
              "requested_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    host = urllib.parse.urlparse(url).hostname
    try:
        opener = urllib.request.build_opener(SameHostRedirect(host))
        req = urllib.request.Request(url, headers={"User-Agent": "Primary-source verification"})
        with opener.open(req, timeout=35) as response:
            final = response.geturl()
            if urllib.parse.urlparse(final).hostname != host:
                raise RuntimeError("Final host rejected before reading")
            record["final_url"] = final
            record["final_host"] = host
            raw = response.read()
        digest = hashlib.sha256(raw).hexdigest()
        record.update({"bytes": len(raw), "sha256": digest,
                       "matches_historical_sha256": expected is not None and digest == expected,
                       "status": "retrieved"})
        return record, raw
    except Exception as exc:
        record.update({"status": "failed", "error": repr(exc)})
        return record, None

CACHE.mkdir(parents=True, exist_ok=True)
RECORDS.mkdir(parents=True, exist_ok=True)
records = []
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    fetched = list(pool.map(fetch, TARGETS))
for record, raw in fetched:
    if raw is not None:
        name = record["name"]
        if record["expected_sha256"] and not record["matches_historical_sha256"]:
            path = CACHE / (Path(name).stem + "_recovered_" + record["sha256"][:12] + Path(name).suffix)
        else:
            path = CACHE / name
        if path.exists() and path.read_bytes() != raw:
            raise FileExistsError("Refusing to overwrite differing source bytes: " + str(path))
        if not path.exists():
            path.write_bytes(raw)
        record["recovered_path"] = str(path)
    records.append(record)
    print(json.dumps(record, sort_keys=True), flush=True)
report = {
    "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "context": "Original /tmp cache was lost at executor restart. Historical openings and hashes remain in immutable ledgers. This is a new direct-primary retrieval, never a reconstruction of historical API responses.",
    "search_engine_calls": 0,
    "historical_discovery_api_raw_responses": "Lost with /tmp; not regenerated or falsely described as recovered",
    "records": records
}
dest = RECORDS / "ch04_surface_primaryonly_source_recovery_v1.json"
payload = (json.dumps(report, indent=2, sort_keys=True) + "\n").encode()
if dest.exists() and dest.read_bytes() != payload:
    raise FileExistsError(str(dest))
if not dest.exists():
    dest.write_bytes(payload)
print(json.dumps({"recovery_report": str(dest), "sha256": hashlib.sha256(payload).hexdigest()}), flush=True)
