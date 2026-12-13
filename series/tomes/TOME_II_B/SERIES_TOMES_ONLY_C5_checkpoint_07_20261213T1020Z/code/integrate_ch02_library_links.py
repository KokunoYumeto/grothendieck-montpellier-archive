"""Insert individually reviewed canonical links and refresh compiled locators."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, csv, hashlib, json, re
R=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser()
ap.add_argument('--insert',action='store_true')
ap.add_argument('--refresh',action='store_true')
a=ap.parse_args()
rows=list(csv.DictReader((R/'records/CH02_CANONICAL435_PRINTED_MAP.tsv').open(),delimiter='\t'))
specs=[]
for x in rows:
    for label in x['printed_labels'].split(';'):
        specs.append((x['eid'],x['library_number'],x['url'],label))
specs.append(('E:VOL_III_A_MOTIVES:lem-morphic-elliptic-cylinder','401.5',
    'https://kokunoyumeto.github.io/results-library/c/0401/index.html#e-vol-iii-a-motives-lem-morphic-elliptic-cylinder',
    'cor:effective-elliptic-cylinder'))
changes=[]
macro_names={
    '435.1':'albaneseparametersresultlink',
    '435.2':'cylinderresultlink',
    '435.3':'albanesebundleresultlink',
    '435.4':'albaneserationalresultlink',
    '435.5':'albaneseopenmovementresultlink',
    '435.6':'albanesedivisibilityresultlink',
    '435.7':'albanesesurfaceresultlink',
    '435.8':'albanesesheafresultlink',
    '435.9':'rectanglesresultlink',
    '435.10':'albanesedefectresultlink',
    '435.11':'albanesewalkerresultlink',
    '435.12':'albanesesupportresultlink',
    '435.13':'albaneseevendegreeresultlink',
    '401.5':'effectiveellipticresultlink',
}
if a.insert:
    files=list((R/'chapters').glob('*.tex'))
    style=R/'tools/resultslinks.sty'
    metadata=style.read_text()
    for eid,num,url,label in specs:
        direct='\\resultlibrary{'+num+'}{'+url.replace('#',r'\#')+'}'
        definition='\\newcommand{\\'+macro_names[num]+'}{'+direct+'}'
        if definition not in metadata:
            assert '\\newcommand{\\'+macro_names[num]+'}' not in metadata
            metadata+=definition+'\n'
    style.write_text(metadata)
    for p in files:
        s=p.read_text();old=s
        for eid,num,url,label in specs:
            direct='\\resultlibrary{'+num+'}{'+url.replace('#',r'\#')+'}'
            s=s.replace(direct,'\\'+macro_names[num]+'{}')
        if s!=old:
            p.write_text(s)
    for eid,num,url,label in specs:
        needle='\\label{'+label+'}\n'
        found=[p for p in files if needle in p.read_text()]
        assert len(found)==1,label
        p=found[0];s=p.read_text();start=s.index(needle)+len(needle)
        stop=s.find('\\end{',start);body=s[start:stop]
        link='\\'+macro_names[num]+'{}'
        existing='\\'+macro_names[num] in body
        if not existing:
            s=s[:start]+link+'\n'+s[start:];p.write_text(s)
            changes.append({'eid':eid,'label':label,'library_number':num,'file':str(p.relative_to(R))})
    (R/'records/CH02_CANONICAL_LINK_INSERTION.json').write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'changes':changes,'scope':'Exact canonical statement/clause matches, not new mathematical admissions.'},indent=2)+'\n')
if a.refresh:
    dest=R/'LIBRARY_LINKS.tsv'
    with dest.open() as f:
        reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;links=list(reader)
    before=hashlib.sha256(dest.read_bytes()).hexdigest()
    for eid,num,url,label in specs:
        if not any(x['eid']==eid and x['label']==label for x in links):
            links.append(dict(eid=eid,library_number=num,tome='TOME_II_B',label=label,theorem_number='',page=''))
    aux=(R/'TOME.aux').read_text()
    for x in links:
        m=re.findall(r'\\newlabel\{'+re.escape(x['label'])+r'\}\{\{([^{}]*)\}\{([^{}]*)\}',aux)
        assert len(m)==1,x['label']
        x['theorem_number'],x['page']=m[0]
    with dest.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(links)
    (R/'records/CHECKPOINT_06_LIBRARY_LINKS.json').write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'prior_sha256':before,'new_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'aux_sha256':hashlib.sha256((R/'TOME.aux').read_bytes()).hexdigest(),'rows':len(links),'scope':'Compiled result locators only; no automatic inventory admission.'},indent=2)+'\n')
print(json.dumps({'inserted':len(changes),'refreshed':a.refresh}))
