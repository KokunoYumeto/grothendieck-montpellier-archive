#!/usr/bin/env python3
"""Exact characteristic-zero H5 checks only where the cached H3 is zero."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
import argparse
import json
from pathlib import Path
from time import monotonic
import check_homology as c


def high_job(record):
    line,index,profile,table=record
    image=c.IMAGES[index-1];q=len(profile)-17
    d2=c.bar_matrix(image,profile,table,2)
    d3=c.bar_matrix(image,profile,table,3)
    d4=c.bar_matrix(image,profile,table,4)
    assert (d2*d3).is_zero() and (d3*d4).is_zero()
    r3,r4=d3.rank(),d4.rank()
    h5=9*q**3-r3-r4
    return {'line':line,'r3':r3,'r4':r4,'H5_Q':h5,
            'd2_d3_zero':True,'d3_d4_zero':True}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--fresh',action='store_true',
                        help='Ignore every previous high-degree result.')
    args=parser.parse_args()
    start=monotonic()
    low=json.loads((c.HERE/'lift_low_homology_output.json').read_text())
    selected={r['line']:r for r in low['results'] if r['H3_Q']==0}
    cache={}
    base=c.HERE/'base_homology_output.json'
    if not args.fresh and base.exists():
        for r in json.loads(base.read_text())['results']:
            cache[r['line']]={k:r[k] for k in ('line','r3','r4','H5_Q')}
    first_path=c.HERE/'first_high_homology_output.json'
    if not args.fresh and first_path.exists():
        first=json.loads(first_path.read_text())
        r=next(r for r in selected.values() if r['group']==first['group'])
        cache[r['line']]={'line':r['line'],**{k:first['result'][k]
                              for k in ('r3','r4','H5_Q')}}
    destination=c.HERE/'lift_high_homology_output.jsonl'
    if not args.fresh and destination.exists():
        for line in destination.open():
            r=json.loads(line);cache[r['line']]=r
    jobs=[r for r in c.records() if r[0] in selected and r[0] not in cache]
    print('H3-zero algebra/module data',len(selected),'cached',len(cache),
          'new jobs',len(jobs),flush=True)
    with destination.open('w' if args.fresh else 'a') as output:
        with ProcessPoolExecutor(max_workers=4) as executor:
            futures=[executor.submit(high_job,record) for record in jobs]
            for future in as_completed(futures):
                result=future.result()
                assert result['H5_Q']>0, result
                cache[result['line']]=result
                output.write(json.dumps(result,sort_keys=True)+'\n');output.flush()
                if len(cache)%20==0:
                    print('completed',len(cache),'/',len(selected),
                          'seconds',round(monotonic()-start,1),flush=True)
    assert set(selected)<=set(cache)
    for r in low['results']:
        if r['H3_Q']==0:r.update(cache[r['line']])
        assert r['H3_Q']>0 or r['H5_Q']>0
    low['low_homology_counts']=low.pop('counts')
    low['high_seconds']=round(monotonic()-start,3)
    low['status']='PASS: H3_Q>0 or H5_Q>0 for every enumerated lift'
    (c.HERE/'lift_homology_output.json').write_text(json.dumps(low,indent=2)+'\n')
    print(low['status'],flush=True)


if __name__=='__main__':main()
