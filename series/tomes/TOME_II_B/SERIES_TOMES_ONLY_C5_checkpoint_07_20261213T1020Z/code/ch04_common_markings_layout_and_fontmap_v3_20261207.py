"""Reflow four measured overflows and enable the already installed RSFS Type1 map."""
from pathlib import Path
from datetime import datetime,timezone
import csv,difflib,hashlib,json,os,shutil,subprocess
from local_tex import tex_environment
R=Path(__file__).resolve().parents[1]
OLD=R/'records/CH04_COMMON_MARKINGS_ROOT_PUBLIC_INTEGRATION_V2_20261207'
D=R/'records/CH04_COMMON_MARKINGS_LAYOUT_REFLOW_V3_20261207'
P=R/'chapters/04_axes_common_real_markings.tex'
assert not D.exists()
def now():return datetime.now(timezone.utc).isoformat()
def fp(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return {'bytes':p.stat().st_size,'sha256':h.hexdigest()}
prior=json.loads((OLD/'ACTUAL_PUBLIC_INSTALLATION_RECEIPT_V2.json').read_bytes())
for q in prior['all_final_source_guards']:assert fp(R/q['path'])=={k:q[k] for k in ('bytes','sha256')}
for p,h in prior['protected_master_guards'].items():assert fp(R/p)==h
D.mkdir();start=now();s=P.read_text();t=s
replacements=[
(r''' J^2=-1,\qquad \psi(Jv,Jw)=\psi(v,w),\qquad
 \psi(v,Jv)>0\quad(v\ne0),\qquad [J,A]=0.''',r''' \begin{gathered}
 J^2=-1,\qquad \psi(Jv,Jw)=\psi(v,w),\\
 \psi(v,Jv)>0\quad(v\ne0),\qquad [J,A]=0.
 \end{gathered}'''),
(r''' d=2r,\qquad Y=B^m,\qquad N=dm,\qquad
 \eta=\sum_a\operatorname{pr}_a^*c_1(H|_B),\qquad
 \mathcal N^i=N^i(Y)_{\mathbb Q}\otimes_{\mathbb Q}\mathbb R.''',r''' \begin{gathered}
 d=2r,\qquad Y=B^m,\qquad N=dm,\\
 \eta=\sum_a\operatorname{pr}_a^*c_1(H|_B),\\
 \mathcal N^i=N^i(Y)_{\mathbb Q}\otimes_{\mathbb Q}\mathbb R.
 \end{gathered}'''),
('Divisor multiplications commute, lower the grading by two, and are\ninfinitesimally $S$-skew, since the two complementary terms have\nopposite signs.',
 'We use commuting divisor multiplication operators of degree $-2$.\nThey are infinitesimally $S$-skew: the two complementary terms have\nopposite signs.'),
(r''' A=\operatorname{diag}(0,1,2),\qquad
 B=\operatorname{diag}(3,4,5),\qquad
 C=\begin{pmatrix}1&1&1\\1&1+i&1+j\\1&1&1\end{pmatrix},\qquad
 S=\begin{pmatrix}A&C\\C^*&B\end{pmatrix}.''',r''' \begin{gathered}
 A=\operatorname{diag}(0,1,2),\qquad
 B=\operatorname{diag}(3,4,5),\\
 C=\begin{pmatrix}1&1&1\\1&1+i&1+j\\1&1&1\end{pmatrix},\qquad
 S=\begin{pmatrix}A&C\\C^*&B\end{pmatrix}.
 \end{gathered}''')]
for a,b in replacements:assert t.count(a)==1;t=t.replace(a,b)
shutil.copy2(P,D/'BEFORE_COMMON_MARKINGS.tex')
(D/'PUBLIC_LAYOUT_DIFF_V3.patch').write_text(''.join(difflib.unified_diff(s.splitlines(True),t.splitlines(True),fromfile='before',tofile='after')))
bindings=json.loads((OLD/'EXACT_STATEMENT_BINDINGS_V2.json').read_bytes())
new={}
for key,row in bindings.items():
 mark='\\label{'+row['label']+'}';i=t.index(mark)
 a=t.rfind('\\begin{'+row['kind']+'}',0,i);tail='\\end{'+row['kind']+'}';b=t.index(tail,i)+len(tail)
 literal=t[a:b];assert a>=0
 if key!='rank_two':assert literal==row['literal']
 q=D/'statements'/f'{key}.tex';q.parent.mkdir(exist_ok=True);q.write_text(literal)
 new[key]={**row,'literal':literal,'statement_file':{'path':str(q.relative_to(D)),**fp(q)},'same_bytes_as_v2':literal==row['literal'],'v2_statement_identity':row['statement_file']}
(D/'EXACT_STATEMENT_BINDINGS_V3.json').write_text(json.dumps(new,indent=2)+'\n')
with (OLD/'PENDING_INVENTORY_ROWS_V2.tsv').open(newline='') as f:
 reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
assert len(rows)==4
for row in rows:
 match=[v for v in new.values() if v['label']==row['printed_label']];assert len(match)==1
 row['statement']=match[0]['literal']
with (D/'PENDING_INVENTORY_ROWS_V3.tsv').open('x',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
P.write_text(t)

# Reproducible dependency configuration. No new font is downloaded.
helper=R/'code/local_tex.py';old_helper=helper.read_text();shutil.copy2(helper,D/'BEFORE_local_tex.py')
old="    cfg.write_text(''.join('MixedMap '+p.name+'\\n' for p in maps))"
new_helper="    entries=[('MixedMap',p.name) for p in maps]\n    rsfs=Path(env['TEXMFDIST'])/'fonts/map/dvips/rsfs/rsfs.map'\n    if rsfs.is_file():\n        entries.append(('Map',rsfs.name))\n    cfg.write_text(''.join(kind+' '+name+'\\n' for kind,name in entries))"
assert old_helper.count(old)==1
changed_helper=old_helper.replace(old,new_helper);compile(changed_helper,str(helper),'exec');helper.write_text(changed_helper)
(D/'RUNTIME_FONTMAP_HELPER_DIFF_V3.patch').write_text(''.join(difflib.unified_diff(old_helper.splitlines(True),changed_helper.splitlines(True),fromfile='before_local_tex.py',tofile='after_local_tex.py')))
env=tex_environment();cfg=Path(env['TEXMFCONFIG'])/'web2c/updmap.cfg'
shutil.copy2(cfg,D/'BEFORE_updmap.cfg');cfg_before=fp(cfg)
assert 'rsfs.map' not in cfg.read_text();cfg.write_text(cfg.read_text()+'Map rsfs.map\n')
font=Path(env['TEXMFDIST'])/'fonts/type1/public/rsfs/rsfs10.pfb';assert font.is_file()
with (D/'UPDMAP_ACTUAL_STDOUT.txt').open('x') as out:
 process=subprocess.Popen(['updmap-sys','--force'],env=env,cwd=R,stdout=out,stderr=subprocess.STDOUT)
 pid,status,usage=os.wait4(process.pid,0);assert pid==process.pid;process.returncode=os.waitstatus_to_exitcode(status)
assert process.returncode==0
active_map=Path(env['TEXMFVAR'])/'fonts/map/pdftex/updmap/pdftex.map'
assert 'rsfs10' in active_map.read_text()
for p,h in prior['protected_master_guards'].items():assert fp(R/p)==h
guards=[{'path':q['path'],**fp(R/q['path'])} for q in prior['all_final_source_guards']]
receipt={'actual_started_utc':start,'actual_completed_utc':now(),'status':'REFLOWED_AND_INSTALLED_BUILD_PENDING',
 'measured_overflow_pt':[7.84825,39.27475,10.83101,63.62067],
 'source_changed':{'path':str(P.relative_to(R)),**fp(P)},
 'four_exact_mathematical_contents_unchanged':True,'statement_bytes_changed_only_for_rank_two_layout':True,
 'all_final_source_guards':guards,'protected_master_guards':prior['protected_master_guards'],
 'master_guards_unchanged':True,'fontmap':{'config_before':cfg_before,'config_after':fp(cfg),'active_map':fp(active_map),'installed_type1_font':fp(font),'command':['updmap-sys','--force'],'actual_exit_code':process.returncode,'maxrss_kib':usage.ru_maxrss},
 'local_tex_helper':fp(helper),'full_build_visual_and_master_publication_pending':True,'chapter4_admitted':False}
(D/'REFLOW_RECEIPT_V3.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'actual_completed_utc':receipt['actual_completed_utc'],'source':receipt['source_changed'],'fontmap':receipt['fontmap'],'statement_binding_file':fp(D/'EXACT_STATEMENT_BINDINGS_V3.json')},indent=2))
