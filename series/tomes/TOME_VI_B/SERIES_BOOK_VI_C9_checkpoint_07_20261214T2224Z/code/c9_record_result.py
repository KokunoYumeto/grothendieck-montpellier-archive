#!/usr/bin/env python3
"""Write a proved result and its actual attribution/check records directly."""
from pathlib import Path
from datetime import datetime,timezone
import csv,re,json
B=Path(__file__).resolve().parents[1]
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C9'

def read(name):
 with (B/name).open() as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)

def write(name,h,rows):
 p=B/name;q=p.with_suffix(p.suffix+'.tmp')
 with q.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rows)
 q.replace(p)

def current_original_decisions(inv=None,events=None):
 """Count original statuses decided after restoration, excluding old rechecks."""
 if inv is None:_,inv=read('INVENTORY.tsv')
 if events is None:_,events=read('CHECK_EVENTS.tsv')
 start=datetime.fromisoformat(json.loads((B/'records/progress_reviews.json').read_text())['restoration_finished_at_utc'].replace('Z','+00:00'))
 ids={r['original_statement_id'] for r in events if 'SERIES_BOOK_VI_C9' in r['who']}
 result=[]
 for r in inv:
  if r['source']!='index' or not r['status'] or r['source_id'] not in ids:continue
  match=re.search(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})',r['processing_state'])
  if not match:
   current_events=[e for e in events if 'SERIES_BOOK_VI_C9' in e['who'] and e['original_statement_id']==r['source_id']]
   if current_events and all(e['type'] in ('used and rechecked in this run','carried as background without fault found') for e in current_events):continue
  assert match,('A decided original row needs its actual processing date',r['row_id'])
  if datetime.fromisoformat(match[0].replace('Z','+00:00'))>=start:result.append(r)
 return result

def record_result(*,row_id,chapter,label,title,environment,after,checks,credit,reason,
                  faithfulness,records,human_names,human_sources,human_loci,
                  human_reading,source_exposure,scope,events,new_finding='',literature_keys=None,source_tier_basis=None,shared=False,original_status='proved',original_statement=None):
 now=datetime.now(timezone.utc).isoformat();text=(B/chapter).read_text()
 statement=re.search(r'\\label\{'+re.escape(label)+r'\}\s*(.*?)\\end\{'+environment+r'\}',text,re.S)[1].strip()
 statement=re.sub(r'^(?:\\label\{[^}]+\}\s*)+','',statement)
 h,rows=read('INVENTORY.tsv');row=next(r for r in rows if r['row_id']==row_id);assert not row['status'];eid=row['source_id']
 row.update(statement=statement,place=chapter+'; '+label,printed_label=label,status=original_status,checks=checks,credited_to=credit,reason=reason,processing_state='Checked and printed directly in C9 at '+now,printed_components=label)
 write('INVENTORY.tsv',h,rows)
 h,rows=read('STATEMENT_STATUS.tsv');matches=[r for r in rows if r['printed_label']==label]
 if shared:
  assert len(matches)==1
  r=matches[0]
  for field,value in [('origin_scope',credit),('statement_faithfulness',faithfulness),('formal_or_ai_check',checks),('review_records',records)]:r[field]+='; '+value
 else:
  assert not matches
  rows.append(dict(printed_label=label,printed_name=title,origin='ours',origin_scope=credit,statement_faithfulness=faithfulness,formal_or_ai_check=checks,human_expert_review='none recorded',review_records=records))
 write('STATEMENT_STATUS.tsv',h,rows)
 h,rows=read('SOURCE_TIERS.tsv')
 if shared:
  matches=[r for r in rows if r['printed_label']==label];assert len(matches)==1
  matches[0]['search_record']+='; '+source_exposure
  matches[0]['scope']+='; '+scope
 else:rows.append(dict(printed_label=label,tier='d',scope=scope,human_inputs_access=human_loci,basis=source_tier_basis or 'Complete source-exposed proof and separate statement-only re-proof; original AI target credited separately.',search_record=source_exposure))
 write('SOURCE_TIERS.tsv',h,rows)
 h,rows=read('PROVENANCE.tsv');rows.extend([
 dict(statement=label,role='uses',names=human_names,sources=human_sources,locators=human_loci,new_and_whose='',read=human_reading,checked_by=WHO+'; named authors in check events',checked_at=now),
 dict(statement=label,role='new',names='',sources='',locators='',new_and_whose=credit,read=checks,checked_by=WHO,checked_at=now)]);write('PROVENANCE.tsv',h,rows)
 h,rows=read('CHECK_EVENTS.tsv')
 for role,typ,outcome in events:
  assert typ in ('targeted proof check','independent re-proof','computation or formal certificate','used and rechecked in this run','carried as background without fault found')
  rows.append(dict(statement_id=label,date=now,who=WHO+'; '+role,type=typ,outcome=outcome,original_statement_id=eid))
 write('CHECK_EVENTS.tsv',h,rows)
 original=B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY.tsv'
 source=next((r for r in csv.DictReader(original.open(),delimiter='\t') if r['eid']==eid),None)
 h,rows=read('LIBRARY_LINKS.tsv');assert not any(r['eid']==eid for r in rows)
 if source:
  previous=next((r for r in rows if shared and r['label']==label),{})
  rows.append(dict(eid=eid,library_number=source['library_number'],tome='TOME_VI_B',label=label,theorem_number=previous.get('theorem_number',''),page=previous.get('page','')));write('LIBRARY_LINKS.tsv',h,rows)
 h,rows=read('LITERATURE.tsv')
 for r in rows:
  if r['key'] in (literature_keys if literature_keys is not None else ('FinArchiveTwenty','MacLaneAct27','SullivanMiller1984','SullivanMiller1985Correction','Hatcher2002')):
   if label not in r['used_in']:r['used_in']+='; '+label
   if r['key']=='FinArchiveTwenty':r['reading_record']+='; '+row_id+' exact current proof and exposure scopes: '+records+'.'
 write('LITERATURE.tsv',h,rows)
 p=B/'TOME.tex';text=p.read_text();needle=r'\input{'+after+'}';new=r'\input{'+chapter.removesuffix('.tex')+'}'
 if new not in text:
  assert text.count(needle)==1;text=text.replace(needle,needle+'\n'+new)
 else:assert text.count(new)==1
 if new_finding:text=text.replace(r'\section*{New findings}',r'\section*{New findings}'+'\n'+new_finding+'\n',1)
 q=p.with_suffix('.tmp');q.write_text(text);q.replace(p)
 _,inv=read('INVENTORY.tsv');_,all_events=read('CHECK_EVENTS.tsv')
 originals=[r for r in inv if r['source']=='index'];decisions=len(current_original_decisions(inv,all_events))
 pending=sum(not r['status'] for r in originals);op=sum(r['status'].lower().startswith('open') for r in originals);determinate=len(originals)-pending-op
 _,status=read('STATEMENT_STATUS.tsv');new_statements=len(status)-json.loads((B/'records/progress_reviews.json').read_text())['initial_counts']['STATEMENT_STATUS.tsv']
 decision_text=('is checked and printed with its complete proof' if original_status=='proved' else ('is refuted as stated, with the exact counterexample and complete corrected statement printed' if original_status.startswith('false as stated') else 'has its proved clause printed; the full original assertion remains '+original_status))
 note=f'\n### {now} — {title}\n\n{row_id} {decision_text}, with the check scopes stated in CHECK_EVENTS.tsv. C9 now has {decisions} original decisions and {new_statements} new numbered statements. Original inventory {determinate} determinate / {op} open or partial / {pending} pending. The current PDF pair precedes this addition; the next scheduled paired build will refresh them.\n'
 for p in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
  with p.open('a') as f:f.write(note)
 print(row_id,'checked and printed',now,source['library_number'] if source else 'no assigned Library number')
 return now

def record_auxiliary(*,label,title,chapter,after,parent_eid,credit,checks,records,
                     scope,exposure,human_names,human_sources,human_loci,human_reading):
 """Print a derived assertion without inventing an original inventory entry."""
 now=datetime.now(timezone.utc).isoformat()
 h,rows=read('STATEMENT_STATUS.tsv');assert not any(r['printed_label']==label for r in rows)
 rows.append(dict(printed_label=label,printed_name=title,origin='ours',origin_scope=credit,statement_faithfulness=scope,formal_or_ai_check=checks,human_expert_review='none recorded',review_records=records));write('STATEMENT_STATUS.tsv',h,rows)
 h,rows=read('SOURCE_TIERS.tsv');rows.append(dict(printed_label=label,tier='d',scope=scope,human_inputs_access=human_loci,basis='Complete printed derived assertion with the exact proof and check scope declared.',search_record=exposure));write('SOURCE_TIERS.tsv',h,rows)
 h,rows=read('PROVENANCE.tsv');rows.extend([dict(statement=label,role='uses',names=human_names,sources=human_sources,locators=human_loci,new_and_whose='',read=human_reading,checked_by=WHO,checked_at=now),dict(statement=label,role='new',names='',sources='',locators='',new_and_whose=credit,read=checks,checked_by=WHO,checked_at=now)]);write('PROVENANCE.tsv',h,rows)
 h,rows=read('CHECK_EVENTS.tsv');rows.append(dict(statement_id=label,date=now,who=WHO+'; root',type='targeted proof check',outcome=checks,original_statement_id=parent_eid));write('CHECK_EVENTS.tsv',h,rows)
 p=B/'TOME.tex';text=p.read_text();new=r'\input{'+chapter.removesuffix('.tex')+'}'
 if new not in text:
  needle=r'\input{'+after+'}';assert text.count(needle)==1;text=text.replace(needle,needle+'\n'+new);q=p.with_suffix('.tmp');q.write_text(text);q.replace(p)
 for p in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
  with p.open('a') as f:f.write('\n### '+now+' — '+title+'\n\nFully proved derived assertion printed directly, with its exact source and check scopes. No original inventory entry or Results Library number is invented.\n')
 print(label,'auxiliary checked and printed',now)
 return now
