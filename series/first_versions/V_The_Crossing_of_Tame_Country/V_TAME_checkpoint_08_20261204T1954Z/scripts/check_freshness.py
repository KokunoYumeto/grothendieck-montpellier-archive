"""Screen authored sections with the unchanged completion checker's word rule.

This mechanical screen does not replace independent semantic editorial review.
"""
from pathlib import Path
import collections, hashlib, json, re, sys

base = Path(__file__).resolve().parents[1]
source = base.parent/'source'
def words(s):
    s = re.sub(r'%[^\n]*', ' ', s)
    s = re.sub(re.escape(chr(92)) + r'[A-Za-z]+\*?', ' ', s)
    s = re.sub(r'\$[^$]*\$', ' ', s)
    return re.findall(r'[^\W\d_]+', s.lower())
grams = collections.defaultdict(list)
count = 0
for directory in ['his_french','his_english']:
    for path in (source/directory).rglob('*.tex'):
        count += 1
        w = words(path.read_text())
        for i in range(len(w)-9):
            grams[' '.join(w[i:i+10])].append(str(path.relative_to(source)))
paths = [Path(p) for p in sys.argv[1:]] or sorted((base/'sections').glob('*.tex'))
results = []
for path in paths:
    if not path.is_absolute():
        path = base/path
    w = words(path.read_text())
    hits = sorted(set(' '.join(w[i:i+10]) for i in range(len(w)-9)) & grams.keys())
    results.append({'section':str(path.relative_to(base)), 'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                    'normalized_words':len(w), 'shared_runs':[{'words':h,'sources':sorted(set(grams[h]))} for h in hits]})
report = {'source_file_count':count, 'rule':'series_done.py words() and N=10', 'sections':results}
(base/'audit/current_freshness.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(results), 'source_files':count, 'hits':[{k:r[k] for k in ['section','shared_runs']} for r in results if r['shared_runs']]},ensure_ascii=False,indent=2))
