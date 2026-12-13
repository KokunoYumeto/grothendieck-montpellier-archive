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

V=B/'records/paths';D=B/'chapters/paths.tex';assert not D.exists()
K=R.parent/'independent_paths_match'
G=R.parent/'independent_paths_scans'
for name in ('paths_match','paths_scans','collar_methods','separation'):
 source=H/name;dest=R.parent/('independent_'+name);dest.mkdir(exist_ok=True)
 for q in sorted(source.iterdir()):
  if q.is_file() and q.suffix in {'.tex','.py','.tsv','.bib','.md','.txt','.sha256','.log','.json'}:
   shutil.copy2(q,dest/q.name)
body=(V/'assembly.tex').read_text()
def pre(marker,what):
 global body
 assert body.count(marker)==1,marker
 body=body.replace(marker,what+'\n\n'+marker)
def rep(marker,what):
 global body
 assert body.count(marker)==1,marker
 body=body.replace(marker,what)
rep(r'is contractible whenever it is nonempty.',r'is contractible whenever it is nonempty, by a finite zigzag of natural transformations from its identity to a constant.')

pre(r'\paragraph{Contraction by runs.}',r'''For example let \(X=[1]\), with only identities marked, and
pull back its nonidentity arrow along the maps
\((0,0,1),(0,1,1):(+,+)\to(+)\). The comparison of the pullbacks
has the nonidentity arrow as its middle component. Thus the action
just proved does not in general restrict to marked transformations.''')
pre(r'\subsection{The specified comparison}',r'''The allocation description also contracts the whole poset at once.
In the notation \(d_j\) for the source edge assigned to target
edge \(j\), one allocation maps to another precisely when each
positive edge moves weakly earlier and each negative edge moves
weakly later. Indeed a component at vertex \(i\) crosses exactly
the target edges whose two assigned positions lie on different
sides of the cut after \(i\). Its direction is therefore allowed
exactly under the indicated inequalities, and thinness supplies
naturality. The minima of all possible positions form an allocation:
the signs are respected, and minima preserve numerical order.
Replace coordinates by these minima from left to right. Each
step preserves all comparisons by the inequalities; across the
joint the new left coordinate is at most the old one. Its sign
gives a transformation between the two endofunctors. This proves
the contraction including its naturality.''')
pre(r'Thus the total category of paths between these endpoints',r'''There is even a natural retraction. A numerical decrease of \(c\)
is possible only on a positive source edge and then traverses
negative target edges. After dropping below a previous maximum
the path stays in that negative run until it returns to that
maximum: moving still farther down again uses a negative target
segment. Thus \(h(i)\to c(i)\) exists and is marked. The running
maximum is functorial by monotonicity of numerical maximum in
the oriented order, so these arrows give a transformation from
the retraction followed by inclusion to the identity. The
construction is compatible with source substitutions, since
within any directed subinterval the extreme values occur at
its ends.''')
pre(r'\paragraph{The alternating component calculation.}',r'''The inference from equality on restricted tests would require
faithfulness. Theorem~\ref{thm:free-permutation-failure} shows
why the separate argument for equality of translations was necessary.''')
rep('The two horizontal arrows agree because the',r'''In particular \(w=(+,-)\) stays reduced and advances from
\(2n\) to \(2n+2\) blocks for \(p=1\) (VII, pp.~167--168).
The two horizontal arrows agree because the''')
rep(r'Its being a functor',r'That this is a functor')
rep(r'That this is a functor'+'\nuses',r'Functoriality uses')

inset=(G/'adjacent.tex').read_text()
a=inset[inset.index(r'\paragraph{The direction'):inset.index('% Place these')].strip()
b=inset[inset.index(r'\paragraph{Keeping'):inset.index('% Retain')].strip()
pre(r'\begin{corollary}[Components and the two endpoint actions]',a)
i=body.index(r'For \(f:a\to b\) in \(\Sigma\), the zigzags')
j=body.index(r'With \(X=[1]\)',i)
body=body[:i]+r'''For \(f:a\to b\) in \(\Sigma\), the two fixed-end
comparisons just verified show that the reverse edge represents
the inverse. In the second comparison the direction matters.
'''+body[j:]
dp=B/'chapters/diagrams.tex';d=dp.read_text()
d=d.replace(r'\paragraph{Associativity.}',b+'\n\n'+r'\paragraph{Associativity.}')
d=d.replace('inference even for associativity. The alternative proposed on the\nsame page is valid conditionally.',r'''inference even for associativity.

\hispassage{vii-products-and-lengths}

The alternative on pp.~127--128 is valid conditionally. The
doubt about the product comparison is significant.''')
d=d.replace('geometric comparison has these properties needs its own argument.',r'''geometric comparison has these properties needs its own argument.
Theorem~\ref{thm:all-type-operation} gives the equality itself for
the mixed blocks by an independent argument.''')
passages=rows(B/'HIS_PASSAGES.tsv')+rows(G/'HIS_PASSAGES.tsv')
flags=rows(B/'READING_FLAGS.tsv')+rows(G/'READING_FLAGS.tsv')
assert {q['id'] for q in passages}>=set(re.findall(r'\\hispassage\{([^}]+)\}',d+body))
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==4991 and len(tiers)==293
idx={x['source_id']:x for x in inv if x['source']=='index'}
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==11,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))

human={
 'G':('Grothendieck','GrothendieckPaths','157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.'),
 'U':('Künzer, Malgoire and Maltsiniotis','GrothendieckDerivateursVIIEdition','Chapter VII, editors’ correction p.42, also pp.78–80.'),
 'B':('Chachólski and Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9 pp.59–63.'),
 'W':('Weibel','WeibelKBook','Proposition IV.3.6.1(i), diagonal comparison.'),
 'Q':('Quillen','Quillen1973','§1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.'),
 'S':('Shoikhet','Shoikhet2016v4','Theorem 1.8 p.8 and §3.2.1, Proposition 3.3 pp.25–26.'),
 'H':('Hatcher','Hatcher2002','Theorems 4.5 p.346, 4.41 p.376; Propositions A.1 p.520, A.14–15 pp.530–531.'),
 'K':('Hovey','Hovey1999','Lemma 3.1.8 p.77 and Theorems 3.6.5, 3.6.7 pp.98–99.')}

spec=[
 ('r','GQ','Whenever a map of types exists, the ordered set of choices contracts by a finite zigzag.'),
 ('r','G','Substitution is a strict action with arbitrary internal arrows. Marked internal arrows alone can obstruct it.'),
 ('r','GBQW','Every sequence cofinal for reachability computes the actual category of all paths up to weak equivalence, also with free ends.'),
 ('r','GB','Strictly commuting maps and projections from concatenations give the same transitive comparison through all types.'),
 ('r','GWB','The homotopy coherent descent to reachability can be represented by an explicit bar diagram.'),
 ('r','GUB','Padding on either side is a weak equivalence for every mixed block. The actual gluing gives an associative unital operation independent of that block.'),
 ('r','GQSH','For alternating paths with all arrows allowed, the strict two-end fibres are the homotopy fibres.'),
 ('r','GHS','Evaluation on the compactified fence carries actual gluing to ordinary path composition.'),
 ('r','GU','Signed words compute the ordinary localization on components. The two endpoint actions extend over that localization.'),
 ('r','GKH','The two pointed categorical loop constructions compare naturally to ordinary loops and admit iteration.'),
 ('r','GB','The contraction works without numerical monotonicity and with a marking generated by negative edges.')]
mapping={x['eid']:x for x in rows(K/'mapping.tsv') if x['classification'] in ('DIRECT','ADDITIONAL','FORMAL')}
assert len(mapping)==123,len(mapping)
original={}
labels={n:m[3] for n,m in enumerate(ms,146)}
aliases={'subsec:all-type-action':147,'par:all-type-orientation':147,'par:all-type-runs':146,'par:all-type-fences':151,'par:all-type-signed':147,'par:all-type-alternating-components':154,'par:all-type-endpoints':152,'subsec:all-type-consequences':149}
labels0={n:m[3] for n,m in enumerate(ms,146)}
for e,v in mapping.items():
 locs=v['root_labels'].split()
 tag=locs[0]; lab=labels[aliases[tag]] if tag in aliases else tag
 if e in ('E:PATHS:C.P1','E:INDLOCAL:C.2'):lab=labels[147]
 if e in ('E:PATHS:C.P2','E:INDLOCAL:C.3'):lab=labels[150]
 if e in ('E:PATHS:A.P1','E:TOTAL_ASPHERICITY:G:components'):lab=labels[154]
 assert lab in labels.values(),(e,lab)
 original[e]=next(n for n,l in labels.items() if l==lab)
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,146)};notes=[];leads=[];status=[];admitted={}
rec='records/paths/COMPARISON.md'
for n,m in enumerate(ms,146):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-146];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/paths/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))

 for eid in ids:
  v=mapping[eid];src=idx[eid];assert not src['status'],eid
  spots=v['root_labels'].split();locs=list(dict.fromkeys([label]+spots))
  if eid in ('E:PATHS:C.P1','E:INDLOCAL:C.2'):locs.append(labels[146]) if labels[146] not in locs else None
  for loc in locs:assert '\\label{'+loc+'}' in body or loc in {'thm:free-permutation-failure','prop:diagram-actual','prop:diagram-hammocks','cor:diagram-interval'},loc
  reason=v['source_title'].strip()+' — '+v['editorial_reason']+' See '+', '.join(locs)+'.'
  z=dict(data,reason=reason,printed_components='; '.join(locs),source_title=v['source_title'])
  z['statement']=v['statement'] if eid.startswith('E:SA32:') else '\n'.join(m1[4].strip() for m1 in ms if m1[3] in locs)
  if eid.startswith('E:SA32:'):z['statement']=z['statement'].replace('the author withdraws','the author withdraws')
  z['checks']+=' '+reason
  if eid in old:z['checks']+=' Inherited checks: '+json.dumps(old[eid].get('checks'),ensure_ascii=False)
  if eid in ('E:CATHOT:E.26','E:CATHOT:E.27'):z['reason']+=' The open status is local to the earlier file. PATHS C.P3 and C.P4 respectively supply prior affirmative answers.'
  if eid.startswith('E:SA32:'):z['credited_to']='Grothendieck, in the reading specified in the text; corrections and verifications: '+rec+'; earlier entry '+eid
  src.update(z);admitted[eid]=dict(row=src['row_id'],label=label,status=z['status'])
  event(label,eid,'targeted proof check',reason)
 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 credit+=BASE+'Independent same-model checks where recorded separately in CHECK_EVENTS.tsv. '
 credit+='Earlier index entries: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')








for n in (148,149,151,152,153):
 event(labels[n],';'.join(e for e,v in original.items() if v==n),'independent re-proof','Frozen separate worker proof for E.20–27, same model. See records/independent_collars/collars_body.tex and collars_comparison.md for scope, post-comparison record and the different double-index method.',BASE+'collars','2026-12-10T14:04:17+00:00')
for n in (146,156):
 event(labels[n],';'.join(e for e,v in original.items() if v==n),'computation or formal certificate','code/prefix_replay.py: 961 pairs, 1756 paths, 285 nonmonotone, 9219 transformations, 7208 marked; 4565 source changes when the final interval has length at most four, 2741 if all lengths are at most three.')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),D:body,dp:d}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'




edit(t,r'\input{chapters/diagrams}',r'''\input{chapters/diagrams}
\input{chapters/paths}''')
marker=r'\noindent\textit{Strict diagrams.}'
edit(t,marker,r'\noindent\textit{Paths and changes of type.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)
bib=B/'TOME_references.bib'

updates[bib]=bib.read_text()+'\n'+(G/'BIBLIOGRAPHY_ADDITIONS.bib').read_text()+r'''
@misc{GrothendieckPaths,author={Grothendieck, Alexander},title={Les D\'erivateurs, intervalles et chemins},
 howpublished={Archives de Montpellier, cotes 157-2 et 157-3},
 note={V, ms.~1--34; VII, ms.~1--98, 115--127, 138--149, 160--170; IX, ms.~11--13; XII, ms.~172. Exact page references in the text},
 url={https://grothendieck.umontpellier.fr/archives-grothendieck/},keywords={verified}}
'''
assert len(admitted)==123,len(admitted)
assert labels[156]=='cor:all-type-marked-interval'
assert d.count('vii-products-and-lengths')==1
edit(B/'code/relations_links.py','assert len(res)==63','assert len(res)==68')
save(B/'READING_FLAGS.tsv',flags)
save(B/'HIS_PASSAGES.tsv',passages)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Paths and changes of type — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(V/'PATHS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(D)))
print(NOW,len(inv),len(tiers))




