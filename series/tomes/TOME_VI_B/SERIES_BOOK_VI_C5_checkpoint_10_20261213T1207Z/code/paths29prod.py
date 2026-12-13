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


N=B/'records/paths29';F=B/'records/independent_chains29';G=B/'records/independent_hierarchy29';J=B/'records/hierarchy29'
rec=json.loads((N/'PATHS_RECEIPT.json').read_text());ex=rec['original_changes']
hier=json.loads((J/'HIERARCHY_RECEIPT.json').read_text())
def excerpt(folder,fn):
 return re.sub(r'^#',r'##',(folder/(fn+'.md')).read_text().strip(),flags=re.M)
title='Chapters 1, 4, 7. The hierarchy and ten manuscript comparisons'
hreview=excerpt(G,'COMPARISON')
add('TOME_PLAN',title,'B-00389 and B-00390 are composite claims. Their earlier numbers and all 59 printed labels, with the ten parts of the table, are identified in records/independent_hierarchy29/components.tsv. Its page and number columns refer to the book consulted during proof checking. The live anchors are obtained from the compiled editions. No duplicate theorem number was assigned.')
add('REFEREE',title,hreview)
add('DECISIVE_STEPS',title,excerpt(G,'DECISIVE_STEPS'))
add('REPORT',title,hreview)
add('OPEN_DECISIONS',title,'The missing table and subsequent argument at F.3 were retrieved from the corresponding pinned revision. The distinction between change of base by pushout in XII and pullback is reflected in the proof. Four new reading flags, at 157-3 scan 164 and 157-4 scans 254 and 264, distinguish mathematical type from transcription. No page was amended. See records/independent_hierarchy29/history.tsv.')
add('NOTATION',title,r"""In II the nonempty connected hypothesis applies to the strict hierarchy. In XII, Corollary 3, \(X'=U'\amalg_U X\) is the new target of the sieve after pushout. In XV the copairing \(X\amalg X\to Y\) uses the common target of both summand maps. The matrix on the five-element action in the book is ordered by cone point, lower copy, upper copy, target. Its \((i,j)\)-entry counts arrows from \(i\) to \(j\). For the complete association between subscripts and earlier expressions see records/independent_hierarchy29/components.tsv.""")
add('records/HOW_THE_RUN_WORKED',title,excerpt(G,'HOW_THE_RUN_WORKED'))
title='Chapter 4. Arbitrary vertical arrows and the localized mapping spaces'
review=excerpt(N,'COMPARISON')
add('TOME_PLAN',title,'The specified comparison uses the earlier theory of all types and the hammock enrichment. The full list is at records/paths29/PLACEMENT.tsv. The original general B.8 question is at 4.230 and the printed link for its poset and three-object forms is at 4.234.\n\n'+'\n'.join('- 4.'+j+' '+l+' — '+(', '.join(k for k,z in ex.items() if z['label']==l) or 'Additional comparison') for j,l in rec['labels'].items()))
add('REFEREE',title,review+'\n\n'+excerpt(F,'COMPARISON'))
add('DECISIVE_STEPS',title,excerpt(F,'DECISIVE_STEPS')+'\n\n'+review.split('### Numerical comparisons')[-1])
add('NOTATION',title,excerpt(F,'NOTATION')+'\n\n| Number | Label | Original |\n|---|---|---|\n'+'\n'.join('| 4.'+j+' | '+l+' | '+(', '.join(k for k,z in ex.items() if z['label']==l) or 'Additional comparison')+' |' for j,l in rec['labels'].items()))
add('OPEN_DECISIONS',title,review.split('### Statement differences')[1].split('### Numerical comparisons')[0])
add('records/HOW_THE_RUN_WORKED',title,excerpt(F,'HOW_THE_RUN_WORKED')+'\n\nThe place of the chain in the public unit and the broader integration formula prompted a separate calculation of the reflection of each representable. At a single inverted arrow an entire resolution is unnecessary, since gluing the missing representable to the given one over its source already makes the two values agree. This also explains why at most two classes can remain. A direct finite calculation kept a state recording whether the inverse had occurred and compared the resulting quotient with the count obtained from this pushout.')
add('REPORT',title,review)
print('Updated placement records')
if not (H/'root_production_review/v29b/sheet_index.json').exists():quit()
v=json.loads((H/'root_production_review/v29b/sheet_index.json').read_text())
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 a=(B/(stem+'.aux')).read_text()
 for n,l in rec['labels'].items():assert r'\newlabel{'+l+'}{{4.'+n+'}' in a,l
 for lab in hier['components']:assert r'\newlabel{'+lab+'}' in a,lab
 assert sha(B/(stem+'.pdf'))==v['after'][stem]['pdf_sha256']
 assert v['reviewed'][stem]['count']>=30
v.update(at_check=datetime.now(timezone.utc).isoformat(),who=WHO,review='Examined the two editions across the path section and at distributed sample pages including hierarchy additions. Checked 13 numbers, 59 earlier anchors, the new public links, all annotation destinations and integration counts.',final_source_sha256={k:sha(B/k) for k in ['chapters/path_localization.tex','chapters/compact_patterns.tex','chapters/acyclic_weights.tex','chapters/weights_excision.tex','chapters/weak_localizers.tex','HIS_PASSAGES.tsv','READING_FLAGS.tsv','TOME.tex','TOME_references.bib']})
for d in [N,J]:js(d/'PRODUCTION.json',v)
print({k:[r['length'],r['count']] for k,r in v['reviewed'].items()})
