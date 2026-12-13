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
assert (len(inv),len(tiers),len(integr))==(5498,769,349)
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)


V=B/'records/weak27';F=B/'records/independent_weak27';G=B/'records/independent_weakblind27'
record='records/weak27/COMPARISON.md'
src='records/independent_weak27/'
alt='records/independent_weakblind27/'
for folder in [F,G]:
 assert sha(folder/'BEFORE.md') in (folder/'FREEZE.txt').read_text()
for n in ['EXTRA','FOOTNOTE','LOOP','PERFECT','PLUS']:
 assert sha(F/('BEFORE_'+n+'.md')) in (F/('FREEZE_'+n+'.txt')).read_text()
assert sha(F/'Q2_BEFORE.md') in (F/'FREEZE_Q2.txt').read_text()
import subprocess,sys
proposed=H/'weak27_corrected.tex'
subprocess.run([sys.executable,str(F/'suggested.py'),str(F/'weak.tex'),str(proposed)],stdout=subprocess.DEVNULL,check=True)
ks=proposed.read_text()
def change(a,b):
 global ks
 assert ks.count(a)==1,a
 ks=ks.replace(a,b,1)


change(r'\end{enumerate}'+'\n\n'+r'\section{Two uses',r"""\item Two overlapping composites of inclusions of alternating
groups pass the filtered test constructed below. Their common
factor fails. A second example uses the reduced diagonal of a
simply connected complex.
\end{enumerate}

\section{Two uses""")

change(r'This is the'+'\n'+r'remaining step in that reading.',r"""By Proposition~\ref{prop:wk28-two-legs} it suffices to consider
two weak legs. By Corollary~\ref{cor:wk28-sequence}, any
counterexample must fail sequential closure and requires a
common source admitting no finite dimensional CW model. Whether their ordinary homotopy pushout has the
required comparison remains open here.""")
for t in (G/'addenda.tex').read_text().split('% insert after proof of wk27-')[1:]:
 k,body=t.split('\n',1)
 lab=':wk27-'+k.strip()+'}'
 a=next(x for x in [i.start() for i in re.finditer(re.escape(lab),ks)] if r'\label{' in ks[x-18:x])
 assert r'\label{' in ks[a-18:a],(k,ks[a-18:a])
 n=ks.index(r'\end{proof}',a)+len(r'\end{proof}')
 ks=ks[:n]+'\n\n'+body.strip()+ks[n:]
change('We retain the numbering of Section',r"""For the forward gluing, saturation and recognition arguments in
this section it suffices to assume the split cancellation rule of
Proposition~\ref{prop:wk27-minimum} in place of cancellation for
opposite composites. The same minimum theorem puts all ordinary
equivalences in \(W\). In the argument with fractions the relevant
pair of arrows has one composite equal to an identity.

We retain the numbering of Section""")
ks=ks.replace('The cyclic clause applied to $j,r$', 'The split rule applied to $j,r$')
ks=ks.split('A separate question in')[0].rstrip()+'\n\\endgroup\n'
q=(G/'q2.tex').read_text().replace(r'\begin{counterexample}',r'\hispassage{xvi-saturation}'+'\n\n'+r'\begin{counterexample}',1)
q+='\n'+(F/'q2_diagonal.tex').read_text()

q+='\n'+(B/'records/independent_restricted28/cyclic_moore.tex').read_text().replace('orders two through sixteen','orders two, four, eight and sixteen').replace('simply connected CW complexes.',r'simply connected CW complexes \cite[Corollary~4.33, p.~367]{Hatcher2002}.').replace(r'is multiplication by \(2^a\).',r'is multiplication by \(2^a\) \cite[Theorem~2.35, p.~139]{Hatcher2002}.')

for focus,name in [('ce:wk27-circle','circle_variant'),('prop:wk27-discrete','discrete_variant'),('ce:wk27-pi','colimit_probe'),('prop:wk27-brown','pieces_by_cancellation')]:
 tag=r'\label{'+focus+'}'
 pos=ks.index(r'\end{proof}',ks.index(tag))+len(r'\end{proof}')
 ks=ks[:pos]+'\n\n'+(B/'records/independent_restricted28'/(name+'.tex')).read_text()+'\n'+ks[pos:]
q+='\n'+(V/'twolegs.tex').read_text()
change(r'\section{Scope of the remaining questions}',q.strip()+'\n\n'+r'\section{An open implication for intrinsic cofibrations}')
change(r'\begin{remark}[The comparison still needed]',r'\begin{remark}[The comparison still needed]')
change('prism subdivision. Strong saturation keeps this',r"""prism subdivision. With the face poset of a square in the
circle factor, the sphere factors have object and arrow counts
\((50,194)\) and \((26,98)\), and the circle has \((8,16)\).
The products therefore have counts \((400,3104)\) and
\((208,1568)\), with the same index. Strong saturation keeps this""")
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==34,len(ps)
places=rows(F/'PLACEMENT.tsv')
assert len(places)==96 and not any(ic[x['eid']]['status'] for x in places)
assert len(set(z['eid'] for z in places))==96
labs={i:m[3] for i,m in enumerate(ps,1)}
assert set(labs.values())-set(z['label'] for z in places)=={'ce:wk28-diagonal','ce:wk28-cyclic-moore','prop:wk28-two-legs','cor:wk28-sequence'}
assert {x['eid'] for x in places if x['eid'] in lib}=={'E:POLES:A.16','E:RESIDUE:B.10'}
for z in places:
 assert z['row_id']==ic[z['eid']]['row_id']
 assert z['statement_at']==idx[z['eid']]['statement_at']
 if z['library_number']:
  e=z['eid'];l=lib[e];assert l['library_number']==z['library_number'] and ('{'+l['library_number']+'}') in ks
 if z['integration_id']:
  i=277;a=si[i];assert a['id']==z['integration_id']==e and a['action']=='keep'
  integr.append(dict(row=i,source_id=e,integration_id=a['id'],result_number=l['library_number'],short_tag_in_library=l['as_tag'],printed_label=z['label']))
assert len(integr)==350
integr.sort(key=lambda r:int(r['row']))
scope={s.split('|')[0]:s.split('|')[1:] for s in (V/'scope.txt').read_text().splitlines() if s}
origins={s.split('|')[0]:s.split('|')[1:] for s in (F/'sources.txt').read_text().splitlines() if s}
origins['cyclic-moore']=['Separate solutions to the question in Hexagon §7, question 2. The Moore space computation uses the cellular boundary and the homology criterion for simply connected spaces.','Hatcher2002 WeakHexagonWk27']
origins['two-legs']=['XVI 3.6, scan 343 and the comparison of intrinsic pushouts. Homotopy cobase along Dwyer maps uses Thomason 4.3 p. 314.','GrothendieckDerivateursXVI Thomason1980 Cisinski2006']
origins['sequence']=['Application to XVI (6A) and (8 bis), scans 343, 347–348 and 350–351. Uses the cone test, without assuming relative Theorem A.','GrothendieckDerivateursXVI Thomason1980 Cisinski2006']
origins['diagonal']=['Montpellier 157-4, p. 38. Independent construction for the same question. Hatcher, Theorems 2.35 p. 139 and 3B.6 p. 275.','Hatcher2002 Cisinski2006 Hovey1999 WeakHexagonWk27']
bib='\n'.join(x.read_text().strip() for x in [F/'addition.bib',G/'q2.bib',G/'alternatives.bib'])
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==7 and not set(newkeys)&set(lr)
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},\s*(?:title|\n)',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x
for k in set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))|set(newkeys):
 assert k in lr,k
 entry=lr[k]
 entry['reading_record']=(entry['reading_record']+' '+src+'literature.tsv, '+record+', '+alt+'stacks_left.out and verify_refs.out.').strip()
 entry['scope']=(entry['scope']+' Chapter 7. '+' / '.join(v[0] for v in origins.values() if k in v[1].split())).strip()
 if k=='StacksLeftWk28':entry['scope']='Categories, pp. 42–43 and 47–48. Tags 04VC, 04VF and 04VG. Left fractions after taking the congruence.'
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
pm=rows(B/'HIS_PASSAGES.tsv')
assert len(pm)==30 and not any(x['id']=='xvi-saturation' for x in pm)
pm.append(dict(id='xvi-saturation',cote='157-4',page_file='157-4_scan314.tex',first_line=14,last_line=18,why='The final sentence distinguishes the two closure conditions and reports the absence of a known example. The group example answers exactly that observation.',commentary=r"""The insertion concerns retracts of arrows. The last clause asks how much more follows from filtered colimits. In the next example both composites of length two become invertible, forcing their common factor to become invertible. That factor still fails the prescribed test."""))
flag=next(t for t in flags if t['page_file']=='157-4_scan243.tex' and t['line']=='6')
flag.update(likely_reading=r'Soit $X$ dans $X$ (as written)',why='Scan 243, sheet 242, manuscript p. 117. The enlargement confirms two Xs. Cat is the intended ambient category in the union construction. The discrepancy belongs to the manuscript wording. Retain the supplied reading.',how_sure='sure')
assert len(flags)==53
who=BASE+'weak27, weakblind27, weakedit28, weakverify28 and root'
docs=[];admitted={};notes=[];leads=[];eventsby=[]
for j,m in enumerate(ps,1):
 lab=m[3];key=lab.split('-',1)[1];role,a=scope[key];head=m[2];place='Chapter 7, '+str(7)+'.'+str(j)
 zlist=[z for z in places if z['label']==lab]
 part=ks[m.start():(ps[j].start() if j<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(origins[key][1].split()))
 for k in ss:assert k in lr,k
 loc=origins[key][0]+' '+' / '.join(y+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))
 if key=='access':loc+=' Hexagon, §7, question 3. Cisinski, Propositions 2.1.39 and 2.3.19.'
 what=m[1].capitalize()+' 7.'+str(j)+' ['+lab+']'
 stxt=re.sub(r'\\resultslibrary\{[^}]+\}\{[^}]+\}\s*','',m[4]).strip()
 docs.append(dict(n=j,label=lab,env=m[1],title=head,statement=stxt))
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+origins[key][0]
 credit=attribution+' See '+src+'sources.txt and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. Earlier checks, statement-only work and computation scopes in '+record+' and the placement and receipt tables at '+src+'PLACEMENT.tsv, receipt.tsv and original_events.tsv. See CHECK_EVENTS.tsv at '+lab+'.'
 st='open' if key=='scope' else ('known, cited' if role=='k' else 'proved')
 fields=dict(statement=stxt,place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=a,processing_state='mathematical scope recorded; production tracked separately',printed_components=lab)
 inv.append(dict(row_id='B-PRINTED-WEAK28-'+str(j),source='printed statement',source_id=lab,kind=m[1],source_title=head,**fields))
 event(lab,lab,'targeted proof check',a+' '+record,who)
 for z in zlist:
  e=z['eid'];u=ic[e];assert not u['status'] and u['row_id']==z['row_id']
  u.update(fields)
  u.update(status=z['status'],reason=z['reason']+' '+z['comparison'],credited_to=z['source_label']+'. '+z['comparison']+' See '+src+'PLACEMENT.tsv and '+record,checks=audit+' '+z['statement_at']+' / '+z['proof_at']+'.')
  u['statement']=z['reason']+' '+stxt
  if z['status']=='false as stated':
   u['reason']='The status refers to the implication tested, whose counterexample is proved. '+u['reason']
   event(lab,e,'refuted','Counterexample and corrected scope at '+lab+'. '+z['reason'],who)
  if e=='E:SA32:B-item-200904':u['printed_components']+='; ce:wk28-diagonal; ce:wk28-cyclic-moore'
  if e in ['E:DER_LOCALIZERS:A52','E:REVLOC:F.1','E:DER_FOLLOWUP:G:Wt-axioms','E:RESIDUE:B.3']:u['printed_components']+='; lem:wk27-access'
  if e=='E:RESIDUE:B.10':u['printed_components']+='; prop:wk27-brown; thm:wk27-relative; prop:wk28-two-legs; cor:wk28-sequence; ce:wk27-fence; ce:wk27-merge'
  admitted[e]=dict(row=u['row_id'],label=lab,status=u['status'])
  event(lab,e,'targeted proof check',z['reason']+' '+record,who)
 prov.append(dict(statement=what,role='uses' if role=='k' else 'extends',names='; '.join(lr[k]['authors'] for k in ss),sources='; '.join(ss),locators=loc,new_and_whose=attribution+' '+a,read=src+'sources.txt, '+record,checked_by=who,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='a' if role=='k' else 'd',scope=head,human_inputs_access='a: '+loc,basis=attribution+' '+a,search_record=record))
 status.append(lab+'|'+role+'|'+a)
 if role!='k' and key!='scope':
  notes.append('- '+what+' — proved. '+a+' '+credit)
  leads.append(a.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')

cover=rows(G/'COVERAGE.tsv')
assert set(labs.values())-{'ce:wk28-cyclic-moore','prop:wk28-two-legs','cor:wk28-sequence'}<=set(x['label'] for x in cover)
for c in cover:
 l=c['label'];k=l.split('-',1)[1]
 typ='independent re-proof' if c['coverage'] in ('independent argument','independent forward argument','independent solution to the common question') else 'targeted proof check'
 event(l,l,typ,'Same-model work. '+c['evidence']+'. '+c['coverage']+'. '+c['reconciliation']+' See '+alt+'COVERAGE.tsv, BEFORE.md and REVIEW.md.',BASE+'weakblind27, weakverify28 and weakedit28 (see individual attribution)')
for key in ['pi','circle','tor','adjoint','518','merge','fence','near','four-groups','diagonal']:
 l=next(l for l in labs.values() if l.split('-',1)[1]==key)
 event(l,l,'computation or formal certificate','Direct finite tests and adverse variants. See '+alt+('q2_tests.py and q2_tests.out' if key in ['four-groups','diagonal'] else 'positive_controls.py, negative_controls.py and outputs')+'. The infinite conclusion uses the proof.',BASE+'weakverify28')

DD=B/'records/independent_restricted28'
assert sha(DD/'BEFORE.md') in (DD/'FREEZE.txt').read_text()
for j,n in enumerate([['pi'],['circle'],['support','access'],['fence','diamond'],['discrete'],['four-groups','diagonal'],['brown']],1):
 for k in n:
  l=next(l for l in labs.values() if l.split('-',1)[1]==k)
  event(l,l,'independent re-proof','Reproof by a separate worker of the same model. See records/independent_restricted28/BEFORE.md section '+str(j)+'. '+['Cover and internal colimits only.','Product and sequential assertions.','Exceptional bounds.','Product counterexamples, differing models.','Both adjunctions.','Negative answer to question 2. Separate cyclic and homological constructions. No independent claim for the exact witnesses in the main text.','Reverse comparison over two arms.'][j-1],BASE+'wrestricted28')
event('ce:wk28-cyclic-moore','ce:wk28-cyclic-moore','computation or formal certificate','Cyclic variants. 1,644 composable pairs and 72 transition squares. Failure of one-step simultaneous vanishing and of the parity test with arbitrary nonzero maps. records/weak27/cyclic_tests.out.')
y=rows(F/'CHECK_EVENTS.tsv')
assert len(y)==96 and all(x['statement_id']==admitted[x['original_statement_id']]['label'] for x in y)
events.extend(y)
for x in rows(F/'original_events.tsv'):
 e=x['eid'];k=admitted[e]['label']
 event(k,e,'earlier record — '+x['type'],x['statement_id']+' / '+x['report_id']+' (original record '+x['original_check_line']+'). '+x['outcome'],x['who'],x['date'])
ct=next(y for y in rows(F/'PLACEMENT.tsv') if y['eid']=='E:SA32:B-item-200904')
assert ct['status']=='proved'

assert sha(DD/'BOTH.md') in (DD/'BOTH_FREEZE.txt').read_text()
event('prop:wk28-two-legs','E:RESIDUE:B.10','independent re-proof','Cofibre and two weak legs only. Separate argument by a worker of the same model from this statement after its other work on the chapter. Uses the fork test. See records/independent_restricted28/BOTH.md.',BASE+'wrestricted28')
event('prop:wk28-two-legs','E:RESIDUE:B.10','targeted proof check','New deduction from the factorization question. The cone construction and its discrete variants are credited in records/weak27/COMPARISON.md.',BASE+'coeffverify28 and root')

event('cor:wk28-sequence','E:RESIDUE:B.10','targeted proof check','Check the restriction lemma by collapsing a complementary cofibre, then use one discrete cone vertex per attaching cell and the dimension filtration. See records/independent_implicit28/discrete.tex and records/weak27/twolegs.tex.',BASE+'coeffverify28 and root')
for l in ['thm:wk27-tor','ce:wk27-518','ce:wk27-merge','ce:wk27-fence']:
 event(l,l,'computation or formal certificate','Normalized nerves, covering torsion and related finite counts with adverse tests. Exact cases and matrices in '+src+'replicate.py and replicate.json.',BASE+'weakedit28')

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path)'
assert v.count(marker)==1
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
updates[B/'chapters/weak_localizers.tex']=ks
edit(B/'chapters/locally_constant_descent.tex','question, including rational derived coefficients; the question about\nall weak fundamental localizers remains separate.',r"""question, including rational derived coefficients. Chapter~\ref{chap:wk27-weak}
gives the counterexamples for arbitrary weak fundamental localizers.""")
mk=r'\input{chapters/finite_models}'
edit(B/'TOME.tex',mk,mk+'\n'+r'\input{chapters/weak_localizers}')
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{Absolute Theorem A and filtered colimits.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
assert len(tiers)==803 and len(inv)==5532 and len({r['row_id'] for r in inv})==len(inv) and len(admitted)==96
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
print(len(inv),len(tiers),len(events),len(labs),len(places))
import sys
if '--stage' in sys.argv:
 temp=H/'stage28'
 temp.mkdir(exist_ok=True)
 for d in ['code','chapters']:
  shutil.copytree(B/d,temp/d,dirs_exist_ok=True)
 for suffix in ('*.tex','*.bib','*.sty','*.tsv','*.aux','*.bbl','*.toc','*.out'):
  for file in B.glob(suffix):
   if file.is_file():shutil.copy2(file,temp/file.name)
 (temp/'records').mkdir(exist_ok=True)
else:
 assert '--admit' in sys.argv
 assert (V/'COMPARISON.md').exists() and (G/'REVIEW.md').exists()
 temp=B
save(temp/'LITERATURE.tsv',lit)
save(temp/'HIS_PASSAGES.tsv',pm)
save(temp/'READING_FLAGS.tsv',flags)
for p,a in updates.items():(temp/p.relative_to(B)).write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv'],[inv,prov,tiers,events,integr]):save(temp/n,a)
if temp!=B:quit()
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Absolute Theorem A and filtered colimits — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'statements.json',docs)
js(V/'WEAK_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
