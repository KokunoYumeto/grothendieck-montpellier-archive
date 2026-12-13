"""Maintain bibliographic, reading and status records from actual chapter inputs."""
from pathlib import Path
import ast
import csv
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]

def fields(text):
    result={}
    pos=0
    while True:
        match=re.search(r'(\w+)\s*=\s*\{',text[pos:])
        if not match:break
        key=match[1];start=pos+match.end();end=start;depth=1
        while end<len(text) and depth:
            if text[end]=='{' and (end==0 or text[end-1]!='\\'):depth+=1
            if text[end]=='}' and (end==0 or text[end-1]!='\\'):depth-=1
            end+=1
        result[key]=text[start:end-1]
        pos=end
    return result

def table(name,columns,rows,keep=None):
    old=[]
    path=ROOT/name
    if keep is not None and path.exists():
        with path.open(newline='') as stream:
            old=[row for row in csv.DictReader(stream,delimiter='\t') if keep(row)]
    with (ROOT/name).open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=columns,delimiter='\t')
        writer.writeheader();writer.writerows(old+rows)

def literature_role(key, author):
    if key=='Hua2026':
        return 'AI-produced proof and correction record; Michel Hua sole credited contributor; actual human mathematical inputs recorded separately'
    ai_author=bool(re.search(r'(?:GPT-\d|Claude\s+(?:Opus|Fable|Sonnet|Haiku|Code)\b)',author))
    if key in {'CSAIConformal2026','CSHua67'} or ai_author:
        return 'Earlier AI theorem, commentary and historical proof/check attribution; human inputs recorded separately'
    return 'Human source at the inspected statement and proof scope'

bib=(ROOT/'TOME_references.bib').read_text()
entries=[]
starts=list(re.finditer(r'@\w+\{([^,]+),',bib))
for index,match in enumerate(starts):
    end=starts[index+1].start() if index+1<len(starts) else len(bib)
    row=fields(bib[match.end():end]);row['identifier']=match[1]
    entries.append(row)

chapter='\n'.join(path.read_text() for path in sorted((ROOT/'chapters').glob('*.tex')))
citations={row['identifier']:[] for row in entries}
for match in re.finditer(r'\\cite\w*\*?(?:\[[^]]*\])*\{([^}]+)\}',chapter):
    labels=re.findall(r'\\label\{([^}]+)\}',chapter[:match.start()])
    label=labels[-1] if labels else 'ch:flags'
    for key in match[1].split(','):
        citations.setdefault(key.strip(),[]).append(label)
literature=[]
for entry in entries:
    key=entry['identifier']
    literature.append({'identifier':key,'authors':entry.get('author',''),
      'title':entry.get('title',''),'date':entry.get('year',''),
      'address':entry.get('url',entry.get('doi','Supplied text; exact record in the bibliography')),
      'where_used':'; '.join(dict.fromkeys(citations.get(key,[]))) or 'Chapter source comparison and bibliography',
      'how_used':literature_role(key,entry.get('author','')),
      'verification':entry.get('note','')})
table('LITERATURE.tsv',list(literature[0]),literature)

metadata={}
tree=ast.parse((ROOT/'code/record_flags.py').read_text())
for item in tree.body:
    if isinstance(item,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='metadata' for t in item.targets):
        metadata=ast.literal_eval(item.value)
sources=[]
for label,values in metadata.items():
    names,titles,locators,role,credit=values
    sources.append({'printed_label':label,'human_names':names,'human_works':titles,
                    'inspected_locators':locators,'relation':role,
                    'access':'Supplied human text or primary author/publisher text, as specified by LITERATURE.tsv and the independent source audit.'})
folder=ROOT/'records/sources';folder.mkdir(parents=True,exist_ok=True)
human_receipt=ROOT.parent/'work_analysis/human_sources/receipts.json'
receipts=json.loads(human_receipt.read_text()) if human_receipt.exists() else []
(folder/'flags_sources.json').write_text(json.dumps({'statement_sources':sources,'retrieval_receipts':receipts},ensure_ascii=False,indent=2)+'\n')

readings=[]
source=ROOT.parent/'source_tome'
for scan in range(36,44):
    name=f'76_scan{scan:03d}.tex'
    candidates=list((source/'his_english').rglob(name))+list((source/'his_french').rglob(name))
    readings.append({'cote':'76','scan':str(scan),'page_file':name,
       'read_scope':'Supplied page text at the normalized-filtration and cartographic statements; compared with the relevant earlier AI notes.',
       'mathematical_use':{36:'Finite normalized-cell and filtration definitions.',37:'Admissible maps and finite-sheet boundary data.',38:'Incidences, full flags and the two local sides.',39:'Theorem 1 compared with the fold, boundary-degree and restricted-equivalence proofs.',40:'Higher-generator quotient formula and normalized incidence cascade.',41:'Cone realization and the transitions between partial flags.',42:'The map correspondence and its proposed inverse.',43:'Essential-image question and its decision problem.'}[scan],
       'reading_flag':'Scan and written foliation are distinguished. The original morphism assertion is used with the explicit corrections proved in the chapter.',
       'source_sha256':'; '.join(hashlib.sha256(p.read_bytes()).hexdigest() for p in candidates),
       'checked_by':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root and independent worker prompt_scope_audit'})
table('records/READING_SCOPE.tsv',list(readings[0]),readings,lambda row:row.get('cote')!='76')
if not (ROOT/'READING_FLAGS.tsv').exists():
    table('READING_FLAGS.tsv',['cote','page_file','line','transcription_has','likely_reading','why','how_sure'],[])

statements=json.loads((ROOT/'records/FLAGS_PRINTED_STATEMENTS.json').read_text())
statuses=[]
known={'def:flags-filtration','lem:flags-manifold','prop:flags-orthogonality'}
for statement in statements:
    label=statement['label']
    statuses.append({'label':label,'origin':'known human construction or input' if label in known else 'earlier AI result or compound refinement from named human inputs',
       'statement_faithfulness':'Exact printed domain and all clauses compared in records/flags_statement_verdicts.tsv.',
       'formal_or_ai_check':'Separate same-model independent derivation where recorded; targeted proof/source check and finite computations listed in CHECK_EVENTS.tsv.',
       'human_expert_review':'none recorded',
       'access_tier':'a' if label=='def:flags-filtration' else 'd',
       'tier_reason':'Human manuscript definition read at its supplied locator.' if label=='def:flags-filtration' else 'The printed assertion and proof assemble or refine the named inspected human inputs; exact whole-statement comparison is recorded in the independent gates.',
       'mathematical_status':'open, with everything proved about it' if statement['kind']=='question' else ('known, cited' if statement['kind']=='definition' else 'proved')})
table('records/STATEMENT_STATUS.tsv',list(statuses[0]),statuses,lambda row:':flags-' not in row.get('label',''))

runtime_receipts=[{'url':'https://deb.debian.org/debian/pool/main/t/texlive-base/texlive-luatex_2024.20250309-1_all.deb','bytes':29141396,'sha256':'c6601d6856af0b9cd25c64fcdab4a219a6ce7fd7a37724f532305add28fc72ff'},
 {'url':'https://mirrors.ctan.org/macros/latex/contrib/ulem/ulem.sty','bytes':15682,'sha256':'c97c15736b46cf13071c52070c07aa933fc8253748422d0df56e97286b563685'},
 {'url':'https://mirrors.ctan.org/fonts/libertinus-fonts/otf/LibertinusSerif-Regular.otf','bytes':337132,'sha256':'eaca0213ab907e36524aa61130ed5b8faa8c0b0f54e74bf84b7c87e85ba25df7'}]
(ROOT/'records/build/RUNTIME_INPUTS.json').write_text(json.dumps(runtime_receipts,indent=2)+'\n')
print(json.dumps({'bibliography_entries':len(entries),'reading_records':len(readings),'statement_status_records':len(statuses)},indent=2))
