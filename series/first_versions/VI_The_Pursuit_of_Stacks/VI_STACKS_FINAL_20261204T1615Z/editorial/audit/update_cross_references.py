"""Apply reviewed secondary archive placements without changing the readings."""
from pathlib import Path
import csv
w=Path('work')
def table(f):
 with f.open() as t:return list(csv.DictReader(t,delimiter='\t'))
r={}
def enter(c,ns,position):
 for n in ns:r[(c,n)]=position
enter('135',[13],'sec:picard-stacks')
enter('134-2',range(44,49),'sec:locally-constant-stacks')
enter('134-2',[129,146,147],'sec:crossed-modules')
enter('134-2',[69,133,134],'sec:stratified-types')
enter('134-2',[81,88],'sec:locally-constant-stacks')
enter('134-2',[84],'sec:coherators')
enter('134-2',[116],'sec:integral-schematization')
enter('134-2',[118,119,120,121],'sec:coherators')
enter('134-2',[142,143,144,182,183,184,185],'sec:stratified-types')
enter('157-3',[90,91,102,103,104,105,106,107,109],'sec:proper-smooth-functors')
enter('157-3',range(167,172),'sec:integrating-categorical-diagrams')
enter('157-3',[353,355],'sec:stratified-types')
enter('157-4',[44,45,46,47,48,49,50,51,82],'sec:derived-kan')
enter('157-4',[125,126],'sec:accessibility')
enter('158',[70,71,73],'sec:recollement')
source='work/editorial/chapters'
import re
for sel in ['alg-B2','alg-B4','alg-B5']:
 s=Path(source,sel+'.tex').read_text();target=re.findall(r'\\label\{(sec:[^}]+)\}',s)[0]
 for rang in re.findall(r'\\arch\{134-3\}\{([^}]+)\}',s):
  for a,b in re.findall(r'(\d+)(?:\s*[-–]+\s*(\d+))?',rang):
   for n in range(int(a),int(b or a)+1):
    if n in {*range(25,32),*range(64,90)}:enter('134-3',[n],target)
for row in table(w/'editorial/audit/PAGE_LABEL_CHANGES_D33_D58.tsv'):
 enter(row['cote'],[int(row['scan'])],row['additional_source_bearing_label'])
for c in set(k[0] for k in r):
 p=w/'records'/(c+'.tsv');data=table(p)
 for row in data:
  n=int(row['page_file'].split('scan')[1][:-4]);val=r.get((c,n));prior=row['section_or_why']
  if val and val not in prior.split('; '):row['section_or_why']=prior+'; '+val
 with p.open('w') as f:
  writer=csv.DictWriter(f,data[0].keys(),delimiter='\t',lineterminator='\n');writer.writeheader();writer.writerows(data)
print(len(r),'physical placements considered')
