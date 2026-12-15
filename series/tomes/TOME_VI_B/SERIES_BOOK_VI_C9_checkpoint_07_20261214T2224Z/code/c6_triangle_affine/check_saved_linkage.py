"""Portable transcription of root's original saved-data linkage check.

The original check ran at20:26:58UTC on2026-12-13. This script checks only
saved case identities, coverage, dimensions and sparse-coordinate syntax.
It does not replay the source census or verify the cup equations anew.
"""
from collections import Counter
from pathlib import Path
import gzip
import json

HERE=Path(__file__).resolve().parent

def main():
    with gzip.open(HERE/'full_source_cases.jsonl.gz','rt') as f:
        sources=list(map(json.loads,f))
    certificates=list(map(json.loads,(HERE/'cup_primitive_certificates.jsonl').read_text().splitlines()))
    source_by_key={r['case_index']:r for r in sources}
    cert_by_key={r['case_index']:r for r in certificates}
    assert len(sources)==len(source_by_key)==447
    assert len(certificates)==len(cert_by_key)==447
    assert set(source_by_key)==set(cert_by_key)==set(range(447))
    equations=0
    denominators=set()
    count=Counter()
    for key,cert in cert_by_key.items():
        source=source_by_key[key]
        for field in ('source_index','column_index','row_index'):
            assert source[field]==cert[field]
        assert cert['order']==len(source['table'])==24
        assert cert['unknowns']==230 and cert['equations_per_product']==5290
        assert cert['all_products_certified'] and not cert['failed_pairs']
        assert len(cert['primitives'])==4
        assert {tuple(p['pair']) for p in cert['primitives']}=={(0,0),(0,1),(1,0),(1,1)}
        for primitive in cert['primitives']:
            assert primitive['integer_matrix_equations_checked']==5290
            equations+=primitive['integer_matrix_equations_checked']
            denominators.add(primitive['denominator'])
            coordinates=[]
            for n,j,i,value in primitive['nonzero_matrix_entries']:
                assert 1<=n<24 and 0<=j<5 and 0<=i<2
                assert isinstance(value,int) and value!=0
                coordinates.append((n,j,i))
            assert len(coordinates)==len(set(coordinates))
        count[cert['source_index']]+=1
    assert equations==9458520 and denominators=={1}
    expected={763:26,764:56,1261:14,1262:10,4187:15,4188:14,4513:156,4514:156}
    assert dict(count)==expected
    print(json.dumps({'saved_sources':447,'saved_certificate_sets':447,
      'primitives':1788,'declared_integer_equations':equations,
      'denominators':sorted(denominators),'counts_by_source':dict(count),
      'scope':'saved-data linkage only; no cup identity or census replay'},indent=2))

if __name__=='__main__':main()
