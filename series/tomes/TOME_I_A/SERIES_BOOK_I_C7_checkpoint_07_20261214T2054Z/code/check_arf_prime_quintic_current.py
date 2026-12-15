#!/usr/bin/env python3
"""One actual source-aware rerun of the retained finite controls in C7."""
from pathlib import Path
import runpy, datetime, hashlib, json
w = Path(__file__).resolve().parents[1]
source = w / "records/C6_arf_prime_quintic_checks.py"
f = runpy.run_path(str(source))
result = {
    "credit": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
    "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "scope": "Actual C7 root rerun after reading the complete retained proofs; source-aware finite controls, not universal proofs.",
    "program_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "arf_and_witt": f["arf_controls"](),
    "ideal_arithmetic": f["ideal_arithmetic_controls"](),
    "quintics": f["quintic_controls"](),
    "status": "all assertions passed",
}
output = w / "records/C7_arf_prime_quintic_checks_output.json"
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
