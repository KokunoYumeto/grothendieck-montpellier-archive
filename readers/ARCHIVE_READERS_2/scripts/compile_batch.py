#!/usr/bin/env python3
"""Compile selected, already generated editions and retain their first build logs."""
import argparse, concurrent.futures, hashlib, json, shutil
from datetime import datetime, timezone
from pathlib import Path
from build_readers import OUT, compile_one

def build(name, passes):
    initial=OUT/'logs'/(name+'.initial.log')
    log=OUT/(name+'.log')
    if log.exists() and not initial.exists():shutil.copy2(log,initial)
    start=datetime.now(timezone.utc).isoformat()
    inputs={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (OUT/(name+'.tex'),OUT/'style.tex')}
    result=compile_one(name,passes)
    if not result and not initial.exists():shutil.copy2(log,initial)
    receipt={'edition':name,'passes':passes,'started_utc':start,'finished_utc':datetime.now(timezone.utc).isoformat(),'exit_code':result,'input_sha256':inputs}
    if not result:
        receipt['pdf_sha256']=hashlib.sha256((OUT/(name+'.pdf')).read_bytes()).hexdigest()
    receipts=OUT/'reports/compile_receipts';receipts.mkdir(exist_ok=True)
    safe=start.replace(':','').replace('+','_')
    (receipts/(name+'_'+safe+'.json')).write_text(json.dumps(receipt,indent=2)+'\n')
    return receipt

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('editions',nargs='*');p.add_argument('--language',choices=['FR','EN','both'],default='both')
    p.add_argument('--workers',type=int,default=3);p.add_argument('--passes',type=int,default=2)
    a=p.parse_args()
    names=a.editions or sorted(x.stem for x in OUT.glob('AR*.tex') if not x.stem.endswith('_master') and (a.language=='both' or '_'+a.language+'_' in x.stem))
    report=OUT/'reports/COMPILE_EVENTS.json'
    records=json.loads(report.read_text()) if report.exists() else []
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
        jobs=[pool.submit(build,name,a.passes) for name in names]
        for job in concurrent.futures.as_completed(jobs):
            record=job.result();records.append(record)
            report.write_text(json.dumps(records,indent=2)+'\n')
            print(json.dumps(record),flush=True)
    if any(x['exit_code'] for x in records[-len(names):]):raise SystemExit(1)

if __name__=='__main__':main()
