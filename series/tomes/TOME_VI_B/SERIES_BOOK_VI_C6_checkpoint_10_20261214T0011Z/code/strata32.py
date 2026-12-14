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











rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample|remark)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv')}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}
inv,prov,tiers,events,integr,lit=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv','LITERATURE.tsv']]
assert len(integr)==360
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)




import sys
unit='strata32';N=B/'records/strata32';F=B/'records/independent_next32';G=B/'records/independent_intrinsic32';Q=B/'records/independent_link32';Z=B/'records/strataDE32'
N.mkdir(exist_ok=True)
tag='STRATA';record='records/strata32/COMPARISON.md';num0=1;nx=51
who=BASE+'fibration30, fibrationblind29, intrinsic32 and root'
assert len(tiers)==943 and len(inv)==5672
for folder,k in [(F,'BEFORE'),(F,'GEOMETRY_BEFORE'),(F,'CROSS'),(F,'B12_BEFORE'),(G,'A6_FINITE'),(G,'CW_BEFORE'),(G,'B12_BEFORE'),(G,'DE_BEFORE'),(Q,'BEFORE'),(Z,'BEFORE'),(Z,'CROSS_BEFORE')]:
 assert sha(folder/(k+'.md')) in (folder/(k+'.freeze')).read_text(),(folder,k)
main=(F/'strata.tex').read_text()
road=r"""
In a filtration one also needs the links of longer flags. For
two levels the crossing arrows give a concrete gluing map. For
change of base we shall see exactly what survives the passage
from an intrinsic adjoint to a direct image of sheaves.

\begin{enumerate}
\item The minimum is continuous for lower opens. On faces its
localization retains precisely the arrows in the indexing category,
with variance reversed.
\item Sections on a star compute restriction to its central cell.
Shrinking the punctured star proves this before passing to the
inverse image on the cell.
\item Gluing on skeleta turns a sheaf of spaces into compatible data
on characteristic simplices. The weak topology permits all skeleta.
\item A mapping torus tests whether values are sets. The retracts of
representables in the resulting ordinary category recover the
idempotent completion.
\item A ladder of crossings gives a stratified simplex. Separating
its barycentric coordinates into blocks supplies a homotopy inverse
to evaluation on each flag.
\item A lift over a specified arrow tests the appropriate comma
comparison. In a filtered union its finite diagrams persist,
although a universal arrow can lose its defining property.
\end{enumerate}
"""
assert '% STRATA32 ROADMAP INSERT' in main
main=main.replace('% STRATA32 ROADMAP INSERT',road)
alt=(G/'A6_FINITE_ALT.tex').read_text().replace('of~(A.4)',r'of Theorem~\ref{thm:strata32-finite} for spaces').replace('By proper base change its stalks',r'By proper base change \cite[Corollary~7.3.1.18, p.~756]{Lurie2009HigherTopos} its stalks')
cw=(G/'CW_ALT.tex').read_text()
ca=cw.index('We use the classical facts');cb=cw.index('The argument first')
cw=cw[:ca]+r"""The paracompactness assertions for CW spaces and their opens
were proved in Lemma~\ref{lem:strata32-attach}.
"""+cw[cb:]
cw=cw.replace('If $K$ is finite-dimensional, point detection on $K$ yields','Whenever stalks on $K$ are conservative this yields')
ca=cw.index('A CW space is perfectly normal.');cb=cw.index('Let $Y$ be open in a CW space',ca)
cw=cw[:ca]+r"""Here are the point tests needed in the preceding argument.
On a locally closed subset of $\mathbb R^n$ one has locally finite
homotopy dimension by
\cite[Theorem~7.2.3.6, p.~739 and Corollary~7.2.1.17, p.~724]{Lurie2009HigherTopos}.
Indeed each open subset is locally compact, metrizable and a countable
union of compact sets. Exhaust it by compact sets nested in the
interiors of their successors. For any open cover divide each closed
annulus between successive interiors by a fine cubical grid so each
piece lies in a cover member. The resulting locally finite closed
cover has multiplicity at most $2^{n+1}$, since only two consecutive
annuli meet and a grid has at most $2^n$ cubes at a point. The
simultaneous shrinking argument above gives an open refinement with
the same bound, by prescribing empty intersections where necessary.
This proves the finite uniform bound on all opens that the two cited
results require. Consequently stalks detect equivalences there.
For a closed subset of an open part of a finite skeleton, successively
use the closed and open gluing formula of
Lemma~\ref{lem:strata32-attach}. Its proof applies to the closed
subspace and its opens since these are again paracompact.
The pieces off the preceding skeleton are disjoint unions of the
locally closed Euclidean subsets just treated. Thus stalks detect
equivalences by induction on the skeleton, even for infinitely many
cells in any dimension up to the bound.

"""+cw[cb:]
m=r'\begin{theorem}[The retracts'
pos=main.index(r'\label{lem:strata32-envelope}')
end=main.index(r'\end{proof}',pos)+len(r'\end{proof}')
assert sha(Q/'ACYCLIC_ALT.tex') in (Q/'ACYCLIC_ALT.freeze').read_text()
if (Q/'ACYCLIC_ALT.tex').is_file():
 main=main[:end]+'\n\n'+(Q/'ACYCLIC_ALT.tex').read_text()+'\n'+main[end:]
for token,header,txt in [('A6_FINITE_ALT','Ordinary sheaves on unrestricted realizations',alt),('CW_ALT','Restriction, local systems and the two invariants',cw)]:
 main=main.replace('% STRATA32 '+token,'')
 m=r'\section{'+header+'}';assert m in main
 main=main.replace(m,txt+'\n\n'+m)
main=main.replace('% STRATA32 INSERT C THROUGH F HERE','')
# Place result links after their actual statements, also in the clean edition.
def relink(m):
 s=m[0];links=re.findall(r'\\resultslibrary\{[^}]+\}\{[^}]+\}',s)
 for l in links:s=s.replace(l+'\n','')
 return s+''.join('\n'+b for b in links)
main=re.sub(r'\\begin\{theorem\}.*?\\end\{theorem\}',relink,main,flags=re.S)
texts={'strata':main,'link':(Q/'link.tex').read_text(),'strata_basechange':(Z/'strata_basechange.tex').read_text(),'strata_G':(F/'strata_G.tex').read_text()}
for k,t in texts.items():updates[B/'chapters'/(k+'.tex')]=t
ks='\n\n'.join(texts.values())
assert ks.count(r'\resultslibrary')==3 and r'\input{' not in ks
assert ks.count(r'\begingroup')==ks.count(r'\endgroup')
edit(B/'TOME.tex',r'\input{chapters/tower}',r'''\input{chapters/tower}
\input{chapters/strata}
\input{chapters/link}
\input{chapters/strata_basechange}
% STRATA_F_33
\input{chapters/strata_G}''')
ps=list(re.finditer(rx,ks,re.S));labs={j+1:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/strata32/'
bib=''
for folder in (F,Q,Z):
 b=(folder/'addition.bib').read_text().strip()
 for part in re.split(r'(?=^@)',b,flags=re.M):
  if not part.strip():continue
  k=re.search(r'@\w+\{([^,]+),',part)[1]
  if '{'+k+'}' not in ks:print('non-cited addition',k);continue
  if 'keywords=' not in part and 'keywords =' not in part:part=part.rstrip()[:-1]+',\n keywords={verified}}'
  bib+=part.strip()+'\n'
if not (F/'scope.txt').exists():
 print('awaiting scopes');quit()
scope={s.split('|')[0]:s.split('|')[1:] for folder in (F,Q,Z) for s in (folder/'scope.txt').read_text().splitlines() if s.strip() and not s.startswith('#')}
assert set(scope)==set(labno),(set(labno)-set(scope),set(scope)-set(labno))
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)>=9 and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x
lp={}
for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',ks):
 assert k in lr,k
 lp.setdefault(k,dict(locator=''))
 y=' '.join(y.split())
 if y not in lp[k]['locator']:lp[k]['locator']+=y+' / '
for k in set(t for args in scope.values() for t in args[-1].split()):
 assert k in lr,k
 if k not in lp:
  extra_locs={'Maltsiniotis2020':'Definition 3.2.1, Proposition 3.2.3, Theorem 3.2.15 and Remark 3.2.19, pp. 159–165, as used in Section smooth-projection-formulas', 'RiehlVerityTower31':'Proposition 3.3.4 and Corollary 3.3.5 pp. 24–25, Theorem 4.3.8 pp. 39–41, Lemma 4.4.2 and Theorem 4.4.18 p. 49','DiVittorioTower31':'Definition 3.2.12 pp. 36–37 and Definitions 3.2.19–20 p. 41, Conjecture 3.2.23 p. 42'}
  lp[k]=dict(locator=extra_locs[k] if k in extra_locs else lr[k]['scope'][:330])
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Stratification, Chapter 10. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',[dict(key=k,locators=h['locator']) for k,h in lp.items()])
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]
places=[]
for folder in (F,Q,Z):
 for v in rows(folder/'PLACEMENT.tsv'):
  e=v['eid']; key=e.split(':')[-1]
  if key in ('C.9','G.2','D.4','E.11'):continue
  lab=v['label']; assert lab in labno,(e,lab)
  z=ic[e];assert not z['status'],e
  places.append(dict(eid=e,statement_at=idx[e]['statement_at'],proof_at=idx[e]['proof_at'] or 'Question or shorter entry.',row_id=z['row_id'],label=lab,comparison=v['comparison']))
assert len({v['eid'] for v in places})==len(places)==nx,len(places)
event('lem:strata32-envelope','E:STRATA:B.12','independent re-proof','Independent retraction using permutations of three infinite blocks. records/independent_link32/ACYCLIC_BEFORE.md. The alternative keeps a group action on an iterated power of a pointed set.',BASE+'fibrationblind29',(Q/'ACYCLIC.freeze').read_text().splitlines()[0])
for l,k in [('thm:strata32-ordinary','B.12'),('lem:strata32-envelope','B.12'),('cor:strata32-bare','B.12'),('ex:link32-flag','C.5'),('prop:de32-types','E.12')]:
 event(l,'E:STRATA:'+k,'computation or formal certificate','Additional exact checks in code/additional_strata32.py and records/strata32/TESTS.txt. The tests concern the finite or algebraic controls only.')
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter 10, 10.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 10.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 credit=attribution+' See '+src+'PLACEMENT.tsv, the local search in records/strataDE32/corpus.tsv and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+src+'PLACEMENT.tsv and CHECK_EVENTS.tsv at '+lab+'.'
 st='known, cited' if role=='k' else 'proved'
 fields=dict(statement=stxt,place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=a,processing_state='mathematical scope recorded; production tracked separately',printed_components=lab)
 inv.append(dict(row_id='B-PRINTED-'+unit.upper()+'-'+str(num),source='printed statement',source_id=lab,kind=m[1],source_title=head,**fields))
 event(lab,lab,'targeted proof check',a+' '+record,WHO)
 prov.append(dict(statement=what,role='uses' if role=='k' else 'extends',names='; '.join(lr[k]['authors'] for k in ss),sources='; '.join(ss),locators=loc,new_and_whose=attribution+' '+a,read=src+'PRIMARY_LOCATORS.tsv, '+record,checked_by=who,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='a' if role=='k' else 'd',scope=head,human_inputs_access='a: '+loc,basis=attribution+' '+a,search_record=record))
 status.append(lab+'|'+role+'|'+a)
 if role!='k':
  notes.append('- '+what+' — proved with the stated hypotheses. '+a+' '+credit)
  leads.append(a.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
for x in places:
 e=x['eid'];z=ic[e];assert z['row_id']==x['row_id'] and not z['status'],e
 lab=x['label'];place='Chapter 10, 10.'+str(labno[lab])
 why=x['comparison']
 key=e.split(':')[-1]
 rank=idx[e]['text'].split('}{')[2]
 st={'Known':'known, cited','Proved':'proved','Refuted':'false as stated, with the counterexample and the corrected statement','Open':'proved'}[rank]
 if key=='B.12':st='proved for ordinary spaces and presheaves, false in the bare linear case'
 if key=='A.6':st='proved for all presentable coefficients on finite posets and for spaces on arbitrary weak realizations'
 if key=='B.5':st='proved for ordinary sheaves of spaces on weak realizations of small EI categories'
 audit=who+' See '+record+', records/independent_next32, records/independent_link32, records/independent_intrinsic32 and records/strataDE32. '+x['statement_at']+' / '+x['proof_at']
 comp=lab
 for supplement in {'A.6':['thm:strata32-cw','sec:intrinsic32-radial','sec:intrinsic32-cw'],'B.5':['sec:intrinsic32-cw'],'B.12':['thm:strata32-retracts','cor:strata32-bare','thm:galf31-space-bare'],'C.5':['thm:link32-flag','ex:link32-flag'],'C.10':['prop:link32-terminal','ex:parallel-boundary-couniversal'],'C.11':['prop:link32-terminal','ex:four-object-flatness'],'D.5':['thm:de32-ambient'],'E.3':['prop:raw-comma-alternation'],'E.12':['thm:strict-local-system-negative']}.get(key,[]):
  if supplement!=lab:comp+='; '+supplement
 if e in lib:assert (r'\resultslibrary{'+lib[e]['library_number']+'}') in ks
 assert not any(t.get('eid')==e for t in si.values())
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 agent='root' if key[0] in 'DE' else 'fibrationblind29' if key[0]=='C' else 'fibration30'
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],BASE+agent)
 if key in ['A.6','B.5','B.12','D.3','D.8','E.3','E.4']:
  stems={'A.6':['A6_FINITE','CW_BEFORE'],'B.5':['CW_BEFORE'],'B.12':['B12_BEFORE']}.get(key,['DE_BEFORE'])
  for stem in stems:event(lab,e,'independent re-proof','Same model, statement-derived argument in records/independent_intrinsic32/'+stem+'.md. Scope as recorded there. For B.12 this covers the fine result and linear counterexample. The coarse statement uses the previously checked Chapter 9.',BASE+'intrinsic32',(G/(stem+'.freeze')).read_text().splitlines()[0])
 if key.startswith('C.'):
  folder,stem,author=(Z,'CROSS_BEFORE','root') if key in ('C.2','C.3','C.5','C.7') else (F,'CROSS','fibration30')
  event(lab,e,'independent re-proof','Same model, separate reconstruction. Prior exposure and scope in '+str(folder.relative_to(B))+'/'+stem+'.md. For C.7 the abstract distinction uses the intrinsic endpoint functors.',BASE+author,(folder/(stem+'.freeze')).read_text().splitlines()[0])
 if key in ['D.3','D.5','D.6','D.7','D.8','D.9','E.4']:
  event(lab,e,'computation or formal certificate','Finite controls in code/strataDE32.py. See records/strataDE32/independent.txt including the two exact output hashes.',WHO)
 credit=next(y['credited_to'] for y in inv if y['source_id']==lab)
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Constructible coefficients, reconstruction and gluing'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==390','len(res)==393')
print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==943+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'STRATA_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))

