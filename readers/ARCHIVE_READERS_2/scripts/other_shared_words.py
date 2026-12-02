import re,json,csv,collections
from pathlib import Path
R=Path('archive_work');O=Path('final_work');cs=set('15 16 53 45 46 48 26 35 97 63 136 120 104 66 71 75 141 143 145 147 150 156-6 162-1 32 36 129'.split());out=collections.defaultdict(list)
def words(s):
 s=s.split('%')[0];s=re.sub(r'\\[A-Za-z]+',' ',s);s=re.sub(r'\b[A-Za-z]+[A-Z]+[a-zA-Z]*\b','',s)
 return set(re.findall(r'(?<![A-Za-zÀ-ÖØ-öø-ÿ])[a-zà-öø-ÿ]{4,}(?![A-Za-zÀ-ÖØ-öø-ÿ])',s))
for p in csv.DictReader((R/'records/PAGES.tsv').open(),delimiter='\t'):
 if p['cote'] not in cs:continue
 f=(R/'french'/p['cote']/(p['page']+'.tex')).read_text().splitlines();e=(O/'english_new'/p['cote']/(p['page']+'.tex')).read_text().splitlines()
 for n,(a,b) in enumerate(zip(f,e),1):
  for w in words(a)&words(b):out[w].append(f"{p['page']}:{n}")
(O/'reports/other_shared_words.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print('Words',len(out))
print(' '.join(sorted(out)))
