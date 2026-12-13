#!/usr/bin/env python3
"""Faithful admission of four source task aliases; no new printed theorem."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,shutil
B=Path(__file__).resolve().parents[1];S=B/'records/C3_FINMON_RECONCILIATION';R=B/'records/C3_FINMON_RECONCILIATION_ADMISSION'
R.mkdir(exist_ok=True);assert not any(R.iterdir()),'Preserve an already admitted record.'
A='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B';N=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for line in (S/'MANIFEST.sha256').read_text().splitlines():
    h,name=line.split(None,1);q=S/name.strip().lstrip('*');assert sha(q)==h,str(q)
assert sha(B/'chapters/finite_models.tex')=='e4e9b0ddc26cd8086b3e020fc2195fa4f17f9ab1d35fdfec4ce11a214ae15db3'
assert sha(B/'records/independent_finite49_review/allfields.tex')=='7e588de5d2e66aac78ced875dc6aced014d9e448cc8e8685b2225ec9605770af'
assert sha(B.parent.parent/'external_sources/C3/finmon_reconciliation/A.tex')=='b55c24ecfd082eae7f39e8d29af21c7e0e68e44a623e76d3a92a8a0b1f17c3ab'
def read(p):
    with p.open() as f:z=csv.DictReader(f,delimiter='\t');return z.fieldnames,list(z)
def write(p,fields,rows):
    shutil.copy2(p,R/(p.name+'.before'))
    with p.open('w',newline='') as f:z=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(rows)
fs,rows=read(B/'INVENTORY.tsv');_,cand=read(S/'INVENTORY_CANDIDATE.tsv');ef,events=read(B/'CHECK_EVENTS.tsv');_,ce=read(S/'CHECK_EVENTS_CANDIDATE.tsv');assert len(cand)==len(ce)==4
byid={r['row_id']:r for r in rows};diff=[]
for new in cand:
    old=byid[new['row_id']];assert old['source']=='index' and not old['status'];assert old['source_id']==new['source_id']
    new['processing_state']='Admitted by exact reconciliation to existing fully proved and checked printed corollaries; no new printed theorem.'
    new['checks']+=' Root read complete original A.tex439–732, complete printed finite_models.tex1180–1424 and entire frozen allfields.tex, with targeted mathematical comparison at '+N+'.'
    rows[rows.index(old)]=new;diff.append({'before':old,'after':new})
source_to_row={x['source_id']:x['row_id'] for x in cand}
for e in ce:
    events.append(dict(statement_id=source_to_row[e['statement_id']],date=e['date_utc'],who=A+'; source_findings',type=e['type'],outcome=e['outcome']+' '+e['scope']+' Existing printed coverage: '+e['printed_label']+'.',original_statement_id=e['statement_id']))
for new in cand:
    events.append(dict(statement_id=new['row_id'],date=N,who=A+'; root',type='targeted proof check',outcome='Complete source and printed proofs read, including the apex filtration, exact tensor-action comparison at the unit, uniform nilpotence of the whole restriction ideal, rational transgression, and the Sylow-growth/Moore-determinant modular argument. Source task polarity and finite-arrow convention checked. Exact negative assertion is already printed at '+new['printed_label']+'. No new independent proof or human review claim. Evidence: records/C3_FINMON_RECONCILIATION_ADMISSION/ROOT_REVIEW.tex.',original_statement_id=new['source_id']))
write(B/'INVENTORY.tsv',fs,rows);write(B/'CHECK_EVENTS.tsv',ef,events)
review=r'''\section*{Root verification of four FINMON task-row reconciliations}
The complete original \texttt{A.tex} proofs, from the apex lemma through both nonrealizability corollaries (439--732), the complete printed detection theorem and two corollaries (1180--1424), and the complete 206-line frozen \texttt{allfields.tex} were read. This is an exposed proof check. The original source task rows, candidate updates and precise historical exposure lineage were also read.

The local-group detection proof controls the whole ideal, not just individual powers. The finite apex filtration is strict in the direction required for induction. The natural transformation between two exact tensor functors is an isomorphism at the unit, which is sufficient to transport the vanishing action. No assertion of an isomorphism at arbitrary modules is needed. The triangle argument gives a uniform exponent through finite composition series.

Over $\mathbb Q$, finite-group averaging places every positive-degree class in that nilpotent ideal. The two-column path-loop spectral sequence has its only possible differential in length three; over $\mathbb Q$, the derivative coefficient $n$ for $u^n$ is nonzero. Thus the rational polynomial algebras for $K(\mathbb Z,2)$ and $\Omega S^3$ contradict bounded cup length. A finite unital monoid is a one-object finite category at the stated convention.

For the modular corollary, central order-two induction gives the cumulative Sylow bound $\binom{n+s}{s}$. A polynomial algebra meets a nilpotent ideal trivially and injects into the finite product of local-group cohomology. The test classes on products of real projective spaces have derivative matrix $(y_j^{2^i})$ with nonzero Moore determinant. A relation of minimal positive degree has zero derivatives; in characteristic two it is a square, and taking its square root contradicts minimality. This checks arbitrary finite subsets of the indicated Steenrod tower. The principal proof suffices without depending on the separately cited Evens--Serre alternative; the latter retains its actual historical human-read scope.

The four source CSV verdicts ``Refuted'' answer existence questions. The inventory states the true negative assertions, so its status is ``proved''. Empty categories cannot realize the nonempty targets. No finite-homology, regularity, local-system or arbitrary-localizer hypothesis has been added. All four entries are faithful duplicates of existing printed conclusions, so no additional numbered theorem or chapter-gate pass is introduced. Existing human provenance and exact prior independent/exposed scopes are preserved.
'''
(R/'ROOT_REVIEW.tex').write_text(review)
orig=[x for x in rows if x['source']=='index'];op=lambda x:any(s in x['status'].lower() for s in ('open','partial'))
counts={'determinate':sum(bool(x['status']) and not op(x) for x in orig),'open_or_partial':sum(op(x) for x in orig),'pending':sum(not x['status'] for x in orig)}
d={'at_utc':N,'attribution':A,'source_rows':[x['row_id'] for x in cand],'printed_labels':[],'numbered_added':0,'scope':'Four exact source task statements reconciled to existing printed corollaries after complete exposed proof checks. No new theorem or main TeX change.','source_packet_manifest_sha256':sha(S/'MANIFEST.sha256'),'counts':counts,'inventory_sha256':sha(B/'INVENTORY.tsv'),'check_events_sha256':sha(B/'CHECK_EVENTS.tsv'),'root_review_sha256':sha(R/'ROOT_REVIEW.tex'),'new_human_review':False,'new_independent_derivation':False}
(R/'ADMISSION.json').write_text(json.dumps(d,indent=2)+'\n');(R/'INVENTORY_DIFF.json').write_text(json.dumps(diff,indent=2)+'\n')
entry='\n## Four FINMON nonrealizability task rows reconciled — '+N+'\n\nB-01091,B-01092,B-01095,B-01096 are now proved at their exact negative assertions, covered by existing Corollaries6.25–6.26. Complete source/dependency/printed proofs were read by the source worker and root; historical first-proof and exposed scopes remain distinct. No new theorem, main TeX or chapter-gate pass was added. Current original counts: '+str(counts)+'. Evidence: records/C3_FINMON_RECONCILIATION and C3_FINMON_RECONCILIATION_ADMISSION.\n'
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md',B/'OPEN_DECISIONS.md']:
    with p.open('a') as f:f.write(entry)
for p in [B/'README.md',B/'REPORT.md',B/'TOME_PLAN.md']:
    s=p.read_text();old='2959 determinate,23 open or partial, and 1641 pending';new='2963 determinate,23 open or partial, and 1637 pending';assert old in s;s=s.replace(old,new,1);p.write_text(s)
print(json.dumps(d,indent=2))
