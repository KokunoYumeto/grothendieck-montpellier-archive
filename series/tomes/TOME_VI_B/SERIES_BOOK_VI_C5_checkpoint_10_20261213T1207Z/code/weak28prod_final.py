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


V=B/'records/weak27';F=B/'records/independent_weak27';G=B/'records/independent_weakblind27'
rec=json.loads((V/'WEAK_RECEIPT.json').read_text());ex=rec['original_changes']
title='Chapter 7. Absolute Theorem A and intrinsic factorizations'
review=(V/'COMPARISON.md').read_text().split('\n',1)[1].strip()
add('TOME_PLAN',title,review.split('\n\n')[0]+'\n\n'+'\n'.join('- 7.'+j+' '+l+' — '+(', '.join(k for k,z in ex.items() if z['label']==l) or 'Additional construction or reduction, no separate original credit.') for j,l in rec['labels'].items()))
add('REFEREE',title,re.sub(r'^## ',r'### ',review,flags=re.M)+'\n\n'+re.sub(r'^#',r'###',(G/'REVIEW.md').read_text(),flags=re.M))
add('DECISIVE_STEPS',title,(V/'DECISIVE.md').read_text())
add('NOTATION',title,r"""Write \(BX=|NX|\), \(e\) for a point, \(d\) for the discrete category functor, \(Q\) for localization, and \(i_\Delta K=\Delta/K\). \(W_\infty\) is the ordinary nerve test. \(W_\pi\) imposes the ordinary test only on connected sources after testing components. \(W_{\rm circ}\) permits nonzero degrees, \(W_{\rm tor}\) tests the four displayed invariants, and \(W_{\rm fin},W_{\rm ctbl}\) bound the exceptional components by finite and countable sets. \(W^\sharp\) tests the zero and positive first-homology parts separately. In XVI, (3) is absolute and (3 bis) relative. The distinction between (1 bis) and (1 ter) is between retracts and detection by invertibility. Primes in the single-square axioms are part of their names. In 7.29 the type begins at zero, in 7.31 the exponent begins at one. \(D_X\) removes the two pure terms of the diagonal. A nonzero symmetric class on the mixed line has positive sign in degree two. The ordered list of source labels, numbers and placements is in records/independent_weak27/PLACEMENT.tsv.

| Number | Label | Earlier label or designation |
|---|---|---|
""" +'\n'.join('| 7.'+j+' | '+l+' | '+(', '.join(z['source_label'] for z in rows(F/'PLACEMENT.tsv') if z['label']==l) or 'Additional construction or reduction')+' |' for j,l in rec['labels'].items()))
add('OPEN_DECISIONS',title,review.split('## Historical and mathematical comparisons')[1].split('## Sources and bounded searches')[0])
add('records/HOW_THE_RUN_WORKED',title,review.split('## New constructions and the remaining question')[1].split('## Sources and bounded searches')[0]+'\n\nThe contrast between the single cover in XVI 3.1 and the question in §7 of the paper suggested using cones one at a time. The change to a whole family required a further observation. To restrict a map to one side of a coproduct, adjoining a single cone to the complementary source is insufficient if the extra cone point stays disconnected. Including a chosen point of the retained source in the same cone attaches a segment. The complementary cofiber can then be removed by the absolute slice argument.')
add('REPORT',title,review)
print('Proof and notation records reconciled.')
if not (H/'root_production_review/v28d/sheet_index.json').is_file():quit()
v=json.loads((H/'root_production_review/v28d/sheet_index.json').read_text())
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 a=(B/(stem+'.aux')).read_text()
 for n,l in rec['labels'].items():assert r'\newlabel{'+l+'}{{7.'+n+'}' in a,l
 assert sha(B/(stem+'.pdf'))==v['after'][stem]['pdf_sha256']
v.update(at_check=datetime.now(timezone.utc).isoformat(),who=WHO,review='Examined both editions at the sampled pages and across Chapter 7. Reviewed statement numbers, the two manuscript passages, the two-leg reduction and its limiting cases. Annotation destinations checked by equality of sets.',final_source_sha256={k:sha(B/k) for k in ['chapters/weak_localizers.tex','chapters/locally_constant_descent.tex','HIS_PASSAGES.tsv','READING_FLAGS.tsv','TOME.tex','TOME_references.bib']})
js(V/'PRODUCTION.json',v)
print({k:[r['length'],r['count']] for k,r in v['reviewed'].items()})
