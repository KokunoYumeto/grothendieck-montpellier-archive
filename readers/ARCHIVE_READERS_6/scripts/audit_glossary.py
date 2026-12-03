#!/usr/bin/env python3
"""Reproducible French/English concordance, not an automatic semantic verdict.

Every archive and family glossary entry has coverage rows, including zero hits.
Literal forms, common inflections, and explicit shorthand patterns are searched
in all supplied French pages; paired English lines remain available for review.
"""
from pathlib import Path
import csv,re,unicodedata

ROOT=Path(__file__).resolve().parents[1];SOURCE=ROOT.parent/'source'

def norm(s):
 return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c)).replace('’',"'")

def forms(label):
 if label.startswith('$=$'):
  return [('same-sign',r'\$\s*=\s*\$'),('barred-m',r'\\(?:bar|overline)\s*(?:\{\s*)?m|\\=\s*\{?m')]
 if label.startswith('abbreviation endings'):
  return [('superscript-abbreviation',r'\b[a-z]+(?:\\?[.$ ]*)\^\s*(?:\{|\\mathrm)*\s*[trn]')]
 cleaned=re.sub(r'\([^()]*\)','',label).strip()
 out=[]
 for value in re.split('[;,]',cleaned):
  value=value.strip()
  if not value:continue
  value=value.split(' -> ')[0]
  escaped=re.escape(norm(value))
  if value.endswith('.'):
   pattern=r'(?<!\w)'+escaped+r'(?!\w)'
  elif re.fullmatch(r'[\wÀ-ÿ’\s\-]+',value):
   pieces=[]
   for token in norm(value).split():
    p=re.escape(token)
    if token.endswith('eau'):p+='x?'
    elif token.endswith(('s','x')):pass
    elif token.endswith('e') and value[-1:] in 'éée':p+='e?s?'
    elif len(token)>3:p+='s?'
    pieces.append(p)
   pattern=r'(?<!\w)'+r'\s+'.join(pieces)+r'(?!\w)'
  else:pattern=escaped
  out.append((value,pattern))
 return out or [(label,re.escape(norm(label)))]

def main():
 entries=[]
 with (SOURCE/'terms/GLOSSARY_EN_ARCHIVE.tsv').open() as f:
  for n,r in enumerate(csv.DictReader(f,delimiter='\t'),2):entries.append((f'archive:{n}',r['french'],r['english'],r['family or cotes']))
 for p in sorted((SOURCE/'terms').glob('glossary_of_family_*.txt')):
  for n,line in enumerate(p.read_text().splitlines(),1):
   if line.startswith('- ') and ' -> ' in line:
    fr,en=line[2:].split(' -> ',1);entries.append((p.name+':'+str(n),fr,en,p.stem))
 patterns={}
 for entry in entries:
  for label,pattern in forms(entry[1]):patterns.setdefault(pattern,[]).append((entry,label))
 records=list(csv.DictReader((SOURCE/'records/PAGES.tsv').open(),delimiter='\t'))
 hits={p:[] for p in patterns}
 compiled={p:re.compile(p,re.I) for p in patterns}
 for record in records:
  fr=(SOURCE/'french'/record['cote']/(record['page']+'.tex')).read_text().splitlines()
  en=(ROOT/'english_new'/record['cote']/(record['page']+'.tex')).read_text().splitlines()
  for line,french in enumerate(fr,1):
   normalized=norm(french)
   for pattern,regex in compiled.items():
    if regex.search(normalized):hits[pattern].append((record['page'],line,french,en[line-1] if line<=len(en) else '',record['state of the English']))
 out=ROOT/'qa';out.mkdir(exist_ok=True)
 with (out/'GLOSSARY_COVERAGE.tsv').open('w',newline='') as f,(out/'GLOSSARY_OCCURRENCES.tsv').open('w',newline='') as g:
  coverage=csv.writer(f,delimiter='\t');occ=csv.writer(g,delimiter='\t')
  coverage.writerow(['rule','french_term','english_rule','scope','searched_form','normalized_regex','paired_line_hits'])
  occ.writerow(['rule','searched_form','page','line','french','english','state','english_rule','scope'])
  for pattern,refs in patterns.items():
   for entry,label in refs:
    rule,fr,en,scope=entry;coverage.writerow([rule,fr,en,scope,label,pattern,len(hits[pattern])])
    for page,line,french,english,state in hits[pattern]:occ.writerow([rule,label,page,line,french,english,state,en,scope])
 print('Entries',len(entries),'distinct patterns',len(patterns),'distinct pattern/line hits',sum(map(len,hits.values())))

if __name__=='__main__':main()
