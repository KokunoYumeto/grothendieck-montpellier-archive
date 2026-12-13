from c2_ch36 import *
d=A/'C2_XV40'
pr,ev,mc,ti,inv=tables('PROVENANCE','CHECK_EVENTS','METHOD_CREDITS','SOURCE_TIERS','INVENTORY')
assert len(pr)==2143 and len(mc)==628 and len(ev)==10055
keys=[x['printed_label']for x in inv[-15:]]
for x in pr[2090:]:
 k=x['statement'].rsplit('[',1)[-1].rstrip(']')
 if k not in keys:continue
 n=keys.index(k)+1
 role='intrinsic, C2_XV40_GRAPH/GATES.md'if n<=5 else'coherent37, C2_XV40_MID/GATES_CC.md'if n<=11 else'blind37, C2_XV40_LATE/GATES_R.md'
 x['checked_by']+=' / Additional same-model source review, scope and corrections recorded by '+role
 x['checked_at']=now
k=keys[12]
row=next(x for x in pr[2090:] if x['statement'].endswith('['+k+']') and x['sources'].startswith('Cisinski2006'))
new=dict(row,sources='CisinskiToposXV — Denis-Charles Cisinski, Théories homotopiques dans les topos',locators='Proposition 3.13, pp.70–71, especially p.71',new_and_whose='The earlier inverse-image proof alternates two increasing sequences of bounded subobjects in topoi. Our interleaving uses solution arrows of arbitrary shape at regular length.')
pr.append(new)
mm=dict(label=k,precedent=new['sources'],locator=new['locators'],method=new['new_and_whose'],status='Read in journal article by reviewer and in held text by coordinator.')
mc.append(mm)
for x in ti:
 if x['printed_label']==k:x['human_inputs_access']+=' / '+new['sources']+', '+new['locators']
inv[-3]['credited_to']+=' '+new['sources']+', '+new['locators']+'.'
ev.append(make(k,'CisinskiToposXV','targeted proof check',new['locators']+'. '+new['new_and_whose'],'blind37 and coordinator'))
for n,body in [(12,'7232 four-vertex tests, including 736 failed steps when the weak restriction test is suppressed.'),(13,'90 nonmonic solution maps, 78 nonweak next intersections in paths of lengths up to twelve. No use of filtered closure at earlier limits.'),(14,'Thirteen diamond classes with two out of three. Seven pass both closure and factorization and six fail both.')]:
 ev.append(make(keys[n-1],'C2_XV40_LATE/controls_late.py','computation or formal certificate',body,'blind37'))
ev.append(make(keys[9],'C2_XV40_MID/controls_cc.py','computation or formal certificate','The distinct ordinal, equivariance, contrary-order and quiver tests were verified separately. Results and limitations are given in controls_cc.out and GATES_CC.md.','coherent37'))
update(('PROVENANCE',pr),('CHECK_EVENTS',ev),('METHOD_CREDITS',mc),('SOURCE_TIERS',ti),('INVENTORY',inv))
for n,x,t in [('PROVENANCE',pr,2090),('CHECK_EVENTS',ev,9887),('METHOD_CREDITS',mc,555),('SOURCE_TIERS',ti,1640),('INVENTORY',inv,6369)]:write(d/('INSERTED_'+n+'.tsv'),x[t:])
print(len(pr),len(ev),len(mc))
