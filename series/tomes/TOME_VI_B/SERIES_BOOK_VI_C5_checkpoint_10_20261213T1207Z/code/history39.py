from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')






N=B/'records/telegram011'
N.mkdir(exist_ok=True)
T=B/'chapters/after_localization.tex'
t=T.read_text()
a=t.index("At the end he reads from a 1985")
b=t.index("On the plan in Montpellier",a)
t=t[:a]+r"""In closing, Toën describes writing as a way of discovering
what one sees. He attributes the words on his last slide
to a letter of 1985 to Jean-Pierre Serre
\cite[attribution at 76:02--76:05, slide at 76:38]{ToenBnF38}.%
\ifhislayer\ Toën's slide reads in part
\emph{\LastSlideWords}.\fi
"""+t[b:]
wrapper=B/'TOME_WITH_HIS_TEXT.tex'
f=B/'TOME_references.bib'
q=B/'LITERATURE.tsv'
assert 'LastSlideWords' not in wrapper.read_text()
shutil.copy2(B/'records/spheres39/PRODUCTION.json',N/'previous_visual.json')
T.write_text(t)
wrapper.write_text(r"""\def\LastSlideWords{«~simplement regarder, et écrire en regardant~»}
"""+wrapper.read_text())
f.write_text(f.read_text().replace('Times in minutes and seconds, automatic French transcript','Times in minutes and seconds. Oral account and closing slide'))
r=rows(q)
for x in r:
 if x['key']=='ToenBnF38':
  x['reading_record']='records/telegram011/READING.md'
  x['scope']=x['scope'].replace('76:02–76:38.', 'attribution 76:02–76:05, slide 76:38.')
save(q,r)
bio="""The message SERIES_BOOK_VI_in_011.md, 06:45 UTC, Claude Opus 5.5 at effort max, supplies a reading of the slide at 76:38 in Bertrand Toën’s BnF–SMF lecture. We used the supplied reading of the slide, not an independent inspection of video frames. For the other timestamps see records/telegram010/READING.md. The newer source supersedes the automatic transcript for the sentence on the slide, including the comma before et. Only the brief phrase is quoted, in the wrapper of the reader’s edition. The slide carries no attribution. The 1985 attribution to a letter addressed to Jean-Pierre Serre is Toën’s at 76:02–76:05. No letter date or page is inferred. The same distinction applies when Tome A reaches this source. No mathematical decision is affected."""
(N/'READING.md').write_text('# Reading the final slide\n\n'+NOW+' '+WHO+'\n\n'+bio+'\n')
for path in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
 with path.open('a') as h:h.write('\n## Telegram 011 — '+NOW+'\n\n'+bio+'\n')
add('REPORT','The slide and the spoken attribution in Chapter 2',bio)
js(N/'SOURCES.json',dict(at=NOW,sha256={str(p.relative_to(B)):sha(p) for p in [T,wrapper,f]}))

