#!/usr/bin/env python3
"""Fetch one public research source and record byte provenance, not a reading claim."""
import argparse,urllib.request,pathlib,csv,hashlib,datetime
p=argparse.ArgumentParser();p.add_argument('url');p.add_argument('filename');p.add_argument('citation');p.add_argument('portions');a=p.parse_args()
root=pathlib.Path(__file__).resolve().parents[1];cache=root/'literature_cache';cache.mkdir(exist_ok=True)
if '/' in a.filename:raise ValueError('basename required')
r=urllib.request.Request(a.url,headers={'User-Agent':'Research source retrieval for commissioned scholarly exposition'})
with urllib.request.urlopen(r,timeout=45) as response:b=response.read();final=response.geturl()
f=cache/a.filename;f.write_bytes(b)
ledger=root/'FETCHED_SOURCES.tsv';exists=ledger.exists()
with ledger.open('a',newline='') as h:
 w=csv.writer(h,delimiter='\t')
 if not exists:w.writerow(['citation','url','resolved_url','sha256','bytes','cache_file','portions_to_check','retrieved_utc'])
 w.writerow([a.citation,a.url,final,hashlib.sha256(b).hexdigest(),len(b),a.filename,a.portions,datetime.datetime.now(datetime.timezone.utc).isoformat()])
print(a.filename,len(b),hashlib.sha256(b).hexdigest())
