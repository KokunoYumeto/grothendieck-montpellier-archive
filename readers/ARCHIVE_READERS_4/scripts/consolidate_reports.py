#!/usr/bin/env python3
"""Consolidate the three disjoint page reviews without inventing source hunks."""
from __future__ import annotations
import csv,json,pathlib,re,subprocess,sys,collections
ROOT=pathlib.Path(__file__).resolve().parents[1]
SRC=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else ROOT.parent/'source').resolve()
def rows(p):
    with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def table(p,header,data):
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(header);w.writerows(data)
def pagekey(r):
    p=r.get('page',r.get('statement id','0_scan0')).split(':')[0]
    m=re.match(r'(\d+)_scan(\d+)',p)
    return (int(m[1]),int(m[2]),int(re.search(r'\d+',r.get('line','0'))[0]) if re.search(r'\d+',r.get('line','0')) else 0) if m else (0,0,0)
schemas={
 'TERMS_CHANGED.tsv':['page','line','French','English before','English now','rule'],
 'TERMS_ADDED.tsv':['French','English','pages','why'],
 'SUSPECT_READINGS.tsv':['page','line','text','why','likely reading','misreading or pen slip','confidence'],
 'CHECK_EVENTS.tsv':['statement id','date','who','type','outcome'],
 'TRANSLATION_FIXES.tsv':['page','line','before','after','reason'],
 'EN_WRITTEN_HERE.tsv':['page','lines'],
}
counts={}
for name,header in schemas.items():
    source_name='EDITS.tsv' if name=='TRANSLATION_FIXES.tsv' else name
    allrows=[]
    for p in sorted((ROOT/'review').glob('*/'+source_name)):allrows+=rows(p)
    if 'page' in header or 'statement id' in header:allrows.sort(key=pagekey)
    table(ROOT/name,header,[[r.get(k,'') for k in header] for r in allrows]);counts[name]=len(allrows)
# The source hunks table is genuinely empty; its output ledger must be too.
hunks=rows(SRC/'changes/HUNKS.tsv')
if hunks:raise RuntimeError('Unexpected source hunks; do not generate an empty change ledger')
table(ROOT/'CHANGES_EN.tsv',['page','hunk','English before','English now','kind','note'],[])
counts['CHANGES_EN.tsv']=0

coverage=[]
for p in sorted((ROOT/'review').glob('*/REVIEW_COVERAGE.tsv')):
    for r in rows(p):
        page=r['page'];cote=page.split('_')[0];fr=(SRC/'french'/cote/(page+'.tex')).read_text();en=(ROOT/'english_new'/cote/(page+'.tex')).read_text()
        coverage.append([page,len(fr.split('\n')),len(en.split('\n')),p.parent.name,'French/English page pair read; supplied rules and glossary searched; source doubts retained'])
coverage.sort(key=lambda r:(int(r[0].split('_')[0]),int(r[0].split('scan')[1])))
if len(coverage)!=275 or len({r[0] for r in coverage})!=275:raise RuntimeError('Review coverage incomplete or overlapping')
table(ROOT/'REVIEW_COVERAGE.tsv',['page','French lines','English lines','review group','scope'],coverage)

subprocess.run([sys.executable,str(SRC/'tools/check_pages.py'),str(SRC/'french'),str(ROOT/'english_new'),str(ROOT/'REPORT.tsv')],check=True,capture_output=True,text=True)
flags={pathlib.Path(r['page']).stem for r in rows(ROOT/'REPORT.tsv') if r['result']!='OK'}
exceptions=[]
for r in rows(ROOT/'review/ega_sga/REPORT_EXCEPTIONS.tsv'):
    exceptions.append([r['page'],r['line'],r['difference'],r['reason']])
for r in rows(ROOT/'review/groups_stacks/CHECKER_FINDINGS.tsv'):
    exceptions.append([r['page'],r['line'],r['kind'],r['explanation']])
topos=(ROOT/'review/topos_formal/REPORT_EXCEPTIONS.md').read_text()
for line in topos.splitlines():
    if re.match(r'^\| (?:39|151)_scan',line):
        cells=[c.strip() for c in line.split('|')[1:-1]]
        # Literal alternatives in backticks may contain bars: retain them in the explanation.
        if len(cells)>=4:exceptions.append([cells[0],cells[1],cells[2],' | '.join(cells[3:])])
listed={r[0] for r in exceptions}
if flags!=listed:raise RuntimeError('Checker exception coverage mismatch: '+str((flags-listed,listed-flags)))
table(ROOT/'REPORT_EXCEPTIONS.tsv',['page','source lines','reported difference','reason'],exceptions)
text=['# Exceptions to the supplied comparison checker','',
      f'The unmodified supplied `tools/check_pages.py` reports {len(flags)} flagged pages out of 275. All 275 pages have matching line counts, scan/page marks and transcription-mark counts. Every flag is listed below, and no flag is silently discarded.','',
      'These flags are limitations of the supplied regular-expression parser: valid row-spacing commands and escaped dollar signs can be mistaken for mathematical delimiters; nested prose boxes and diagram labels can be treated as formulas; prescribed word-sign and abbreviation expansions can be rejected. They are **not** a claim that the French manuscript was reread or corrected.','',
      'The prompt restricts exceptions to malformed French while also requiring these legitimate translations. Those requirements conflict in these cases. The recorded decision is to preserve the faithful English and the original checker output, explain the exact differences, and supplement the checker with line/mark/diagram review and saved structural checks. See `OPEN_DECISIONS.md` and the review-specific reports.','']
for page,lines,diff,why in sorted(exceptions,key=lambda r:(int(r[0].split('_')[0]),int(r[0].split('scan')[1]))):
    text += [f'## {page}, source line(s) {lines}','',f'**Difference:** {diff}','',why,'']
(ROOT/'REPORT_EXCEPTIONS.md').write_text('\n'.join(text))

decisions=json.loads((ROOT/'records/editorial_decisions.json').read_text())
out=['# Editorial decisions and unresolved source questions','',
     'Decisions were made consistently to complete the requested edition without changing the manuscript readings. “Unresolved” below means that a scan or provenance check is still needed; it does not mean that a page was omitted from the deliverable.','',
     '## Scope','',
     '`records/BOOKS.tsv` supplies nine book sets covering ten cotes. Its concrete list governs over the prompt’s incidental reference to “six sets.” All 275 supplied page records belong in the books.','']
for i,d in enumerate(decisions,1):out += [f'## D{i:02}: {d["case"]}','',d['decision'],'']
out += ['## Shared terminology decisions','',
        'Use **if and only if** for ssi/sss; **fiber product** for produit fibré; **final object** (and final sheaf) for objet final; **topoi** for the plural; **integrity** for intégrité in the supplied scheme/domain context, reserving integrality for integral dependence; retain the historical adjective **simple** without silently changing it to smooth. Preserve existing source English, including its original spelling. Every chosen term and each actual edit is recorded separately.','',
        '## Review-specific decisions','']
for p in sorted((ROOT/'review').glob('*/DECISIONS.md')):
    out += [f'### {p.parent.name}','',p.read_text(),'']
(ROOT/'OPEN_DECISIONS.md').write_text('\n'.join(out))

conf=collections.Counter(r['confidence'] for r in rows(ROOT/'SUSPECT_READINGS.tsv'))
checks=collections.Counter(r['type'] for r in rows(ROOT/'CHECK_EVENTS.tsv'))
counts.update({'pages':275,'cotes':10,'book_sets':9,'required_pdfs':36,'comparison_flags':len(flags),'unlisted_comparison_flags':len(flags-listed),'suspect_confidence':dict(conf),'check_event_types':dict(checks)})
(ROOT/'records/consolidated_counts.json').write_text(json.dumps(counts,indent=2));print(json.dumps(counts,indent=2))
