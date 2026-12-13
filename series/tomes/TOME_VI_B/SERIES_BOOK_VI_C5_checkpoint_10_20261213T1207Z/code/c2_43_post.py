from c2_ch36 import *
import hashlib
s=B/'chapters/43_tests.tex'; main=B/'TOME.tex';doc=s.read_text()
assert '1.5.9'not in doc
a='For the finite product version see Maltsiniotis\n'+r'\cite[Corollary~1.5.7, p.~48]{Malt2005CatXV}.'
doc=doc.replace(a,a+r'''
For the two enlarged categories in the next proposition
see his Examples~1.5.9(a),(e), pp.~48--49.''')
doc=doc.replace(r'For \(\widetilde\Delta\) take ordinary products',r'''As in Maltsiniotis's Examples~1.5.9(a),(e)
\cite[pp.~48--49]{Malt2005CatXV}, for
\(\widetilde\Delta\) take ordinary products''')
doc=doc.replace(r'\hispassage{xv-right}',r'\ifhislayer\newpage\fi'+'\n'+r'\hispassage{xv-right}')
m=main.read_text().replace('axiom '+r'(pp.~\pageref{prop:xv-weak-test}'+'\nand '+r'\pageref{lem:xv-test-cylinder}).','axiom '+r'(p.~\pageref{prop:xv-weak-test}).')
assert doc.count('Examples~1.5.9')==2 and m!=main.read_text()
s.write_text(doc);main.write_text(m)
ev,pr,mc,ti,iv=tables('CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','SOURCE_TIERS','INVENTORY')
z='prop:xv-four-tests'
loc='Examples 1.5.9(a),(e), pp. 48–49.'
how='Nonempty finite sets and cubes with constants and arbitrary projections. Checked in the supplied text and against the 2005 version, source digest bb5f26c01acdf880fd7938c02f6deab7f3bac81aa1aa719282136cfafeb367b9.'
for r in pr:
 if z in r['statement'] and r['names']=='Maltsiniotis':
  r['locators']+=' '+loc;r['read']+=' '+how;r['checked_at']=now;r['checked_by']+=' and coherent37 for the additional examples.'
mc.append(dict(label=z,precedent='Maltsiniotis — Malt2005CatXV',locator=loc,method=how,status='Source and scope matched.'))
for r in ti:
 if r['printed_label']==z:r['human_inputs_access']+=' / a. Malt2005CatXV '+loc
for x in iv:
 if x['printed_label']==z and x['status']:x['credited_to']+=' Maltsiniotis, Astérisque 301 (2005), '+loc
ev.append(make(z,'C2_XV43_CYL/REFEREE_1_6.md','targeted proof check',how,'coherent37, blind37 and coordinator'))
for sig,report,reviewer,remark in [('thm:xv-reverse-right','C2_XV43_CYL/REFEREE_1_6.md','coherent37','Scope of transfer, nonempty slice, orientation, degree-one characters, relative lifts, cycle and quotient verified. Prior role in designing the square.'),('ce:xv-cylinder-fail','C2_XV43_TEST/GATES_R.md','blind37','Both pairs and cardinal obstructions, distinctions between the two factorization claims and right class tests checked in assembled text.')]:
 ev.append(make(sig,report,'targeted proof check',remark,reviewer))
update(('CHECK_EVENTS',ev),('PROVENANCE',pr),('METHOD_CREDITS',mc),('SOURCE_TIERS',ti),('INVENTORY',iv))
