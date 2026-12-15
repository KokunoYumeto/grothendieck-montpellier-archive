#!/usr/bin/env python3
"""Root reconstruction of the odd projection, before reading candidate code."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json
import sympy as S
from sympy.polys.matrices import DomainMatrix

B=Path(__file__).resolve().parents[1]

def compositions(total,parts):
    if parts==1:
        yield (total,)
    else:
        for first in range(total+1):
            for rest in compositions(total-first,parts-1):
                yield (first,)+rest

def odd_projection(dim,s):
    high=list(compositions(s+1,dim));low=list(compositions(s,dim))
    cols=[(a,b) for a in high for b in low]
    pairs=[(a,b) for ia,a in enumerate(low) for b in low[ia:]]
    rows=[(i,a,b) for i in range(dim) for a,b in pairs]
    indices={x:i for i,x in enumerate(rows)}
    entries={}
    for col,(a,b) in enumerate(cols):
        for i,ai in enumerate(a):
            if not ai:continue
            c=tuple(x-(j==i) for j,x in enumerate(a))
            left,right=sorted((c,b))
            row=indices[(i,left,right)]
            entries[row,col]=entries.get((row,col),0)+ai
    matrix=S.MutableSparseMatrix(len(rows),len(cols),entries)
    dm=DomainMatrix.from_Matrix(matrix).convert_to(S.QQ)
    reduced,pivots=dm.rref()
    assert len(pivots)==len(cols)
    # The multiplication after ordinary polarization is (s+1) times identity.
    for a in high:assert sum(a)==s+1
    return dict(dim=dim,s=s,source_basis=cols,target_basis=rows,
                nonzero_entries=[(i,j,int(c)) for (i,j),c in sorted(entries.items())],
                rank=len(pivots),pivots=list(pivots),source_dimension=len(cols),
                target_dimension=len(rows),kernel_dimension=len(cols)-len(pivots))

def main():
    result=dict(recorded_at_utc=datetime.now(timezone.utc).isoformat(),
        credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
        reasoning_effort='not exposed; not inferred',
        exposure='The own precomparison proof and received claims of ranks 18, 60, 315 are known. No TAIL candidate text, code or matrix output has yet been opened. The matrix is built afresh by differentiating monomials and multiplying the two degree-s generators. The degree-three and zero cases are root additions.',
        formula='Theta(x^alpha tensor x^beta)=sum_i alpha_i e_i tensor (x^(alpha-e_i) x^beta) in Sym^2(Sym^s W).',
        code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        controls=[odd_projection(dim,s) for dim,s in [(2,1),(3,0),(3,1),(3,2),(3,3),(3,4)]])
    result['status']='PASS'
    p=B/'records/GCT_TAIL_ODD_PROJECTION_ROOT_01.json';assert not p.exists()
    p.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');p.chmod(0o444)
    print(json.dumps({'status':result['status'],'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest(),'controls':[{k:c[k] for k in ['dim','s','rank','source_dimension','target_dimension']} for c in result['controls']]},indent=2))

if __name__=='__main__':main()
