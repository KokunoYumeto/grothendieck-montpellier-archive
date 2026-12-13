"""Verify edition files, identify target pages and render selected single pages into temporary space.
Run with argument C2_production36, C2_production36b etc. Use --sign with one or more inspected page numbers to record hashes after review, plus findings on stdin."""
from pathlib import Path
import sys,hashlib,json,subprocess,datetime,tempfile,fitz
P=Path(__file__).resolve().parent.parent/sys.argv[1]
js=json.loads((P/'TOME.json').read_text())
pdf=P/'TOME.pdf'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
assert sha(pdf)==js['sha256']
def readall():
 with fitz.open(pdf) as doc:
  assert len(doc)==js['pages']
  for title,n in js['end_chapters']:print(n,title)
  n0=js['end_chapters'][3][1]-1
  for i in range(max(1,n0-5),len(doc)):
   page=doc[i];s=' '.join(page.get_text().split())
   if any(term in s.lower() for term in ['reading the three','several replacements','flat presentation','scalar comparison in','proposition 34.16','lemma 35.11','the pure relative','the six-object','five-object example','the bottom homology','direct sum of bounded below','chapter 36','truncations and the converse','arbitrary fundamental groups']):
    print(i+1,s[:160])
if len(sys.argv)==2:readall()
assert [p for img in js['images'] if 'sample' not in img for p in range(img['start'],img['end']+1)]==list(range(1,js['pages']+1))
files=[('TOME.pdf',f"1–{js['pages']}",js['sha256'])]
for ext in ['json','log','labels.tsv','edges.tsv']:
 name='TOME.'+ext
 if (P/name).exists():files.append((name,'Build record',sha(P/name)))
sample=[]
for q in js['images']:
 assert sha(P/q['file'])==q['sha256']
 if 'sample' in q:
  pages=', '.join(map(str,q['sample']))
  sample+=q['sample']
 else:pages=f"{q['start']}–{q['end']}"
 files.append((q['file'],pages,q['sha256']))
if len(sys.argv)==2:
 print('Manifest verified',len(js['images']),js['pages'],len(sample),js['sha256'])
 print('bad_log, overfull, missing_labels, no_text, violations')
 for k in ['bad_log','overfull','missing_labels','no_text','violations']:print(k,js.get(k,[])[:5])
 sys.exit()
sign=sys.argv[2]=='--sign'
digits=list(map(int,sys.argv[3:] if sign else sys.argv[2:]))
if not sign:
 d=Path(tempfile.mkdtemp(prefix='cc0_')); print(d)
direct=[]
for n in digits:
 data=subprocess.check_output(['pdftoppm','-f',str(n),'-l',str(n),'-r','108','-singlefile','-png',str(pdf)])
 direct.append((n,hashlib.sha256(data).hexdigest()))
 if not sign:(d/f'{n}.png').write_bytes(data)
if sign:
 findings=sys.stdin.read().strip()
 assert len(findings)>100
 lines=['# Visual review of the CC0 edition', '', 'Signed electronically by GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, worker blind31. Recorded '+datetime.datetime.now(datetime.timezone.utc).isoformat()+'. The attribution follows records/HOW_THE_RUN_WORKED.md. This is an AI review. The reviewer contributed to material in Chapters 32, 34 and 35.', '', '## Edition and coverage', '', f"All {js['pages']:,} physical pages of {P.name}/TOME.pdf were inspected on thumbnail sheets. I inspected the {len(set(sample))} detail-sheet pages at larger scale and {len(direct)} individual pages in full-page 108 dpi renders. Counting overlaps, {len(set(sample+digits))} distinct pages received larger inspection. The remaining {js['pages']-len(set(sample+digits)):,} pages were seen on thumbnails alone. Numbering starts with the title page.", '', 'The PDF and all supplied image digests match TOME.json. The all-page sheets give consecutive and exhaustive ranges. The single-page digests below were regenerated with the same Poppler rendering command after review. The procedure is in records/C2_LATE_FLAGS/visual.py.', '', '| File | Physical pages | SHA-256 |','|---|---|---|']
 lines+=['| '+f+' | '+str(p)+' | '+sha+' |' for f,p,sha in files]
 lines+=['','## Individual pages','','| Physical page | PNG SHA-256 |','|---|---|']
 lines+=['| '+str(n)+' | '+sh+' |' for n,sh in direct]
 lines+=['','## Findings','',findings,'','This inspection addresses visible composition, legibility on the selected pages and layout anomalies. It does not establish correctness of every glyph, link or mathematical assertion.','']
 (P/'VISUAL_CC0.md').write_text('\n'.join(lines))
 print('Signed',P,len(set(sample+digits)),'distinct larger pages')
