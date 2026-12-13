"""Preserve and repair the four measured new horizontal overflows."""
from pathlib import Path
import datetime,difflib,hashlib,json,shutil
R=Path(__file__).resolve().parents[1]
D=R/'records/CH04_SURFACE_ZETA_LAYOUT_FIX_V1_20261207';assert not D.exists();D.mkdir()
def ident(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
changes={
 'chapters/04_surface_prime_to_covers.tex':[(r''' \omega_Y\ \text{is very ample},\qquad
 K_Y^2,p_g(Y)\geq N,\qquad c_2(Y)>0,\qquad
 \left|K_Y^2/c_2(Y)-\lambda\right|<\varepsilon,''',r''' \begin{gathered}
 \omega_Y\ \text{is very ample},\qquad K_Y^2,p_g(Y)\geq N,\\
 c_2(Y)>0,\qquad
 \left|K_Y^2/c_2(Y)-\lambda\right|<\varepsilon,
 \end{gathered}''')],
 'chapters/04_surface_prescribed_zeta.tex':[(r''' K_Y^2,p_g(Y)\geq N,\quad c_2(Y)>0,\quad
 \left|K_Y^2/c_2(Y)-\lambda\right|<\varepsilon,\quad
 b_d(Y)=n_d\quad(1\leq d\leq B).''',r''' \begin{gathered}
 K_Y^2,p_g(Y)\geq N,\quad c_2(Y)>0,\quad
 \left|K_Y^2/c_2(Y)-\lambda\right|<\varepsilon,\\
 b_d(Y)=n_d\quad(1\leq d\leq B).
 \end{gathered}'''),(r''' K_Y^2=P\int_VH^c(K_V+sH)^2,\qquad
 c_2(Y)=P\int_VH^c
       \bigl(c_2(V)+sK_VH+\tfrac12(s^2+q_2)H^2\bigr).''',r''' \begin{aligned}
 K_Y^2&=P\int_VH^c(K_V+sH)^2,\\
 c_2(Y)&=P\int_VH^c
       \bigl(c_2(V)+sK_VH+\tfrac12(s^2+q_2)H^2\bigr).
 \end{aligned}''')],
 'TOME_references.bib':[('0ELE,0BMA(1),0C0J,0ELB,0C1D,0FW0,0B5U,0BED,0FVC,02UO,02UN,0BEM,0BEP,0BEV','0ELE, 0BMA(1), 0C0J, 0ELB, 0C1D, 0FW0, 0B5U, 0BED, 0FVC, 02UO, 02UN, 0BEM, 0BEP, 0BEV')]
}
rows=[]
for name,replacements in changes.items():
 p=R/name;s=p.read_text();q=D/'before'/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 t=s
 for old,new in replacements:
  assert t.count(old)==1,(name,old);t=t.replace(old,new)
 p.write_text(t)
 (D/(name.replace('/','__')+'.diff')).write_text(''.join(difflib.unified_diff(s.splitlines(True),t.splitlines(True),fromfile='before/'+name,tofile='after/'+name)))
 rows.append({'path':name,'before':ident(q),'after':ident(p)})
report=json.loads((R/'records/CH04_SURFACE_ZETA_DUAL_BUILD_FIRST_20261207/AFTER_BUILD_REPORT.json').read_text())
receipt={'actual_fixed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_changes':rows,
 'before_build_counts':report,'reason':'Three displayed lines exceeded2pt; one bibliography tag list lacked breakable comma spaces. Only display grouping and spacing changed, without mathematical changes.',
 'after_build_and_visual':'PENDING'}
(D/'LAYOUT_FIX_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
old=R/'code/ch04_run_surface_zeta_dual_build_v1_20261207.py';new=R/'code/ch04_run_surface_zeta_dual_build_v2_20261207.py';assert not new.exists()
s=old.read_text();needle="for row in installed['installed_files']:\n q=R/row['path'];assert q.stat().st_size==row['bytes'] and sha(q)==row['sha256']"
replacement="layout=json.loads((R/'records/CH04_SURFACE_ZETA_LAYOUT_FIX_V1_20261207/LAYOUT_FIX_RECEIPT.json').read_text())\nupdated={x['path']:x['after'] for x in layout['source_changes']}\nfor row in installed['installed_files']:\n expected=updated.get(row['path'],row)\n q=R/row['path'];assert q.stat().st_size==expected['bytes'] and sha(q)==expected['sha256']"
assert s.count(needle)==1;t=s.replace(needle,replacement);compile(t,str(new),'exec');new.write_text(t)
(D/'dual_build_wrapper_v2.diff').write_text(''.join(difflib.unified_diff(s.splitlines(True),t.splitlines(True),fromfile=old.name,tofile=new.name)))
print(json.dumps({'actual_fixed_utc':receipt['actual_fixed_utc'],'changed':rows,'new_build_wrapper':ident(new)},indent=2))
