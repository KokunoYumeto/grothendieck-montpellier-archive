from pathlib import Path
import csv,hashlib
p=Path('/workspace/scratch/177ff9398e5b/CAMP_WORK');r=p/'records'
who='GPT-6 Astra Pro /root/read_documents; inherited setting';date='2026-12-04';sec='sec:trace-forms'
def append(name,header,rows):
 f=r/name
 old=list(csv.reader(f.open(),delimiter='\t')) if f.exists() else [header]
 keys={tuple(x[:2]) for x in old[1:]}
 new=[x for x in rows if tuple(x[:2]) not in keys]
 with f.open('a' if f.exists() else 'w') as out:
  w=csv.writer(out,delimiter='\t',lineterminator='\n')
  if not f.exists():w.writerow(header)
  w.writerows(new)
 print(name,'added',len(new))
# All strings below were authored after the actual paired-page and source readings.
append('LITERATURE_ROOT_ADDITIONS.tsv',['work','statement_used','section','where_read'],[
 ['Serre, J.-P. (1994). Algèbre et géométrie. Annuaire du Collège de France 1993–1994, 91–99.','Sections 2.2–3.4, printed pp94–97: general sextic resolvent and rank-six trace criterion/counterexample. Full report text and these four original pages read; classification is reported without its complete proof.',sec,'https://www.college-de-france.fr/sites/default/files/media/document/2023-03/1993-1994_serre.pdf; WEB_SOURCES_DOCUMENTS/Serre1994_Cours.pdf; SHA7fc9c20c6325ab95b78b746307ffdb55d74253d960c37545888d421bf97fe886'],
 ['Elman, R., Karpenko, N., and Merkurjev, A. (2008). The algebraic and geometric theory of quadratic forms.','Pfister isotropy: Proposition9.8/Corollary9.10 p54; Subform Theorem22.5 p94 and complete supporting Representation Theorem17.12 pp73–74 and Similarity Theorem20.16 pp86–87; direct quadric counterexample calculation.',sec,'WEB_SOURCES_DOCUMENTS/EKM2008Quadratic.pdf; complete specified proofs read, plus Proposition6.1/Corollaries6.2–6.3 and Section17 through17.13; earlier transfer/residue theorems are identified classical inputs.']])
f=r/'FIELD_ROOT.tsv';rows=list(csv.reader(f.open(),delimiter='\t'))
for x in rows:
 if x[0]=='GaribaldiMerkurjevSerre2003doi10.1090/ulect/028':
  x[3]='Use no unread book proof; resolve the historical sextic question from Serre1994 instead'
  x[5]='Publisher contents checked; full book unavailable. General formula is in public Serre1994 Section3.3, and rank-six counterexample in3.4(iv), with classification stated rather than fully proved there. The book is not claimed read.'
newfield=[
 ['Serre1994Cours','1994','Published course report; statements and example checked; classification proof not reproduced','Include general sextic identity and reported classical rank-six counterexample',sec,'All nine report pages read as text; printed94–97 visually inspected. Exact formula independently expanded using reflection detection. Pfister/subform calculation checked from EKM; existence as an étale trace form retains the report-only proof scope.'],
 ['ElmanKarpenkoMerkurjev2008 / trace counterexample','2008','Published classical textbook; specified proofs independently read','Include Pfister isotropy and subform theorem as classical inputs',sec,'Full9.8–9.10,17.3–17.13,20.14–20.16 and22.1–22.5 proofs read. With a=b=1, a split8<1> over Q(phi) would contain phi and force7 to be three rational squares, excluded modulo8.']]
for x in newfield:
 if not any(z[0]==x[0] for z in rows):rows.append(x)
with f.open('w') as out:csv.writer(out,delimiter='\t',lineterminator='\n').writerows(rows)
f=r/'SOURCES_ROOT.tsv';rows=list(csv.reader(f.open(),delimiter='\t'))
for x in rows:
 if x[0]==sec and 'Serre1994' not in x[2]:x[2]+=' Serre1994 printed94–97 text and images, reported classification scope explicit; EKM2008 Corollary9.10 p54 and Theorem22.5 p94 with full representation/similarity proof chain independently reread.'
with f.open('w') as out:csv.writer(out,delimiter='\t',lineterminator='\n').writerows(rows)
append('RESULTS_ROOT_AUDITED_ADDITIONS.tsv',['id','statement','status','paper','identifier','theorem','section','key_step'],[
 ['SERRE1994:3.3-3.4','The sextic outer resolvent has GW class lambda3(q)−<1,2>lambda2(q)+<1,1,2>q−<1,2>; over the function field of7X0²+X1²+...+X5²=0, <1,1,−1,−1,−1,−1> is a reported rank-six étale trace form with w1=w2=0 and is not6<1>.','Published classical report; general identity and quadratic anisotropy independently checked. Trace-realizability criterion is reported there without its complete classification proof; no originality claim.','Algèbre et géométrie, Annuaire du Collège de France1993–1994','https://www.college-de-france.fr/sites/default/files/media/document/2023-03/1993-1994_serre.pdf','Sections3.3 and3.4(i),(iv), printed96–97',sec,'Triple-quadratic restriction and exterior powers give the formula. Over k(sqrt2),7 is three squares; over k, the subform theorem would otherwise force7 to be three rational squares.']])
a=[]
def row(record,key,status,checked,outcome):a.append([record,key,sec,date,who,status,checked,outcome])
row('READING.tsv','119/119_scan296.tex','pass after locator repair (trace component)','All raw French and English; r35 and full Lewis–Morales proof','Matrix units, odd-degree descent and n/2 Brauer correction developed. Initial restriction question is separately assigned to exceptional-invariants.')
row('READING.tsv','119/119_scan297.tex','pass after locator repair (trace component)','All raw French and English; Serre1984/1994/2025; r35','Both sextic questions now treated, with scalar convention and exact later classical resolution. Final normal-basis subsection belongs to its separate section.')
row('IDEAS.tsv','W-R50','pass after expansion and record repair','Whole section twice; raw296–297; all specified source proofs','General sextic formula and rank-six counterexample added; integral isometry developed through explicit generators, not rational invariants alone.')
row('RESULTS_CITED.tsv','EXTERNAL-ZHANG-TRACE-2026','pass, remains claimed','All15 primary PDF pages and complete proofs; r35','Local reconstruction, parity, associated-order input and Fourier isometry checked. Quartic discriminants and Gram signatures independently recomputed.')
row('RESULTS_CITED.tsv','SERRE1994:3.3-3.4','pass with reported-classification qualification','Original printed94–97 images; EKM full used proof chain; r35','The general formula and anisotropy calculation check; étale trace realizability remains explicitly a theorem stated in the published report without its full proof.')
for key,checked,outcome in [
 ('LewisMoralesTrace1994','Complete7pages and cover; theorem page3 image','Spinor character and Hasse correction checked; division-component splitting avoids the original unnecessary maximal-subfield assertion.'),
 ('SerreTrace1984','Complete651–665 and670–671, all used lemmas/proofs','Double-cover normalization, sqrt2 correction, unit-line decomposition and quintic criterion match. Nonzero-square5 hypothesis repaired.'),
 ('SnaithTrace1985','Complete218–222','Induced monomial cocycle and spinor cross-term recover the transfer formula; no unrelated higher theorem imported.'),
 ('SerreAlternating2025','Actualv4 complete8–15; primary version history','Odd-index typeD reduction, reflection detection and Witt-filtration transfer checked; general S6 basis is a named classical input.'),
 ('ZhangIntegralTrace2026','Complete primary15pages; original quartic page14 image','Every main proof read; missing idempotent/Gauss-sum/J definitions supplied in exposition; unrefereed standing retained.'),
 ('AokiIntegers2026','Firstpage and complete Section3 p10','Exact Leopoldt associated-order statement compared; new cyclic-cubic generators remain excluded/unread.'),
 ('GilleHirschSplitting2019','Complete old-author13–17','Both residue-induction cases checked. Its coprime-characteristic hypothesis is distinguished from the subsequent polynomial-quotient extension.'),
 ('HirschWeyl2020','Complete AppendixA preprint38–39','TypeD polynomial invariants justify every odd characteristic; inaccessible final Gille–Hirsch PDF is not marked read.'),
 ('Serre1994Cours','All report text; printed94–97 visually inspected','Exact general formula and counterexample recovered; no full classification-proof reading claimed.'),
 ('ElmanKarpenkoMerkurjev2008 / trace','Full used Pfister, representation, similarity and subform proofs','Theorem22.5 with a=b=1 gives the needed rational subform; cancellation and mod8 establish anisotropy.')]:row('LITERATURE.tsv',key,'pass',checked,outcome)
for key,checked,outcome in [
 ('arXiv2610.29876v1','Primary PDF version/date and all15pages','Included as claim; human authorship/ChatGPT assistance as source declaration, no referee certification.'),
 ('arXiv2401.12738v4','PrimaryarXiv history and selected full proofs','November7,2025 version verified; precise detection theorem included.'),
 ('arXiv2410.20403v2','Primary PDF header and author page; Section3','February22,2026 revision and submitted standing; only classical theorem used.'),
 ('HigaHirakawa2025doi10.1016/j.jnt.2024.12.007','Primary ScienceDirect abstract/publication metadata','Published October2025 ideal-root-lattice restriction remains excluded; full proof unread.'),
 ('GaribaldiQueguinerTignol2001doi10.4171/DM/98','Primary EMS abstract and cached-paper scope','Exterior-power involution theorem excluded; no reliance or independent full-proof reading claimed; pagination discrepancy retained.'),
 ('BrusamarelloMorales2000doi10.1112/S0024610799008431','Primary OUP/Cambridge abstract and date','Published April2000 scaled-trace extension excluded; exact unscaled proof is Lewis–Morales.'),
 ('GaribaldiMerkurjevSerre2003doi10.1090/ulect/028','Unavailable-book record versus new public report','Repaired stale unresolved-status statement: the accessible1994 report resolves the historical question, without pretending the book was read.'),
 ('Serre1994Cours','Primary Collège de France PDF, text and original formula images','Published report included with explicit limits on proof supplied, and independently checked quadratic calculation.'),
 ('ElmanKarpenkoMerkurjev2008 / trace counterexample','Actual complete selected proofs','Classical proof input, not a recent claim; exact a=b=1 subform application checked.')]:row('FIELD.tsv',key,'pass',checked,outcome)
row('SECTION','r35_trace_forms.tex','pass after two full readings and repairs','Raw ranges; exact primary proofs; independent quadratic and integral computations','Trace-form conventions and source statuses are explicit; recovered classical resolution is not a new finding. Final assembled-PDF visual review remains separate.')
append('AUDIT_READ_DOCUMENTS.tsv',['record','row_key','section','date','auditor','status','checked_against','outcome'],a)
sha=hashlib.sha256((p/'sections/r35_trace_forms.tex').read_bytes()).hexdigest()
append('CHECK_EVENTS_READ_DOCUMENTS.tsv',['statement_id','date','who','type','outcome'],[
 ['ROOT:R35-TRACE',date,who,'Independent nonauthor section/source/row audit','PASS after repairs and25 authored record checks; audit/ROOT_R35_INDEPENDENT_READ_DOCUMENTS.md; finalsourceSHA256 '+sha],
 ['ROOT:R35-ZHANG',date,who,'Independent full source proof reading and computation','All15pages of2610.29876v1 read; local subgroup and integral Fourier proof checked against named classical associated-order input. Both quartic discriminants and Gram determinants2048; signatures(4,0)/(2,2). Remains unrefereed claim.'],
 ['ROOT:R35-SERRE1994',date,who,'Primary source recovery and independent classical calculation','General resolvent formula expanded and quadric anisotropy checked via EKM22.5 with a=b=1; rank-six trace existence explicitly reported from Serre1994 criterion, not a full classification proof read here.']])
with (p/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:f.write('\n\n## Independent trace-form audit by /root/read_documents\n\nAll source ranges, proof qualifications and repairs are recorded in ROOT_R35_INDEPENDENT_READ_DOCUMENTS.md. Full Zhang15, Lewis–Morales7+cover and Snaith5 independently read; Serre1984 651–665/670–671; actual Serre2025v4 8–15; Gille–Hirsch13–17; Hirsch AppendixA38–39; Aoki Section3 p10. Recovered Serre1994 report all9 text pages and visual94–97, plus complete used EKM Pfister/representation/similarity/subform proof chain. Source classification status remains reported, with exact limitations.\n')
print('audit rows',len(a),'source sha',sha)
