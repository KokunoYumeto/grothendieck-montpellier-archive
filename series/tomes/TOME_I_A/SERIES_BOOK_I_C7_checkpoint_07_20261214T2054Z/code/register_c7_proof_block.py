"""Register a completed, reviewed proof block. This is bookkeeping, not a proof test.

The JSON specification identifies actual mathematical checks and their evidence.
Exact printed statements are extracted from the current chapter environments.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, sys

A = Path(__file__).resolve().parents[1]
spec = json.loads(Path(sys.argv[1]).read_text())
now = datetime.now(timezone.utc).isoformat()
credit = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode'
names = ['INVENTORY','CHECK_EVENTS','PROVENANCE','SOURCE_FINDINGS','LITERATURE','LIBRARY_LINKS','GLOSSARY']
tables, fields = {}, {}
for name in names:
    with (A/(name+'.tsv')).open(newline='') as stream:
        reader=csv.DictReader(stream,delimiter='\t'); fields[name]=reader.fieldnames; tables[name]=list(reader)

def append(name, keys, data):
    assert not set(data)-set(fields[name]), (name,set(data)-set(fields[name]))
    if not any(all(row.get(k,'')==str(data.get(k,'')) for k in keys) for row in tables[name]):
        tables[name].append({k:str(data.get(k,'')) for k in fields[name]})

def printed(label):
    found=[]
    for path in (A/'chapters').glob('*.tex'):
        text=path.read_text()
        if '\\label{'+label+'}' not in text: continue
        for m in re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary|counterexample|remark)\}(.*?)\\end\{\1\}',text,re.S):
            if '\\label{'+label+'}' not in m.group(): continue
            body=m.group(2).lstrip()
            if body.startswith('['):
                depth=0
                for i,ch in enumerate(body):
                    if ch=='[':depth+=1
                    elif ch==']':
                        depth-=1
                        if depth==0:body=body[i+1:];break
            body=re.sub(r'\\label\{[^}]+\}','',body).strip()
            found.append((str(path.relative_to(A)),m.group(1),body))
    assert len(found)==1,(label,len(found))
    return found[0]

mapping={}
if spec.get('mapping'):
    with (A/spec['mapping']).open(newline='') as stream:
        for row in csv.DictReader(stream,delimiter='\t'):
            mapping[int(row['original_line'])]=row
packet=json.loads((A/spec['packet']).read_text()) if spec.get('packet') else {'entries':[]}
originals={int(x['original_line']):x for x in packet['entries']}
processed=[]
for item in spec['entries']:
    n=item.get('original_line'); auxiliary=n is None
    native=mapping.get(n,{})
    source_id=item.get('source_id') or originals[n]['id']
    label=item['label']; status=item.get('status','proved')
    place,kind,body=printed(label)
    rows=[r for r in tables['INVENTORY'] if r['source_id']==source_id]
    if auxiliary and not rows:
        row={k:'' for k in fields['INVENTORY']}
        row.update(row_id=source_id,source='C7 supporting mathematical result',source_id=source_id)
        tables['INVENTORY'].append(row)
    else:
        assert len(rows)==1,(source_id,len(rows));row=rows[0]
        assert not row['status'] or row['printed_label']==label,(source_id,row['status'],row['printed_label'])
    reason=item.get('reason') or native.get('exact_link') or native.get('scope_note','Complete statement and proof in the cited current fragment.')
    source_detail=native.get('native_sources') or '; '.join(filter(None,[native.get('native_locator',''),native.get('source_url','')])) or spec.get('source_note','Current proof and its exact sources.')
    if item.get('original_line') in [1023,1024,1041]:
        reason+=' The supplied indexed original is already a negative/corrective statement; it is proved, although the positive native source assertion is refuted.'
    checks=[]
    stages=['ROOT'] if auxiliary else ['ROOT','INITIAL','SOURCE']
    for stage in stages:
        eid=spec['event_prefix']+':'+str(n if n is not None else source_id)+':'+stage
        typ='targeted proof check'
        if stage=='INITIAL':typ=item.get('initial_type',spec.get('initial_type','independent re-proof'))
        if stage=='ROOT' and status=='false as stated':typ="refuted, with the refined statement's id"
        if stage=='INITIAL' and item.get('established'):typ='used and rechecked in this run'
        outcome='COMPLETE_DERIVATION_CHECKED'
        if status=='open':outcome=item.get('open_outcome','SPECIFIED_COMPONENTS_PROVED;ORIGINAL_REMAINS_OPEN')
        elif status=='false as stated':outcome='COUNTEREXAMPLE_AND_REFINED_STATEMENT_CHECKED'
        elif stage=='SOURCE':outcome='EXACT_SOURCE_SCOPE_COMPARED'
        outcome=item.get('stage_outcomes',{}).get(stage,outcome)
        evidence=item.get({'ROOT':'root_evidence','INITIAL':'initial_evidence','SOURCE':'source_evidence'}[stage],spec.get({'ROOT':'root_evidence','INITIAL':'initial_evidence','SOURCE':'source_evidence'}[stage],''))
        scope=item.get('stage_scopes',{}).get(stage,reason if stage!='SOURCE' else source_detail)
        append('CHECK_EVENTS',['event_id'],dict(statement_id=label,date='2026-12-14',who=credit+('; separate same-model worker' if stage=='INITIAL' else '; root/source-aware integration'),type=typ,outcome=outcome,event_id=eid,row_id=source_id,event_utc=spec.get('initial_utc','') if stage=='INITIAL' else spec.get('mathematical_utc',now),scope=scope,evidence=evidence,source_ledger=spec.get('source_note','Exact statement packet and native/public comparison retained.'),independence=spec.get('independence','Separate statement-first derivation followed by source-aware comparison and root rederivation. Earlier exposures remain disclosed.'),registration_note=spec.get('registration_note','Completed mathematical work registered.')+' Current registration bytes written '+now,linked_statement_ids=source_id,refined_statement_id=item.get('refined','') if status=='false as stated' else ''))
        checks.append(eid)
    old=[x.strip() for x in row['checks'].split(';') if x.strip()]
    row.update(kind=kind,statement=body,place=place,printed_label=label,status=status,checks='; '.join(dict.fromkeys(old+checks)),credited_to=credit+'; '+native.get('human_credit',item.get('human_credit','Exact human prerequisites and earlier AI provenance in the printed source credit.')),reason=reason+' Whole-entry provenance is tier(d) unless its exact earlier human statement is explicitly identified; no priority claim.')
    for role,src,read in [('source',source_detail,'Full current mathematical fragment and the cited comparison; all declared exposure limitations retained.'),('human inputs and retained comparison',native.get('human_credit',item.get('human_credit','Immediate printed human source credit.')),'Only the bounded primary passages explicitly identified in the comparison are claimed as read.')]:
        append('PROVENANCE',['statement','role','sources'],dict(statement=row['row_id'],role=role,names=credit if role=='source' else src,sources=src,locators=src,new_and_whose=reason,read=read,checked_by=credit+'; root and separate same-model comparator',checked_at=spec.get('mathematical_utc',now)))
    number=native.get('library_number',native.get('fixed_result_number',native.get('library_result',item.get('library_number',''))))
    if number:append('LIBRARY_LINKS',['eid','library_number'],dict(eid=source_id,library_number=number,tome='A',label=label,theorem_number='',page=''))
    processed.append({'original_line':n,'source_id':source_id,'label':label,'status':status})
for finding in spec.get('findings',[]):append('SOURCE_FINDINGS',['finding_id'],finding)
for lit in spec.get('literature',[]):append('LITERATURE',['identifier'],lit)
for term in spec.get('glossary',[]):append('GLOSSARY',['english','notation'],term)
for event in spec.get('extra_events',[]):append('CHECK_EVENTS',['event_id'],event)
for name in names:
    with (A/(name+'.tsv')).open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=fields[name],delimiter='\t');writer.writeheader();writer.writerows(tables[name])
for parent,fragments in spec.get('includes',{}).items():
    path=A/parent;text=path.read_text()
    for fragment in fragments:
        line='\\input{'+fragment+'}'
        if line not in text:text+='\n'+line+'\n'
    path.write_text(text)
if spec.get('bibliography'):
    path=A/'TOME_references.bib';text=path.read_text()
    entries=re.split(r'(?=^@\w+\{)',(A/spec['bibliography']).read_text(),flags=re.M)
    keys=set(re.findall(r'^@\w+\{([^,]+),',text,re.M))
    for entry in entries:
        match=re.match(r'@\w+\{([^,]+),',entry)
        if match and match.group(1) not in keys:text+='\n'+entry;keys.add(match.group(1))
    path.write_text(text)
decided=[r for r in tables['INVENTORY'] if r['status'] in ['proved','known, cited','false as stated','false as stated, with the counterexample and the corrected statement']]
report={'registration_utc':now,'mathematical_utc':spec.get('mathematical_utc'),'entries':processed,'inventory_rows':len(tables['INVENTORY']),'represented':len(decided),'canonical':len({r['printed_label'] for r in decided}),'blank':sum(not r['status'] for r in tables['INVENTORY']),'status_counts':{s:sum(r['status']==s for r in tables['INVENTORY']) for s in sorted({r['status'] for r in tables['INVENTORY']})},'tables':{n:len(tables[n]) for n in names}}
(A/spec['report']).write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='entries'},indent=2))
