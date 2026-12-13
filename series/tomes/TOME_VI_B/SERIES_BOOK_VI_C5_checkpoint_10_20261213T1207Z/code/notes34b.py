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




D=B/'records/independent_pathD33'
N=B/'records/rectify34'
for k in ['DECISIVE_STEPS','NOTATION','HOW_THE_RUN_WORKED']:
 add(('records/' if k=='HOW_THE_RUN_WORKED' else '')+k,'Chapter 13, the finite diagram tests','\n'.join((D/(k+'.md')).read_text().splitlines()[1:]))
extra=(N/'COMPARISON.md').read_text()+'\n\n'+(N/'SECOND.md').read_text()
add('REPORT','Bounded diagrams, realizations and smallness',(D/'COMPARISON.md').read_text()+'\n\n'+extra)
add('REFEREE','Checks on rectification and on the independent arguments',extra)
add('OPEN_DECISIONS','Scope of PATHS D.22 at the first placement',"""The index groups six distinct questions and a further implication into one entry. We keep its single row. The positive and negative conclusions already proved have their own statements in Chapter 13. The working formulation of 13.6 includes the comparison under ordinary diagrams. The stronger recognition assertion asks for the same conclusion from the indexed family and the action on transformations alone. At this admission the proof of that assertion is still in separate review, so the whole row remains explicitly open, with only this issue left. The regular bound is taken in the universe of small categories. We distinguish local smallness there from the existence of the diagram theory in the larger universe. No appeal to a large cardinal principle is implicit in the individual criterion.""")
add('DECISIVE_STEPS','A new approach to the remaining recognition question',"""The independent finite-cell construction is being tested in records/independent_bare34. The correction for cycles is in records/test33/TOWER.md with its UTC and SHA-256 receipt. The proposal to first use components of the pseudolimit came from rectify33. The calculation for the automorphism kernel was supplied by root and read back by rectify33. The free-loop classification alone gives surjectivity only up to conjugacy. On an inverse tower the kernel on the target is abelian. Surjectivity on the quotient permits a correcting conjugation in the source. A product of circles with zero derived limit would fail to test that step. Neither this proposed extension nor the second descent proof of the initial-shape assertion in records/independent_IL34/second-initial.tex is used as evidence for the present admission. The two proofs are being checked separately.""")
add('records/HOW_THE_RUN_WORKED','Follow-up calculations for Chapters 12 and 13',"""At 03:09:02 UTC on 11 December the finite-category argument was frozen. The fibration assertion in the subsequent TeX version uses the marked simplicial mapping space over a point in Higher Topos Theory, April 2017, Remark 3.1.3.1, p. 154, Propositions 3.1.3.7 and 3.1.4.1, pp. 157 and 160, and Corollary 3.1.4.4, p. 162. The rest of the current record distinguishes separate re-proofs from targeted checks following an exchange of ideas. At 03:17:02 UTC the boundary test by generating spheres was checked separately after seeing the statement and the existence construction. See records/cube34/SPHERES.md. The computation there uses the connected cover before taking the homotopy exact sequence. The comparison with the other proof agrees, including the disconnected and empty cases. See records/indgroup34/RERUN.log for the group controls. These are work in progress outside the inventory changes of this checkpoint. All checks in these notes are by GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B. None is a human referee report.""")
a=json.loads((N/'FIRST_PASSES.json').read_text())
g=json.loads((B/'build/BUILD_AUDIT.json').read_text())
v=json.loads((N/'PRODUCTION.json').read_text())
assert g['typesetting_log_gate']
parts=[]
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
 e=a['final'][stem];t=g['final'][stem];h=v['reviewed'][stem]
 assert sha(B/(stem+'.pdf'))==t['pdf_sha256']==v['after'][stem]['pdf_sha256']
 parts.append(f"{stem}, {h['length']} pages, {h['count']} rendered pages inspected in sheets. The initial stabilized build had {e['overfull_all']} overfull boxes, {e['overfull_gt_2pt']} over 2 pt, maximum {e['largest_overfull_pt']} pt and {e['missing_characters']} missing characters. Final log, {t['overfull_all']} overfull boxes, {t['overfull_gt_2pt']} over 2 pt, maximum {t['largest_overfull_pt']} pt, {t['missing_characters']} missing characters. Unresolved references or citations in the final log, {t['undefined_references_or_citations']}.")
add('REPORT','Two editions after the additions on slices and rectification','\n\n'.join(parts)+"""

Before inclusion the isolated slice chapter had one 3.29558 pt excess on page 15. Its opening was shortened, inspected and rebuilt cleanly. The isolated rectification chapter gave no excess. In the two complete books every overrun in the initial stabilized logs came from four-digit page numbers in the contents. The physical pages are 51 and 52, one more than the logical number in each log. The recordings of the preceding physical pages were also checked. The page column was widened to 2.65 em and the right margin of the contents to 3.7 em. A replacement pass terminated with signal 9. See INTERRUPTED.json and INTERRUPTED.stdout. A fresh full build completed. Image inspection also showed cramped spacing at sections 10.10 and 13.10. Widening the section number to 3.2 em separated the titles. The supplementary passes check the table and the complete auxiliary file for stability. The two final page images and the pages preceding them were checked at larger scale in addition to the distributed review. See records/rectify34/PRODUCTION.json, FIRST_PASSES.json, PAGES_WIDENED.json, the initial logs, and build/BUILD_AUDIT.json. The 57 labels have the required numbers in both editions. Each has 363 integration marks and 397 annotation instances for 394 different results-library destinations. The quotation and completeness report is kept separately. There are 69 provisional transcription flags. The six added lines concern 157-1 scan 212, 157-3 scans 274 and 276, and 157-4 scans 034, 064 and 013. The transcription was left unchanged.""")

