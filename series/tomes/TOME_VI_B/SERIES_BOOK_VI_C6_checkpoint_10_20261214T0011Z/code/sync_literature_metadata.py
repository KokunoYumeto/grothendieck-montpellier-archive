"""Index all cited bibliography records without inventing new source readings."""
from pathlib import Path
import csv, datetime, json, re

B=Path(__file__).resolve().parents[1]
def table(p):
    with p.open(newline='') as f: return list(csv.DictReader(f,delimiter='\t'))

def parse_fields(block):
    result={}
    pat=re.compile(r'([A-Za-z][A-Za-z0-9_]*)\s*=\s*')
    pos=block.index(',')+1
    while True:
        m=pat.search(block,pos)
        if not m: break
        start=m.end(); end=start
        if block[start]=='{':
            depth=1; end=start+1
            while end<len(block) and depth:
                if block[end]=='{' and block[end-1]!='\\': depth+=1
                if block[end]=='}' and block[end-1]!='\\': depth-=1
                end+=1
            value=block[start+1:end-1]
        elif block[start]=='"':
            end=start+1
            while end<len(block) and not (block[end]=='"' and block[end-1]!='\\'): end+=1
            value=block[start+1:end]; end+=1
        else:
            end=block.find(',',start)
            if end<0: end=len(block)
            value=block[start:end].strip()
        result[m[1].lower()]=' '.join(value.split())
        pos=end
    return result

bib=(B/'TOME_references.bib').read_text()
entries={}
for block in re.split(r'(?=^@)',bib,flags=re.M):
    m=re.match(r'@\w+\{([^,]+),',block)
    if m: entries[m[1]]=parse_fields(block)
old=table(B/'LITERATURE.tsv'); rows={r['key']:r for r in old}
prov=table(B/'PROVENANCE.tsv')
uses={key:[] for key in entries}
for p in [B/'TOME.tex',*(B/'chapters').glob('*.tex')]:
    s=p.read_text()
    for m in re.finditer(r'\\(?:cite|citep|citet|nocite)(?:\[[^\]]*\])*\{([^}]+)\}',s):
        for key in m[1].split(','):
            key=key.strip()
            if key in uses:
                labels=re.findall(r'\\label\{([^}]+)\}',s[:m.start()])
                locus=str(p.relative_to(B))+((' ['+labels[-1]+']') if labels else '')
                if locus not in uses[key]: uses[key].append(locus)
added=[]; updated=[]
fields=['key','access_tier','source','reading_record','scope','identifier','authors','title','date','used_in','how_used']
for key, info in entries.items():
    related=[p for p in prov if key in [x.strip() for x in p['sources'].split(';')]]
    if key not in rows:
        added.append(key)
        rows[key]=dict(key=key,access_tier='not newly assessed',source='TOME_references.bib',
            reading_record='Statement-specific PROVENANCE.tsv rows; the version and reading limits recorded in TOME_references.bib',
            scope='Metadata registration only in this synchronization. Earlier actual source readings retain their individually recorded scope; no whole-work reading is asserted.')
    row=rows[key]
    identifiers=[]
    for name in ['doi','eprint','isbn','url']:
        if info.get(name): identifiers.append(name+': '+info[name])
    row.update(identifier='; '.join(identifiers),authors=info.get('author',''),title=info.get('title',''),
        date=info.get('year','undated; no publication date inferred'),used_in='; '.join(uses[key]),
        how_used=' | '.join(dict.fromkeys(p['locators'] for p in related)) or info.get('annotation') or info.get('note') or 'See the actual citation contexts listed in used_in; no new proof claim made by this metadata index.')
    updated.append(key)
with (B/'LITERATURE.tsv').open('w',newline='') as f:
    z=csv.DictWriter(f,fieldnames=fields,delimiter='\t'); z.writeheader()
    for key in sorted(rows): z.writerow({k:rows[key].get(k,'') for k in fields})
receipt=dict(at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),bibliography_entries=len(entries),
    literature_rows=len(rows),newly_registered_keys=added,metadata_columns=fields[5:],
    source_reading_limit='This is an index of existing bibliographic fields, citation contexts and provenance locators. It performs no source access or new mathematical verification.',
    movement=False)
(B/'records/LITERATURE_METADATA_SYNC.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
