"""Bounded structural and unchanged ten-word freshness checks of owned sections."""
from pathlib import Path
import collections, hashlib, json, re, sys

base = Path(__file__).resolve().parents[1]
source = base.parent / 'source'

def words(s):
    s = re.sub(r'%[^\n]*', ' ', s)
    s = re.sub(re.escape(chr(92)) + r'[A-Za-z]+\*?', ' ', s)
    s = re.sub(r'\$[^$]*\$', ' ', s)
    return re.findall(r'[^\W\d_]+', s.lower())

grams = collections.defaultdict(set)
count = 0
for directory in ['his_french', 'his_english']:
    for path in (source / directory).rglob('*.tex'):
        count += 1
        w = words(path.read_text())
        for i in range(len(w) - 9):
            grams[' '.join(w[i:i + 10])].add(str(path.relative_to(source)))

bib = '\n'.join(p.read_text() for p in (base / 'sections_support').glob('*.bib'))
bibkeys = set(re.findall(r'@\w+\{([^,]+),', bib))
results = []
for arg in sys.argv[1:]:
    path = Path(arg)
    if not path.is_absolute():
        path = base / path
    txt = path.read_text()
    w = words(txt)
    hits = sorted(set(' '.join(w[i:i + 10]) for i in range(len(w) - 9)) & grams.keys())
    labels = re.findall(r'\\label\{([^}]+)\}', txt)
    cites = set()
    for group in re.findall(r'\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}', txt):
        cites.update(x.strip() for x in group.split(','))
    starts = collections.Counter(re.findall(r'\\begin\{([^}]+)\}', txt))
    ends = collections.Counter(re.findall(r'\\end\{([^}]+)\}', txt))
    results.append({
        'section': str(path.relative_to(base)),
        'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
        'normalized_words': len(w),
        'shared_runs': [{'words': h, 'sources': sorted(grams[h])} for h in hits],
        'duplicate_labels': [x for x,c in collections.Counter(labels).items() if c > 1],
        'environment_balance': dict(starts - ends) | {k: -v for k,v in (ends - starts).items()},
        'missing_bibkeys': sorted(cites - bibkeys),
        'malformed_mathrel': re.findall(r'\\mathrel\s*\\[A-Za-z]+', txt),
    })

report = {'source_file_count': count, 'word_rule': 'unchanged series_done.py N=10', 'sections': results}
out = base / 'audit/forms_collar_sections_check.json'
out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(report, ensure_ascii=False, indent=2))
