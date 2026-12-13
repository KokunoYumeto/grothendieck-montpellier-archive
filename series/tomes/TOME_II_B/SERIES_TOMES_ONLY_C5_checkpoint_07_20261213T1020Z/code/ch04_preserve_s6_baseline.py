"""Preserve the accepted first Chapter 4 section build before adding incidence."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil
R = Path(__file__).resolve().parents[1]
out = R / 'records/layout/ch04_incidence'
out.mkdir(exist_ok=False)
base = R / 'records/history/ch04_before_incidence_build'
base.mkdir(exist_ok=False)
expected = {
    'TOME': 'a89aa2ee337a650eb54809007120892ec89f30e73327535f1f2147cfdf80dc6f',
    'TOME_WITH_HIS_TEXT': '354c8893dcdf40743169b71f87cc1e872100520d91675349fd48c356482bb948',
}
receipt = {'utc': datetime.now(timezone.utc).isoformat(), 'editions': {}}
for name, wanted in expected.items():
    pdf = R / (name + '.pdf')
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    assert digest == wanted, (name, digest)
    for extension in ['pdf', 'aux', 'log', 'bbl']:
        path = R / (name + '.' + extension)
        shutil.copy2(path, base / path.name)
    receipt['editions'][name] = {'sha256': digest, 'baseline_pdf': str((base / pdf.name).relative_to(R))}
shutil.copy2(R / 'records/BUILD_REPORT.json', out / 'PREVIOUS_BUILD_REPORT.json')
(out / 'BASELINE.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
