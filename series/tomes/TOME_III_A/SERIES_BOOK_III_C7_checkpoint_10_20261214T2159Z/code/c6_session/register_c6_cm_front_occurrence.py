from pathlib import Path
from datetime import datetime,timezone
import csv,json,collections
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat();rid='A-8c5b687e957923d86490';base='A-af278e0fdfd014e2bcd3'
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
h,rs=load('INVENTORY.tsv');d={r['row_id']:r for r in rs};r=d[rid];p=d[base];assert r['status']=='' and p['status']=='proved';assert p['printed_label']=='thm:aq-cm-frame-elimination'
ef,es=load('CHECK_EVENTS.tsv');e=dict(statement_id=p['printed_label'],date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',type='targeted proof check',outcome='PASS: exact whole front theorem agrees with the already printed and doubly proved result',scope=r'Complete native152.264 was compared with complete native152.265 and the entire printed statement thm:aq-cm-frame-elimination. The latter native explicitly defines \(G_1=G\cap M_0\), exactly canonical \(M\), without enlargement to the gentle kernel. The actual paired image, closed normal kernel, saturation, exact arithmetic intersection, induced quotient and abelian-character consequence are all identical. Both previously accepted complete source-aware and separate same-model statement-led proofs cover this same mathematical theorem. The new event is an occurrence/whole-statement check, not an additional independent-reproof procedure.',record='records/work_in_progress/C6_main_cm_alias_review.md; chapters/01aj_cm_frame_quotient.tex; CHECK_EVENTS.tsv',check_id='C6-A-CM-FRONT-MATCH');assert not any(v['check_id']==e['check_id'] for v in es);es.append(e)
for k in ['statement','printed_label','status','place','credited_to','formal_or_ai_check','human_expert_review','processing_state','publication_boundary']:r[k]=p[k]
r['reason']='The complete native front theorem is exactly the already printed paired-CM quotient theorem, with G1=M explicitly verified from its complete native detailed occurrence. Every clause is covered by both accepted full proofs.'
r['statement_faithfulness']='Native source_statement remains unchanged. All clauses compared individually; no expansion from full GT to the whole gentle group. Identical mathematical theorem printed once and linked from both occurrences.'
c=json.loads(p['checks']) if p['checks'] else {};c.setdefault('this_run',[]).append(e);r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
save('INVENTORY.tsv',h,rs);save('CHECK_EVENTS.tsv',ef,es)
lh,ls=load('LIBRARY_LINKS.tsv');assert not any(v['eid']==r['source_id'] for v in ls)
old=next(v for v in ls if v['eid']==p['source_id']);link=dict(old);link.update(eid=r['source_id'],library_number='152.264');ls.append(link);save('LIBRARY_LINKS.tsv',lh,ls)
with (B/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## Whole CM front-theorem occurrence bound — '+now+'\n\nNative152.264 is exactly the already printed thm:aq-cm-frame-elimination, including all six conclusions and the full-GT multiplier-kernel domain. It is now proved by the two already accepted complete methods. The occurrence check adds no independent procedure, auxiliary theorem or new body text. The same theorem remains printed once. Current inventory192proved/23known/10330blank,451checkevents,92librarylinks.\n')
for pp in [B/'README.md',A/'REPORT.md']:
 t=pp.read_text();t=t.replace('191 proved','192 proved',1).replace('191 proved','192 proved',1).replace('Chapter1 has191','Chapter1 has192',1).replace('10,331','10,330',1).replace('48 newly decided','49 newly decided',1).replace('integrated48','integrated49',1);pp.write_text(t)
print(json.dumps({'at':now,'counts':dict(collections.Counter(v['status'] for v in rs)),'checks':len(es),'links':len(ls)},indent=2))
