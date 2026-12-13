from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/large_groups'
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
dest=B/'chapters/large_groups.tex'
assert not dest.exists()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==4955 and len(tiers)==257
idx={x['source_id']:x for x in inv if x['source']=='index'}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
def link(eid):
 a=lib[eid];return r'\resultslibrary{'+a['library_number']+'}{'+a['url'].replace('#',r'\#')+'}'


body=(R/'assembly.tex').read_text()
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==9,len(ms)
human={
'T':('Thomason','Thomason1980','Theorem 4.9 p. 321, categorical model for the localization.'),
'Y':('The Stacks Project Authors','StacksYoneda','Categories, Lemma 4.3.5, Tag 001P.'),
'I':('The Stacks Project Authors','StacksInd05PW','Categories, Remark 4.22.4, Tag 05PW.'),
'M':('Grothendieck','GrothendieckFreeTests','Montpellier 157-2, ms. 37–44, scans 039–046; question on representatives.'),
'G':('Hatcher','Hatcher2002','Proposition 1B.9 p. 90, Theorem 1B.11 and Examples 1B.12–13 pp. 92–93; Theorem 1.20 p. 43.'),
'K':('Hatcher','Hatcher2002','Theorem 3A.3 p. 264; Theorem 3B.6 pp. 275–276 and Corollary 3B.7 p. 276.'),
'H':('Hatcher','Hatcher2002','Theorem 3.2 p. 195, Theorem 4.57 pp. 393–394, Corollary 4.68 and Theorem 4.69 pp. 411–412.'),
'F':('Hatcher','Hatcher2002','Propositions 1.30 p. 60, 4.1 p. 342 and 4A.2 p. 422.'),
'B':('Baumslag, Dyer and Heller, via Löh','LoehBCD','Löh, Corollary 1.3 p. 2 and Definition 4.1 p. 11, Theorem 4.2 p. 12.'),
'S':('Domínguez and Segovia','DominguezSegovia','arXiv:2012.02464v2 equation (35), Proposition 20 p. 13; Corollary 21 p. 14.'),
'L':('Lawson','LawsonLocalization','Chapter 7, Example 7.9.2, p. 323.'),
'D':('Lurie','Lurie2009HigherTopos','Lemma 6.1.3.14(1), arXiv HTT p. 442.'),
'A':('Leary','LearyKT','Theorem A(i), p. 2, Kan–Thurston construction p. 3; Theorem 5.1 pp. 12–14 and Theorem B.8 p. 28.'),
'W':('Hatcher','Hatcher2002','Theorem 2C.5 p. 182; Theorem 4.32 p. 366; Corollary 4.33 p. 367; Proposition A.1 p. 520.'),
'E':('Hatcher','HatcherSerreSS','Theorem 1.3 p. 8 and naturality with respect to the identity fibration p. 19.')}
spec=[
('r','GY','If all actions are trivial, evaluation on the group category is an isomorphism of ordinary functor categories.'),
('r','GBK','A group embeds in a simple acyclic group of any prescribed infinite size at least its own.'),
('o','AGBK','A perfect group of prescribed infinite size can model the integral homology of a specified higher sphere while admitting no nontrivial map to a smaller group.'),
('k','LH','A simply connected space is local for integral homology equivalences; taking homotopy fibres of evaluation gives the pointed version.'),
('o','FGHAL','Each prescribed nonzero higher class is detected by a group of arbitrary infinite size invisible to smaller groups.'),
('r','SK','A fixed four-letter cycle controls the integral second homology of finitary alternating groups of all infinite sizes.'),
('r','SMHT',r'The two classes on a finitary alternating group already rule out the proposed envelope for \(K(\mathbb Z/2,2)\).'),
('r','DWGE','The fold of the two legs joined along an acyclic map is a weak equivalence, giving epimorphy on free homotopy classes.'),
('o','AGKWE','The kernel of a Kan--Thurston map can be made invisible to all groups up to a prescribed cardinal, either by one amalgam or by replacing the simplices.')]
original={}
parts={}
def add(e,n,why,*others):
 original[e]=(n,why)
 if others:parts[e]=list(others)
def c(k,n,why,*others):add('E:CATHOT:'+k,n,why,*others)
c('B.1',121,'The automorphism-group bound suffices even for noninvertible intertwiners and an empty target category.')
c('B.2',126,'The finite part is the named calculation of Schur with the explicit torus of Domínguez and Segovia. The same four labels verify the transition maps.')
c('B.3',126,'Finite support puts cycles and all bounding chains in finite stages. The fresh points give simplicity in the infinite case.')
c('B.4',127,'The proposal on Montpellier 157-2, V ms. 37, 42–43 fails at the indicated Eilenberg–Mac Lane space. The right-adjoint assertion is refuted; the corrected local replacement is the groupoid criterion.',126,121)
c('B.5',122,'The first embedding uses free letters to avoid torsion in both cyclic subgroups. The orbit-matching variant obtains the same size without a simultaneous HNN extension.')
c('B.6',122,'The mitotic embedding with no increase at infinite cardinals is the one recorded in Löh; for finite input apply the construction after adjoining an infinite cyclic direct factor.')
c('B.7',122,'Cofinality of the simple stages and separately of the acyclic stages gives the two properties on the same group.')
c('B.8',123,'Replacing both cones by the same acyclic simple group realizes every suspension step. Only the vertex groups are required to be simple.')
c('B.9',124,'The unpointed statement is Lawson’s homological locality. The pointed fibre comparison works on all components, including the comparison over the constant map.')
c('B.10',125,'Lifting to the universal cover of the selected component protects the chosen higher class against a free nullhomotopy.',123,124)
c('B.11',125,'The contradiction uses naturality of restriction along the projection to a point, so it also applies when the target has infinitely many components.',121)
add('E:GALOIS:B.9',128,'The suspension of the homotopy fibre and the Mayer–Vietoris proof on universal covers both identify the codiagonal. Free classes are then compared by an actual homotopy.')
add('E:GALOIS:B.10',122,'This is the same alternating sequence of embeddings as CATHOT B.7, with the cardinal obstruction to nonzero homomorphisms included.')
add('E:GALOIS:B.11',129,'The graph of the acyclic surjection and the construction relative to all subcomplexes give two proofs for the specified kernel. Its perfectness is proved, not taken as an input.')
components={}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,121)};notes=[];leads=[];status=[];admitted={}
rec='records/large_groups/COMPARISON.md'
for n,m in enumerate(ms,121):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-121];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a[0]==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/large_groups/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 for eid in ids:
  assert not idx[eid]['status']
  _,reason=original[eid];details=dict(data,reason=reason)

  ks=parts.get(eid,components.get(n,[]))
  details['printed_components']='; '.join([label]+[labels[k] for k in ks])
  if ks:details['statement']+='\n'+'\n'.join(ms[k-121][4].strip() for k in ks)
  if eid in {'E:CATHOT:B.2','E:CATHOT:B.6'}:details.update(status='known, cited',credited_to=human['S' if eid.endswith('.2') else 'B'][0])
  if eid=='E:CATHOT:B.4':
   details['status']='false as stated, with the counterexample and the corrected statement'
   details['reason']+=' This verdict concerns the universal affirmative reading, not the negative theorem printed here or the fact of past uncertainty.'
   event(label,eid,'refuted, with the refined statement’s id','Universal affirmative reading excluded at '+label+'. '+reason)
  if eid in old:details['checks']+=' Inherited record: '+json.dumps(old[eid].get("checks"),ensure_ascii=False)
  details['checks']+=' '+reason
  idx[eid].update(details);admitted[eid]=dict(row=idx[eid]['row_id'],label=label,status=details['status'])
  event(label,eid,'targeted proof check',reason+' Printed at '+label+'.')

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 credit+=BASE+'acyclic_blind supplied a separate same-model re-proof from the indexed statements. '
 credit+='Earlier AI material: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')






# A previous corollary already carries the exact unit. Its new proof is in the concluding paragraph.
eid='E:GALOIS:B.12'
assert not idx[eid]['status']
dst=idx[eid]
unit=idx['E:CATHOT:E.17']
for k in ['statement','place','printed_label','status','printed_components']:dst[k]=unit[k]
dst.update(checks=WHO+' '+NOW+' targeted proof check. Unpointed injectivity and the isomorphism on action categories, with an arbitrary set of components, in '+rec,credited_to='ours; input: the groupoid reflector and the Kan–Thurston construction as recorded at thm:lg-kt.',reason='The specified ind-unit is precisely the isomorphism on the original index in Corollary 4.117. The new proof after Theorem 4.129 shows inversion of fundamental groupoid equivalences explicitly, componentwise before passing to classes.',processing_state='mathematics admitted; production tracked separately')
admitted[eid]=dict(row=dst['row_id'],label=dst['printed_label'],status=dst['status'])
event(dst['printed_label'],eid,'targeted proof check',dst['reason'])
S[eid]=next(u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid']==eid)
for n in range(121,128):
 event(labels[n],';'.join(e for e,q in original.items() if q[0]==n),'independent re-proof','Same model; written before the two comparisons. Proof and digest in records/independent_large_groups/derivations.tex and FROZEN.sha256.',BASE+'acyclic_blind','2026-12-10T13:18:26+00:00')
for n in [122,123,126]:
 event(labels[n],';'.join(e for e,q in original.items() if q[0]==n),'computation or formal certificate','Independent exterior operators, stable word lengths, permutation arrays, shortest paths and double cylinders in EXACT_CONTROLS.json. Original outputs reproduced exactly. Numerical controls, not a proof-assistant check.')

for n in [128,129,117]:
 event(labels.get(n,'cor:relations-original'),{128:'E:GALOIS:B.9',129:'E:GALOIS:B.11',117:'E:GALOIS:B.12'}[n],'independent re-proof','Same model; independent derivation of the codiagonal, free construction and the ind-unit. See records/independent_large_groups/G_FROZEN.sha256.',BASE+'acyclic_blind','2026-12-10T13:25:45+00:00')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),dest:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



edit(t,r'\input{chapters/relations}',r'''\input{chapters/relations}
\input{chapters/large_groups}''')
marker=r'\noindent\textit{Local representatives.}'
edit(t,marker,r'\noindent\textit{Large groups.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)


bib=B/'TOME_references.bib'
updates[bib]=bib.read_text()+r"""
@misc{LoehBCD,
 author={L{\"o}h, Clara},
 title={A note on bounded-cohomological dimension of discrete groups},
 year={2015},eprint={1504.05760},archivePrefix={arXiv},
 url={https://loeh.app.uni-regensburg.de/preprints/bcd.pdf},
 note={Author version, Corollary 1.3 and Section 4.1},keywords={verified}}
@misc{DominguezSegovia,
 author={Dom{\'i}nguez, Jes{\'u}s Emilio and Segovia, Carlos},
 title={Extending free group action on surfaces},
 year={2021},eprint={2012.02464v2},archivePrefix={arXiv},
 url={https://arxiv.org/abs/2012.02464v2},
 note={Version 2, equation (35), Proposition 20 and Corollary 21},keywords={verified}}
@misc{LawsonLocalization,
 author={Lawson, Tyler}, title={An introduction to {Bousfield} localization},
 howpublished={Mathematical Sciences Research Institute Publications, vol. 69, Chapter 7},
 url={https://library.slmath.org/books/Book69/files/chap7.pdf},
 note={Example 7.9.2, p. 323},keywords={verified}}
@misc{LearyKT,author={Leary, Ian J.},title={A metric {Kan--Thurston} theorem},
 year={2012},eprint={1009.1540v3},archivePrefix={arXiv},
 url={https://arxiv.org/abs/1009.1540v3},
 note={Theorem A, Theorems 5.1 and B.8 and the sphere construction},keywords={verified}}
"""
assert len(admitted)==15,len(admitted)
assert labels[129]=='thm:lg-kt'
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Large groups — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(R/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(R/'LARGE_GROUPS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(dest)))
print(NOW,len(inv),len(tiers))



