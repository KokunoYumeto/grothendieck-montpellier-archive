#!/usr/bin/env python3
"""Replay three binary jet certificates with a separate square-minor elimination.
The inspected worker Jacobian generator is reused; this is a computation check,
not an independent derivation of the whole theorem. Frozen files are read only.
"""
from pathlib import Path
import datetime,hashlib,json,time
import numpy as np
from gct_four_row_binary_jets import jacobian
B=Path(__file__).resolve().parents[1];R=B/'records';I=R/'independent';P=1000003
def determinant(a):
    a=np.array(a,dtype=np.int64,copy=True)%P;n=len(a);assert a.shape==(n,n);v=1
    for c in range(n):
        nz=np.flatnonzero(a[c:,c])
        if not len(nz):return 0
        r=c+int(nz[0])
        if r!=c:a[[r,c]]=a[[c,r]];v=-v
        pivot=int(a[c,c]);v=v*pivot%P
        fac=a[c+1:,c]*pow(pivot,-1,P)%P
        a[c+1:,c+1:]=(a[c+1:,c+1:]-fac[:,None]*a[c,c+1:])%P
    return v%P
out=R/'GCT_ROOT_BINARY_MINOR_REPLAY_01.json';assert not out.exists()
result=dict(started_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    who='GPT-6 Astra (OpenAI), ChatGPT Pro mode',scope=__doc__,cases=[])
for name in ['BINARY_JETS_SHARP_BASES.json','BINARY_JETS_BRIDGE_BASES.json','BINARY_JETS_Q10_BRIDGE.json']:
    for w in json.loads((I/('GCT_FOUR_ROW_ISOLATED_'+name)).read_text())['witnesses']:
        if (w['n'],w['q']) not in [(17,8),(21,9),(26,10)]:continue
        start=time.monotonic();a=jacobian(w['n'],w['q'],P,w['matrices'])
        assert hashlib.sha256(a.astype('<i8').tobytes()).hexdigest()==w['jacobian_sha256']
        cols=[p[1] for p in w['certificate']['pivots']];value=determinant(a[:,cols])
        assert value==w['certificate']['selected_columns_minor_det_mod_p'] and value
        row=dict(n=w['n'],q=w['q'],rows=len(a),minor=value,seconds=time.monotonic()-start,passed=True)
        result['cases'].append(row);print(json.dumps(row),flush=True)
        if w['n']==17:
            bad=a[:,cols].copy();bad[-1]=bad[0];assert determinant(bad)==0
            result['duplicate_row_control']=dict(determinant=0,passed=True)
assert {(x['n'],x['q']) for x in result['cases']}=={(17,8),(21,9),(26,10)}
result.update(finished_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),all_passed=True,Lean_kernel_replay=False)
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(output=str(out),sha256=hashlib.sha256(out.read_bytes()).hexdigest())),flush=True)
