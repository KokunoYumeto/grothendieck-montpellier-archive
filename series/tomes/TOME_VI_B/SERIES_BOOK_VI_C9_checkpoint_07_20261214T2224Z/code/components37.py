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
assert len(integr)==384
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


unit='components37';N=B/'records'/unit;F=N
tag='COMPONENTS';record='records/components37/COMPARISON.md';num0=1;nx=47
who=BASE+'root, with statement-only reproofs by linear33 for the main tests'
assert len(tiers)==1224 and len(inv)==5953
for r in rows(N/'MANUSCRIPT.tsv'):assert sha(H/'source_b'/r['path'])==r['sha256']
ks=(N/'placement.tex').read_text()
p=B/'chapters/components.tex';assert not p.exists()
updates[p]=ks
edit(B/'TOME.tex',r'\input{chapters/finite_tests}',r'\input{chapters/finite_tests}'+'\n'+r'\input{chapters/components}')
his=rows(B/'HIS_PASSAGES.tsv')
for code,scan,ln,why,comm in [
 ('sa37-two',210,7,'The two readings of the problem have different answers.','On this leaf the question concerns one comma direction. Both directions already follow by using constants. The diagram on the next page places the comparison with all factorizations at issue. A two-element chain of coefficients separates the conditions.'),
 ('sa37-omitted',167,8,'The author identifies the precise omitted proof.','For a connected slice the tacit step concerns the category of all generators over its base. A colouring of those generators is forced to agree along each arrow, and the matching condition on intersections gives the converse.')]:
 assert all(z['id']!=code for z in his)
 his.append(dict(id=code,cote='157-1',page_file=f'157-1_scan{scan}.tex',first_line=ln,last_line=ln,why=why,commentary=comm))

ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/components37/'
bib=(N/'addition.bib').read_text()
scope={labs[int(r.split('|')[0])]:r.split('|')[1:] for r in (N/'scope.txt').read_text().splitlines() if r.strip()}
assert set(scope)==set(labno),(set(labno)-set(scope),set(scope)-set(labno))
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==7 and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x

lp={}
for r in rows(F/'PRIMARY_LOCATORS.tsv'):
 h=lp.setdefault(r['key'],dict(locator=''))
 h['locator']+=(' / ' if h['locator'] else '')+r['locators']
for k in set(t for args in scope.values() for t in args[-1].split()):assert k in lp,k
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Components and comparison, Chapter 18. '+h['locator']).strip()

assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]


S=H/'source_b'

SAs={};err=[]
for k,x in idx.items():
 if not k.startswith('E:SA32:'):continue
 t=x['text'].strip().rstrip(',')
 if not t.startswith('{'):continue
 try:d=json.loads(t)
 except Exception:
  a=re.search(r'"statement":\s*("(?:[^"\\]|\\.)*")',t)
  if not a:err.append(k);continue
  d={'id':k.split('SA32:')[-1],'statement':json.loads(a[1]),'kind':'too long','scans':'?','cote':'?'}
 SAs[k]=d

mp={
151:(2,'P','The equalizer is the inverse image of the diagonal in the original topos. Its nonemptiness supplies the equalizing arrow. The two-coordinate proof is also included.'),
152:(1,'P','A partition of the generators descends precisely because the overlaps can be covered again.'),
153:(2,'F','The withdrawn inference from slices over generators fails for the regular group action. Its slice is Set but its square has several orbits.'),
154:(3,'P','The local hypothesis is inherited by every connected slice needed in the induction. The constant-sheaf result of Serre is distinguished from the cohomology assertion.'),
158:(3,'P','The relative slice is the category of elements. The enlarged slice has an extra identity. Compare the full construction at Proposition 1 in the action section and the circle attachment here.'),
160:(3,'P','II p.36 and the pointer to p.45 are signposts. Distinguish the degrees one and two. No particular XII endpoint is imposed on the uncertain wording.'),
161:(5,'K','Use i=u(j) for a fixed lifting endpoint. The three comparisons on components are different.'),
162:(5,'P','The source component is indexed separately. The covering groupoid has two point fibres over its single base object in the sense of two discrete lifts of that object.'),
166:(6,'K','The connected factorization criterion is the lax epimorphism theorem. The variance, slice and coefficient versions are given together.'),
167:(12,'P','A request for a formulation. The abelian version for every degree, and its slice refinement, are proved. The unclear margin determines no unique nonabelian problem.'),
168:(4,'P','The common test brings together II 3.2 and XVIII 4.9.6.3, with the reinstated equalizer axiom and a precise replacement for faithfulness.'),
169:(7,'F','For a fixed M the implication from full faithfulness to comparison on all slice coefficients is false. The other implication holds. Two nonidentical parallel maps with copowers suffice for equivalence.'),
170:(5,'P','In the formulas the fixed arrow ends or begins over i=u(j). Keep the two component indices distinct. Use F on both sides of the section comparison and postcompose at the chosen stage. These are type checks, without resolving ambiguous ink.'),
171:(6,'K','The fibre is indexed by the arrow a, and the representable argument is for the left counit.'),
172:(6,'F','Density does not imply absolute density. The identity on two elements is not constant.'),
173:(8,'F','The universal condition suffices. The stronger assertion up to equivalence of the source fails over a poset. The separate fibre claim requires transportability and trivial idempotents.'),
174:(8,'P','The group projection separates localization. With smoothness, properness or weak fibration, use the fibre comparison of the derivator proposition for sets.'),
175:(9,'P','The direction b to a follows without a supplementary assumption. It is a to b that uses an extra hypothesis. The coefficient and the direction of the comparison are fixed.'),
176:(11,'P','The second leg is the second projection followed by its own structure map. Empty second factor masks the entire first.'),
177:(10,'P','Conservativity is a pointwise assertion. Splitting off one summand works for arbitrary small cardinality.'),
178:(11,'F','The faithfulness qualification in 4.7 is false for derived diagrams. The nonzero connecting map is killed by left extension.'),
179:(9,'P','Literal failure of one-sided asphericity is impossible. Failure for factorization categories occurs already in a represented derivator.'),
180:(9,'P','The composition proof uses the comma over each intermediate factorization. The universality converse needs a fibre comparison.'),
181:(9,'P','Use the fibre over the arrow, the slice coefficient, and the second product leg. Treat the supplementary hypotheses as sufficient. Preserve both questions on scan 210.'),
210:(2,'P','Every example in the six-class table is computed, including the distinction between slice refinement and common predecessors.'),
386:(4,'P','The version printed here includes the restored PF2 condition and the cardinal test with simultaneous lifting and exact equal-fibre equalization.'),
387:(4,'F','Connectedness plus filtered undercategories does not imply filtering. Natural levels work only for the finite claim. The successor ordinal gives the indicated strengthening.')}
dup={62:152,63:154,68:162,72:166,73:172,74:173,75:174,76:175,77:176,78:177,79:178,80:180,100:210}
links={158:'prop:total-action-collage cor:total-action-suspension',160:'prop:final-truncations thm:total-ordered-injections',174:'prop:sa37-der',181:'ex:sa37-fork cor:sa37-conservative'}
assign={('E:SA32:A-SA32-100'+str(i) if i<300 else 'E:SA32:C-SA32-3000'+str(i-300)):i for i in mp}
assign.update({'E:SA32:A-C-SA32-100%03d'%k:v for k,v in dup.items()})
assign.update({'E:SA32:C-C-SA32-300057':386,'E:SA32:C-C-SA32-300058':387})
places=[];texts={}
for e,i in assign.items():
 z=SAs[e];n,rank,rem=mp[i]
 if '-C-SA32' in e:rem='Same assertion as the detailed reading. '+rem
 texts[e]=z['statement']
 assert e not in lib and not any(y.get('eid')==e for y in si.values())
 places.append(dict(eid=e,row_id=ic[e]['row_id'],label=labs[n],original_status=rank,statement_at=z['cote']+' scans '+','.join(map(str,z['scans'])),proof_at=idx[e]['proof_at'] or idx[e]['statement_at'],comparison=rem,printed_components=(labs[n]+' '+links.get(i,'')).strip()))
for row in rows(next((S/'draft').glob('*/IDEAS.tsv'))):
 e=row['id']
 if e not in ['R30','R31','R32','R33','R34']:continue
 n,other={'R30':(6,'ex:sa37-long prop:sa37-der ex:sa37-fork'),'R31':(4,'prop:limits-inclusions thm:total-ordered-injections thm:tc20-example prop:tc22-pair'),'R32':(2,'lem:sa37-label'),'R33':(3,'prop:sa37-generator prop:total-action-collage cor:total-action-suspension'),'R34':(5,'thm:sa37-bounds prop:final-truncations')}[e]
 texts[e]=row['what_the_reader_learns']+' '+row['example_and_what_it_computes']
 places.append(dict(eid=e,row_id=ic[e]['row_id'],label=labs[n],original_status='P',statement_at=row['cotes_scans'],proof_at=row['section'],comparison='The example is computed in the section and at its cross references. '+row['example_and_what_it_computes'],printed_components=labs[n]+' '+other))
assert len(places)==nx
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter 18, 18.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 18.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 if not zlist:

  attribution+=' Supplementary argument with comparison in '+src+'COMPARISON.md.'
 credit=attribution+' See '+src+'PLACEMENT.tsv, the local search in '+src+'LOCAL_SEARCH.tsv and '+record+'.'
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

 lab=x['label'];place=next(q['place'] for q in inv if q['source_id']==lab and q['source']=='printed statement')
 why=x['comparison']

 st={'K':'known, cited','P':'proved','F':'false as stated, with the counterexample and the corrected statement'}[x['original_status']]
 audit=who+' '+NOW+' See '+record+' and records/test37. '+x['statement_at']+' / '+x['proof_at']
 comp='; '.join(x['printed_components'].split())
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],WHO)

 credit=next(y['credited_to'] for y in inv if y['source_id']==lab)
 z.update(statement=texts[e],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)

for nm,ls in [('topos-clean',[1,2,3,6,7]),('bound-clean',[4])]:
 f=B/'records/independent_DLX37'/(nm+'.md')
 assert sha(f)==f.with_suffix('.sha256').read_text().split()[1]
 for i in ls:event(labs[i],labs[i],'statement-only reproof by a separate worker of the same model','Independent proof, '+str(f.relative_to(B))+' SHA-256 '+sha(f)+'.',BASE+'linear33',f.with_suffix('.sha256').read_text().split()[0])
for n in [2,3,4,5,6,7,8,9,10,11]:
 event(labs[n],labs[n],'independent control','Direct checks in code/controls37.py and records/components37/controls.out. See DECISIVE_STEPS.md for the scope.')
integr.sort(key=lambda r:int(r['row']))
assert len(integr)==384
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Components, cofinality and restriction'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==1224+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'COMPONENTS_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'HIS_PASSAGES.tsv',his)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))




