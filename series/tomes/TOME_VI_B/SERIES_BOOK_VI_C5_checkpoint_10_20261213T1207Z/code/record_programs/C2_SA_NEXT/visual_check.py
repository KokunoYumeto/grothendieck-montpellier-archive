"""Verify a particular TOME contact sheet bundle before actual human-scale review.
Run from the record directory with the production directory basename as argument.
"""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,sys,re,hashlib,subprocess
from collections import Counter
D=Path(__file__).resolve().parent
source=D.parent/sys.argv[1]
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
meta=json.loads((source/'TOME.json').read_text())
pdf=source/meta['file']
digest=sha(pdf)
assert meta['sha256']==digest
info=subprocess.run(['pdfinfo',str(pdf)],check=True,capture_output=True,text=True).stdout
n=int(re.search('Pages: +([0-9]+)',info)[1])
assert n==int(meta['pages'])
sheets=[]
pages=[]
samples=[]
for i in meta['images']:
    image=source/i['file']
    assert sha(image)==i['sha256']
    sheets.append(i['file'])
    if 'sample' in i:
        samples.extend(i['sample'])
    else:
        pages.extend(range(i['start'],i['end']+1))
assert pages==list(range(1,n+1))
assert len(set(samples))==len(samples) and set(samples)<=set(pages)
with (source/'TOME.edges.tsv').open() as f:
    edges=list(csv.DictReader(f,delimiter='\t'))
assert len(edges)==n
assert [int(e['pdf_page']) for e in edges]==pages
assert sum(int(e['lines']) for e in edges)==int(meta['lines'])
logs=(source/'TOME.log').read_text(errors='replace').splitlines()
alerts=[line for line in logs if re.search('(^!|undefined|Missing character|multiply defined|Overfull .[vh]box|Label[(]s[)]|Rerun to get|Error:)',line,re.I)]
edge_out=[r for r in edges if int(r['lines_beyond_4pt'])>0]
max_edge=max(float(r['max_line_end']) for r in edges)
widest=[int(r['pdf_page']) for r in edges if float(r['max_line_end'])==max_edge]
with (source/'TOME.labels.tsv').open() as f:
    labels=[r for r in csv.DictReader(f,delimiter='\t') if r['number'].startswith(('34','35'))]
summary=dict(time=datetime.now(timezone.utc).isoformat(),source=source.name,sha256=digest,pages=n,images=sheets,detail_samples=samples,lines=int(meta['lines']),maximum=max_edge,widest=widest,edge=meta['edge'],beyond=edge_out,sparse=[int(r['pdf_page']) for r in edges if int(r['lines'])<=4],alerts=alerts,missing=meta['missing_labels'],end_chapters=meta['end_chapters'],labels=labels)
print(json.dumps({k:v for k,v in summary.items() if k!='labels'},indent=2))
print('Labels:',len(labels),labels[:2],labels[-2:])
(D/'CC0_AUDIT.json').write_text(json.dumps(summary,indent=2)+'\n')
