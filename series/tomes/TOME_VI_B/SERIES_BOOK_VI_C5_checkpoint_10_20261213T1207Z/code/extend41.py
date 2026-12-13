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
assert len(integr)==388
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

ch=28
unit,tag,dirn,filename,stem,prev,agent,nx,bibcnt,old,nnew='ext41','EXT','EXT40','chapter.tex','stiefel','hopf','rectify33',0,1,1420,4
N=B/'records'/unit;N.mkdir(exist_ok=True);F=B/'records'/('independent_'+dirn)
record='records/'+unit+'/COMPARISON.md';num0=22;src='records/independent_'+dirn+'/'
who=BASE+'rectify33, root, linear33 and biloc33. Additional reproof of 28.24 by extblind41 in records/independent_BLINDEXT41. Scope by event in '+src+'CHECK_EVENTS.tsv'
assert len(tiers)==old and len(inv)==4729+old
assert sha(F/'FINAL.sha256')=='0ad5c521a60da940795e077c683b23cc344619cbace0e207f4911357a6633f33'
for line in (F/'FINAL.sha256').read_text().splitlines():
 dig,f=line.split(None,1)
 assert sha(F/f)==dig,f
for line in rows(F/'verification.tsv'):
 assert line['comparison']=='identical'
assert sha(F/'other.tex')==sha(B/'records/independent_REEXT40/moore.tex')
ks=(F/filename).read_text()
for env,k,title in [
 ('theorem','thm:ext40-finite','An ordinary finite correction'),
 ('corollary','cor:ext40-integral','An integral obstruction to lifting the relative class'),
 ('theorem','thm:ext40-eight','Dividing the half-square'),
 ('proposition','prop:prop39-comparison','Comparing two stable nullhomotopies')]:
 a=r'\begin{'+env+r'}\label{'+k+'}'
 assert ks.count(a)==1
 ks=ks.replace(a,a.replace(r'\label','['+title+r']\label'))

G=B/'records/independent_BLINDEXT41'
for f in ['CARD','ORDER']:
 assert (G/(f+'.freeze')).read_text().strip().split()[0]==sha(G/(f+'.md'))
def blind(l,t,r):
 event(l,l,'independent re-proof',r,BASE+'extblind41',t)
blind('thm:ext40-eight','2026-12-11T08:09:05+00:00','Statement and preceding results only. Two suspensions, compatible normalization, character pairing and direct cone proof. ORDER.md, ORDER.compare.md in records/independent_BLINDEXT41.')
for l in ['thm:pof-card','prop:pof-uniform']:
 blind(l,'2026-12-11T08:11:33+00:00','Statement, definitions and preceding countability lemmas only. CARD.md and CARD.compare.md in records/independent_BLINDEXT41. The target theorem is a cited premise for the cardinal result.')
event('thm:pof-dual','thm:pof-dual','targeted proof check','Checked both routes after freezing CARD.md. See records/independent_BLINDEXT41/CARD.compare.md.',BASE+'extblind41')
for v in inv:
 if v['source']=='printed statement' and v['source_id'] in ['thm:pof-card','prop:pof-uniform','thm:pof-dual']:
  v['checks']+=' '+BASE+'extblind41. Additional comparison in records/independent_BLINDEXT41/CARD.compare.md, '+NOW+'.'
for v in prov:
 if any(k in v['statement'] for k in ['thm:pof-card','prop:pof-uniform','thm:pof-dual']):
  v['checked_by']+=' and extblind41 (scope in records/independent_BLINDEXT41/CARD.compare.md)'
  v['checked_at']=NOW
ks=ks.replace(r'There is also a direct sphere for \(4\omega\).',r"""There is a shorter construction of the last sphere. In the
Stiefel model \(T=V_{9,2}\) used in the proof of
Theorem~\ref{thm:ext40-finite}, the relation
\(2l_4=i_8\sigma'\) gives \(4l_4=0\). Indeed the degree-two
map on \(S^7\) acts by doubling by octonion multiplication
and is killed by the bottom Moore inclusion \(i_8\).
A nullhomotopy of \(l_4\) precomposed by degree four
gives a map of cones
\(S^{15}=C(S^{14}\to *)\to C(l_4)\)
of degree four on the top cell. Compose with \(T\to L\).

One can also keep track of both original nullhomotopies.""")
ks=ks.replace(r'A nullhomotopy of \(l_4\) precomposed by degree four',r'A nullhomotopy of the composite \(l_4\circ[4]\)')
ks=ks.replace(r'First, double cohomology suspension is still injective on',r"""The obstacle to division by two is a mod-two class.
We detect it after two loops, where a square has a split
fibre. The choice of splitting matters. We must absorb
the error on the kernel of homology suspension before we
can conclude that the obstruction vanishes.

First, double cohomology suspension is still injective on""")
p29=B/'chapters/stable_detection.tex'
def lead(label,txt):
 s=p29.read_text()
 start=s.index(r'\label{'+label+'}')
 end=s.index(r'\begin{proof}',start)
 marker=s[start:end]
 edit(p29,marker,marker+txt.strip()+'\n\n')
lead('thm:pof-size',r"""The subtle direction is from spectra back to categories.
Following the localization argument of Casacuberta,
Gutiérrez and Rosický \cite[Theorem~3.7 and Proposition~3.8,
pp.~22, 24]{CGRpof}, we construct an exact quotient. This
expresses the inverse image by an accessible test on arrows.""")
lead('ce:pof-loss',r"""The distinction is connectivity. Ordinary homology detects
vanishing for the defects of spaces. A periodic telescope
escapes this test because its cells extend to arbitrarily
negative degrees.""")
lead('prop:pof-action',r"""Abelianization forgets conjugation. We exploit that freedom
to arrange a collision of two homomorphisms into the same
finite group while retaining the identity on homology.""")
lead('thm:pof-null',r"""Acyclicity makes the fundamental group perfect, so the plus
construction kills it and leaves ordinary homology unchanged. The action above supplies the extra
information needed for testing arbitrary arrows.""")
lead('prop:pof-retract',r"""To see exactly which retracts occur, first transport the
two splitting squares and then ask how an idempotent on a
spectrum could produce such squares.""")
lead('thm:pof-chain',r"""The point of using duals is to turn the persistence of one
class under precomposition into a homology class of a
telescope. In the other direction a finite piece of an
acyclic spectrum can be enlarged to kill its entire
mod-\(p\) homology while a chosen class after smashing survives.""")
lead('prop:pof-uniform',r"""A common bound controls a finite stage of the tower built
from the unit of \(H\). Finite tests there give a phantom.
Doubling the length removes this ambiguity by the preceding
countability argument.""")
lead('thm:pof-dual',r"""The character dual changes a tower of maps into homology
groups under a direct limit. Returning from the double dual
to \(Z\) is the delicate step. We shall do this by factoring
through a second phantom. A second proof below constructs
individual ghosts directly.""")
lead('thm:pof-card',r"""A failure of stabilization would encode every binary sequence
in a single group. For sharpness we must also control the
size of a reflection, including maps invisible on each
finite subcomplex.""")

edit(p29,r'This proves the required compactness.',r"""This proves the required compactness. Equivalently, apply
the telescope exact sequence for maps from \(H\) and its
shifts. In abelian groups a colimit over \(\omega_1\)
commutes with countable products, since both representatives
and equalities of countably many coordinates occur at a
common stage. Exactness then gives the comparison on the
middle group as well.""")


edit(p29,r'the composite, so \(d_n\) is phantom.',r"""the composite, so \(d_n\) is phantom.

Here is a way to select the stages one at a time. Write
\(Y_i=J^{\wedge i}\wedge X\). For a finite probe
\(F\to Y_i\), factor its composite to \(Y_{i-1}\)
through a finite stage. Its homology vanishes in \(Y_{i-1}\)
by the same splitting. Enlarge the stage to kill the images
of a finite basis of \(H_*F\) there. The resulting map
from \(F\) is a ghost. Repetition gives the same conclusion
without a simultaneous choice of finite factors.""")

sub='A finite correction for the fourth suspension'
his=rows(B/'HIS_PASSAGES.tsv')
p=B/'chapters/stiefel.tex';orig=p.read_text()
opening=orig.split(r'\section{What remains of the extension question}')[0]
opening=opening.replace(r'\end{enumerate}',(F/'opening.tex').read_text().strip()+'\n'+r'\end{enumerate}',1)
opening=opening.replace('fails. Neither calculation decides the full extension problem.',r"""fails. Two constructions will realize the required value on
the cofiber by a specific nullhomotopy of twice a sphere
composite. Extension over the whole infinite loop space
remains open.""")
assert opening.split(r'\end{enumerate}',1)[0].count(r'\item')==6
updates[p]=opening+ks
for expr in [r'\\label\{([^}]+)\}',r'\\integratedlabel\{([^}]+)\}',r'\\resultslibrary\{([^}]+)\}']:
 assert set(re.findall(expr,orig))<=set(re.findall(expr,updates[p]))
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
assert len(labs)==nnew
bib=''
for folder in (F,):
 b=(F/'addition.bib').read_text()
 for part in re.split(r'(?=^@)',b,flags=re.M):
  if not part.strip():continue
  k=re.search(r'@\w+\{([^,]+),',part)[1]
  if '{'+k+'}' not in ks:print('non-cited addition',k);continue
  if 'keywords=' not in part and 'keywords =' not in part:part=part.rstrip()[:-1]+',\n keywords={verified}}'
  bib+=part.replace('arXiv:2611.01423v2','Hexagon 2611.01423v2').strip()+'\n'
if not (F/'scope.txt').exists():
 print('awaiting scopes');quit()
scope={s.split('|')[0]:s.split('|')[1:] for folder in (F,) for s in (F/'scope.txt').read_text().splitlines() if s.strip() and not s.startswith('#')}

assert set(scope)==set(labno),(set(labno)-set(scope),set(scope)-set(labno))
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==bibcnt and not set(newkeys)&set(lr),newkeys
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
 entry['scope']=(entry['scope']+' '+sub+', Chapter '+str(ch)+'. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',rows(F/'PRIMARY_LOCATORS.tsv'))
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
edit(B/'TOME.tex',"relative operation controlling a further extension.",r"""relative operation controlling a further extension. We realize
its prescribed value on a finite cofiber, leaving the full
extension open.""")
docs=[];admitted={};notes=[];leads=[]
places=[];back=[]
current={x['source_id'] for x in inv if x['source']=='printed statement'}
alllabels= set(re.findall(r'\\label\{([^}]+)\}',ks+opening+'\n'+'\n'.join(t.read_text() for t in (B/'chapters').glob('*.tex'))))
for v in places:
 e=v['eid']
 if e in idx:assert v['statement_at']==idx[e]['statement_at'] and (not idx[e]['proof_at'] or v['proof_at']==idx[e]['proof_at']),e
 assert set(v['printed_components'].split())<=alllabels,(e,set(v['printed_components'].split())-alllabels)
 assert v['label'] in current|set(labno) or v['label'].startswith(('par:dl36-','sec:dla39-')),v
assert len({v['eid'] for v in places})==len(places)==nx,len(places)
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter '+str(ch)+', '+str(ch)+'.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' '+str(ch)+'.'+str(num)+' ['+lab+']'
 stxt=re.sub(r'\\(?:resultslibrary|integratedlabel)\{[^}]*\}(?:\{[^}]*\})?', '', m[4]).strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 if not zlist:

  attribution+=' New results on the extension test, with comparison and search scope in '+src+'COMPARISON.md.'
 credit=attribution+' See '+src+'CREDIT.md and COMPARISON.md, the local search in '+src+'search.tsv and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+src+'PROVENANCE.tsv and CHECK_EVENTS.tsv at '+lab+'.'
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
assert all(x['statement_id'] in labno for x in rows(F/'CHECK_EVENTS.tsv'))
events.extend(rows(F/'CHECK_EVENTS.tsv'))
for label in labno:
 e='E:REVLOC:D.2.61'
 z=ic[e]
 comps=[x.strip() for x in z['printed_components'].split(';') if x.strip()]
 z.update(printed_components='; '.join(dict.fromkeys(comps+[label])))
v=ic['E:REVLOC:D.2.61']
extra='The additional finite realization is now proved in 28.22–25. It does not settle extension over the entire infinite loop space. No status change. See '+record+'.'
v.update(reason=v['reason']+' '+extra,checks=v['checks']+' '+NOW+' '+WHO+' '+extra)
event('thm:ext40-finite','E:REVLOC:D.2.61','used and rechecked in this run',extra)
integr.sort(key=lambda r:int(r['row']))
assert len(integr)==388,len(integr)
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)

mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==old+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/(tag+'_RECEIPT.json')).exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'HIS_PASSAGES.tsv',his);save(B/'READING_FLAGS.tsv',flags);save(B/'INTEGRATION_LINKS.tsv',integr)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'ADDITIONAL.tsv',rows(F/'NUMBERED.tsv'))
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))










