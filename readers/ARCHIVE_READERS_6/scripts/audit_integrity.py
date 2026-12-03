#!/usr/bin/env python3
"""Verify page inventory, line alignment, immutable source and marker identities."""
from pathlib import Path
import csv,hashlib,json,re,collections,sys
from build_readers import Annotator,MARKS

ROOT=Path(__file__).resolve().parents[1];SOURCE=ROOT.parent/'source'
def rows(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def main():
 records=rows(SOURCE/'records/PAGES.tsv');issues=[];report=[];allmarks=[]
 for r in rows(SOURCE/'MANIFEST.tsv'):
  p=SOURCE/r['file'];b=p.read_bytes()
  if len(b)!=int(r['bytes']) or hashlib.sha256(b).hexdigest()[:16]!=r['sha256 (16)']:issues.append(['SOURCE',r['file'],'manifest mismatch'])
 expected=set()
 for r in records:
  rel=Path(r['cote'])/(r['page']+'.tex');expected.add(str(rel))
  fp=SOURCE/'french'/rel;ep=ROOT/'english_new'/rel
  if not ep.exists():issues.append(['MISSING',r['page'],'English page']);continue
  fb=fp.read_bytes();eb=ep.read_bytes();fr=fb.decode();en=eb.decode()
  fc=len(fr.splitlines());ec=len(en.splitlines())
  if fc!=ec:issues.append(['LINES',r['page'],f'{fc}/{ec}'])
  unchanged=r['state of the English']!='already English' or fb==eb
  if not unchanged:issues.append(['AUTHOR_ENGLISH',r['page'],'bytes changed'])
  expectedurl=f"https://grothendieck.umontpellier.fr/web/viewer.html?file=../{r['cote']}.pdf#page={int(r['scan'])}"
  if r["archive's viewer"]!=expectedurl:issues.append(['URL',r['page'],r["archive's viewer"]])
  pair=[]
  for lang,s in [('fr',fr),('en',en)]:
   a=Annotator(r['page'],lang);a.parse(s);pair.append(a)
   allmarks+=a.marks
   # Lexical counts omit TeX comments. Escaped backslashes are consumed first.
   counts=collections.Counter()
   for line in s.splitlines():
    for token in re.finditer(r'\\(?:[A-Za-z@]+|.)|%',line):
     if token[0]=='%':break
     if token[0][1:] in MARKS:counts[token[0][1:]]+=1
   for k in MARKS:
    if a.counts[k]!=counts[k]:issues.append(['MARK_CENSUS',r['page'],f'{lang} {k}: parser {a.counts[k]} lexical {counts[k]}'])
  if pair[0].counts!=pair[1].counts:issues.append(['MARK_PAIR',r['page'],str([a.counts for a in pair])])
  report.append([r['page'],r['state of the English'],fc,ec,unchanged,hashlib.sha256(fb).hexdigest(),hashlib.sha256(eb).hexdigest()])
 actual={str(p.relative_to(ROOT/'english_new')) for p in (ROOT/'english_new').rglob('*.tex')}
 for p in actual-expected:issues.append(['EXTRA_ENGLISH',p,'not in page inventory'])
 out=ROOT/'qa';out.mkdir(exist_ok=True)
 with (out/'PAGE_INTEGRITY.tsv').open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['page','state','french_lines','english_lines','author_english_unchanged','french_sha256','english_sha256']);w.writerows(report)
 with (out/'SOURCE_MARKS.tsv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['page','language','line','kind','source_id'],delimiter='\t');w.writeheader();w.writerows(allmarks)
 summary={'pages':len(records),'english_files':len(actual),'hunks':len(rows(SOURCE/'changes/HUNKS.tsv')),'states':dict(collections.Counter(r['state of the English'] for r in records)),'issues':issues}
 (out/'INTEGRITY.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2));return bool(issues)

if __name__=='__main__':sys.exit(main())
