from c2_31 import *
u=B/'records/C2_33';f=B/'records/C2_F14';h=u/'components'
inv,ev,lit,pr,ti=tables('INVENTORY','CHECK_EVENTS','LITERATURE','PROVENANCE','SOURCE_TIERS')
assert len(inv)==6235 and len(ev)==8081
links={w['printed_label']:w for w in inv if w['source']not in ('index','idea')}
ids={w['source_id']:w for w in inv if w['source']=='index'}
labels=set(re.findall(r'^\\newlabel\{([^}]+)',(B/'build/C2/TOME.10.aux').read_text(),re.M))
ch=(B/'chapters/33_slices.tex').read_text();ff=(B/'chapters/stable_detection.tex').read_text()
ms=[m for m in numbered(ff)if ':f14-' in m[3]]+numbered(ch)
assert len(ms)==32
lits={x['key']:x for x in lit}
files=collections.defaultdict(list)
for path in [u/'SOURCE_RECEIPTS.tsv',f/'SOURCE_RECEIPTS.tsv']:
 if path.exists():
  for a in read(path):files[a['key']].append(a['pages_or_locus'])
names={'JechF14':'Thomas Jech','PrestonF14':'Chris Preston','ChristensenStricklandF14':'J. Daniel Christensen and Neil P. Strickland'}
mappings={a[0]:a[1:]for a in [t.split('|')for t in (h/'scope.txt').read_text().splitlines()]}
f14=[
'Finite ghosts of any prescribed length have images of cardinal at least continuum on every nonzero object under the stated orthogonality and acyclicity assumptions.',
'Every finite mod-p visible factor preserves nonvanishing and forces p-torsion of dimension at least continuum in arbitrarily high degrees.',
'For an inverse tower with both derived limits zero, persistent transitions force the cardinal lower bound at every sufficiently late stage.',
'An element surviving precomposition supplies a large image on the corresponding cofibres by applying the tower argument to image groups.',
'The prescribed source bound and finite augmentation length exclude a nonzero phantom inducing all the indicated isomorphisms.',
'A persistent nonzero image is incompatible with separation by countable tests in the analytic tower under the stated hypotheses.',
'Analytic codes and countably many separating tests on the finite probes or a fixed ghost length force the orthogonal spectrum to vanish.',
'Smashing with a Moore factor and using finite duality puts the large images on probes of arbitrarily high connectivity.',
'Countably many selected classes admit an intermediate countable factorization with two cellular cofibres and injection on all finite probes.',
'Analytic equality of images forces continuum many distinct images with the same pattern of answers to the specified countable tests.']
prior=read(f/'imported_PROVENANCE.tsv')
for w in prior:
 if w['statement']=='prop:f14-high':w['locators']=w['locators'].replace('p.5','pp.5–6')
pr.extend(prior)
for path in (f/'imported_CHECK_EVENTS.tsv',u/'imported_CHECK_EVENTS.tsv'):
 for w in read(path):
  if w['type']=='computation':w['type']='computation or formal certificate'
  if not w['original_statement_id']:w['original_statement_id']='E:POLES:F.14'
  ev.append(w)
bl={x['label']:x for x in read(B/'records/C2_BLIND33/comparison.tsv')}
assert len(bl)==22 and all(x['identical']=='True' for x in read(u/'rerun.tsv'))
assert (f/'COMPARISON.md').exists()and (u/'ORIGINALS.md').exists()
sco=[];findings=[];f14labels=[]
for j,m in enumerate(ms):
 env,title,l,st=m.groups()
 fcase=j<10
 n='29.'+str(13+j)if fcase else '33.'+str(j-9)
 assert l in labels and l not in links,l
 if fcase:
  f14labels.append(l);origin='o';point=f14[j]
  keys=['JechF14','PrestonF14']if j in (5,6,9) else ['ChristensenStricklandF14']if j in (1,7,8) else []
  cred='See Chapter 29, finite ghost criterion and cardinal bound, thm:pof-chain and thm:pof-card. Additional argument in working texts 06 and 08.'
  refer='records/C2_F14/BEFORE.md, COMPARISON.md, checks.txt and SOURCE_RECEIPTS.tsv.'
  method='blind32'
 else:
  origin,point,ks=mappings[l]
  keys=ks.replace('HSFB42','HopkinsSmith1998').replace('GrothendieckDerivateursXII ','GrothendieckDerivateursXIIc33 ').split()
  keys=['GrothendieckDerivateursXIIc33' if k=='GrothendieckDerivateursXII' else k for k in keys]
  refer='records/C2_33/ORIGINALS.md, BIBLIOGRAPHY_READING.md, SOURCE_RECEIPTS.tsv, records/C2_BLIND33/'+bl[l]['derivation']+' and comparison.tsv.'
  cred=bl[l]['comparison']
  method='blind31'
 a=' / '.join(names[k] if k in names else lits[k]['authors'] for k in keys)or 'Chapter 29. Dependencies as indicated.'
 loc=' / '.join(k+' '+(' '.join(dict.fromkeys(files[k])) or lits.get(k,{}).get('scope','See the precise locus in the annotated source register.'))for k in keys)or cred
 stid='B-PRINTED-C2-'+n.replace('.','-')
 ent=dict(row_id=stid,source='printed statement',source_id=l,kind=env,statement=st.strip(),place=f'Chapter {n[:2]}, {n}',printed_label=l,status='proved',checks=who+', '+method+', '+now+'. '+refer,credited_to=a+'. '+cred,reason=point,processing_state='Checked at the stated hypotheses. Production check separate.',source_title=title,printed_components=l)
 inv.append(ent);links[l]=ent
 ev.append(make(l,l,'independent re-proof',point+' '+cred+' '+refer,method))
 ev.append(make(l,l,'targeted proof check','Compared the hypotheses, statement and scope. '+point+' '+refer))
 ti.append(dict(printed_label=l,tier='d',scope=title,human_inputs_access=loc,basis=point,search_record=refer))
 pr.append(dict(statement=f'{env.capitalize()} {n} ({title}) [{l}]',role='extends',names=a,sources='; '.join(keys)or 'thm:pof-chain and thm:pof-card',locators=loc,new_and_whose=point+' Earlier work consolidated from 06 and 08.' if fcase else point+' Earlier work consolidated from 03, 05 and 19.',read=refer,checked_by=who,checked_at=now))
 sco.append('|'.join([l,origin,point]));findings.append(f'- {n} [{l}] Proved at the stated scope. {point} Inputs in '+(' / '.join(keys)or'thm:pof-card and thm:pof-chain')+'.')
z=ids['E:POLES:F.14']
z['printed_components']+='; '+'; '.join(f14labels)
z['reason']+=' The new cardinal bounds hold at every chosen length and arbitrary connectivity. Analytic codes with countable separation are excluded. No construction of such codes for arbitrary finite probes, nor a witness violating the equality, follows.'
z['checks']+=' '+now+'. '+who+'. See records/C2_F14/COMPARISON.md.'
ev.append(make(z['printed_label'],z['source_id'],'targeted proof check',z['reason']))
ev.append(make('prop:f14-persistent',z['source_id'],'computation or formal certificate','114072 recurrence checks, 4956 zero-sum checks, 476 unit sums and 420 negative controls. See records/C2_F14/checks.txt.','blind32'))
M=read(h/'MAPPING.tsv');src={x['eid']:x for x in read('input/B/index/ENTRIES_TOME.tsv')}
replacements={'C.3':'Equivalence and equality on intrinsic objects force comparison on all intermediate full subcategories.','D.4':'The intrinsic fibrations form the right lifting class of some class of maps.','D.8':'Connected intrinsic homology coverings must be trivial for every nonzero spectrum.'}
for x in M:
 e=x['eid'];z=ids[e];l=x['label'];short=e.split(':')[-1]
 assert not z['status'] and z['row_id']==x['row_id']
 co=x['printed_components'].split()
 assert set(co)<=labels,(e,set(co)-labels)
 why=x['comparison'];docp='records/C2_33/ORIGINALS.md, components/MAPPING.tsv and records/C2_BLIND33/comparison.tsv.'
 original=src[e]['text'].split('}',4)[-1].split(r'\end{claim}')[0].strip()
 if short in replacements:
  original='Rejected implication. '+replacements[short]+' Corrected formulation in return. '+original
 if short=='C.8':original='Determine the minimum number of objects and arrows for (a) and (b) without (c) among finite categories with pullbacks.'
 if short=='D.7':original='Characterize intrinsic functors for locally constant rational and prime-field derived coefficients without assuming strict pullbacks compute homotopy pullbacks.'
 if short=='D.9':original='Give a necessary and sufficient criterion for arbitrary spectrum homology, including coverings and smooth proper functors. The simpler prime-only variant is separate.'
 status={'Known':'known, cited','Refuted':'false as stated, with the counterexample and the corrected statement','Open':'proved','Proved':'proved'}[x['original_status']]
 a=links[l]
 z.update(statement=original,place=a['place'],printed_label=l,status=status,checks=who+', '+now+'. '+docp,credited_to=a['credited_to']+' '+why,reason=why,processing_state='Compared to '+short[0]+'.tex lines '+x['statement_lines']+' and '+(x['proof_lines']or'the new proof of the returned question')+'.',printed_components='; '.join(co))
 ev.append(make(l,e,'refuted, with the refined statement '+l if short in replacements else 'targeted proof check',why+' '+docp))
for k,d in [('C.3','5 objects, 16 arrows, 71 composable triples and 66 pullback cospans. One failure of factorization above base 4.'),('C.8','Marked orders through six slice vertices. Five survivors at six, identical up to renaming. This finite control is separate from the lower-bound argument.'),('D.4','Fence distances through 24 and simultaneous products through 5040 tuples. The countable diagonal argument is in the proof.'),('D.7','Compatible character prefixes in eight settings. The Baire and extension arguments treat the unbounded case.'),('D.8','Five regular actions, unique lifts and nilpotent augmentation ideals.'),('D.10','48 entries agree exactly with the original return. Three programs reproduced four outputs byte for byte.'),('D.11','All 30 cells checked against the original and prior results. See ORIGINALS.md.'),('D.12','Integral determinants for cycles through 18 equal 2^n−1.')]:
 e='E:RESIDUE:'+k;ev.append(make(ids[e]['printed_label'],e,'targeted proof check' if k=='D.11' else 'computation or formal certificate',d+' See records/C2_33/rerun.tsv and records/C2_32/replay/{orders,fence,residue}.out.'))
print('registers',len(inv),len(ev),len(pr),len(ti))
if '--apply' in sys.argv:
 assert (f/'SOURCE_RECEIPTS.tsv').exists()
 add('NEW_FINDINGS.md','## Further results in Chapter 29 and Chapter 33\n\n'+'\n'.join(findings))
 insert_scopes('\n'.join(sco))
 update(('INVENTORY',inv),('CHECK_EVENTS',ev),('SOURCE_TIERS',ti),('PROVENANCE',pr))
 (u/'receipt.json').write_text(json.dumps(dict(at=now,labels=[m[3]for m in ms],source=digest(B/'chapters/33_slices.tex'),chapter29=digest(B/'chapters/stable_detection.tex'),index_rows=[w['row_id']for w in M],additional_open_update='B-01681',events=len(ev)-8081),indent=2))
 subprocess.run([sys.executable,'b/code/build_statement_status.py'], check=True)
