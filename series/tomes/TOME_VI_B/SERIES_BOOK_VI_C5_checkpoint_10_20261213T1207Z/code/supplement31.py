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
assert len(integr)==357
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
unit='supplement31';tag='SUPPLEMENT'
N=B/('records/'+unit);F=B/'records/weightroot31';D=B/'records/bandroot31'
record='records/supplement31/COMPARISON.md'
assert len(tiers)==908 and len(inv)==5637
assert sha(B/'records/independent_weightblind31/finite_weight.out')==sha(H/'weightctrl31.out')
for f,k in [(F,'BEFORE'),(D,'BEFORE'),(D,'TOR'),(D,'MINIMUM'),(B/'records/independent_bandblind31','BEFORE'),(B/'records/independent_bandblind31','TOR'),(B/'records/independent_weightblind31','BEFORE')]:
 assert sha(f/(k+'.md')) in (f/(k+'.freeze')).read_text()
bib=r"""@misc{SteinbergBand31,
 author={Steinberg, Benjamin},
 title={The homology of completely simple semigroups},
 year={2024}, eprint={2405.06594v1}, archivePrefix={arXiv},
 url={https://arxiv.org/abs/2405.06594v1},
 note={Theorem 3.1, p.~6, and the rectangular band case on p.~8.},
 keywords={verified}
}"""
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
lit.append(dict.fromkeys(lit[0],''))
lit[-1].update(key='SteinbergBand31',access_tier='a',source='TOME_references.bib',authors='Benjamin Steinberg',scope='Theorem 3.1 p. 6 and the explicit case of finite rectangular bands p. 8 in arXiv:2405.06594v1.',reading_record='records/supplement31/STEINBERG.json and '+record)
lr={y['key']:y for y in lit}
ks=(F/'weight_after.tex').read_text()
bs=(D/'band_after.tex').read_text()
updates[B/'chapters/weights_more.tex']=ks
updates[B/'chapters/band_ideal.tex']=bs
edit(B/'TOME.tex',r'\input{chapters/ordinal_acts}',r'\input{chapters/ordinal_acts}'+'\n'+r'\input{chapters/weights_more}')
edit(B/'chapters/finite_models.tex',r'\section*{An open realization problem}',r'\input{chapters/band_ideal}'+'\n\n'+r'\section*{An open realization problem}')
who=BASE+'root'
scopes=[
 ('r','The restricted action bar computes integral Tor, so flat weights with connected nonempty elements are homologically total.'),
 ('o','For an integrally total weight, loops in its element category have trivial image on the base. Subterminal weights of this kind are weakly total.'),
 ('o','Bounded semisimplicial totality forces representability. In the polygon example a marking with first Betti number 28 ceases to exist after adding degeneracies.'),
 ('o','Countably many finite presentations test arbitrary semisimplicial weights. Degreewise finiteness makes the dimension cutoffs finite.'),
 ('r','For a rectangular minimal ideal, two augmentation kernels compute homology above degree one over the quotient ring, for any commutative coefficient ring.'),
 ('k','Steinberg gives a wedge of two-spheres indexed by the pairs of remaining rows and columns.'),
 ('o','Explicit integral nerve cycles give a spherical basis. A wedge of two two-spheres needs exactly seven elements in a monoid.')]
labs={};docs=[];leads=[];notes=[];admitted={};ps=list(re.finditer(rx,ks+'\n'+bs,re.S));assert len(ps)==7
places={};newrows=[]
for j,m in enumerate(ps):
 key=m[3];labs[str(j+1)]=key;role,a=scopes[j]
 n='1.'+str(389+j) if j<4 else '6.'+str(23+j)
 num='Chapter '+n[0]+', '+n
 s=(ks+'\n'+bs)[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks+'\n'+bs))]
 lc=[(' '.join(t.split()),k) for t,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',s)]
 ss=sorted(set(k for t,k in lc))
 loc=' / '.join(t+' '+k for t,k in lc) or ['Equation eq:weight26-tor and prop:weight21-actions','Hatcher covering criterion','Propositions prop:weight21-actions and prop:weight26-degrees, Theorem thm:weight26-height','Proposition prop:weight21-actions','The two-sided bar and the dimension shift at thm:finite-sphere-minima','',''][j]
 assert loc,(j,key)
 cred=('Known. Steinberg Theorem 3.1 p. 6 and p. 8. Fiedorowicz for two rows and two columns.' if role=='k' else 'Refinement of the integral bar calculation.' if j==0 else 'The FINMON calculation also occurs in E_II_SMALLMONOIDS, lines 107–124. The commutative ring proof is given here.' if j==4 else 'Ours. '+('FINMON order assertion and explicit integral basis, with the wedge formula credited to Steinberg.' if j==6 else 'Section 22 of the colimits volume, checked against message 005.'))
 credit=cred+' See '+record+' and records/supplement31/SEARCH.tsv.'
 checked=WHO+' '+NOW+' targeted proof check, with separate same-model check recorded at '+key+' in CHECK_EVENTS.tsv. '+record
 z=dict(row_id='B-PRINTED-SUP31-'+str(j+1),source='printed statement',source_id=key,kind=m[1],statement=m[4].strip(),place=num,printed_label=key,status='known, cited' if role=='k' else 'proved',checks=checked,credited_to=credit,reason=a,processing_state='mathematical scope recorded; production tracked separately',source_title=m[2],printed_components=key)
 inv.append(z);places[key]=z
 name=m[1].capitalize()+' '+n+' ['+key+']'
 prov.append(dict(statement=name,role='uses' if role=='k' else 'extends',names='; '.join(lr[k]['authors'] for k in ss) or 'Internal results cited by label',sources='; '.join(ss) or 'Book VI B',locators=loc,new_and_whose=cred+' '+a,read=record,checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=key,tier='a' if role=='k' else 'd',scope=m[2],human_inputs_access='a: '+loc,basis=cred+' '+a,search_record=record))
 status.append(key+'|'+role+'|'+a)
 event(key,key,'targeted proof check',a+' '+record)
 docs.append(dict(label=key,number=n,statement=m[4].strip(),title=m[2]))
 if role!='k':
  leads.append(a.rstrip('.')+r' (proved, \ref{'+key+r'}, p.~\pageref{'+key+'}).')
  notes.append('- '+name+' — proved with the stated hypotheses. '+a+' '+credit)
def independent(l,e,k,d,method):
 p=B/('records/independent_'+d)/(k+'.freeze')
 event(l,e,'independent re-proof','Same model. '+method+' See '+str(p.relative_to(B))+'.',BASE+('fibrationblind29' if d=='weightblind31' else 'fibration30'),p.read_text().splitlines()[0])
weights=['prop:weight26-degrees',labs['1'],'prop:weight26-projective','prop:triangle-regular-rank',labs['2'],'thm:weight26-poset','thm:weight26-height',labs['3'],labs['4']]
comp=[
 'The finite-degree test and both unbounded clauses are printed with the two filtrations at prop:weight26-degrees and prop:weight21-actions.',
 'The flat integral specialization follows from the projective bar resolution at eq:weight26-tor. Both ends of the comparison are natural.',
 'The normalized disk decomposition and its converse are at prop:weight26-projective. See also thm:weight21-ordinals.',
 'The separate eighteen-copy and fifteen-copy splittings agree. See par:weight26-regular and prop:triangle-regular-rank for the sharper minimum.',
 'The cyclic test is restricted to base actions. The change-of-base clause is for left extension. No new claim about arbitrary restriction.',
 'The two-copy test and a directed lower support give the two directions at thm:weight26-poset.',
 'The primitive quotient proof at par:weight26-primitive and the geometric comparison at thm:weight26-height include the bounded case with arbitrary sets.',
 'All truncated actions extend. The second proof uses distinct occurrences of each incidence and the marked-edge retraction.',
 'The countable presentations and passage to larger cutoffs agree. Local finiteness means degreewise finiteness for the finite matrices. A ray refutes the geometric reading.']
sts=(H/'t005statements22.md').read_text()
src= re.findall(r'### Statement (\d+) at (\d+)\s+(\\begin.*?\\end\{(?:theorem|proposition|corollary|lemma)\})',sts,re.S)
assert len(src)==9
for (i,line,t),l,comment in zip(src,weights,comp):
 e=re.search(r'\\label\{([^}]+)\}',t)[1]
 z=next(x for x in inv if x['source']=='printed statement' and x['printed_label']==l)
 z['checks']+=' Additional comparison with '+e+' of message 005, '+NOW+' by '+WHO+'. '+record
 newrows.append(dict(source_id=e,line=line,label=l,status='proved with degreewise finiteness for the matrix assertion' if i=='9' else 'proved',comparison=comment))
 event(l,e,'targeted proof check',comment+' Section 22, line '+line+'. '+record)
 independent(l,e,'BEFORE','weightblind31','Statement and definition re-proof of all nine assertions before the comparison. Earlier exposure to variants described in the record.')
 if i in ('4','8','9'):event(l,e,'computation or formal certificate','Marked flags and graph checked integrally. The separate equivariant 18-summand retraction and section agree on rerun. See records/weightroot31/marked.out and records/independent_weightblind31/finite_weight.out.')
save(N/'WEIGHTS.tsv',newrows)
for nr,n,why in [
 (563,5,'The two projectives and the annihilation by the ideal work over any commutative base. The double complex also checks the original change-of-rings argument.'),
 (567,7,'The integral basis gives the wedge multiplicity. For the order bound the two rational kernels have rank one through order six. This replaces reliance on a separate classification. The right row resolution is retained.'),
 (568,6,'The wedge formula is already explicit in Steinberg, arXiv:2405.06594v1, Theorem 3.1 p. 6 and p. 8. Its added left resolution is printed after prop:band31-min.')]:
 q=si[nr];e=q['eid'];l=labs[str(n)];u=lib[e];z=ic[e];assert not z['status'];t=places[l]
 assert u['library_number'] in bs and q['id'] in bs
 integr.append(dict(row=str(nr),source_id=e,integration_id=q['id'],result_number=u['library_number'],short_tag_in_library=u['as_tag'],printed_label=l))
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(x['original_statement_id']==e and x['who']==a['who'] and x['outcome']==a['scope'] for x in events):event(l,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(l,e,'targeted proof check',why+' '+idx[e]['statement_at']+' / '+idx[e]['proof_at'])
 independent(l,e,'BEFORE' if nr==568 else 'TOR','bandblind31','Statement-only wedge proof. For the Tor extension and minimum the worker knew the earlier two-by-two shift in Chapter 6.')
 event(l,e,'computation or formal certificate','Nerve differential and integral invariant factors, all nine choices of dimensions through three plus the row-swapping involution control. See records/bandroot31/nerves.py and nerves.out.')
 z.update(statement=idx[e]['text'],place=t['place'],printed_label=l,status=t['status'],checks=t['checks']+' '+idx[e]['proof_at'],credited_to=t['credited_to'],reason=why,processing_state=t['processing_state'],printed_components=l+('; prop:band31-min' if nr==568 else '; prop:band31-wedge; lem:band31-tor' if nr==567 else ''))
 admitted[e]=dict(row=z['row_id'],label=l,status=t['status'])
integr.sort(key=lambda x:int(x['row']))
p=B/'code/build_statement_status.py';m='\n"""\n\ndef read(path)'
edit(p,m,'\n'+'\n'.join(status)+m)
p=B/'TOME.tex';mk='These are the proved deductions and constructions supplied in this text.'
edit(p,mk,r'\noindent\textit{Restricted actions and rectangular ideals.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==386','len(res)==389')
print(len(inv),len(tiers),len(events),len(integr))
assert len(inv)==5644 and len(tiers)==915 and len(integr)==360
for lst in [inv,prov,tiers,integr,events,lit]:assert all(set(r)==set(lst[0]) for r in lst)
assert not (N/'SUPPLEMENT_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').is_file()
for p,data in updates.items():p.write_text(data)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,integr,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Restricted actions and rectangular ideals — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
