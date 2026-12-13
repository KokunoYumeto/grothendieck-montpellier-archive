#!/usr/bin/env python3
"""Repair two citation overflows observed in the isolated current surface draft."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path(__file__).resolve().parents[1]
P=R/'chapters/03_surface_zero_cycles.tex'
H=R/'records/HISTORY_CH03_BEFORE_SURFACE_LAYOUT_REPAIR.tex'
O=R/'records/CH03_SURFACE_LAYOUT_REPAIR.json'
assert not H.exists() and not O.exists()
def sha(b):return hashlib.sha256(b).hexdigest()
b=P.read_bytes();s=b.decode()
assert sha(b)=='335d869ca0856f68e1884fc29ad587d7485fd7f04a58ab5042c13ba413e1733a'
changes=[
(r'''\item Extend the nested-Hilbert recursion of
\citet[Sections~1--3, pp.~3--8]{CH03-BlochEGL1999} while retaining
the two output factors. Connected equality graphs produce the
diagonal; separated graphs produce external products.''',r'''\item Retain the two output factors in the nested-Hilbert recursion
\cite[pp.~4--8]{CH03-BlochEGL1999}. Connected equality graphs
produce the diagonal; separated graphs produce external products.'''),
(r'''kernel zero. The surface-motive equivalence gives \(t_2(S)=0\)
and finite-dimensionality
\cite[Corollary~7.4.9, pp.~26--27, and Corollary~7.6.11,
pp.~39--40]{CH03-BlochKMP2005}.''',r'''kernel zero. The surface-motive equivalence gives \(t_2(S)=0\)
\cite[Corollary~7.4.9, pp.~26--27]{CH03-BlochKMP2005}.
Finite-dimensionality follows from Corollary~7.6.11,
pp.~39--40 of the same work.''')
]
for old,new in changes:
 assert s.count(old)==1
 s=s.replace(old,new)
H.write_bytes(b);P.write_text(s)
O.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root; TOME_II_B','before_sha256':sha(b),'after_sha256':sha(P.read_bytes()),'observed_overflows_pt':[7.74731,0.8276,11.34845],'repairs':'Shorten one outline citation while retaining its exact pages; separate the t2 and finite-dimensionality locators into distinct sentences. The 0.8276pt line is within the required limit.','mathematical_change':False,'isolated_prior_build':'records/CH03_SURFACE_ISOLATED_BUILD_20261205T2008.json','changes':[{'before':x,'after':y}for x,y in changes]},indent=2)+'\n')
print(sha(P.read_bytes()))

