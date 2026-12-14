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












F=B/'records/independent_towers25';G=B/'records/independent_tower_blind25';V=B/'records/towers25';V.mkdir(exist_ok=True)
assert sha(F/'BEFORE.md') in (F/'FREEZE.txt').read_text() and sha(G/'BEFORE.md') in (G/'BEFORE.sha256').read_text()
assert sha(H/'towers25/tmp/sections/E.tex')=='9314a58ccdbb1e72c1a0311dfa877fc9d9f7a7fee60ee1c7286158376a2ae4d4'
idx={r['eid']:r for r in rows(I/'ENTRIES_TOME.tsv')}
lib={r['eid']:r for r in rows(I/'LIBRARY.tsv')}
si={j:json.loads(l) for j,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}
ls={1:144,4:148,5:149,6:151,7:152}
units={z['id']:z for z in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if z['id'].startswith('E:FREX:E:')}
eids={i:'E:FREX:'+s for i,s in enumerate('E:obstruction E.2 E.3 E:compact E:uncountable E:models E:gray'.split(),1)}
ks=(F/'towers.tex').read_text()
for j,i in ls.items():
 e=eids[j];a=lib[e];b=si[i];s=e.split(':')[-1]
 assert b['action']=='keep' and b['eid'] in ('',e) and b['id'].endswith('e-'+s) and 'E:'+s in str(b['source'])
 link=r'\resultslibrary{'+a['library_number']+'}{'+a['url'].split('results-library/')[-1].replace('#',r'\#')+'}\n'+r'\integratedlabel{'+b['id']+'}'
 assert '%LINK '+s in ks
 ks=ks.replace('%LINK '+s,link)

extras=(G/'alternatives.tex').read_text()
def alternate(lab,v):
 global ks
 end=ks.index(r'\end{proof}',ks.index(r'\label{'+lab+'}'))+len(r'\end{proof}')
 ks=ks[:end]+'\n\n'+v.strip()+'\n\n'+ks[end:].lstrip()
alternate('thm:tw25-lift',r'''\paragraph{Nonextension on a countable tower.}
\label{par:tw25-noextension}
'''+extras[extras.index('Even for one tower'):extras.index(r'\paragraph{Affine approximation')])
alternate('thm:tw25-compact',extras[extras.index(r'\paragraph{A compactness proof'):extras.index(r'\paragraph{Counting the branches.')].replace('Let $X$ be a compact',r'''\label{par:tw25-filtered}
Let $X$ be a compact''').replace('Use the cochain complex for derived limits','Use the cochain complex for derived limits'))
alternate('thm:tw25-gray',extras[extras.index(r'\paragraph{Why countable'):].replace('Let $P=',r'''\label{par:tw25-uncountable-coefficients}
Let $P='''))

sb=(B/'TOME_references.bib').read_text()
bib=(F/'addition.bib').read_text()+'\n'+(B/'records/independent_assembly24/addition.bib').read_text().split('@misc{ShiftKa24')[0].strip()
assert len(re.findall(r'@\w+\{([^,]+),',bib))==5
rx=r'\\begin\{(theorem|counterexample|proposition)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==7
docs={j+277:dict(n=j+277,label=m[3],env=m[1],title=m[2],statement=m[4].strip(),eid=eids[j]) for j,m in enumerate(ps,1)}
labels={n:d['label'] for n,d in docs.items()}
place='Chapter 1, Section 1.26'
rec='records/towers25/COMPARISON.md';anchor='records/independent_towers25/';other='records/independent_tower_blind25/'
contributors=BASE+'root and tower_blind25'
inv,prov,tiers,events,integr,lit=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv','LITERATURE.tsv']]
assert (len(inv),len(tiers),len(integr))==(5379,650,287)
ic={x['source_id']:x for x in inv if x['source']=='index'}
notes=[];leads=[];status=[];admitted={};hist={}
refs={'M':('Markus Riefer','RieferTw25','Theorem 2.1, Corollary 2.2 and Proposition 2.3, pp. 12–14, dense maps of complete metric spaces.'),
'B':('George M. Bergman','BergmanEmptyTw25','Some empty inverse limits, condition (10) and Corollary 8, pp. 5–6, countable free algebras.'),
'F':('George M. Bergman','BergmanModulesTw25','Lemma 3, pp. 1178–1179, free modules on the branchless system.'),
'G':('Claude L. Schochet','SchochetTw25','Proposition 3.5 crediting Gray and Example 3.6 p. 10. The exact cardinal strengthening is derived here.'),
'D':('Romyar Sharifi','SharifiKa24','Theorem 2.5.2, p. 60, contravariant duality of compact and discrete abelian groups.'),
'S':('The Stacks Project Authors','Stacks01D7','Lemma 15.55.1, Tag 01D7. Extension of characters.'),
'C':('The Stacks Project Authors','Stacks00DB','Lemma 10.8.8, Tag 00DB. Exactness of filtered colimits.')}
for person,k,locus in refs.values():
 if any(x['key']==k for x in lit):continue
 u={c:'' for c in lit[0]};u.update(key=k,source='TOME_references.bib',scope=locus,reading_record=rec+' and '+anchor+'retrieval.tsv',access_tier='a');lit.append(u)
assert len(lit)==205
aims=r"""The obstruction is the kernel between the first derived limits. On a countably cofinal directed set, surjective transitions or dense transitions of completely metrizable source groups identify the closure with the limit of the closed images and kill the first derived limit of the source.
An irrational rotation gives a nonzero closure quotient with zero obstruction group even for a constant tower.
Dense transitions of incomplete groups can leave a right side soluble at every stage outside the closure of the global image.
For compact abelian diagrams, lifting every right side soluble at each stage is equivalent to exactness of abelian colimits over the opposite index.
Over \(\omega_1\), surjective systems of discrete countable groups with zero limit can map onto the constant binary group at every object.
Reduction modulo powers of two, the sparse triple equations and the uncountable augmentation distinguish a dense image, failure of exactness of the index and failure of lifting on a directed index.
For a countably cofinal directed set and countable abelian groups the first derived limit vanishes or has cardinality \(2^{\aleph_0}\).""".splitlines()

methods=[
 'For the earlier nonextension formulation, the zero map is natural. The stronger failure of any extension in one diagram follows from the integrated C4 construction. A parallel pair and a countable tower give other countertests. Translation also gives vanishing of the source derived limit in the dense case.',
 'In the constant irrational example the gap is the quotient by a dense cyclic subgroup. The first derived limit of the kernel is zero.',
 'Tail spans are dense and the intersection is zero by finite support and transcendence. This is a counterexample to removing completeness.',
 'Closed images reduce lifting to surjectivity for the image diagram. All degrees also admit a direct finite-equation proof over filtered categories.',
 'Bergman gives both the countable free version and the support lemma. The explicit injections and augmentation specify a compatible right side which fails to lift.',
 'Schochet gives the 2-adic case. The earlier sparse triple diagram computes all of the first-derived kernel group by representability, while the ordinal example computes its distinguished subgroup only.',
 'Gray is credited via Schochet. The integration has the sharper cardinality, which follows by a quotient by a countable diagonal image. The example after the proof shows the role of countability.']
ranges=[(6,54),(56,64),(65,73),(74,84),(86,97),(99,114),(116,135)]
previous=rows(H/'towers25/tmp/CHECK_EVENTS.tsv')
earliest=(H/'towers25/tmp/sections/E.tex').read_text().splitlines()
def normalize(t):return re.sub(r'\s+','',t)
arr=[]
for n,d in docs.items():
 j=n-277;u=eids[j];a=ic[u];src=idx[u];lab=d['label'];aim=aims[j-1];why=methods[j-1];tag='E.'+str(j)
 l1,l2=ranges[j-1];text='\n'.join(earliest[l1-1:l2])
 if j in ls:
  assert normalize(src['text']) in normalize(text),(u,normalize(src['text'])[:92])
  i=ls[j];r=si[i];g=lib[u]
  integr.append(dict(row=i,source_id=u,integration_id=r['id'],result_number=g['library_number'],short_tag_in_library=g['as_tag'],printed_label=lab))
 else:
  r={};i=''
  assert u not in lib
  csvtext=(H/'towers25/tmp/FREX_results.csv').read_text().splitlines()[j+95]
  assert normalize(src['text'])==normalize(csvtext)
 loc='FREX/sections/E.tex, '+str(l1)+'–'+str(l2)+'; '+src['statement_at']+(' and integration line '+str(i) if i else '')
 old=[z for z in previous if z['statement_id']==tag];assert len(old)==1
 hist[u]=dict(locators=loc,judgment=why,previous=old,unit_checks=units.get(u,{}).get('checks'),integration_check=r.get('check'),integration_source=r.get('source'),integration_search=r.get('searched'),integration_literature=r.get('literature'),digest=hashlib.sha256(text.encode()).hexdigest())
 ks0=['M','','','DSC','BF','GBF','G'][j-1]
 reading=[refs[k] for k in ks0]
 names,sources,loci=['; '.join(v) for v in zip(*reading)] if reading else ['GPT-6 Astra (OpenAI), ChatGPT Pro mode, FREX 18 November 2026','FREX '+tag,loc]
 knd=['r','o','o','r','r','r','r'][j-1]
 note=contributors+' '+NOW+' '+('targeted check on the indexed example containing its own derivation' if j in (2,3) else 'independent same-model re-proof with exposures in both BEFORE.md files')+'. '+rec+' '+anchor+'BEFORE.md, '+other+'BEFORE.md. '+why
 credit='FREX, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 18 November 2026; '+loc+'. '+names+' '+loci+' '+why
 what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
 assert a['status']==''
 shared=dict(place=place,statement=d['statement'],status='proved',printed_label=lab,printed_components=lab,credited_to=credit,processing_state='mathematics admitted; production tracked separately',checks=note)
 a.update(**shared,reason=why+' '+rec+' and retained_checks.json by '+u)
 inv.append(dict(**shared,row_id='B-PRINTED-TW25-'+str(n),source='printed statement',source_id=lab,kind=d['env'],reason=aim,source_title=d['title']))
 admitted[u]=dict(row=a['row_id'],label=lab,status='proved')
 prov.append(dict(statement=what,role='corrects' if j==1 else 'extends' if knd=='r' else 'uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read=rec+' '+anchor+'retrieval.tsv',checked_by=contributors,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d',scope=d['title'],human_inputs_access='a: '+loci,basis=why,search_record=rec+' and '+loc))
 status.append(lab+'|'+knd+'|'+why)
 notes.append('- '+what+' — proved. '+aim+' '+why+' '+loci)
 leads.append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
 for c in old:events.append(dict(statement_id=lab,date=c['date'],who=c['who']+' (earlier run)',type='historical: '+c['type'],outcome=c['outcome'],original_statement_id=tag))
 for action,who,result in [('targeted proof check',WHO,why),('targeted proof check' if j in [2,3] else 'independent re-proof',BASE+'tower_blind25',other+'BEFORE.md and COMPARISON.md. '+note),('computation or formal certificate',BASE+'tower_blind25','Finite control for '+tag+'. '+other+'sharp.py and sharp.log. Hypotheses and limitations in DECISIVE_STEPS.md.')]:
  events.append(dict(statement_id=lab,date=NOW,who=who,type=action,outcome=result,original_statement_id=u))
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



D=B/'chapters/towers.tex';updates[D]=ks;updates[B/'TOME_references.bib']=sb.rstrip()+'\n\n'+bib+'\n'
mk=r'\input{chapters/smooth_averaging}'
edit(t,mk,mk+'\n'+r'\input{chapters/towers}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{Approximation and inverse limits.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==313','len(res)==318')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
save(B/'LITERATURE.tsv',lit)
js(V/'statements.json',list(docs.values()))
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Approximation and inverse limits — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'TOWERS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))


