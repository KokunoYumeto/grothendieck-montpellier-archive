#!/usr/bin/env python3
"""Capture the current source boundary and actual changed chapter intervals."""
import argparse,hashlib,json,re
from datetime import datetime,timezone
from pathlib import Path
from c7_build_edition import source_hashes
from c9_record_result import B,read,current_original_decisions

p=argparse.ArgumentParser();p.add_argument('--number',type=int,required=True);a=p.parse_args()
cp=a.number;hashes=source_hashes()
if cp==1:
 base=B.parents[1]/'restored/SERIES_BOOK_VI_C7/TOME_VI_B'
 old={n:hashlib.sha256((base/n).read_bytes()).hexdigest()
      for n in hashes if (base/n).is_file()}
else:
 old=json.loads((B/f'records/c9_checkpoint{cp-1:02d}_source_boundary.json').read_text())['source_hashes']
_,inv=read('INVENTORY.tsv');_,st=read('STATEMENT_STATUS.tsv');_,links=read('LIBRARY_LINKS.tsv')
ori=[r for r in inv if r['source']=='index'];pending=sum(not r['status'] for r in ori)
opened=sum(r['status'].startswith('open') for r in ori)
changed=[n for n in hashes if hashes[n]!=old.get(n)]
boundary=dict(run='SERIES_BOOK_VI_C9',checkpoint=cp,
 source_boundary_utc=datetime.now(timezone.utc).isoformat(),
 source_hashes=hashes,source_manifest_sha256=hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest(),
 changed_included_sources=changed,original_decisions=len(current_original_decisions()),
 new_numbered_statements=len(st)-2161,library_locator_count=len(links),
 original_inventory=dict(total=len(ori),determinate=len(ori)-pending-opened,open_or_partial=opened,pending=pending),
 all_inventory=dict(total=len(inv),pending=sum(not r['status'] for r in inv)))
assert hashes['series.sty']=='32664a88b59f8bbed2f388375e92d3e15a4b09396887b1142ffc160d5998e726'
inputs=re.findall(r'\\input\{(chapters/[^}]+)\}',(B/'TOME.tex').read_text())
ch={n.removesuffix('.tex') for n in changed if n.startswith('chapters/')}
groups=[]
for i,n in enumerate(inputs):
 if n not in ch:continue
 if groups and groups[-1][-1]+1==i:groups[-1].append(i)
 else:groups.append([i])
def label(n):
 m=re.search(r'\\label\{((?:sec|chap):[^}]+)\}',(B/(n+'.tex')).read_text());assert m,n
 return m[1]
ranges=[]
for g in groups:
 end=g[-1]+1;assert end<len(inputs)
 ranges.append(['; '.join(inputs[i] for i in g),label(inputs[g[0]]),label(inputs[end])])
assert ch=={inputs[i] for g in groups for i in g},ch-{inputs[i] for g in groups for i in g}
(B/f'records/c9_checkpoint{cp:02d}_source_boundary.json').write_text(json.dumps(boundary,indent=2)+'\n')
(B/f'records/c9_checkpoint{cp:02d}_proof_ranges.json').write_text(json.dumps(ranges,indent=2)+'\n')
print(json.dumps({k:v for k,v in boundary.items() if k!='source_hashes'},indent=2))
print(json.dumps(ranges,indent=2))
