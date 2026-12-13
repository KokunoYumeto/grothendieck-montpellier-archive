from c2_31 import *
W=B/'records/C2_BLIND31';V=B/'records/C2_BLIND32'
inv,ev,lit,pr,ti=tables('INVENTORY','CHECK_EVENTS','LITERATURE','PROVENANCE','SOURCE_TIERS')
assert len(inv)==6183
idrow={x['row_id']:x for x in inv}
X,Y,Z=[read(s/(k+'_candidate.tsv')) for k in ('INVENTORY','CHECK_EVENTS','PROVENANCE')]
assert (len(X),len(Y),len(Z))==(195,299,131)
audit={a['row_id']:a for a in read(W/'audit32.tsv')}
more={a['row_id']:a for a in read(s/'sectionchecks.tsv')}
assert len(audit)==175 and len(more)==20 and set(audit).isdisjoint(more)
assert set(audit)|set(more)==set(x['row_id']for x in X)
def amend(a,b):
 for k,v in b.items():
  if v and k in a:a[k]=v
for w in read(W/'provenance_fixes32.tsv'):amend(Z[int(w['candidate_line'])-2],w)
for w in Z:
 w['locators']=re.sub(r'IV, Lemma 5.2 and \(5.3\), pp\. ?234–236','IV, Lemma 5.2 and specialization to the identity, pp. 235–236',w['locators'])
 if 'lem:sa47-labels' in w['statement']:w['locators']+=' For compact subsets, Hatcher, Proposition A.1, p.520.'
 if w['statement']=='paper':w['statement']='Chapter 32, general background'
fix={x['row_id']:x for x in read(W/'fixes32.tsv')}
ch=(B/'chapters/32_cocones.tex').read_text()
sc=[x.split('|') for x in (s/'scope.txt').read_text().splitlines()]
ms=numbered(ch);assert len(ms)==len(sc)==52
alllabels=set(re.findall(r'^\\newlabel\{([^}]+)',(B/'build/C2/TOME.6.aux').read_text(),re.M))
assert all(x['statement_id']in alllabels for x in Y)
assert Y[277]['original_statement_id']=='E:SA32:B-item-200288'
Y[277]['outcome']='Historical only. This checked sheet 201, whereas the indexed insertion belongs to sheet 198. Superseded by the C2 event for B-02922. Original outcome follows. '+Y[277]['outcome']
ev.extend(Y);pr.extend(Z)
for w in X:
 rid=w['row_id'];z=idrow[rid];e=w['source_id'];assert not z['status'] and z['source_id']==e
 if rid in fix:amend(w,fix[rid])
 l=w['printed_label'];co=w['printed_components'].split()
 assert l in alllabels|{'not printed'} and all(k in alllabels for k in co),(rid,co)
 assert not co or l in co,(rid,l,co)
 if rid in more:
  a=more[rid];assert e==a['source_id'] and l==a['printed_label']
  proof=a['outcome']+' 157-3, '+a['cote_157_3']+'. See records/C2_32/SECTIONS_10_11_19.md.'
  worker='texruntime'
 else:
  a=audit[rid];assert a['source_id']==e
  proof=a['source']+' ('+a['index_location']+'). '+w['reason']+' '+a['notes']+' See records/C2_BLIND31/audit32.tsv.'
  worker='blind31'
 if l=='not printed':
  w['processing_state']='Nonmathematical record. Indexed notes only. The leaf is absent and no reading of the leaf is inferred.'
  w['status']='not printed, nonmathematical record'
  typ='carried as background without fault found'
 else:
  typ='refuted, with the refined statement '+l if w['status'].startswith('false')else 'targeted proof check'
  w['processing_state']='Checked at the scope of the amended text. Production evidence is separate.'
  if rid=='B-02922':proof+=' The map out of the three-input integral detects cocartesianness. The comparison on sheet 201 is a different test.'
  assert any(t['original_statement_id']==e for t in Y),rid
 w['checks']+=' '+who+', '+worker+', '+now+'. '+proof
 w['printed_components']='; '.join(co)
 z.update(w);ev.append(make(l if l!='not printed' else rid,e,typ,proof,worker))
for x in read(s/'sectionchecks.tsv'):
 assert set(x['printed_components'].split())<=set(idrow[x['row_id']]['printed_components'].split('; ')),x['row_id']
tests=['local','local','local','local','local','local','chains','local','quadratic','quadratic','bary selections','bary chains','chains','chains','smash chains','bary','split','split','split','split','split','split','sieve','projector','sieve projector','sieve','smith','smith','smith','smith','smith','powers','powers','powers','powers','powers least','powers','least','tower','tower','parameters','parameters','parameters','parameters','parameters','boolean','late','late','grid','grid','grid','grid']
sco=[];findings=[]
primary={x['key']:x for x in read(s/'primary.tsv')}
assert len((s/'replay/integral_python.out').read_text().splitlines())==8
assert len(list(V.glob('*after.md')))==9
assert len(json.loads((s/'replay/results.json').read_text()))==22
for n,m in enumerate(ms,1):
 env,title,l,st=m.groups()
 role,point=sc[n-1]
 src=[a for a in Z if '['+l+']' in a['statement']]
 assert len(src)>0 and any(f'32.{n} 'in a['statement']for a in src),(l,[a['statement']for a in src])
 a=' / '.join(dict.fromkeys(w['names']+' — '+w['locators'] for w in src))
 path='records/C2_BLIND32/'+('A' if n<=3 else 'B' if n<=6 else 'C' if n<=10 else 'D' if n<=16 else 'E' if n<=22 else 'F' if n<=26 else 'G' if n<=38 else 'HI' if n<=45 else 'JK')+'_*'
 typ='targeted proof check' if n in [25,51]else 'independent re-proof'
 disclosure={25:'The exact arrow count was verified after comparison.',51:'The terminal-presheaf case was checked after exposure to the last paragraph.',52:'The independent implication uses the realization lemma as an input.'}.get(n,'')
 detail=point+' '+disclosure+' See '+path+' before, after and chronology.sha256. Comparison with the exported source and corrected locators in records/C2_32.'
 inv.append(dict(row_id='B-PRINTED-C2-32-%02d'%n,source='printed statement',source_id=l,kind=env,statement=st.strip(),place='Chapter 32, 32.'+str(n),printed_label=l,status='proved',checks=who+', blind32, '+now+'. '+detail,credited_to=a+'. '+src[0]['new_and_whose'],reason=point,processing_state='Checked at stated scope. The rank-two existence question is separate.',source_title=title,printed_components=l))
 ev.append(make(l,l,typ,detail,'blind32'))
 ev.append(make(l,l,'targeted proof check','Compared statement, printed proof scope, human credit and dependencies. '+point+' '+a))
 ti.append(dict(printed_label=l,tier='d',scope=title,human_inputs_access='Opened human inputs recorded individually in PROVENANCE.tsv. '+a,basis=point,search_record='See records/C2_32/READING.md and the label entries in PROVENANCE.tsv. Reconciliation of the earlier comparison, without a claim of priority.'))
 findings.append(f'- 32.{n} [{l}] Proved at stated scope. {point} '+a)
 sco.append('|'.join([l,role,point]))
file_tests=['local','quadratic','local','split','projector sieve','smith','tower','tower','least','boolean','parameters','parameters','boolean','late','late']
for idx,(w,names) in enumerate(zip([w for w in Y if w['type'].startswith('computation')],file_tests,strict=True)):
 for name in names.split():assert (s/'replay'/(name+'.out')).exists()
 ev.append(make(w['statement_id'],w['original_statement_id'],'computation or formal certificate','Replayed the finite tests. '+w['outcome']+' Output in records/C2_32/replay, '+names+'. See results.json.'))
for l,desc in [('thm:sa42-quadratic','Direct full nerves modulo two, integer unit cancellation and SymPy Smith forms. Matched all ranks, sizes and torsion lists through degree three. See integral_python.out.'),('par:sa44-grid','All 49 grids, 196 exceptional corners and 98 adjoint checks. The three-point control failed. See sectioncontrols.json and crosswalk.out.'),('ce:sa45-two','Two unimodular matrices, 2200 identities, duplicated relations give zero determinants, five failures after reversing order. See sectioncontrols.json and C2_BLIND32/check33.out.'),('thm:sa42-bary','Barycenter and selection outputs reproduced. See replay/bary.out and selections.out.'),('thm:sa42-smash','All chain tests matched and the sign-shift mutation fails the boundary-square check. See chains.out and smash.out.'),('thm:sa42-points','The two-cone and comma tests agree across two languages. See crosswalk.out.')]:
 ev.append(make(l,l,'computation or formal certificate',desc))
print('Verified all items',len(inv),len(ev),len(pr),len(ti))
if '--apply' in sys.argv:
 add('NEW_FINDINGS.md','## Chapter 32. Strict cocones and barycenters\n\n'+'\n'.join(findings))
 insert_scopes('\n'.join(sco))
 update(('INVENTORY',inv),('CHECK_EVENTS',ev),('SOURCE_TIERS',ti),('PROVENANCE',pr))
 (s/'receipt.json').write_text(json.dumps(dict(at=now,labels=[m[3]for m in ms],source=digest(B/'chapters/32_cocones.tex'),index_rows=[w['row_id']for w in X],historical_events=len(Y),historical_provenance=len(Z),new_events=len(ev)-7462),indent=2))
 subprocess.run([sys.executable,'b/code/build_statement_status.py'],check=True)
