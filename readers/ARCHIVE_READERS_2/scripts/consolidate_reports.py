#!/usr/bin/env python3
"""Consolidate reviewed fragments and check complete page/hunk coverage."""
import argparse, csv, hashlib, json, re
from collections import Counter
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]
PREFIXES=['root_new10','motives','topology','other']
HEADERS={
 'CHANGES_EN':['page','hunk','English before','English now','kind of change','note'],
 'TERMS_CHANGED':['page','line','French','English before','English now','rule or glossary row'],
 'TERMS_ADDED':['French','English','pages','why'],
 'SUSPECT_READINGS':['page','line','text as it stands','why it looks misread','most likely reading','misreading or slip','certainty'],
 'CHECK_EVENTS':['statement id','date','who (model, effort, run)','type','outcome'],
 'EN_WRITTEN_HERE':['page','lines'],
}
ALIASES={'who':'who (model, effort, run)','origin':'misreading or slip','confidence':'certainty'}

def rows(path,raw=False):
    with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE if raw else csv.QUOTE_MINIMAL))

def write(path,head,data):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=head,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',type=Path,default=OUT.parent/'archive_work');p.add_argument('--allow-incomplete',action='store_true');a=p.parse_args()
    pages=rows(a.source/'records/PAGES.tsv',True);hunks=rows(a.source/'changes/HUNKS.tsv',True)
    order={x['page']:i for i,x in enumerate(pages)};combined={};issues=[]
    for name,head in HEADERS.items():
        data=[]
        for prefix in PREFIXES:
            path=OUT/'reports'/(prefix+'_'+name+'.tsv')
            if not path.exists():continue
            for row in rows(path):
                row={ALIASES.get(k,k):v for k,v in row.items()}
                if set(row)!=set(head):raise ValueError(f'Unexpected schema in {path.name}: {list(row)}')
                data.append(row)
        if 'page' in head:
            data.sort(key=lambda x:(order[x['page']],int(x.get('hunk') or x.get('line') or 0)))
        if name=='CHECK_EVENTS':
            for row in data:
                if row['statement id'].startswith('10_scan0') and row['who (model, effort, run)'].startswith('GPT-6 Astra (ChatGPT Pro mode)'):
                    row['type']='used and rechecked in this run'
            data.append({'statement id':'none — all other statements','date':'2026-12-02','who (model, effort, run)':'GPT-6 Astra Pro; reasoning effort not exposed; run 20261202-archive-readers-2','type':'none','outcome':'No mathematical check event is claimed for any other statement. Translation, terminology review, and typesetting are not proof checks.'})
        write(OUT/(name+'.tsv'),head,data);combined[name]=data
    expected={(x['page'],x['hunk']) for x in hunks}
    counts=Counter((x['page'],x['hunk']) for x in combined['CHANGES_EN'] if x['hunk']!='0')
    missing=sorted(expected-set(counts));extra=sorted(set(counts)-expected);duplicates=[list(k)+[v] for k,v in counts.items() if v!=1]
    if missing or extra or duplicates:issues.append('Hunk coverage incomplete or duplicated.')
    no_base={x['page'] for x in pages if x['state of the English']=='older, its first French not at hand'}
    zero={x['page'] for x in combined['CHANGES_EN'] if x['hunk']=='0'}
    if zero!=no_base:issues.append('No-base hunk0 page coverage differs.')
    missing_english={x['page'] for x in pages if x['state of the English'].startswith('English missing')}
    written={x['page']:int(x['lines']) for x in combined['EN_WRITTEN_HERE']}
    if set(written)!=missing_english:issues.append('New English page report coverage differs.')
    files=[];bad_lines=[];own_differences=[]
    for x in pages:
        relative=Path(x['cote'])/(x['page']+'.tex');fr=(a.source/'french'/relative).read_bytes();ep=OUT/'english_new'/relative
        if not ep.exists():issues.append('Missing English '+x['page']);continue
        en=ep.read_bytes();fl=len(fr.splitlines());el=len(en.splitlines())
        if fl!=el or fr.endswith(b'\n')!=en.endswith(b'\n'):bad_lines.append(x['page'])
        if x['state of the English']=='already English' and en!=fr:own_differences.append(x['page'])
        if x['page'] in written and written[x['page']]!=el:issues.append('New-page reported line count differs: '+x['page'])
        files.append({'page':x['page'],'French lines':fl,'English lines':el,'English sha256':hashlib.sha256(en).hexdigest(),'original English':x['state of the English']=='already English'})
    if bad_lines:issues.append('Line or terminal-newline mismatch.')
    if own_differences:issues.append('Original-English record differs.')
    expected_paths={str(Path(x['cote'])/(x['page']+'.tex')) for x in pages}
    extra_paths=[str(x.relative_to(OUT/'english_new')) for x in (OUT/'english_new').rglob('*.tex') if str(x.relative_to(OUT/'english_new')) not in expected_paths]
    if extra_paths:issues.append('Extra English files.')
    write(OUT/'reports/ENGLISH_FILE_INTEGRITY.tsv',['page','French lines','English lines','English sha256','original English'],files)
    report={'pages_expected':len(pages),'pages_present':len(files),'hunks_expected':len(expected),'hunks_present':len(counts),'hunks_missing':missing,'hunks_extra':extra,'hunks_duplicated':duplicates,'hunk0_expected':sorted(no_base),'hunk0_present':sorted(zero),'new_English_expected':sorted(missing_english),'new_English_present':sorted(written),'line_mismatches':bad_lines,'original_English_differences':own_differences,'extra_English_paths':extra_paths,'rows':{k:len(v) for k,v in combined.items()},'issues':issues,'passed':not issues}
    (OUT/'reports/CONTENT_INTEGRITY.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    for stem in ['OPEN_DECISIONS','REPORT_EXCEPTIONS']:
        parts=[]
        root=OUT/'reports'/('root_'+stem+'.md')
        if root.exists():parts.append(root.read_text())
        for prefix in PREFIXES:
            f=OUT/'reports'/(prefix+'_'+stem+'.md')
            if f.exists():parts.append('\n## '+prefix+' review\n\n'+f.read_text())
        (OUT/(stem+'.md')).write_text('\n\n'.join(parts)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k in ['pages_expected','pages_present','hunks_expected','hunks_present','rows','issues','passed']},indent=2))
    if issues and not a.allow_incomplete:raise SystemExit(1)

if __name__=='__main__':main()
