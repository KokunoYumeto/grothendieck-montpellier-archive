#!/usr/bin/env python3
"""Reconstruct selected certificates from stored full matrices, not PRNG seeds."""
from pathlib import Path
import argparse,json,hashlib
from gct_four_row_jet3_rank import jet3_witness

base=Path(__file__).resolve().parents[1]/'records/independent'
parser=argparse.ArgumentParser()
parser.add_argument('--all',action='store_true',help='Reconstruct every stored Jacobian from full input matrices; this takes several minutes.')
args=parser.parse_args()
names=['GCT_FOUR_ROW_ISOLATED_JET3_CERTIFICATES.json',
       'GCT_FOUR_ROW_ISOLATED_JET3_BOUNDARY_CERTIFICATES.json',
       'GCT_FOUR_ROW_ISOLATED_JET3_EXTENSION_CERTIFICATES.json']
all_w={};files=[]
for name in names:
    p=base/name;data=p.read_bytes();obj=json.loads(data)
    files.append({'path':str(p),'sha256':hashlib.sha256(data).hexdigest()})
    for w in obj['witnesses']:
        n=w['n'];c=w['certificate']
        assert n not in all_w
        assert len(w['matrices'])==4 and all(len(a)==n and all(len(row)==n for row in a) for a in w['matrices'])
        assert c['rank']==c['rows']==2*n*n+2 and c['columns']==4*n*n
        assert len(c['pivots'])==c['rank']
        product=1
        for r,col,i,v in c['pivots']:
            assert v%w['p']!=0
            product=product*v*(-1 if r!=i else 1)%w['p']
        assert product==c['selected_columns_minor_det_mod_p']!=0
        all_w[n]=w
assert set(all_w)=={3,4,5}|set(range(17,35))
reconstructed=[]
for n in (sorted(all_w) if args.all else [17,24]):
    old=all_w[n]
    new=jet3_witness(n,old['p'],old['seed'],old.get('depth',3),old['matrices'])
    assert new['jacobian_sha256']==old['jacobian_sha256']
    assert new['certificate']==old['certificate']
    reconstructed.append({'n':n,'jacobian_sha256':new['jacobian_sha256'],'result':'PASS'})
    print(json.dumps({'reconstructed_size':n,'rank':new['certificate']['rank'],'result':'PASS'}),flush=True)
negative=json.loads((base/'GCT_FOUR_ROW_ISOLATED_JET4_MUST_FAIL.json').read_text())['witnesses'][0]
assert negative['n']==4 and negative['certificate']['rank']==34 and negative['certificate']['rows']==35
report={'files':files,'certificate_sizes':sorted(all_w),'all_stored_pivot_products_verified':True,'reconstructed_from_stored_matrices':reconstructed,'must_fail_4_jet_control':'rank 34 < 35, verified'}
(base/'GCT_FOUR_ROW_ISOLATED_CERTIFICATE_VERIFICATION.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
