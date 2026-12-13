#!/usr/bin/env python3
"""Admit one complete, hash-bound formal proof; no mathematical gate bypass.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; Tome VI.B.
"""
import csv,datetime,difflib,hashlib,io,json,re,sys
from pathlib import Path
from zoneinfo import ZoneInfo
B=Path(__file__).resolve().parents[1];ROOT=B.parent
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; Tome VI.B'
def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def sha(p):return sha_bytes(p.read_bytes())
def read(p):
 with p.open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def encoded(fields,rows):
 s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);return s.getvalue().encode()
def main():
 cfgpath=Path(sys.argv[1]).resolve();C=json.loads(cfgpath.read_text());R=cfgpath.parent
 assert R.parent==B/'records' and not (R/'ADMISSION.json').exists()
 ready=json.loads((R/'READY.json').read_text());review=json.loads((R/'ROOT_FINAL_REVIEW.json').read_text())
 assert ready['status']==review['status']=='PASS' and review['full_printable_read'] and not review['remaining_math_gaps']
 assert all(sha(R/p)==h for p,h in ready['files'].items())
 source=R/C['candidate'];assert sha(source)==ready['candidate_sha256']==C['candidate_sha256']
 text=source.read_text();label=C['label'];anchor='\\label{'+label+'}';link='\\resultslibrary{'+C['library_number']+'}{'+C['url'].replace('#','\\#')+'}'
 assert text.count(anchor)==text.count(link)==1
 text=text.replace(link+'\n','');at=text.index(anchor)+len(anchor);text=text[:at]+'\n'+link+text[at:]
 match=re.search(r'\\begin\{'+C['kind']+r'\}(?:\[([^]]*)\])?\s*\\label\{'+re.escape(label)+r'\}(.*?)\\end\{'+C['kind']+r'\}',text,re.S);assert match
 title,body=match.groups();statement=re.sub(r'\s+',' ',body).strip()
 now=datetime.datetime.now(datetime.timezone.utc);stamp=now.isoformat();statepath=ROOT/'CONTINUATION_STATE.json';state=json.loads(statepath.read_text());counts=state['counts']
 assert state['new_mathematical_admissions']==C['expected_session_admissions']
 invf,inv=read(B/'INVENTORY.tsv');row=next(x for x in inv if x['row_id']==C['row_id']);assert not row['status'] and row['source_id']==C['eid'];oldrow=row.copy()
 lf,links=read(B/'LIBRARY_LINKS.tsv');assert not any(x['eid']==C['eid'] for x in links)
 chapter=B/C['chapter'];assert not chapter.exists()
 targets={};before={}
 def stage(path,data):
  path=Path(path);before[path]=path.read_bytes() if path.exists() else None;targets[path]=data.encode() if isinstance(data,str) else data
 def addtable(name,extra):
  fields,rows=read(B/name);assert all(set(x)==set(fields) for x in extra),name;stage(B/name,encoded(fields,rows+extra))
 place='Chapter6, '+C['chapter'];evidence=C['evidence'];credit=C['credit'];reason=C['reason']
 update=dict(statement=statement,place=place,printed_label=label,status='proved',checks=evidence,credited_to=credit,reason=reason,processing_state='Complete printed proof admitted '+stamp+'; matching full-book PDF pending.',printed_components=label)
 row.update(update);fresh={k:'' for k in invf};fresh.update(update,row_id=C['printed_row_id'],source='printed statement',source_id=label,kind=C['kind'],source_title=title);assert not any(x['row_id']==fresh['row_id'] for x in inv);inv.append(fresh)
 stage(B/'INVENTORY.tsv',encoded(invf,inv));stage(chapter,text)
 fp=B/'chapters/finite_models.tex';oldtext=fp.read_text();needle='\\input{'+C['after_chapter']+'}';assert oldtext.count(needle)==1;stage(fp,oldtext.replace(needle,needle+'\n\\input{'+str(Path(C['chapter']).with_suffix(''))+'}'))
 fp=B/'TOME.tex';oldtext=fp.read_text();needle='Explicit integral nerve cycles give a spherical basis.';assert oldtext.count(needle)==1;stage(fp,oldtext.replace(needle,C['intro_tex']+'\n\n'+needle))
 events=[dict(statement_id=label,date=stamp,who=ATTR+'; '+who,type=kind,outcome=outcome,original_statement_id=C['eid']) for who,kind,outcome in C['events']];addtable('CHECK_EVENTS.tsv',events)
 addtable('PROVENANCE.tsv',[dict(statement=label,role='uses',names=C['human_names'],sources=C['source_keys'],locators=C['source_locators'],new_and_whose=credit,read=C['source_read_scope'],checked_by=ATTR,checked_at=stamp),dict(statement=label,role='new',names='',sources='',locators='',new_and_whose=ATTR+'; '+C['new_proof_scope']+' '+credit,read=evidence,checked_by=ATTR+'; separate proof roles and root audit',checked_at=stamp)])
 addtable('SOURCE_TIERS.tsv',[dict(printed_label=label,tier='a',scope=title,human_inputs_access=credit,basis=evidence,search_record=C['source_read_scope'])])
 addtable('STATEMENT_STATUS.tsv',[dict(printed_label=label,printed_name=title,origin='ours',origin_scope=C['new_proof_scope'],statement_faithfulness=reason,formal_or_ai_check=ATTR+'; '+evidence+' No proof-assistant certificate.',human_expert_review='none recorded',review_records=str(R.relative_to(B))+'/ADMISSION.json; READY.json; ROOT_FINAL_REVIEW.json')])
 addtable('METHOD_CREDITS.tsv',[dict(label=label,precedent=C['method_precedent'],locator=C['source_locators'],method=C['method'],status=credit)])
 pending=dict(eid=C['eid'],library_number=C['library_number'],tome='TOME_VI_B',label=label,theorem_number='',page='');links.append(pending);stage(B/'LIBRARY_LINKS.tsv',encoded(lf,links))
 if C.get('bibliography_fragment'):
  p=B/'TOME_references.bib';bib=p.read_text();fragment=(R/C['bibliography_fragment']).read_text();key=C['literature']['key'];assert not re.search(r'@\w+\{'+re.escape(key)+r'\s*,',bib);stage(p,bib+'\n'+fragment)
  addtable('LITERATURE.tsv',[C['literature']])
 counts.update(all_inventory_rows=len(inv),determinate=counts['determinate']+1,pending=counts['pending']-1,all_undecided_rows=counts['all_undecided_rows']-1,numbered=counts['numbered']+1,statement_status_rows=counts['statement_status_rows']+1)
 assert len(list(csv.DictReader(io.StringIO(targets[B/'STATEMENT_STATUS.tsv'].decode()),delimiter='\t')))==counts['statement_status_rows']
 session=C['expected_session_admissions']+1
 state.update(recorded_at_utc=stamp,recorded_at_europe_berlin=now.astimezone(ZoneInfo('Europe/Berlin')).isoformat(),new_mathematical_admissions=session,fresh_mathematical_proof_checks=state['fresh_mathematical_proof_checks']+1,accepted_pdf_pair_matches_current_source=False,accepted_pdf_pair_matches_current_typesetting_inputs=False)
 state['active_next_target']=C['next_target'];state['current_state_precedence'].insert(0,str((R/'ADMISSION.json').relative_to(ROOT)));stage(statepath,json.dumps(state,indent=2)+'\n')
 note='## '+C['note_title']+' — '+stamp+'\n\n'+ATTR+'\n\n'+C['note']+'\n\nOriginal inventory: '+str(counts['determinate'])+' determinate,28 open/partial,'+str(counts['pending'])+' pending of4623. There are '+str(counts['numbered'])+' numbered statements plus3 nonnumbered discussions, '+str(counts['findings'])+' source findings and '+str(session)+' original admissions in this session. Tome VI.B remains INCOMPLETE; Tome VI.A remains unopened. '+state['accepted_pdf_pair']+' remains the accepted prior PDF pair; this new statement and its exact Library map row require the next matching full-book build and actual page/link review. This admission follows checkpoint04 and Review01 and will enter the next scheduled archive.\n'
 for name in ['REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','PROGRESS_LEDGER.md','REFEREE.md','NEW_FINDINGS.md']:stage(B/name,note+'\n'+(B/name).read_text())
 stage(ROOT/'PROGRESS_LEDGER.md',note+'\n'+(ROOT/'PROGRESS_LEDGER.md').read_text())
 for name,key in [('DECISIVE_STEPS.md','decisive'),('NOTATION.md','notation')]:stage(B/name,'## '+C['note_title']+' — '+stamp+'\n\n'+C[key]+'\n\n'+(B/name).read_text())
 fp=B/'records/HOW_THE_RUN_WORKED.md';stage(fp,fp.read_text()+'\n'+note)
 beforehash={str(p.relative_to(ROOT)):None if data is None else sha_bytes(data) for p,data in before.items()};(R/'ADMISSION_BEFORE.json').write_text(json.dumps({'at_utc':stamp,'hashes':beforehash,'configuration_sha256':sha(cfgpath)},indent=2)+'\n')
 staged=[]
 for p,data in targets.items():
  tmp=p.with_name(p.name+'.admission-new');assert not tmp.exists();tmp.write_bytes(data);staged.append((p,tmp))
 for p,tmp in staged:tmp.replace(p)
 diffs=R/'ADMISSION_DIFFS';diffs.mkdir();changes=[]
 for p,oldbytes in before.items():
  newbytes=p.read_bytes();oldtext=(oldbytes or b'').decode();newtext=newbytes.decode();rel=str(p.relative_to(ROOT))
  if newbytes!=oldbytes:
   (diffs/(rel.replace('/','__')+'.diff')).write_text(''.join(difflib.unified_diff(oldtext.splitlines(True),newtext.splitlines(True),fromfile=rel+' before',tofile=rel+' after')))
   changes.append(dict(path=rel,before_sha256=beforehash[rel],after_sha256=sha_bytes(newbytes)))
 (R/'PENDING_COMPILED_LIBRARY_ROWS.json').write_text(json.dumps({'at_utc':stamp,'rows':[pending],'status':'Exact identities admitted; next settled production and actual page/link review pending.'},indent=2)+'\n')
 receipt=dict(at_utc=stamp,attribution=ATTR,status='One original and one complete formal statement admitted; matching main PDF pending.',original_rows_decided=[C['row_id']],original_rows_before={C['row_id']:oldrow},printed_statements=[dict(row_id=C['row_id'],label=label,title=title,kind=C['kind'],eid=C['eid'],library_number=C['library_number'],url=C['url'],reason=reason)],printed_tex={C['chapter']:sha(chapter)},candidate_sha256=sha(source),ready_sha256=sha(R/'READY.json'),configuration_sha256=sha(cfgpath),counts=counts,changes=changes)
 (R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({k:receipt[k] for k in ['at_utc','status','original_rows_decided','counts']},indent=2))
if __name__=='__main__':main()
