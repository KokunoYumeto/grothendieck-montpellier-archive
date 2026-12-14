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




D=B/'chapters/categorical19.tex'
V=B/'records/categorical19';W=H/'cat_colimit'
extra=re.sub(r'^%[^\n]*\n','',(W/'earlier_routes.tex').read_text(),flags=re.M).replace('thm:cc-comparison','thm:cat-colimit-class')
assert 'thm:cc-earlier-tests' not in D.read_text()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5043 and len(tiers)==345
idx={x['source_id']:x for x in inv if x['source']=='index'}
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',extra,re.S));assert len(ms)==1,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))


human={'C':('Charney','CharneyRAAG','Preprint §§2.6–2.7, Theorem 2.6 pp.9–10; finite graphs.'),
 'G':('Grothendieck','GrothendieckDerivateursXII','157-3 XII pp.88–89, 102–103; definitions and question, not the detector.'),
 'H':('Hatcher','Hatcher2002','Theorem 1B.11 p.92, Propositions 1B.9, 1.26, 1A.2, A.1 (pp.90–91, 50–51, 84 and 520).'),
 'T':('Chachólski and Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9 pp.59–63.'),
 'Q':('Quillen','Quillen1973','§1 pp.92–93, contraction and Theorem A.')}

spec=[('r','CHT','The groupoid test and either colimit convention on posets characterize componentwise filteredness. The two poset conventions give different obstructions.')]
original={'E:PATHS:A.8':182,'E:RESIDUE:F.7':182}
body=extra
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,182)};notes=[];leads=[];status=[];admitted={}
rec='records/categorical19/COMPARISON.md'
for n,m in enumerate(ms,182):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-182];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section='When do all categorical colimits compute homotopy colimits?' # (r'\\section\{([^}]+)\}',body[:m.start()])[-1]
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












for eid in original:
 idx[eid]['printed_components']+='; '+labels[182]
 idx[eid]['checks']+=' Additional integration proof: groups, groupoids and both poset comparisons at '+labels[182]+'.'
 event(labels[182],eid,'targeted proof check','Comparison against STACKS_INTEGRATION.jsonl fields in B, lines 285 and 292. Includes a second classifying-space proof for the bipartite case.')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),D:D.read_text()+"\n"+extra}

bib=B/'TOME_references.bib'
assert 'CharneyRAAG' not in bib.read_text()
updates[bib]=bib.read_text()+'\n'+(W/'BIB_ADDITIONS.bib').read_text()
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Colimit comparisons and filteredness — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')

p=V/'CAT_RECEIPT.json';r=json.loads(p.read_text())
r.update(supplement_at=NOW,numbered=len(tiers),sha256=sha(D));r['labels'][182]=labels[182];js(p,r)
print(len(tiers),len(inv))

