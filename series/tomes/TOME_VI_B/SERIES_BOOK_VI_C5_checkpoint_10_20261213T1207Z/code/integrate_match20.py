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



U=B/'records/independent_exact_match19';V=B/'records/overlaps20';V.mkdir(exist_ok=True)
C=B/'chapters';main=(B/'TOME.tex').read_text()
chap={k:(B/(k+'.tex')).read_text() for k in re.findall(r'\\input\{(chapters/[^}]+)\}',main)}
changes={}
def replace(c,old,new):
 assert chap[c].count(old)==1,(c,old[:64])
 chap[c]=chap[c].replace(old,new,1);changes[c]=chap[c]
def loc(label):
 token=r'\label{'+label+'}'
 cs=[k for k,t in chap.items() if token in t]
 assert len(cs)==1,(label,cs)
 return cs[0]
def after(label,txt):
 c=loc(label);t=chap[c];start=t.index(r'\label{'+label+'}')
 end=t.index(r'\end{proof}',start)+len(r'\end{proof}')
 replace(c,t[start:end],t[start:end]+'\n\n'+txt.strip()+'\n')
def afterenv(label,txt):
 c=loc(label);t=chap[c];start=t.index(r'\label{'+label+'}')
 end=start+re.search(r'\\end\{(?:lemma|corollary|theorem|proposition|counterexample)\}',t[start:]).end()
 replace(c,t[start:end],t[start:end]+'\n'+txt.strip())
M={x['eid']:x for x in rows(U/'mapping.tsv')}
items={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv')}
P={};xtra={};anchors={};numbers={}
for f in ['consequences.tex','supplements.tex','held_notes.tex']:
 for s,txt in re.findall(r'^% (B-[0-9 B\-]+)[^\n]*\n(.*?)(?=^% B-|\Z)',(U/f).read_text(),re.M|re.S):
  name=re.search(r'\\label\{par:m19-([^}]+)\}',txt)[1]
  ids=s.strip().split();numbers[name]=ids
  for i in ids:xtra.setdefault(i,[]).append(name)
  rows0=[x for x in M.values() if x['inventory_id'] in ids]
  anc=rows0[0]['root_labels'].split()[0]
  anchors[name]=anc
  P[name]=txt.strip()
assert len(P)==23 and len(xtra)==55,(len(P),len(xtra),P.keys())
anchors.update(arrow='prop:derivator-fibration-base-change',relative='prop:derivator-adjoint-cofinality',shifts='thm:locally-constant-relative-theorem-a',primary='cor:accessible-reversible-closure-and-separator',square='prop:specified-span-totalizations',ordinary='lem:total-filtered-final-image')

assert not any(x['library_number'] for x in M.values())
assert not any(any(k in s for k in M) for s in open(I/'STACKS_INTEGRATION.jsonl'))
for k,t in P.items():
 P[k]=t.replace('scan~247.','scans 247--248.').replace('235--237','235--237 and 240').replace('190--193','187--193').replace('scan~179.','scans 179--180.').replace('scan~285.','scans 284--285.').replace('scan~190.','scans 188--191.').replace('213--218','212--218').replace('143--144.','140--144.').replace('scan~251.','scans 61 and 251.').replace('Proposition~4.3]', 'Proposition~4.3, p.~314]')
P['cube']=P['cube'].replace('The cofiber calculation',r'''In the setting of Montpellier 157-3, scans 317--320, the cofiber calculation''').replace(r'If \(W\) is invariant',r'''At scans 127--128 there is also a change of variance. If \(W\) is invariant''')
P['dwyer']=P['dwyer'].replace('This is the\nintrinsic',r'''This gives the forward assertion at Montpellier 157-3,
scans 277--278, namely the intrinsic''')
P['shifts']=P['shifts'].replace('For a two-sided',r'''Consider the locality question of Montpellier 157-2, scans
89--91, 93--94 and 106--107. For a two-sided''')
P['action']=P['action'].replace(r'For \(p:X',r'''We use the notation of the preceding Kan formulas for the
action proposed at Montpellier 157-1, scans 248--249 and
253--254. For \(p:X''').replace('For spaces, the simplicial',r'''For spaces (Montpellier 157-2, scans 187--189), the simplicial''')
P['fence']=P['fence'].replace('157-3, scan~278.',r'''157-3, manuscript pp.~228--230, scans 278--280
\cite[ms.~228]{GrothendieckDerivateursXII}.''')
P['short-fence']+=r'''
The failure here concerns the Dwyer condition itself. For the
different question about the pushout-product, see
Corollary~\ref{cor:paths-fence-cofibration}.
'''
P['relative']=P['relative'].replace(r'In the presheaf convention,',r'''
\hispassage{xii-limit-side}
In the presheaf convention,''').replace(r'For covariant diagrams evaluation there is left adjoint instead.',r'''The side of the adjunction in the lemma on manuscript
p.~257, Montpellier 157-3, must therefore be reversed
\cite[ms.~257]{GrothendieckDerivateursXII}.
To see the difference take \(I=(0\to1)\) and use sets with
isomorphisms as weak equivalences. For the presheaf
\(F(1)=\varnothing\to F(0)=*\) there is no map
\(F\to\operatorname{const}(\varnothing)\), although there is
a map \(F(1)\to\varnothing\). Evaluation at \(1\) cannot be
left adjoint. For covariant diagrams evaluation there is left
adjoint instead.''')
for k in reversed(P):after(anchors[k],P[k])
print('chapters',list(changes))


inv,events=[rows(B/name) for name in ['INVENTORY.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5044
idx={x['source_id']:x for x in inv if x['source']=='index'}
which={r['printed_label']:r for r in inv if r['printed_label'] and r['source'] in ['printed statement','paper']}
aux={l:n for l,n in re.findall(r'^\\newlabel\{([^}]+)\}\{\{([^}]+)\}',(B/'TOME.aux').read_text(),re.M)}
old={u['id']:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in M}
rec='records/independent_exact_match19/'
admitted={};together=[]
def event(label,eid,t,why,who=WHO):
 events.append(dict(statement_id=label,date=NOW,who=who,type=t,outcome=why,original_statement_id=eid))
for eid,x in M.items():
 r=idx[eid];prior=x['root_labels'].split();num=x['inventory_id']
 assert r['row_id']==num and not r['status'],eid
 z=list(xtra[num])
 if num=='B-02538':z+=['fence']
 if num=='B-03496':assert len(z)==2
 labels=['par:m19-'+h for h in z]
 a=list(dict.fromkeys(labels+[anchors[h] for h in z]+prior))
 for h in a:loc(h)
 lab=a[0];pn=aux[anchors[z[0]]]
 isknown=num in {'B-01374','B-02385','B-02160'}
 st='false as stated, with the counterexample and the corrected statement' if num=='B-02538' else 'known, cited' if isknown else 'proved'
 how=x['individual_argument']+' '+x['comparison']+' Printed at '+', '.join(labels)+'.'
 if num=='B-02538':
  how='The combined statement specifying at least two edges is false. The sink 1 has both discrete endpoints below it. The bound in B-03009 is correct. Root inspected Montpellier 157-3 scan 278, ms.228, showing 2n arrows with n at least 2. '+how
 if num=='B-03061':
  how+=' Root inspected Montpellier 157-3 scan 307, ms.257. Adjunction descends as claimed. Left in the lemma on that page must be right for a presheaf; the example on two objects in the book distinguishes these.'
 if num=='B-02862':how+=' The ledger affirms the comparison and the existence of a target with higher homotopy, and refutes the embedded conjecture on totality.'
 if num=='B-03065':how+=' Here only a coherent pushout comparison is asserted; there is no general conclusion about arbitrary factorization axioms.'
 who='Grothendieck, mathematical question or argument at the Montpellier locus in '+rec+'sidecars.tsv' if ':SA32:' in eid else 'Prior AI result at '+x['statement_at']
 if num=='B-02538':who='English restatement at '+x['statement_at']+'; correct bound from Grothendieck, 157-3 ms.228'
 if isknown:who='Cisinski, Theorem 3.13 and coherent shifts'
 attribution=who+'; '+x['human_method']+'; check and presentation by '+x['credit']+' and '+WHO
 checks=WHO+' '+NOW+' targeted proof check. '+rec+'mapping.tsv and proofs.tsv. '+x['ai_check']+' '+how
 if eid in old:checks+=' Prior record: '+json.dumps(old[eid].get('checks'),ensure_ascii=False)
 stmt='\n\n'.join(P[h] for h in z)
 r.update(reason=how,printed_components='; '.join(a),printed_label=lab,statement=stmt,place='Chapter '+pn.split('.')[0]+', after '+pn+': '+'; '.join(labels),status=st,checks=checks,credited_to=attribution,processing_state='mathematics admitted; production tracked separately')
 admitted[eid]=dict(row=num,label=lab,status=st)
 for l in labels:
  event(l,eid,'targeted proof check',x['ai_check']+' '+x['comparison']+' '+rec+'before.tsv, FREEZE.json, proofs.tsv.',BASE+'paths_match')
  event(l,eid,'targeted proof check',how+' '+rec+'mapping.tsv.')
 if num=='B-02538':event(lab,eid,'refuted','The endpoint sieve of the two-arrow fence is not Dwyer. See par:m19-fence for the correct length.')
 together.append(dict(eid=eid,inventory_id=num,anchor=lab,components=r['printed_components'],status=st,argument=how,original_kind=x['status'],credits=x['credit']+'; '+WHO,reading=rec+'mapping.tsv',scope=x['human_method']))
assert len(admitted)==55
print('decisions',len(admitted))

hp=rows(B/'HIS_PASSAGES.tsv')
assert not any(x['id']=='xii-limit-side' for x in hp)
hp.append(dict(id='xii-limit-side',cote='157-3',page_file='157-3_scan307.tex',first_line='19',last_line='19',why='The direction of the adjunction in the lemma is the disputed point; ms.257. Original manuscript visually checked.',commentary=r'The functor in question is the constant diagram functor \(p^*\), and \(\varepsilon^*\) evaluates at the final object of the original category. The proof calls \(p_*\) a limit. In the presheaf convention the limit description is right, but the side of the adjunction has to change.'))
rf=rows(B/'READING_FLAGS.tsv')
rf.append(dict(cote='157-3',page_file='157-3_scan278.tex',line='22',transcription_has=r'\unsure{\pi|\partial}(1)=2n',likely_reading=r'\partial(1)=2n',why='The visibly descending loop strongly resembles the preceding mark for the value at zero. Both values specify the two-point inclusion. The manuscript is clear on the bound regardless of this abbreviation.',how_sure='likely'))
lit=rows(B/'LITERATURE.tsv')
for e in lit:
 if e['key']=='GrothendieckDerivateursXII':
  e['reading_record']+='; records/overlaps20/SCAN.json'
  e['scope']+=' Manuscript pp.228, 257 (157-3, original images 278 and 307, selected lines).'
sc=H/'fence_primary'
pdf=sc/'montpellier.pdf';assert sha(pdf)=='32a011404755f0833bbf62b84f3c774b0d743e59a223740ded9ac5b4affb3b5b'
for no in [278,307]:
 for kind in ['crop','line']:shutil.copy2(sc/(str(no)+kind+'.png'),V)
js(V/'SCAN.json',dict(url='https://grothendieck.umontpellier.fr/157-3.pdf',sha256=sha(pdf),bytes=pdf.stat().st_size,read_by=WHO,at=NOW,read='PDF pages 278, 307; footers 277, 306. Ms.228 ends the fence at 2n, n≥2. Ms.257 gives the side as left; not a transcription error. Presheaf limit is right adjoint. Crops included.'))
save(B/'HIS_PASSAGES.tsv',hp);save(B/'READING_FLAGS.tsv',rf);save(B/'LITERATURE.tsv',lit)
for n,z in changes.items():(B/(n+'.tex')).write_text(z)
save(B/'INVENTORY.tsv',inv);save(B/'CHECK_EVENTS.tsv',events);save(V/'DECISIONS.tsv',together);js(V/'INHERITED.json',old)
js(V/'MATCH_RECEIPT.json',dict(at=NOW,who=WHO,original_changes=admitted,awaiting=[],whole_tome=False,chapters={n:sha(B/(n+'.tex')) for n in changes}))
print(NOW)

