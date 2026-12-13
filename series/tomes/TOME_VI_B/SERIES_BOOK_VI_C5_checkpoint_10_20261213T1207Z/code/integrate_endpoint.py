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



V=B/'records/endpoint_supplements';D=B/'chapters/endpoint_supplements.tex';assert not D.exists()
body=(V/'assembly.tex').read_text()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5025 and len(tiers)==327
idx={x['source_id']:x for x in inv if x['source']=='index'}
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==10,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))

human={

 'G':('Grothendieck','GrothendieckPaths','157-2, VII ms.108–109, 149–150, 161–165, 170–171. See sources.tsv, scope per row in mapping.tsv.'),
 'X':('Grothendieck','GrothendieckDerivateursXVI','157-4, XVI ms.93 and 95, scans 369 and 371; edition pp.47–48.'),
 'Y':('Grothendieck','GrothendieckDerivateursXII','157-3, XII ms.102–103, scans 153–154.'),
 'J':('Grothendieck','GrothendieckPaths','157-3, IX ms.22–23, scans 24–25.'),
 'K':('Kaledin','KaledinPaths2026','v3, Examples 7.1.1.5 and 7.2.1.16, pp.420–421 and 447.'),
 'T':('Thomason','Thomason1980','Corollary 4.4 p.314 applied to opposites.'),
 'L':('Lurie','LurieHA2017','Definition A.6.2 p.1428.'),
 'B':('Chachólski and Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9 pp.59–63.'),
 'W':('Weibel','WeibelKBook','Proposition IV.3.6.1(i), diagonal comparison.'),
 'Q':('Quillen','Quillen1973','§1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.'),
 'S':('Shoikhet','Shoikhet2016v4','§2.3 variable finite intervals.'),
 'H':('Hatcher','Hatcher2002','Examples 1B.1, 1B.3, 1B.7, Proposition 1B.9 pp.87–91, Example 2.42 p.144 and Proposition 3B.1 pp.269–270.'),
}

spec=[
('r','GBQH','The categorical colimit over increasing injections misses a copy of the integers in every degree at least two. The comparison is correct over a disjoint union of filtered categories.'),
('r','XQ','In the triangle example of Chapter XVI all 456 reverse maps have degree zero.'),
('r','JK','The finite pointed category has rectification at every shape and a represented enhanced family, despite failing to have finite products.'),
('r','GQ','For the walking arrow neither endpoint functor is a fibration or an opfibration. Only the eventual model passes both homotopy lift tests.'),
('r','GQS','The mapping path construction using the eventual fence gives a natural factorization with strict fibres computing the homotopy fibres.'),
('r','HQ','The two nerve lift tests do not ensure preservation of rational homology equivalences by pullback.'),
('r','L','A single stratum loses the noninvertible idempotent retained by both relative path categories.'),
('r','T','For every positive alternating block the grid comparison takes a weak equivalence by pushout to a map from a contractible space to a three-sphere up to homotopy.'),
('r','YQ','The endpoint map from a fixed origin is final over a simply connected category. An initial origin contracts the category of paths.'),
('r','Y','Starting at the initial object of the fork gives a contractible path category which is neither filtered nor totally aspherical.')]
U=B/'records/independent_paths_second'
M={x['eid']:x for x in rows(U/'mapping.tsv')}
origlabels={e:x['root_labels'].split() for e,x in M.items()}
for e,z in [('A.1','prop:paths-exact-colimits'),('E.6','prop:paths-lifting')]:origlabels['E:PATHS:'+e].insert(0,z)
labels={i:m[3] for i,m in enumerate(ms,166)}
original={e:{v:k for k,v in labels.items()}.get(a[0],0) for e,a in origlabels.items()}
assert len(original)==23 and list(original.values()).count(0)==3
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,166)};notes=[];leads=[];status=[];admitted={}
rec='records/independent_paths_second/mapping.tsv'
for n,m in enumerate(ms,166):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-166];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/endpoint_supplements/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 credit+=BASE+'Independent same-model checks where recorded separately in CHECK_EVENTS.tsv. '
 credit+='Earlier index entries: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')










prior={r['source_id']:r for r in inv if r['source']=='printed statement'}
fr=json.loads((U/'FREEZE.json').read_text())
for eid,a in origlabels.items():
 label=a[0];p=prior[label];x=M[eid];src=idx[eid]
 assert not src['status'] and src['row_id']==x['inventory_id'],eid
 reason=x['individual_argument']+' '+x['comparison']
 st='refuted' if '{Refuted}' in S[eid]['text'] or eid.endswith(':G:counterexample') else 'proved'
 detail=p['statement']
 if eid=='E:PATHS:A.1':detail=body[body.index("Grothendieck's span"):body.index(r'\begin{proposition}')].strip()
 if eid=='E:PATHS:E.6':detail=body[body.index(r'\paragraph{The five'):body.index(r'\begin{proposition}[The mapping',body.index(r'\paragraph{The five'))].strip()
 if eid=='E:PATHS:E.12':detail+='\n'+prior['ex:paths-origin-fork']['statement']
 if eid=='E:PATHS:E.13':detail+='\n'+body[body.index(r'\paragraph{Translation'):body.index(r'\begin{counterexample}[A single')].strip()
 extra={'A.2':'The common-stage comma proof is also printed.','A.5':'The replacement calculation with vanishing vertical boundary is also printed.','E.3':'The doubled-word argument is also printed.','E.5':'The base change proof is included with a proof that lift tests compose.','E.6':'The test here concerns the specified models. See the separate general obstruction for all models.','E.7':'The direct crossing-arrow calculation is printed as a second proof for every n.','E.9':'There is also an averaged bar contraction.'}.get(eid.split(':')[-1],'')
 if extra:reason+=' '+extra
 checks=WHO+' '+NOW+' targeted proof check. '+reason+' See '+rec+'; '+x['ai_check']+'.'
 if eid in old:checks+=' Inherited checks: '+json.dumps(old[eid].get('checks'),ensure_ascii=False)
 src.update(reason=reason,printed_components='; '.join(a),printed_label=label,statement=detail,place=p['place'],status=st,checks=checks,credited_to=p['credited_to']+'; '+x['origin']+'; '+x['human_method'],processing_state='mathematics admitted; production tracked separately')
 admitted[eid]=dict(row=src['row_id'],label=label,status=st)
 event(label,eid,'targeted proof check',reason+' '+rec)
 if st=='refuted':event(label,eid,'refuted','Original implication or expectation only. Proved replacement: '+label+'. '+reason)
 if x['batch']=='primary':
  event(label,eid,'targeted proof check','Statement-first derivation before supplied proof lines; related chapters already known, not a blind re-proof of all dependencies. See records/independent_paths_second/FREEZE.json and derivations.md. '+x['individual_argument'],BASE+'paths_match',fr['time'])
 else:event(label,eid,'targeted proof check',x['ai_check']+'. '+x['comparison'],BASE+'paths_match')
for j,tag in [(166,'Coordinate summands for every injection through [5], degrees 0 to 6.'),(167,'456 maps counted by image size and degree.'),(169,'10,648 splits for lengths through seven; multiplication on all 125 triples and 25 products.'),(171,'Averaging over C2 on 1023 tuples including the augmentation.'),(173,'Least successors through n=50; independent crossing-arrow calculation and rational homology n=1,2,3.')]:
 event(labels[j],';'.join(e for e,v in original.items() if v==j),'computation or formal certificate',tag+' Bounded calculations; see code/endpoint_tests.py, code/grid_pushout_independent.py and records/independent_paths_second/finite_check.py.')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),D:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'






edit(t,r'\input{chapters/separation}',r'''\input{chapters/separation}
\input{chapters/endpoint_supplements}''')
marker=r'\noindent\textit{Strict diagrams.}'
edit(t,marker,r'\noindent\textit{Colimits and endpoints.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)
bib=B/'TOME_references.bib'
edit(bib,'VII, ms.~1--102, 109, 112, 115--127, 138--149, 160--170; IX, ms.~11--13','VII, ms.~1--102, 108--109, 112, 115--127, 138--150, 160--171; IX, ms.~11--13, 22--23')
updates[bib]+='\n'+(U/'KaledinPaths.bib').read_text()
edit(B/'code/relations_links.py','assert len(res)==71','assert len(res)==75')
assert len(admitted)==23
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Tests on colimits and endpoint maps — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(V/'ENDPOINT_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(D)))
print(NOW,len(inv),len(tiers))




