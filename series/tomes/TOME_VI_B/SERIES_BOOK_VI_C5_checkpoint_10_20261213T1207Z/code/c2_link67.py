from c2_source48 import *
A=B/'records';D=A/'C2_LATE_FLAGS';P=B/'chapters'
inv,ev,fl,mc=tables('INVENTORY','CHECK_EVENTS','READING_FLAGS','METHOD_CREDITS')
by={x['row_id']:x for x in inv}
assert len(ev)==8812
aux=(A/'C2_production36b/TOME.aux').read_text()
nums=dict(re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}',aux))
files={}
def ins(name,mark,k,where):
 p=P/(name+'.tex')
 s=files.get(p,p.read_text());assert s.count(mark)==1
 x=(D/('link'+str(k)+'.tex')).read_text().strip()
 if k==136:
  x=x.replace('is weaker than the classical Dwyer requirement.',r'''is weaker than the classical Dwyer requirement
\cite[Definition~4.1, p.~313]{Thomason1980}.''').replace('every reached\nslice','every reached\nslice')+'\n'
 if k==285:x='\n'+x
 files[p]=s.replace(mark,(x+'\n'+mark if where==0 else mark+'\n'+x))
ins('weak_localizers',r'\paragraph{A second repair by products.}',285,0)
ins('pushout_recovery','suffices there to recover relativity.',344,1)
ins('32_cocones','For the finite version there is a direct check.',136,0)
fl.extend(read(D/'LINK_FLAGS_EXTRA.tsv'))
rows=[]
def check(k,v,mode,msg):
 ev.append(make(k,v['source_id'],mode,msg,'coordinator with blind31'))
n=by['B-02857'];assert not n['status']
n.update(statement='For a sieve with terminal complement, weakness is equivalent to asphericity of the incoming slice under the reversible opposite-edge axiom. A right adjoint on the generated cosieve implies asphericity there. For ordinary nerve equivalences the converse to this last assertion fails.',place='Chapter 31, prop:pog41-point and Chapter 32, par:sa46-onepoint and par:sa45-near',printed_label='prop:pog41-point',status='proved',checks=who+', coordinator with blind31, '+now+'. 157-3 scans 136–137 and 200. The proof uses the terminal cone, then the earlier idempotent comparison in the opposite direction. See records/C2_LATE_FLAGS/LINK_FULL.tsv at 0035.',credited_to='A. Grothendieck, XII pp.85–86 and Corollary 4 p.149. R. W. Thomason, Definition 4.1 p.313. D.-C. Cisinski, construction after Lemma 1 pp.228–229, cited in par:sa45-near.',reason='The deleted density assumption is unnecessary. The critical hypothesis on the reverse implication is W(7 bis). The right adjoint test and the asphericity test on the generated cosieve are distinct.',processing_state='mathematical scope recorded; production tracked separately',printed_components='prop:pog41-point; par:sa46-onepoint; prop:sieve-weights-actions; par:sa45-near')
rows.append(n)
check('prop:pog41-point',n,'targeted proof check','If the complementary category is terminal, the incoming comma is the actual crossing category. The other upper corner is its terminal cone, so the opposite-edge axiom gives both implications, including the empty comma case. Omitting the reverse hypothesis would contradict the two-cone example.')
check('par:sa45-near',n,'targeted proof check','Right adjunction represents the incoming presheaf and so gives a terminal element. For the singleton over the two-element idempotent monoid the incoming category is contractible by the zero endomorphism but has no terminal object. This establishes the precise strict comparison on XII p.86.')
z=read(D/'LINK_FULL.tsv')
def link(q):
 v=by[q['link_row']];ids=q['item_row'].split('; ');parents=[by[s]for s in ids]
 if v['status']:return
 k=q['printed_components'].split('; ')[0]
 assert v['source_id']==q['link_source'] and all(x['status']for x in parents)
 assert len(parents)==len(q['item_source'].split('; '))
 for y in q['key'].split('; '):
  x=next(x for x in parents if y in getentry(x)['sources']);m=q['item_source'].split('; ')[parents.index(x)]
  assert y in ix[v['source_id']]['text']and y in getentry(x)['sources']and x['source_id']==m
 assert k in nums,(k,q['link_row'])
 assert set(q['printed_components'].split('; '))<=set(nums),q
 reason='Cross-reference to '+q['item_row']+' at '+q['key']+'. '+q['proposed_scope']
 v.update(statement=parents[0]['statement'],place='Chapter '+nums[k].split('.')[0]+', '+k,printed_label=k,status=parents[0]['status'],checks=who+', coordinator with blind31, '+now+'. '+q['source_link']+' checked against '+q['source_item']+' in agent b. The source relation is checked against '+q['printed_components']+'. See records/C2_LATE_FLAGS/LINK_FULL.tsv and individual check records at '+q['item_row']+'.',credited_to=' '.join(dict.fromkeys(x['credited_to'] for x in parents)),reason=reason,processing_state='mathematical scope recorded; production tracked separately',printed_components=q['printed_components'])
 rows.append(v)
 check(k,v,'used and rechecked in this run',reason+' The repeated relation uses the proof and its restrictions at '+q['printed_components']+'. This does not count a further independent re-proof.')
for q in z:link(q)
check('cor:wk27-connected',by['B-03731'],'targeted proof check','For the insertion on 157-4 scan 285 line 8, XII pp.20–22, not p.31, supplies the comparison with the fibre hypothesis. The other reference on this sheet leads to XV 9.12. The merger example still excludes the deduction from the absolute axioms alone.')
check('prop:pog41-lists',by['B-03759'],'targeted proof check','XVI pp.66–68 has 4.4.15 and the later reservation, irrespective of the numbering in the earlier pointer. The proof uses relativity. No conclusion from factorization alone is drawn.')
mc.append(dict(label='par:sa46-onepoint',precedent='Thomason1980',locator='Definition 4.1, p.313. Compare Cisinski1999Dwyer after Lemma 1, pp.228–229.',method='Representability gives terminal objects in the incoming comma categories. The terminal presheaf on the idempotent monoid is only a retract of a representable.',status='Read with the comparison of XII pp.85–86 and the printed proof in par:sa45-near. The two tests are distinct.'))
assert len(rows)==68
print(len(rows),len(ev),collections.Counter(x['status'] for x in rows))
if '--apply' in sys.argv:
 for p,s in files.items():p.write_text(s)
 write(D/'LINK_ADMITTED.tsv',rows)
 write(D/'LINK_EVENTS.tsv',ev[8812:])
 update(('INVENTORY',inv),('CHECK_EVENTS',ev),('READING_FLAGS',fl),('METHOD_CREDITS',mc))
