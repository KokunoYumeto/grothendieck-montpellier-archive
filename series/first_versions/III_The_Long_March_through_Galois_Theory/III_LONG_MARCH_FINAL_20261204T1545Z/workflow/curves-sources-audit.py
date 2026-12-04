import csv,re,collections,itertools
from pathlib import Path
t=lambda name:list(csv.DictReader(open('deliver/'+name+'.tsv'),delimiter='\t'))
sr={r['section']:r for r in t('SOURCES')}; mm=collections.defaultdict(lambda:collections.defaultdict(list))
for r in t('READING'):
 s=r['section_or_why'];c=r['cote']
 if s not in sr:continue
 p=int(re.search(r'scan(\d+)',r['page_file'])[1]);a=sr[s]['cotes_scans'];listed=set()
 for m in re.finditer(r'(?<![\d-])'+c+r'\s*[/：:]\s*(\d{2,3}(?:\s*[-–—]\s*\d{2,3})?(?:,\s*\d{2,3}(?:\s*[-–—]\s*\d{2,3})?)*)',a):
  for z in m[1].split(','):
   n=list(map(int,re.findall(r'\d+',z)));listed.update(range(n[0],n[-1]+1))
 if p not in listed:mm[s][c].append(p)
for s,m in mm.items():
 compact=lambda l:','.join(str(a[0])+(('–'+str(a[-1])) if len(a)>1 else '') for k,g in itertools.groupby(enumerate(sorted(l)),lambda z:z[1]-z[0]) for a in [[p for j,p in g]])
 print(s,' '.join(c+'/'+compact(a) for c,a in m.items()))
print('Divergent',sum(sum(len(v) for v in m.values()) for m in mm.values()))
print('Field missing source IDs', sorted(set(re.findall(r'\d{4}\.\d{5}',Path('source/field/HEXAGON.tsv').read_text()))-set(re.findall(r'\d{4}\.\d{5}',Path('deliver/FIELD.tsv').read_text()))))
