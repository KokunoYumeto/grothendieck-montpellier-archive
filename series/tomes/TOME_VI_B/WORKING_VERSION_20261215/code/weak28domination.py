from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'












v=B/'records/weak27'
D=B/'records/independent_implicit28'
p=B/'chapters/weak_localizers.tex'
t=p.read_text()
mark=r'\paragraph{A reduction to relative folds.}'
assert t.count(mark)==1 and 'Centres of finite Lusternik' not in t
para=(B/'records/independent_weak27/more_open.tex').read_text().split('There is nevertheless a restriction on possible examples.')[1].split('Suppose in addition')[0]
t=t.replace('For $p:B',r"""The assertion about strict pushouts can also be seen directly.
"""+para.strip()+'\n\nFor $p:B')
t=t.replace(mark,(D/'domination.tex').read_text().strip()+'\n\n'+mark)
t=t.replace('common source admitting no finite dimensional CW model. Equivalently,','common source admitting no finite numerable categorical cover.\nIt cannot even be dominated by a finite tower of simultaneous\ncone attachments. Equivalently,')
t=t.replace('of a fibre and a path','of a fibre and a path')
t=t.replace('the unresolved step is universality of the relative folds above. Whether their ordinary homotopy pushout has the\nrequired comparison remains open here.','the unresolved step is universality of the relative folds above.')
mt='In particular both the saturation and the relative conclusion'
assert t.count(mt)==1
t=t.replace(mt,r'\hispassage{xvi-wk27-relative}'+'\n\n'+mt)
pm=rows(B/'HIS_PASSAGES.tsv')
pm+=rows(B/'records/independent_weak27/HIS_PASSAGES.tsv')
assert len(pm)==32 and len(set(x['id'] for x in pm))==27
save(B/'HIS_PASSAGES.tsv',pm)
p.write_text(t)
a='In addition to the finite-dimensional case, a common source dominated by finitely many stages of simultaneous cone attachment suffices. A finite numerable cover by open subsets contractible in the whole space supplies this domination. The geometric retraction uses one homotopy on the two ends of each joining interval. A test case is the suspension of an unbounded-dimensional space, obtained by two cone tips. In contrast, the cup-power calculation on infinite complex projective space forbids this finite construction. This narrows the remaining question about relative folds.'
q=B/'CHECK_EVENTS.tsv';z=rows(q)
z.append(dict(statement_id='rem:wk27-scope',date=NOW,who=BASE+'root and coeffverify28',type='targeted proof check',outcome=a+' See records/independent_implicit28/domination.tex.',original_statement_id='E:RESIDUE:B.10'))
z.extend(rows(B/'records/independent_weak27/CHECK_EVENTS_EXTRA.tsv'))
save(q,z)
for file,key,col in [('INVENTORY','printed_label','reason'),('PROVENANCE','statement','new_and_whose'),('SOURCE_TIERS','printed_label','basis')]:
 q=B/(file+'.tsv');z=rows(q)
 for r in z:
  if 'rem:wk27-scope' in r[key]:r[col]+=' '+a
 save(q,z)
for q in [v/'COMPARISON.md',B/'NEW_FINDINGS.md',B/'DECISIVE_STEPS.md',B/'REPORT.md',B/'records/HOW_THE_RUN_WORKED.md',B/'OPEN_DECISIONS.md']:
 with q.open('a') as g:g.write('\n\n### Finite categorical covers and domination\n\n'+a+' See the argument following Corollary 7.33 and the construction in records/independent_implicit28/domination.tex. The finite cover construction uses the usual cone-length argument with an explicit section from a partition of unity. The application to the intrinsic factorization question here was proposed by coeffverify28. No extra row credit.\n')
for f in ['NOTATION','DECISIVE_STEPS','NEW_FINDINGS','REFEREE']:
 g=B/(f+'.md')
 add=B/'records/independent_weak27'/(('COMPARISON' if f=='REFEREE' else f)+'.md')
 with g.open('a') as z:z.write('\n\n### Chapter 7. Source-by-source supplement\n\n'+re.sub(r'^#',r'###',add.read_text(),flags=re.M)+'\n')
with (B/'OPEN_DECISIONS.md').open('a') as f:f.write('\n\n### XVI 7.7.2\n\nDirect comparison with the manuscript page 118, 157-4 scan 394, confirms cancellation of the relative conclusion. The reader passage uses lines 13–18 with the marginal note preserved. The text of record needs no change in that interval.\n')
shutil.copy2(B/'build/BUILD_AUDIT.json',v/'AFTER_FOLDS_BUILD.json')
js(v/'DOMINATION.json',dict(at=NOW,sha256=sha(p),scope=a))
