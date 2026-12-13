"""Join the actual Chapter 2 admission to cumulative records."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib

R=Path(__file__).resolve().parents[1]
A=json.loads((R/'records/TRI_ADMISSION_RECEIPT.json').read_text())
audit=A['independent_audit']
def read(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
verdicts=read(R/'records/tri_statement_verdicts.tsv')
statuses=[r for r in read(R/'records/STATEMENT_STATUS.tsv') if ':tri-' not in r['label']]
for v in verdicts:
    statuses.append({'label':v['label'],'origin':v['origin'],
      'statement_faithfulness':v['statement_faithfulness']+'; exact whole-statement verdict in records/tri_statement_verdicts.tsv.',
      'formal_or_ai_check':v['independent_scope'],'human_expert_review':v['human_expert_review'],
      'access_tier':v['tier'],'tier_reason':v['reason'],'mathematical_status':v['status']})
write(R/'records/STATEMENT_STATUS.tsv',statuses)
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV independent worker prompt_scope_audit'
events=[r for r in read(R/'CHECK_EVENTS.tsv') if not (':tri-' in r['statement_id'] and r['who']==who)]
for v in verdicts:
    events.append({'statement_id':v['label'],'date':v['checked_at'],'who':who,
      'type':'targeted proof check','outcome':v['reason']+' Exact source and exposure scope: '+v['independent_scope']+' Full signed gates: records/TRI_AUDIT_RECEIPT.json.'})
for label in ['thm:tri-surfaces','thm:tri-arithmetic','thm:tri-covers','thm:tri-kernel','thm:tri-torus','thm:tri-envelope','ex:tri-unit-quotients']:
    events.append({'statement_id':label,'date':audit['statement_only_freeze_at'],'who':who,'type':'independent re-proof',
      'outcome':'Strict statement-only separate-worker reconstruction frozen before chapter, supplied proof and crosswalk access. SHA256 5e7028b1e87813ab3b5e0cf6b8091d2bba4ba32b631ea511b6fb635aa8278e5c; exact exposure receipt and later comparison retained. Hsu level theorem was inspected after freeze for the torus input.'})
for label in ['thm:tri-surfaces','lem:tri-level12','thm:tri-torus','ex:tri-torus-three','prop:tri-genus14']:
    events.append({'statement_id':label,'date':audit['checked_at'],'who':who,'type':'computation or formal certificate',
      'outcome':'New independent Python programs and exact outputs in code/check_tri_independent_base12.py, code/check_tri_independent_postfreeze.py and records/tri_independent_*_certificate.json. Scope and exposure are in the signed audit; these are finite exact computations, with no proof-assistant execution claimed.'})
write(R/'CHECK_EVENTS.tsv',events)
prov=read(R/'PROVENANCE.tsv')
for row in prov:
    if ':tri-' in row['statement']:
        row['checked_by']+='; '+who
        row['checked_at']=audit['checked_at']
write(R/'PROVENANCE.tsv',prov)
summary=f'''\n\n## Chapter 2 admission, {A['admitted_at']}

Chapter 2 is admitted with 26 formal statements. The independent final reviewer approved gates 0, 3 and 5, all 347 source occurrences, all 65 unchanged historical check records, and 101 exact row dispositions: 96 proved and five known and cited. Eight broader rows remain undecided with their held clauses explicit. Cumulative inventory states are {json.dumps(A['whole_inventory_statuses'])}. The complete before/after record is records/TRI_ADMISSION_CHANGES.json.

The chapter contains the uniform simultaneous family, the exact modular intersection kernel and covering towers, the valence-six torus and its boundary control, the primitive-vector presentation, the displaced-star theorem, the marked genus-fourteen certificate, and the complete arithmetic corrections. The final scope repair retained the arbitrary-group product theorem before its family instance. The original twin-star manuscript page was subsequently inspected directly.

The current public PDF has 55 pages and the reader PDF has 57. Both logs have no errors, undefined references, missing characters or overfull boxes. The all-page right-edge scan found no violation above four points. The actual viewed pages and exact current PDF/log hashes are in records/build and the admission receipt. There are 99 cumulative library-link rows with current printed numbers/pages. The unchanged structural checker still reports unfinished inventory statements and its 36 required-library-URL matches; the complete tome remains incomplete.

Actual movement is the integration and admission of the chapter and the 101 recorded status changes. The additional separate-worker checks are now in CHECK_EVENTS.tsv under the revised definition received in message 002. Chapter 3, regular figures, is the next manuscript work.\n'''
for filename in ['REPORT.md','PROGRESS_LEDGER.md']:
    p=R/filename
    if '## Chapter 2 admission,' not in p.read_text():p.write_text(p.read_text()+summary)
report=R/'REPORT.md'
text=report.read_text().replace('The triangulated material is the next actual chapter being assembled.','The triangulated material has now been admitted as Chapter 2, as recorded below.')
text=text.replace('Independent research packets cover triangulated surfaces, regular figures, basis triangles, profinite operations and the effective arithmetic consequences. They carry exact exposure histories, fresh computations and source comparisons. They are working material, not admitted later chapters.','The remaining independent research packets cover regular figures, basis triangles, incidence and order, profinite operations, conformal surgery and effective arithmetic. They carry exact exposure histories, fresh computations and source comparisons and await their sequential chapter checks.')
report.write_text(text)
print(json.dumps({'statement_status_rows':len(statuses),'check_event_rows':len(events),'inventory_states':A['whole_inventory_statuses']},indent=2))
