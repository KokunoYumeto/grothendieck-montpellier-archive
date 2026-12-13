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



D=B/'records/independent_hot30'
for f in ['DECISIVE_STEPS','NOTATION','HOW_THE_RUN_WORKED']:
 add(('records/' if f=='HOW_THE_RUN_WORKED' else '')+f,'Chapter 8, 8.61–8.75','\n'.join((D/(f+'.md')).read_text().splitlines()[1:]))
add('REPORT','Chapter 8, 8.61–8.75', (D/'READING_NOTES.md').read_text().split('\n',1)[1]+"""

E:BISITE:A.20, section A, lines 293–298. After a general base change an incoming comma inside the cosieve has a terminal object. It need not be a point, as the identity on an interval checked at its last vertex shows. For the fibre formula the terminal object suffices. For the two uses of transport compare E:GALOIS:D.2 and D.7. Each is printed with the improved hypothesis and a separate positive and negative test. E:GALOIS:D.1 needs invariance under isomorphism or quantification over every pullback. Ordered pairs supply the adverse example.

The full builds before adding these fifteen statements had 906 and 921 pages. Their first and final passes had 0 overfull boxes and 0 missing characters. On the initial complete render 59 pages per edition were checked. Following the change to the two counterexamples, 24 per edition were checked again. The final edition builds have 918 and 933 pages. Their logs also have zero overfull boxes, zero missing characters and no unresolved links in the final passes. Visual inspection covered 33 physical pages per edition, including the entire addition. The auxiliary files, labels, PDF annotation targets and all chapter sources were compared. Each PDF has 385 result annotations with 382 distinct destinations. The register has 384 linked source rows. Multiple references and shared numbers account for the different totals. The bibliographic verified marker was supplied on the opened Baker–Richter article and separately checked.
""")
add('OPEN_DECISIONS','GALOIS D and the manuscript register',r"""
The twenty-one items in the separate I-b audit are a line comparison with manuscript evidence. Their coverage is recorded in records/independent_hot30/MANUSCRIPT.tsv. We did not count these a second time as newly placed inventory rows. The 13 decisions correspond to D.1–12 and the distinct earlier source entry BISITE A.20. The qualified and rejected assertions in their original headings are retained in the statement field. Where the indexed heading is negative, the negative status concerns the proposal it rejects, not the proof of the correction. The short converse for p.119 uses the same pointwise unit calculation and is retained in P119.md for explicit insertion on the next pass.
""")
add('TOME_PLAN','Chapter 8, composition and the fibre over a vertex',r"""
8.61–8.75 place all twelve GALOIS D entries and BISITE A.20. The following section records the open question about the finite transitional dimensions. The change-of-coefficients and reconstruction material is assigned to Chapter 9. See records/independent_hot30/MANUSCRIPT.tsv for the twenty-one related manuscript claims.
""")
add('REFEREE','Focused checks of 8.61–8.75',r"""
In the second proof of ce:hot30-section a source component lying over zero may map to a component meeting the other end. The projection then kills the vertical fundamental group, and the given surjection still proves the desired assertion. The text covers this case explicitly. In par:hot30-proper the new comma at an interior point need not be a single object. Its terminal object suffices. The restricted and universal pullback tests have separate hypotheses at prop:hot30-tests. The two distinct readings of manuscript p. 93 are preserved with a reading flag.
""")
print(NOW)
