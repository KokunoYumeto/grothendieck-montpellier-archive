from c2_diff_late import *
u=B/'records/C2_LATE_LIT';b48=B/'records/C2_LATE_48';d35=B/'records/C2_D35_40'
inv,ev,pr,ti,mc=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','SOURCE_TIERS','METHOD_CREDITS')
byid={x['row_id']:x for x in inv}
assert not any(x['printed_label']=='thm:rc48-orbits' for x in ti)
loc='records/C2_LATE/ORBITS.md, records/C2_LATE_48/BEFORE.md, COMPARISON.md and checks.json, records/C2_LATE_LIT/SOURCE_RECEIPTS.tsv and PROJECT_METHODS.tsv'
dloc='records/C2_D35_40/READING.md, LEDGER.tsv, SCANS.tsv, FACSIMILE_HASHES.tsv and SOURCES.sha256'
for f in [late/'ORBITS.md',b48/'checks.json',b48/'COMPARISON.md',d35/'READING.md']:assert f.exists()
for row in read(d35/'INVENTORY_candidate.tsv'):
 x=byid[row['row_id']];assert not x['status'] and x['source_id']==row['source_id'];x.update(row)
for name,t in [('CHECK_EVENTS_candidate',ev),('METHOD_CREDITS',mc),('PROVENANCE',pr)]:
 t.extend(read(d35/(name+'.tsv')))
oldpr=readreg(newdoc(1,'PROVENANCE'))
roles=['corrects','extends','completes','completes']
for i,row in enumerate([r for r in oldpr if 'rc48-'in r['statement']]):
 old=row['statement'];nowlabel='33.'+str(i+23)
 row['statement']=re.sub(r'32\.\d+',nowlabel,old)
 row['sources']=row['sources'].replace('Levy48','Levy2025')
 row['role']=roles[i]
 row['read']+=' Checked here at '+loc
 row['new_and_whose']+=' Historical proof roles in C2_LATE_LIT/PROJECT_METHODS.tsv. SERIES_BOOK_VI, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 11 December. C2 checked the arguments and added explicit intermediate steps.'
 row.update(checked_by=who+', blind32 and texruntime on the scopes in the receipts',checked_at=now)
 pr.append(row)
pts=['Ind-unipotent modules need not be extension closed. The necessary conclusion for arbitrary groups is hypercentrality. Finite generation recovers the filtered union.','For any coherent action of a finite p-group on a spectrum Z, zero homotopy orbits imply that p acts invertibly on Z. Detection on spectra killed by inverting p characterizes finite p-groups.','For E nonzero the finite-orbit and prime condition on monodromy is necessary and sufficient for intrinsicity of a covering for W_E, without bounds. For E zero all maps qualify.','For G finite nontrivial and R a nonzero commutative ring spectrum, the unit generates the local systems of R-modules on BG exactly for p-groups with p nilpotent in the coefficient ring in degree zero.','A single factor satisfying the contractible pullback test suffices to compute the raw product in the fine localization, even with an arbitrary other factor.']
why=['Each lift of the quotient generator survives arbitrarily long powers of some difference. The sequence condition survives extensions, and finite branching makes the length uniform at each vector for finitely generated groups.','Perform the augmentation filtration on a finite auxiliary module. The Cech stages have trivial quotient labels. The singleton retract is induced, reducing to the reduced classifying space of a cyclic group.','The cofiber for the principal cover has zero orbits and vanishes after inverting p. Detection upstairs and passage to the stabilizer give the transitive case.','Use generation of the suspended Moore spectrum, not just detection. Successive powers and null multiplication split off the regular object.','First compare the pullback with replacement over Y by pulling back from the identity point of each outgoing slice. Compare the split total family with a constant one by transport.']
matches=numbered((B/'chapters/33_slices.tex').read_text())[-4:]+numbered((B/'chapters/34_change.tex').read_text())[-1:]
labels=[m[3]for m in matches]
assert labels==['ce:rc48-mathew','thm:rc48-orbits','cor:rc48-covers','cor:rc48-unit','prop:d40-raw']
orig=[];notes=[]
for j,m in enumerate(matches):
 typ,title,label,statement=m.groups();n='33.'+str(23+j) if j<4 else '34.16'
 sc=pts[j];why0=why[j];src=loc if j<4 else dloc
 x=next(x for x in pr if '['+label+']'in x['statement'])
 a=x['names']+'. '+x['locators']
 inv.append(dict(row_id='B-PRINTED-C2-'+n.replace('.','-'),source='printed statement',source_id=label,kind=typ,statement=statement.strip(),place='Chapter '+n.split('.')[0]+', '+n,printed_label=label,status='proved',checks=who+' '+now+'. '+src,credited_to=a+'. '+x['new_and_whose'],reason=why0,processing_state='Mathematical check at stated scope. See separate build records.',source_title=title,printed_components=label))
 ti.append(dict(printed_label=label,tier='d',scope=title,human_inputs_access='a. '+a,basis=why0,search_record=src))
 orig.append('|'.join([label,'r' if j in [0,3,4] else 'o',sc]))
 notes.append('- '+n+' ['+label+'] '+sc+' '+why0)
 e='E:RESIDUE:D.9' if j<4 else 'D40'
 ev.append(make(label,e,'targeted proof check',why0+' '+src))
 if j==0:ev.append(make(label,e,'independent re-proof','Shift chains on a countably generated free group. The shifts commute and descend to the countable sum of cyclic groups. Before and after comparison in C2_LATE_48.','blind32'))
 if j in (1,2,3):ev.append(make(label,e,'targeted proof check','Partial first pass and full comparison after the returned proof was available. '+why0+' See records/C2_LATE_48/COMPARISON.md.','blind32'))
 if j<3:ev.append(make(label,e,'computation or formal certificate',['127 nonzero final iterates, 149733 cross-chain zeros.','20 group algebras, 284737 Cech arrows and 1678859 action squares, plus the infinite telescope through 18 stages.','180 norm polynomial tests and 36 increasing orbit orders.'][j]+' See records/C2_LATE_48/checks.json. Finite check only.','blind32'))
for v in read(u/'METHOD_CREDITS.tsv'):
 if v['label'] in labels+['thm:rc42-circle']:mc.append(v)
x=byid['B-01770'];assert x['source_id']=='E:RESIDUE:D.9'
x['statement']='Give a necessary and sufficient criterion for arbitrary spectrum homology, including coverings and smooth proper functors. Determine whether the prime condition together with finiteness on each orbit suffices for coverings.'
x['place']='Chapter 33, 33.14 and 33.24–25'
x['printed_components']+='; thm:rc48-orbits; cor:rc48-covers; cor:rc48-unit'
x['reason']=x['reason'].split('The elementary prime-only')[0]+pts[2]
x['credited_to']=x['credited_to'].split('The elementary prime-only')[0]+' '+pr[-2]['names']+' '+pr[-2]['locators']+'. Further proof in SERIES_BOOK_VI, GPT-6 Astra (OpenAI), ChatGPT Pro mode, December 2026.'
x['checks']+=' '+who+' '+now+'. '+loc
x['processing_state']='Exact family test retained and unrestricted orbit test added after checking the closing register.'
for l,e,a in [('cor:rc48-covers','E:RESIDUE:D.9','The open prime-only qualification in 33 and in the first C2 record is superseded for coverings. No extra index count. No claim of such a test for all functors.'),('thm:rc42-circle','E:RESIDUE:D.8','Inserted Dwyer, Dror Farjoun and Ravenel at their Thom and circle construction. Characteristic p there, elementwise primary torsion here. The mapping torus comparison and Thom isomorphism cover the change.'),('prop:rc42-transport','E:RESIDUE:D.9','The second proof uses inverse precomposition in a free representable family. Back transport identifies the pairing, then surjectivity for a sum forces finite support. No boundedness used.'),('ce:rc48-mathew','E:RESIDUE:D.9','Only the first implication at arbitrary connected bases requires correction. The converse keeps its stated hypotheses and finite-group applications survive. Earlier necessity proofs here use the telescope independently.'),('thm:rc42-family','E:RESIDUE:D.9','Retain the test for arbitrary functors. The new characterization concerns its covering specialization. It changes the summary, findings and inventory, not the 13 open keys.')]:
 ev.append(make(l,e,'used and rechecked in this run',a+' '+loc))
for idx,pt in [(300,'680+680 retractions and 819 wrong coefficient failures.'),(367,'71 triples and 66 cospans in the five-object witness.'),(371,'2048 markings filtered to 89, 19, 14. Only fgp fails at k.'),(392,'Signed determinant, full rank and unit minor checked through length 18.'),(398,'Eight flags and all three second-differential ranks match.')]:
 v=readreg(newdoc(2,'CHECK_EVENTS'))[idx-1]
 ev.append(make(v['statement_id'],v['original_statement_id'],'computation or formal certificate',pt+' D03 event '+str(idx)+'. code/c2_late_replay.py and records/C2_LATE/D03_replay.json. No formal certificate.'))
print(len(inv),len(ti),len(ev),len(pr),len(mc))
if '--apply'in sys.argv:
 update(('INVENTORY',inv),('PROVENANCE',pr),('CHECK_EVENTS',ev),('SOURCE_TIERS',ti),('METHOD_CREDITS',mc))
 insert_scopes('\n'.join(orig))
 add('NEW_FINDINGS.md','## Coverings without a boundedness hypothesis and fine products\n\n'+'\n'.join(notes))
 add('DECISIVE_STEPS.md','## Closing register and the criterion for a strict product\n\n'+'\n\n'.join(notes)+'\n\n'+loc+'. '+dloc+'.')
 add('REFEREE.md','## The four late results\n\n'+who+'. See '+loc+'. Only the portions completed before exposure to the returned proof have statement-first standing. The unit-generation sufficiency and the unbounded orbit proof were checked with the original argument available. No human reviewer or formal validation.')
