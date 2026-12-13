from c2_31 import *
A=B/'records'
p=B/'code/c2_links.py'
t=p.read_text()
t=t.replace("res=[]\nfor x",'''redirect={a['eid']:a['library_number'] for a in rows(B/'records/C2_FINMON_1/LIBRARY_VERIFIED.tsv')}
def number(e):
 row=lib[e]
 if row['library_number']:return row['library_number']
 if row['survivor']in lib:return lib[row['survivor']]['library_number']
 assert e=='E:FINMON:C:trivial-biset-side-H2' and redirect[e]=='608.5'
 return redirect[e]
res=[]
for x''').replace("lib[eid]['library_number'] or lib[lib[eid]['survivor']]['library_number']","number(eid)")
p.write_text(t)
p=B/'code/c2_package.py'
p.write_text(p.read_text().replace("if '/C2_production32/' in n and sys.argv[1]!='01' and p.suffix in ['.pdf','.jpg']:return False","""if any('/C2_production'+i+'/' in n for i in ('32','33')) and sys.argv[1]!='01' and p.suffix in ['.pdf','.jpg','.png']:return False"""))
p=B/'code/c2_sync.py'
s0=p.read_text().replace("B/'records/C2_F14'):","B/'records/C2_F14',B/'records/C2_MC',B/'records/C2_SA_NEXT',B/'records/C2_RESTRICTION'):")
s0=s0.replace("for x in rows:\n k=x['key']",'''manual={}
for x in read(B/'records/C2_FINMON_1/BIB_VERIFIED.tsv'):
 manual[x['key']]=('AI comparison only' if x['key'].startswith('FinArchive') else 'a','records/C2_FINMON_1/BIB_VERIFIED.tsv. '+x['read_at']+' '+x['scope'])
manual['Maltsiniotis2005Lifts']=('a','records/C2_R2527/READING.md and SOURCES.sha256. Lemma 2.16, p.10, Proposition 4.3 and Corollary 4.4 pp.24–25, Example 4.17 p.35.')
for x in read(B/'records/C2_METHOD_1/PRIMARY_URLS.tsv'):
 manual[x['key']]=('a','records/C2_METHOD_1/PRIMARY_URLS.tsv and README.md. '+' / '.join(z['locator'] for z in read(B/'records/C2_METHOD_1/METHOD_CREDITS.tsv')if z['precedent']==x['key']))
for x in rows:
 k=x['key']''')
s0=s0.replace(' if k not in old and k not in sources:print',''' if k in manual and k not in old:
  tier,where=manual[k]
  x.update(access_tier=tier,reading_record=where,scope=where,how_used='See PROVENANCE.tsv, METHOD_CREDITS.tsv and '+where)
 if k not in old and k not in sources and k not in manual:print''')
p.write_text(s0)
cp=A/'C2_RESTRICTION'
keys=read(cp/'SOURCE_RECEIPTS.tsv')
g='Theorem 1.34 and Proposition 1.36, pp.24–25.'
for x in keys:
 if x['key']=='Groth2012v2':x['pages_or_locus']=g
z=next(x for x in json.loads((cp/'second/sources.json').read_text()) if x['key']=='ZhangWk27')
keys.append(dict(key=z['key'],source=z['url'],sha256=z['sha256'],pages_or_locus='Lemma 2.4 p.4, citing Maltsiniotis, Lemma 2.1.7.'))
write(cp/'SOURCE_RECEIPTS.tsv',keys)
pr,mc,ev=tables('PROVENANCE','METHOD_CREDITS','CHECK_EVENTS')
for v in pr:
 if v['statement'].endswith('[sec:mc-detection]')and v['sources']=='Groth2012v2':v['locators']=g
pr.append(dict(statement='Chapter 34, finite products [sec:mc-detection]',role='uses',names='Chencheng Zhang',sources='ZhangWk27',locators='Lemma 2.4 p.4. Maltsiniotis credited through Zhang.',new_and_whose='Finite products of relative categories and coordinate interchange.',read='records/C2_RESTRICTION/second/sources.json',checked_by=who+', blind31',checked_at=now))
mc.append(dict(label='sec:mc-detection',precedent='ZhangWk27',locator='Lemma 2.4 p.4, citing Maltsiniotis 2.1.7.',method='Use coordinate maps and interchange for the finite product.',status='Proof site updated.'))
ev.append(make('sec:mc-detection','sec:mc-detection','targeted proof check','Groth 1.34 constructs the diagram model structures. 1.36 gives the derivator statement. Zhang 2.4 is the finite localization comparison. Checked the exact locators in the primary PDFs.','blind31'))
ev.append(make('lem:fin-wedge','lem:fin-wedge','targeted proof check','The infinite wedge is given the CW topology. Degree two splits by lifting a free basis. Wedge homology and homological Whitehead now apply, with no finite-rank hypothesis.'))
update(('PROVENANCE',pr),('METHOD_CREDITS',mc),('CHECK_EVENTS',ev))
