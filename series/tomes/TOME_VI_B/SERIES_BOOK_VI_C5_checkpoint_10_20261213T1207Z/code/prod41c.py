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











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')


records=['pbe41/PBE']
rec=dict(labels={})
for no,k in enumerate(records,30):
 for a,b in json.loads((B/('records/'+k+'_RECEIPT.json')).read_text())['labels'].items():
  rec['labels'][str(no)+'.'+a]=b
assert len(rec['labels'])==10
v=json.loads((H/'root_production_review/v41c/sheet_index.json').read_text())
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 a=(B/(stem+'.aux')).read_text()
 for n,l in rec['labels'].items():assert r'\newlabel{'+l+'}{{'+n+'}' in a,l

 assert sha(B/(stem+'.pdf'))==v['after'][stem]['pdf_sha256']
 assert v['reviewed'][stem]['count']>=30
v.update(at_check=datetime.now(timezone.utc).isoformat(),who=WHO,review='Examined the contact sheets of both editions including the inserted sections, end of the chapter, front matter and a distributed sample. Ten labels, annotation and target sets checked.',final_source_sha256={k:sha(B/k) for k in ['chapters/local_coefficients.tex','chapters/stable_detection.tex','chapters/stiefel.tex','chapters/hopf.tex','chapters/primary_comparisons.tex','chapters/arithmetic_reduction.tex','chapters/universal_primary_normal_form.tex','chapters/sphere_targets.tex','chapters/bounded_enlargement.tex','chapters/countable_primary.tex','chapters/ordinary_counit.tex','chapters/homology_fibres.tex','chapters/finite_stable.tex','chapters/simple_orders.tex','chapters/kan_duality.tex','chapters/pointing.tex','chapters/after_localization.tex','chapters/components.tex','chapters/finite_tests.tex','chapters/finite_models.tex','chapters/total_action_criterion.tex','chapters/predimension.tex','chapters/open_images.tex','chapters/cofibrations_families.tex','chapters/cofinal.tex','chapters/endpoint_supplements.tex','chapters/categorical19.tex','chapters/acyclic_resolutions.tex','chapters/slices.tex','chapters/rectification.tex','chapters/linear.tex','chapters/strata_f.tex','chapters/dimension.tex','chapters/strata.tex','chapters/link.tex','chapters/strata_G.tex','chapters/strata_basechange.tex','chapters/space_recovery.tex','chapters/rigid_cogroup.tex','chapters/F_ORDINARY.tex','chapters/reconstruction.tex','chapters/constant_recovery.tex','chapters/tower.tex','chapters/hot_fibrations.tex','chapters/stable_coefficients.tex','chapters/fibration_comparisons.tex','chapters/spectral_tests.tex','chapters/coefficient_tests.tex','HIS_FRONT.tex','HIS_PASSAGES.tsv','READING_FLAGS.tsv','TOME.tex','TOME_WITH_HIS_TEXT.tex','TOME_references.bib']})
for k in ['pbe41/PBE']:js(B/('records/'+k.split('/')[0]+'/PRODUCTION.json'),v)
print({k:[r['length'],r['count']] for k,r in v['reviewed'].items()})


















