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











F=B/'records/independent_reachability23';G=B/'records/independent_loc_blind24';V=B/'records/reachability24';V.mkdir(exist_ok=True)
tbl=rows(F/'comparison.tsv');rx=r'\\begin\{(theorem|counterexample|lemma|corollary|proposition)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
ks=(F/'reachability.tex').read_text()
sb=(B/'TOME_references.bib').read_text()
bib=(F/'reachability.bib').read_text()
keys=set(re.findall(r'@\w+\{([^,]+),',sb));nkeys=set(re.findall(r'@\w+\{([^,]+),',bib));assert len(nkeys)==6 and not nkeys&keys
sb=sb.replace('VII, ms.~1--102, 108--109, 112, 115--127, 138--150, 160--171','VII, ms.~1--127, 138--171').replace('Remark 3.2.19 p.165.','Remark 3.2.19 p.165, sections 3.2.41--3.2.45 pp.180--183.')
assert 'VII, ms.~1--127, 138--171' in sb and '3.2.41--3.2.45' in sb
ids={x['row_id']:x['eid'] for x in tbl}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
assert [x['row_id'] for x in tbl if x['eid'] in lib]==['B-04102']
m0=lib[ids['B-04102']]
assert m0['library_number']=='573.10' and m0['url'].split('results-library/')[-1].replace('#',r'\#') in ks
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==24
docs={n:dict(n=n,label=m[3],env=m[1],title=m[2],statement=m[4].strip(),ids=[x['eid'] for x in tbl if m[3] in [x['label']]+x['additional_labels'].split()]) for n,m in enumerate(ps,193)}
labels={n:d['label'] for n,d in docs.items()}
bylab={v:k for k,v in labels.items()}
anchor='records/independent_reachability23/';alt='records/independent_loc_blind24/';rec=anchor+'COMPARISON.md';rec2='records/reachability24/MOMENTS.md'
inv,prov,tiers,events,lit,flags=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','READING_FLAGS.tsv']]
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
notes=[];leads=[];status=[];admitted={}
contributors=BASE+'reachability23, reach_recover24, loc_blind24, root'
place='Chapter 4, Section 4.36'
assert len(tbl)==len(ids)==50 and all(ic[e]['row_id']==r and not ic[e]['status'] for r,e in ids.items())

spec=r"""193|r|YG|Every natural operation on paths of a fixed shape is induced by a unique functor between the shapes. The two endpoints are preserved exactly when that functor preserves them.
194|o|Q|For an alternating subword the category of its stratum over any word containing it is contractible.
195|o|QK|Every nonempty bounded interval of path types is weakly contractible. One may also remove the upper bound.
196|r|T|The two alternating simplices cut the sphere of sign functions into closed balls with common boundary, as seen by projecting the moments of these functions.
197|o|H|The simplex category outside a simplicial subset models the complement of its realization.
198|o|GQ|No cofinal sequence of types works for all diagrams. The opposite category of types fails exactness over every nonzero unital ring.
199|o|QC|Coherent descent to the reachability order is equivalent both to a local weak equivalence on each principal ideal and to a strict action up to objectwise weak equivalences.
200|o|Q|For path types the local test holds precisely when parallel arrows induce homotopic maps of classifying spaces, or equivalently when arrows preserving the run count induce weak equivalences.
201|o|QH|For a cofinal sequence the comparison with all types is the sequential homotopy colimit of the comparisons on principal ideals.
202|o|Q|A diagram works on every cofinal sequence of types exactly when its extension to countable signed orders sends both inclusions of each specified sum to weak equivalences.
203|o|Q|A set diagram can work on every cofinal sequence without satisfying the local criterion.
204|o|Q|A finitely presented set diagram with contractible total can work on one cofinal sequence and fail on another.
205|o|Q|The three tests by local descent, every cofinal sequence and one cofinal sequence form a strict chain of implications even for sets.
206|o|AB|For the path action the strict comparison through the fibred sequence, the all-type category and the total \(2\)-category consists of Thomason weak equivalences.
207|r|GS|Categorically homotopic parallel restrictions determine an ind-object over the filtered opposite reachability order, with a sequential presentation when a countable left-cofinal family exists.
208|r|G|Forming the reachability order need not commute with slicing, even up to equivalence.
209|r|GQ|Under the parallel homotopy and filtering hypotheses, smoothness with coasphericity or properness with asphericity suffices for the comparison in the homotopy category of spaces.
210|r|GQ|For types the parallel homotopy assumption suffices in the homotopy category of spaces. In particular all the path diagrams satisfy the comparison.
211|o|G|Independence of the sequence in categorical homotopy can fail even when all parallel restrictions are categorically homotopic.
212|r|GM|The endpoint maps for all types and for the symmetric fibred sequence are smooth, and neither need be proper.
213|r|GM|On the eventual path fibres the map induced by postcomposing comma objects adjoins a backward edge at the left and a forward edge at the right. It is invertible in the homotopy category of spaces.
214|r|GM|A smooth proper map gives a transport functor on the fundamental groupoid. For the mapping-path projection the two transports are inverse already on the associated ind-objects of categorical homotopy.
215|r|GMQ|Fibrewise weak equivalences compare smooth categories over a fixed base. In the induced path factorization the second map is a weak equivalence precisely when the original map is.
216|o|GM|The eventual path factorization may fail both the Thomason cofibration test for its first arrow and the Thomason fibration test for its second.""".splitlines()
scope={int(n):(kind,s,a) for n,kind,s,a in [l.split('|') for l in spec]}
assert set(scope)==set(labels)

primary={m[1]:m[2] for m in re.finditer(r'^- (Reach\w+), (.+)$',(F/'COMPARISON.md').read_text(),re.M)}
assert set(primary)==nkeys
ref={r:k for r,k in zip('KTHBAS','ReachKM ReachTab ReachHirschhorn ReachCH ReachAM ReachSplit'.split())}
ref.update(dict(G='GrothendieckPaths',M='Maltsiniotis2020',Q='Quillen1973',Y='StacksYoneda',C='ChacholskiScherer2001',X='Hatcher2002'))
primary.update(dict(GrothendieckPaths='Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table.',Maltsiniotis2020='Georges Maltsiniotis, §3.2.41 pp. 180–181, Proposition 3.2.42 p. 181, Theorem 3.2.45 pp. 182–183.',Quillen1973='Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text.',StacksYoneda='The Stacks Project Authors, Lemma 4.3.5, Tag 001P.',ChacholskiScherer2001='W. Chachólski and J. Scherer, Theorem 26.8 and Corollary 26.9 p. 63.',Hatcher2002='Allen Hatcher, Theorem 4.5 p. 346.'))
lr={x['key']:x for x in lit}
for k,note in primary.items():
 if k not in lr:
  assert k in nkeys
  lr[k]={z:'' for z in lit[0]};lr[k].update(key=k,access_tier='a',source='TOME_references.bib');lit.append(lr[k])
 y=lr[k]
 if rec not in y['reading_record']:y['reading_record']=(y['reading_record']+'; '+rec+' and '+anchor+'primary.tsv').strip('; ')
 if note not in y['scope']:y['scope']=(y['scope']+' '+note).strip()
for rr in rows(F/'READING_FLAGS.tsv'):
 assert not any(row['page_file']==rr['page_file'] and row['line']==rr['line'] for row in flags)
 flags.append(rr)

history=rows(F/'CHECK_EVENTS.tsv')
assert len(history)==162 and len(rows(F/'events.tsv'))==103
events+=history
assert set(labels.values())<={x['statement_id'] for x in history}
for n,d in docs.items():
 lab=d['label'];kind,refcode,aim=scope[n];ids1=d['ids'];title=d['title']
 m=ps[n-193];span=ks[m.start():ps[n-192].start() if n<216 else len(ks)]
 cited=[ref[z] for z in refcode]+re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',span)
 cited=list(dict.fromkeys(cited));names='; '.join(primary[k].split(',')[0] for k in cited)
 loci=' '.join(primary[k] for k in cited)
 z=anchor+'comparison.tsv by '+(', '.join(ids1) if ids1 else 'the neighbouring statement')+'. '+rec
 who=contributors+' '+NOW+' targeted proof review. '+z+' '+anchor+'CHECK_EVENTS.tsv by '+lab+'.'
 how=(('Refinement of the manuscript or cited source. ' if kind=='r' else 'Proof in the project chapter. ')+aim+' '+z)
 if n==196:how+=' See '+rec2
 what=d['env'].capitalize()+' 4.'+str(n)+' ['+lab+']'
 inv.append(dict(row_id='B-PRINTED-REACH23-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status='proved',checks=who,credited_to=how+' '+loci,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
 prov.append(dict(statement=what,role='corrects' if n in [196,208,210,212,215,216] else 'extends' if kind=='r' else 'uses',names=names,sources='; '.join(cited),locators=loci,new_and_whose=how+' '+contributors,read=rec+' '+anchor+'primary.tsv and proofs.tsv',checked_by=contributors,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d',scope=title,human_inputs_access='a: '+loci,basis=aim,search_record=z))
 status.append(lab+'|'+kind+'|'+aim)
 notes.append('- '+what+' — proved. '+aim+' '+loci)
 leads.append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')

all_labs=set(re.findall(r'\\label\{([^}]+)\}',ks+'\n'+(B/'TOME.tex').read_text()+'\n'+'\n'.join(f.read_text() for f in (B/'chapters').glob('*.tex'))))
for x in tbl:
 e=x['eid'];u=x['row_id'];o=ic[e];lab=x['label'];decision=x['status']
 comps=[lab]+x['additional_labels'].split()
 assert all(c in all_labs for c in comps),comps
 printed=docs[bylab[lab]]['statement'] if lab in bylab else x['scope']
 check=x['checks']+' '+x['who']+' '+anchor+'CHECK_EVENTS.tsv by '+lab+' and '+anchor+'comparison.tsv by '+e+'. '+WHO+' '+NOW+' targeted comparison.'
 reason=x['reason']+' '+x['comparisons']
 o.update(printed_label=lab,printed_components='; '.join(comps),statement=printed,status=decision,place=place,checks=check,credited_to=x['credited_to']+' '+x['source_locator']+' '+rec,reason=reason,processing_state='mathematics admitted; production tracked separately')
 admitted[e]=dict(row=u,label=lab,status=decision)
assert len(admitted)==50
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



D=B/'chapters/reachability.tex';updates[D]=ks;updates[B/'TOME_references.bib']=sb.rstrip()+'\n\n'+bib+'\n'
mk=r'\input{chapters/strict_higher}'
edit(t,mk,mk+'\n'+r'\input{chapters/reachability}')
mk=r'\noindent\textit{Finite models and local groups.}'
edit(t,mk,r'\noindent\textit{Sequences and the category of path types.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==312','len(res)==313')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,flags] for row in lst)
save(B/'LITERATURE.tsv',lit)
js(V/'statements.json',list(docs.values()))
save(B/'READING_FLAGS.tsv',flags)

for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Sequences and the category of path types — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'REACH_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))


