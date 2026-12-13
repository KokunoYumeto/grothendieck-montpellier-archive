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



V=B/'records/categorical19';D=B/'chapters/categorical19.tex';assert not D.exists()
body=(V/'assembly.tex').read_text()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5037 and len(tiers)==339
idx={x['source_id']:x for x in inv if x['source']=='index'}
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==6,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))


human={
 'G':('Grothendieck','GrothendieckDerivateursXII','157-3 XII pp.88–89, 102–103; definitions and question, not the detector.'),
 'H':('Hatcher','Hatcher2002','Theorem 2.35 pp.139–140, p.153, Proposition 3B.1 pp.269–270.'),
 'T':('Chachólski and Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9 pp.59–63.'),
 'Q':('Quillen','Quillen1973','§1 pp.92–93, contraction and Theorem A.')}
spec=[
 ('r','G','Set colimits preserve monomorphisms exactly when every span has a commuting completion. Vanishing of first homology of every action implies this condition.'),
 ('o','TH','In any fixed degree at least two, injectivity with any fixed nonzero coefficient group for free commutative monoid diagrams detects componentwise filteredness. Failure gives a split copy of the coefficient group in a kernel.'),
 ('r','G','Siftedness and total asphericity together characterize filteredness among nonempty connected categories.'),
 ('o','TH','After the action test one family of representable coordinates suffices, with coefficients modulo two.'),
 ('o','THQ','On any unbounded set of injection levels the coordinate example has integral homology of rank one in every degree, despite its circle target.'),
 ('o','TH','The vanishing implication in degree two alone suffices for diagrams on three fixed objects, with each long arrow having one or two factorizations.')]
original={'E:TOTAL_ASPHERICITY:D:set-monos':176,'E:PATHS:A.8':177,'E:RESIDUE:F.7':177}
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,176)};notes=[];leads=[];status=[];admitted={}
rec='records/categorical19/COMPARISON.md'
for n,m in enumerate(ms,176):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-176];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/categorical19/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 credit+=BASE+'The general classification is already in the supplied B integration, lines 285 and 292; separate new degree tests and a statement-only re-proof at 4.181. See records/categorical19/COMPARISON.md. '
 credit+='Earlier index entries: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')











prior={x['source_id']:x for x in inv if x['source']=='printed statement'}
for eid,n in original.items():
 src=idx[eid];assert not src['status'];lab=labels[n];p=prior[lab];parts=[lab];statement=p['statement']
 if n==176:reason='The doubled action detects each failed injection by pairing. The span implication and both converses are printed.'
 else:
  parts.extend([labels[i] for i in [176,178,179,181]])
  reason='The open question in the original return was already closed in the supplied Tome B integration at lines 285 and 292. Two independent detections here use commuting coordinates and three fixed objects, with exact universal and single-degree implications. No finiteness, countability or terminal-object bound is used.'
 if eid=='E:RESIDUE:F.7':
  parts+=[labels[180],'prop:paths-exact-colimits']
  reason+=' Unbounded level restriction: direct contraction and affine calculation, not representability after restriction.'
  statement+='\n'+prior[labels[180]]['statement']
 checks=p['checks']+' '+reason
 if eid in old:checks+=' Inherited: '+json.dumps(old[eid].get('checks'),ensure_ascii=False)
 src.update(dict(printed_label=lab,statement=statement,place=p['place'],status='proved',printed_components='; '.join(parts),checks=checks,credited_to=p['credited_to']+'; supplied mathematical work and exact prior scope in '+rec,reason=reason,processing_state='mathematics admitted; production tracked separately'))
 event(lab,eid,'targeted proof check',reason)
 admitted[eid]=dict(row=src['row_id'],label=lab,status='proved')
for i in [177,181]:
 event(labels[i],'E:PATHS:A.8;E:RESIDUE:F.7','independent re-proof','Same model from question alone before seeing other proofs, including the later integration. The blind proof uses the three-object comparison, not the separate one-object strengthening. See records/independent_cat_colimit_blind/prior.md and frozen.sha256.',BASE+'separation')
event(labels[181],'E:PATHS:A.8;E:RESIDUE:F.7','computation or formal certificate','records/independent_cat_colimit_blind/check.py and check.json: normalized nerves of four finite examples, typed associativity and exact boundary ranks.',BASE+'separation')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),D:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'






edit(t,r'\input{chapters/endpoint_supplements}',r'''\input{chapters/endpoint_supplements}
\input{chapters/categorical19}''')
marker=r'\noindent\textit{Strict diagrams.}'
edit(t,marker,r'\noindent\textit{Recognizing filtered shapes.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)

edit(B/'code/relations_links.py','assert len(res)==81','assert len(res)==84')
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Colimit comparisons and filteredness — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(V/'CAT_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(D)))
print(NOW,len(inv),len(tiers))




