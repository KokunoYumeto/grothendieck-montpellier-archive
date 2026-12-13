#!/usr/bin/env python3
"""Admit the local sphere truncation consequence and its exact retained source finding."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,importlib.util,json,shutil,io,sys
sys.dont_write_bytecode=True
B=Path(__file__).resolve().parents[1]; S=B/'records/C3_FINMON_RECONCILIATION_03';R=B/'records/C3_XII_TRUNCATION_ADMISSION'
A='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B';N=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:z=csv.DictReader(f,delimiter='\t');return z.fieldnames,list(z)
def save(p,data):
 if p.exists():
  q=R/'before'/p.relative_to(B);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 p.write_text(data)
def tsv(p,fields,rows):
 out=io.StringIO();z=csv.DictWriter(out,fieldnames=fields,delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(rows);save(p,out.getvalue())
assert not R.exists()
sff,sf=read(B/'SOURCE_FINDINGS.tsv');cf,candidate=read(S/'SOURCE_FINDINGS_CANDIDATE.tsv');assert sff==cf and len(candidate)==1 and len(sf)==40
finding=candidate[0].copy(); fid=finding['finding_id'];assert fid=='C3-SF-XII-001' and fid not in {r['finding_id'] for r in sf}
finding['remaining_valid_results']=finding['remaining_valid_results'].replace('the proposed unnumbered paragraph','the printed unnumbered paragraph')
finding['check_events']=r'CHECK\_EVENTS.tsv, rows keyed by C3-SF-XII-001. The worker events C3-FINMON03-SF01 and C3-FINMON03-SF02 are preserved in SOURCE\_CHECK\_EVENTS.tsv in the source packet; the root image and proof receipt is in C3\_XII\_TRUNCATION\_ADMISSION.'
finding['scope']='Two exposed model workers: source_findings and root, at their individually recorded primary-image and complete-proof scopes. Root directly viewed archive leaf351 and its lower crop, the earlier leaf346 correction crop, and edition leaves9 and12. No statement-blind discovery, new human review, priority claim, or repair of the entire surrounding argument is asserted.'
sf.append(finding)
fs,rows=read(B/'INVENTORY.tsv');_,allcand=read(S/'INVENTORY_CANDIDATE.tsv');take={r['row_id']:r for r in allcand if r['row_id'] in {'B-01137','B-01138','B-01158'}};assert len(take)==3
oldby={r['row_id']:r for r in rows};diff=[]
for ident,new0 in take.items():
 old=oldby[ident];assert not old['status'];new=new0.copy();new['place']='Chapter1, Proposition1.9 and Corollary1.10; exact labels are authoritative'
 new['processing_state']='Individually adjudicated; complete existing sphere proof and new exact truncation paragraph printed.'
 new['checks']+=' Root read complete original source claims and proofs, printed sphere and chain proofs, and current truncation convention; viewed exact primary images and reran the finite control at '+N+'. Evidence: records/C3_XII_TRUNCATION_ADMISSION.'
 if ident!='B-01138':new['printed_components']+=';par:xii-truncation-start'
 diff.append({'before':old,'after':new});rows[rows.index(old)]=new
# Do not invent printed numbers: obtain the existing labels from the settled aux.
aux=(B/'records/C3_RUNTIME/builds/c3_production_12/source/TOME.aux').read_text()
import re
nums={k:re.search(r'\\newlabel\{'+re.escape(k)+r'\}\{\{([^}]+)\}',aux).group(1) for k in ['prop:four-object-sphere','cor:four-object-integral-chains']}
for d in diff:d['after']['place']='Chapter1, Proposition '+nums['prop:four-object-sphere']+' and Corollary '+nums['cor:four-object-integral-chains']+'; truncation paragraph for the page15 correction'
# Verify the finite control using the already read implementation. This is exposed reuse.
p=B/'code/check_finite_categories.py';spec=importlib.util.spec_from_file_location('c3_xii_root_control',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
c=m.terminal_cones(m.parallel_pair(),['a','b']);triples,pairs=m.verify_category(c);h,mat=m.integral_homology(c)
control=dict(objects=len(c.objects),arrows=len(c.arrows),composable_pairs=len(pairs),associativity_triples=triples,**h)
assert control['objects']==4 and control['arrows']==10 and triples==34 and len(pairs)==20 and h['nondegenerate_simplices']==[4,6,4] and h['integral_homology_free_ranks']==[1,0,1]
para=(S/'W_TRUNCATION_PARAGRAPH.tex').read_text()
para=para.replace('\\paragraph{The truncation scope of this example.}',r'''\label{par:xii-truncation-start}
\paragraph{The truncation scope of this example.}
The retained parenthesis on manuscript p.~15 asserts
\(\pi_1(BZ)\cong\mathbb Z\) and infers non-\(W\)-asphericity
from \(W\subseteq W_1\)
\cite[manuscript p.~15; edition p.~11]{GrothendieckDerivateursAppendix}.
The preceding sphere calculation gives \(\pi_1(BZ)=1\), so that
parenthesis needs the following correction.''')+'\\label{par:xii-truncation-end}\n'
chap=(B/'chapters/cofibrations.tex').read_text();needle='\\begin{corollary}[Integral nerve chains of the four-object category]';assert chap.count(needle)==1
chap=chap.replace(needle,para+'\n'+needle)
appendix=(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()+'\n\\section*{The retained truncation implication in Chapter XII}\n\\subsection*{'+fid+'}\\label{'+fid+'}\n'+''.join('\\SourceFindingField{'+k+'}{'+finding[k]+'}\n' for k in sff)
for r in sf:
 for k in sff:assert '\\SourceFindingField{'+k+'}{'+r[k]+'}' in appendix,(r['finding_id'],k)
ef,events=read(B/'CHECK_EVENTS.tsv')
for d in diff:events.append(dict(statement_id=d['after']['row_id'],date=N,who=A+'; root',type='targeted proof and source-status check',outcome=r'Exact source assertion and complete sphere/chain proof checked; \(BZ\cong S^2\), \(\pi_1=1\), \(\pi_2\cong\mathbb Z\), \(Z\to *\in W_1\setminus W_2\). Finite table rerun verifies4objects,10arrows,20pairs,34triples and integral Smith invariants. Negative correction polarity retained. Evidence: records/C3_XII_TRUNCATION_ADMISSION.',original_statement_id=d['after']['source_id']))
_,sourceevents=read(S/'SOURCE_CHECK_EVENTS.tsv')
for e in sourceevents:events.append(dict(statement_id=fid,date=e['date'],who=A+'; source_findings',type=e['type'],outcome=e['event_id']+': '+e['outcome']+' '+e['exposure'],original_statement_id=fid))
events.append(dict(statement_id=fid,date=N,who=A+'; root',type='targeted primary-source and mathematical check',outcome='Actually viewed archive leaf351 full and lower crop, leaf346 correction crop, and edition leaves9,12. Retained parenthesis, earlier author correction, separate footnote8 and cancelled next sentence distinguished. Complete existing sphere/chain proofs and truncation consequence checked; same finite control rerun with exact match. Local repair only, no human review or priority claim. Root receipt: records/C3_XII_TRUNCATION_ADMISSION/ROOT_READ.json.',original_statement_id=fid))
pf,prov=read(B/'PROVENANCE.tsv');common=dict(statement='Chapter1, truncation consequence of the four-object sphere [par:xii-truncation-start]',read='Specified original and edition images directly read by source_findings and root; exact independent scopes in C3_FINMON_RECONCILIATION_03 and C3_XII_TRUNCATION_ADMISSION.',checked_by=A+'; source_findings and root, exposed checks',checked_at=N)
prov.append(dict(common,role='uses',names='Alexander Grothendieck',sources='Les Dérivateurs, Appendix to ChapterXII; Montpellier cote157-3 and MontpellierII–ParisVII electronic edition,20June2003.',locators='Manuscriptp15, archiveleaf351/footer350; editionp11,PDFleaf12. Earlier author correction: manuscriptp11,leaf346; editionfootnote7,p8,PDFleaf9.',new_and_whose='The earlier sphere/retraction correction belongs to the author; the later retained parenthesis is the exact claim repaired.'))
prov.append(dict(common,role='new',names='',sources='',locators='',new_and_whose='Exact truncation consequence and central registration by '+A+'; source_findings and root. The correction is already present in inherited FINMON work; no novelty or priority claim.'))
orig=[r for r in rows if r['source']=='index'];op=lambda r:any(s in r['status'].lower() for s in ('open','partial'));counts=dict(determinate=sum(bool(r['status']) and not op(r) for r in orig),open_or_partial=sum(op(r) for r in orig),pending=sum(not r['status'] for r in orig),findings=len(sf));assert counts==dict(determinate=2977,open_or_partial=28,pending=1618,findings=41),counts
R.mkdir();(R/'before').mkdir()
for p,fields,data in [(B/'INVENTORY.tsv',fs,rows),(B/'CHECK_EVENTS.tsv',ef,events),(B/'PROVENANCE.tsv',pf,prov),(B/'SOURCE_FINDINGS.tsv',sff,sf)]:tsv(p,fields,data)
for p,text in [(B/'chapters/cofibrations.tex',chap),(B/'SOURCE_FINDINGS_APPENDIX.tex',appendix)]:save(p,text)
for fn in ['SOURCE_FINDINGS_CANDIDATE.tsv','SOURCE_CHECK_EVENTS.tsv','PRIMARY_SOURCE_RECEIPTS.json','W_TRUNCATION_PARAGRAPH.tex','INVENTORY_CANDIDATE.tsv']:
 shutil.copy2(S/fn,R/fn)
(R/'INVENTORY_DIFF.json').write_text(json.dumps(diff,indent=2,ensure_ascii=False)+'\n');(R/'ADMITTED_PARAGRAPH.tex').write_text(para)
imgs=Path('external_sources/C3/finmon_reconciliation_03/primary_render')
receipt=dict(at_utc=N,checked_by=A+'; root',images=[dict(path=str((imgs/name).resolve()),sha256=sha(imgs/name)) for name in ['leaf_351.png','leaf_351_lower.png','leaf_346_lower.png','edition_leaf_09.png','edition_leaf_12.png']],printed_proofs='chapters/cofibrations.tex168–238 before insertion; cofibrations_families.tex35–49; code/check_finite_categories.py1–200; original F.tex307–348 and exact three index records.',scope='Complete source-exposed proof check and actual images at stated scope. No whole-manuscript reading, blind discovery or human review.',source_receipt_sha256=sha(S/'PRIMARY_SOURCE_RECEIPTS.json'))
(R/'ROOT_READ.json').write_text(json.dumps(receipt,indent=2)+'\n');(R/'ROOT_CONTROL.json').write_text(json.dumps(dict(at_utc=N,code_sha256=sha(p),result=control,scope='Exposed reuse of the inspected finite-sphere program; general sphere proof is the actual cone union.'),indent=2)+'\n')
review=r'''\section*{Root verification of the retained sphere-truncation error}
The original and edition images listed in the companion receipt were actually viewed. The page-15 parenthesis retaining $W\subseteq W_1$ and $\pi_1(BV'_0)\cong\mathbb Z$ is distinct from the following cancelled sentence. The earlier author's correction identifies the suspension as a two-sphere and rejects the circle retraction; the edition reproduces that as footnote~7. Footnote~8 concerns the separate $(W7\mathrm{bis})$ premise and does not change the page-15 truncation assertion.

The full printed cone decomposition and integral-chain proof were read. Both full subcategories are terminal cones on the parallel pair, their nerves cover and their intersection is the circle nerve. Thus the actual realization is a sphere, independently of the numerical homology check. The table has four identities and six nonidentities. There are $4+2\cdot6+4=20$ composable pairs and $4+3\cdot6+3\cdot4=34$ composable triples. The exposed finite rerun agrees exactly. The printed unit minor proves the three unit Smith invariants of $D_2$; a spanning tree supplies the same conclusion for $D_1$.

Under the explicitly printed convention for $W_n$, the projection is in $W_1$ and outside $W_2$. Taking $W=W_1$ refutes the source's implication; $W\subseteq W_2$ is sufficient to conclude non-$W$-asphericity for this example. This repairs exactly the local implication and makes no assertion that the surrounding cofibration proof is repaired. The inherited FINMON negative assertion and its repair are true and receive status ``proved''; they are not confused with the false positive manuscript claim. No new formal theorem or statement-only derivation is claimed for this immediate consequence of the already printed sphere proof.
'''
(R/'ROOT_REVIEW.tex').write_text(review)
ad=dict(at_utc=N,attribution=A,source_rows=list(take),printed_labels=[],numbered_added=0,scope='Three exact FINMON sphere/correction aliases reconciled; one complete unnumbered truncation consequence and one retained source finding.',source_findings_added=[fid],counts=counts,chapter_path='chapters/cofibrations.tex',chapter_sha256=sha(B/'chapters/cofibrations.tex'),paragraph_labels=['par:xii-truncation-start','par:xii-truncation-end'],source_findings_sha256=sha(B/'SOURCE_FINDINGS.tsv'),appendix_sha256=sha(B/'SOURCE_FINDINGS_APPENDIX.tex'),inventory_sha256=sha(B/'INVENTORY.tsv'),human_review=False)
(R/'ADMISSION.json').write_text(json.dumps(ad,indent=2)+'\n')
# Update only the current summary block; older dated blocks remain historical.
for name in ['README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_AND_KNOWN.md']:
 p=B/name
 if not p.exists():continue
 text=p.read_text();cut=text.find('\n## ',1);cut=len(text) if cut<0 else cut;top,rest=text[:cut],text[cut:]
 top=top.replace('2974 determinate, 28 open or partial, and 1621 pending','2977 determinate, 28 open or partial, and 1618 pending').replace('out of4623','out of 4,623').replace(';55of106ideas placed;40field-matched source findings.','; 55 of 106 ideas placed; 41 field-matched source findings.').replace('Proposition4.243','Proposition 4.243')
 top+='\nThree additional original sphere entries are proved. The retained page-15 truncation error is registered as C3-SF-XII-001 with literal matching appendix fields and a printed local repair. Its already acknowledged sphere/retraction predecessor, the deleted next sentence and the separate comma hypothesis are distinguished.\n'
 save(p,top+rest)
entry='\n## C3 sphere-truncation reconciliation — '+N+'\n\nThree original entries proved; C3-SF-XII-001 centrally registered after exact image and mathematical checks. Counts: 2977 determinate, 28 open or partial, 1618 pending, 1784 numbered statements, 41 source findings. No whole surrounding argument or human-review claim. Evidence: records/C3_XII_TRUNCATION_ADMISSION.\n'
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write(entry)
(R/'SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.relative_to(R)}\n' for p in sorted(R.rglob('*')) if p.is_file()))
print(json.dumps(ad,indent=2))
