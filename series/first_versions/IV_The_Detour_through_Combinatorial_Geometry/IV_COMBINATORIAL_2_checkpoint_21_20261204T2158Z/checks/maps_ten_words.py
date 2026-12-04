"""Run the mandated unmodified ten-word normalizer on authored unit files."""
from pathlib import Path
import re, sys, hashlib

root = Path(__file__).resolve().parents[2]
def words(text):
    text = re.sub(r'%[^\n]*', ' ', text)
    text = re.sub(re.escape('\\') + r'[A-Za-z]+\*?', ' ', text)
    text = re.sub(r'\$[^$]*\$', ' ', text)
    return re.findall(r'[^\W\d_]+', text.lower())

paths = [Path(p).resolve() for p in sys.argv[1:]]
assert paths, 'Pass one or more authored source paths.'
authored = '\n'.join(p.read_text() for p in paths)
w = words(authored)
grams = {' '.join(w[i:i+10]) for i in range(len(w)-9)}
hits = []
for language in ('his_french','his_english'):
    for page in (root/'source'/language).rglob('*.tex'):
        v = words(page.read_text(errors='replace'))
        overlap = grams.intersection(' '.join(v[i:i+10]) for i in range(len(v)-9))
        if overlap:
            hits.append((str(page.relative_to(root/'source')), sorted(overlap)))
for hit in hits:
    print(hit)
print('Ten-word matches:', len(hits))
for p in paths:
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
raise SystemExit(bool(hits))
