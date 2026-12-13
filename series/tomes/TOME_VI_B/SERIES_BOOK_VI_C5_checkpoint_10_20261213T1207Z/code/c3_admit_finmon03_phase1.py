#!/usr/bin/env python3
"""Admit only the fully root-checked finite-insert alias from FINMON packet03."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,io,json,shutil
B=Path(__file__).resolve().parents[1];S=B/'records/C3_FINMON_RECONCILIATION_03';R=B/'records/C3_FINMON03_PHASE1_ADMISSION';A='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B';N=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:z=csv.DictReader(f,delimiter='\t');return z.fieldnames,list(z)
def write(p,fields,rows):
 shutil.copy2(p,R/(p.name+'.before'))
 with p.open('w',newline='') as f:z=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(rows)
assert not R.exists();assert sha(S/'FINAL_MANIFEST.sha256')=='87ed2391985089c054098d7aed9bfb72af6e9c51995c968c4f8dd351e88dff3e'
for line in (S/'FINAL_MANIFEST.sha256').read_text().splitlines():
 h,name=line.split(None,1);assert sha(S/name.strip().lstrip('*'))==h
fs,rows=read(B/'INVENTORY.tsv');_,cand=read(S/'INVENTORY_CANDIDATE.tsv');new=next(r.copy() for r in cand if r['row_id']=='B-01135');old=next(r for r in rows if r['row_id']=='B-01135');assert not old['status'] and new['status']=='proved'
new['place']='Chapter4; exact finite-insert scope at prop:free-compact, thm:compact-flat, prop:compact-uniform and prop:cofinal-filtered'
new['processing_state']='Individually adjudicated by complete printed/source comparison; no new numbered theorem or core change.'
new['checks']+=' Root read complete original F.tex1–123 and256–275, exact index claim, compact_tests.tex714–939 and cofinal.tex237–399; prior root complete compact_tests.tex418–545 reading from C3_FINMON_RECONCILIATION_02_ADMISSION is explicitly reused. Check completed '+N+'.'
rows[rows.index(old)]=new
ef,events=read(B/'CHECK_EVENTS.tsv')
events.append(dict(statement_id='B-01135',date=N,who=A+'; root',type='targeted proof check',outcome='Exact finite-insert source scope and complete relevant proofs checked: noncompactness, finite-bound element-category criterion, strict power of a finite endofunctor splitting the homotopy idempotent, and strict filtered-colimit comparison with its two separate finiteness hypotheses. Auxiliary type-category assertions remain separate. Earlier full compact-test read explicitly reused; no new first derivation or human review. Evidence: records/C3_FINMON03_PHASE1_ADMISSION/ROOT_REVIEW.tex.',original_statement_id=old['source_id']))
R.mkdir();write(B/'INVENTORY.tsv',fs,rows);write(B/'CHECK_EVENTS.tsv',ef,events)
review=r'''\section*{Root verification of the FINMON finite-test insert}
The exact index claim names noncompactness of $BC_2$, the finite-bound assertions B.8 and B.9, and only the strict colimit assertion of C.22. It explicitly tracks auxiliary type-category assertions separately. The complete original proofs at \texttt{F.tex}, 1--123 and 256--275, were read. Root freshly read \texttt{compact\_tests.tex}, 714--939, and \texttt{cofinal.tex}, 237--399; the preceding complete root read of \texttt{compact\_tests.tex}, 418--545, is reused at its recorded scope.

For the finite-bound flatness criterion, equalizing restrictions are represented at one stage by a finite zigzag. The four-vertex integral collapses to the specified two-map homotopy coequalizer relative to the copy of the target; the actual interval collapse is homotopic to the identity relative to endpoints. Invariance on finite tests therefore gives the required lifting. The converse category of elements is nonempty, has common targets and coequalizes parallel arrows using the two tagged transformations. It is a small filtered category and the density map gives the specified presheaf. No invariance outside the finite domain is inferred.

For the uniform bound $m$, the full category of representatives of finite category tables of size at most $m$ is finite, including its functors modulo zigzags. Every restricted presheaf value is uniformly finite. A finite filtered category of elements admits a cocone on its identity diagram, giving an actual presheaf retract. The restricted presheaf realization is fully faithful on the ind-objects with these stages, so the retract is global in the ind-category. A positive power of a representative endofunctor is a strict idempotent, since its powers are eventually periodic; every positive power still represents the original idempotent class. Fixed objects and arrows form the finite splitting category. This checks the strictification step and the case $m=0$.

For increasing full subcategories, finitely many object images suffice, because fullness supplies all arrow images and faithfulness checks all equations. For general filtered diagrams, finitely many arrow data, compositions, naturality equations and equality witnesses must be moved to one stage. This proves an isomorphism of ordinary functor categories and then their components. It is not a comparison with all derived mapping classes. The $BC_2$ noncompactness argument retains the earlier recorded complete proof; no auxiliary assertion about the type category is added to this source row.
'''
(R/'ROOT_REVIEW.tex').write_text(review)
orig=[r for r in rows if r['source']=='index'];op=lambda r:any(s in r['status'].lower() for s in ('open','partial'));counts=dict(determinate=sum(bool(r['status']) and not op(r) for r in orig),open_or_partial=sum(op(r) for r in orig),pending=sum(not r['status'] for r in orig));assert counts==dict(determinate=2978,open_or_partial=28,pending=1617)
receipt=dict(at_utc=N,attribution=A,source_rows=['B-01135'],numbered_added=0,scope='Only the exact FINMON finite-test insert; no auxiliary type-category claims, new theorem, or core change.',counts=counts,source_manifest_sha256=sha(S/'FINAL_MANIFEST.sha256'),inventory_sha256=sha(B/'INVENTORY.tsv'),root_review_sha256=sha(R/'ROOT_REVIEW.tex'),new_human_review=False,new_independent_first=False)
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n');(R/'INVENTORY_DIFF.json').write_text(json.dumps({'before':old,'after':new},indent=2)+'\n')
for name in ['README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_AND_KNOWN.md']:
 p=B/name
 if not p.exists():continue
 text=p.read_text();cut=text.find('\n## ',1);cut=len(text) if cut<0 else cut;top,rest=text[:cut],text[cut:];top=top.replace('2977 determinate, 28 open or partial, and 1618 pending','2978 determinate, 28 open or partial, and 1617 pending');p.write_text(top+rest)
entry='\n## FINMON finite-insert alias reconciled — '+N+'\n\nB-01135 is proved at its exact finite-insert scope by existing complete proofs. No new numbered theorem or core change. Current original counts: 2978 determinate, 28 open or partial, 1617 pending. Exact root review: records/C3_FINMON03_PHASE1_ADMISSION.\n'
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write(entry)
(R/'SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.name}\n' for p in sorted(R.iterdir()) if p.is_file()))
print(json.dumps(receipt,indent=2))
