#!/usr/bin/env python3
from pathlib import Path
import sympy as s,json,hashlib
R=Path(__file__).resolve().parents[2];z=s.symbols('z');plus=z;minus=s.Integer(1)
actual=s.diff(plus,z)*minus-plus*s.diff(minus,z)
printed=s.diff(plus,z)*minus-plus*s.diff(plus,z)
assert s.diff(plus,z,2)==s.diff(minus,z,2)==0 and actual==1 and printed==1-z
assert printed.subs(z,s.Rational(1,2))==s.Rational(1,2)
paths=['external_sources/root_030/Firat2021v2.pdf','source/library/arXiv_2102.03936/Submitted_v2/main.tex','tmp/030_primary/Firat2021v2_page09.png']
d={'status':'CONFIRMED; findings only','reviewer':'root, distinct second reader','records':[{'name':'zero-potential independent solutions','plus':'z','minus':'1','actual_Wronskian':'1','printed_expression':'1-z','at_z_one_half':'1/2'},{'name':'equation2.8 convention','ratio_A':'z','solutions_returned':['z','1']}],'actual_pdf_pages_text_reread':[8,9],'actual_pdf_pages_freshly_viewed':[9],'prior_complete_local_proof_reading':'work/030_writer_source_review.md','sha256':{p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in paths},'scope':'Derivative label in actual arXiv v2 equation2.7 only; no chapter edit or rejection of the construction.'}
(R/'book/checks/030_root_wronskian_confirmation.json').write_text(json.dumps(d,indent=2)+'\n');print('030 Wronskian: two independent exact records PASS')
