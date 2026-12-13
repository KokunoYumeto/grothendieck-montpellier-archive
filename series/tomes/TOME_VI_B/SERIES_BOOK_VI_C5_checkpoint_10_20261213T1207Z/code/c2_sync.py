from c2_31 import *
p=B/'records/LITERATURE_METADATA_SYNC.json'
if p.exists()and not (r/'historical_sync.json').exists(): (r/'historical_sync.json').write_bytes(p.read_bytes())
old={w['key']:w for w in read(B/'LITERATURE.tsv')}
subprocess.run([sys.executable,'b/code/sync_literature_metadata.py'],check=True,stdout=subprocess.DEVNULL)
rows=read(B/'LITERATURE.tsv')
if len(rows)<len(old):raise Exception('key loss')
sources=collections.defaultdict(list)
for folder in (s,B/'records/C2_33',B/'records/C2_F14',B/'records/C2_MC',B/'records/C2_SA_NEXT',B/'records/C2_RESTRICTION',B/'records/C2_LATE_LIT',B/'records/C2_LATE',B/'records/C2_RANK2_X',B/'records/C2_F14_NEXT',B/'records/C2_R26_28',B/'records/C2_R26_28/R29',B/'records/C2_XIII',B/'records/C2_XIII_EXACT',B/'records/C2_XIII_SIZE',B/'records/C2_XIII_SHIFT',B/'records/C2_XIII_SUP',B/'records/C2_XIII_DIAGRAM',B/'records/C2_Q_MORE',B/'records/C2_XIV',B/'records/C2_COHERENT_BLIND',B/'records/C2_006',B/'records/C2_Q_BLIND',B/'records/C2_XV',B/'records/C2_XV_ORD',B/'records/C2_XV_SIZE',B/'records/C2_XV39_EARLY',B/'records/C2_XV39_LATE',B/'records/C2_XV_INTRINSIC',B/'records/C2_XV_MONO',B/'records/C2_XV40_GRAPH',B/'records/C2_XV40_MID',B/'records/C2_XV40_LATE',B/'records/C2_XV41',B/'records/C2_XV41_CAT',B/'records/C2_XV41_FREQ',B/'records/C2_XV41_VP',B/'records/C2_XV42_PROPER',B/'records/C2_XV43_RIGHT',B/'records/C2_XV43_TEST',B/'records/C2_XV43_CYL',B/'records/C2_XV44',B/'records/C2_XV44_SYN',B/'records/C2_XV44_CONST_BLIND',B/'records/C2_XVI_OPEN',B/'records/C2_XVI_SUMS',B/'records/C2_XVI_CC',B/'records/C2_XVI_FIB',B/'records/C2_XVI_LIMITS',B/'records/C2_R35'):
 for z in (folder.glob('SOURCE_RECEIPTS.tsv')):
  for a in read(z):
   if 'pages_or_locus' in a:sources[a['key']].append((folder.name,a['pages_or_locus']))
manual={}
for x in read(B/'records/C2_FINMON_1/BIB_VERIFIED.tsv'):
 manual[x['key']]=('AI comparison only' if x['key'].startswith('FinArchive') else 'a','records/C2_FINMON_1/BIB_VERIFIED.tsv. '+x['read_at']+' '+x['scope'])
manual['Maltsiniotis2005Lifts']=('a','records/C2_R2527/READING.md and SOURCES.sha256. Lemma 2.16, p.10, Proposition 4.3 and Corollary 4.4 pp.24–25, Example 4.17 p.35.')
for x in read(B/'records/C2_METHOD_1/PRIMARY_URLS.tsv'):
 manual[x['key']]=('a','records/C2_METHOD_1/PRIMARY_URLS.tsv and README.md. '+' / '.join(z['locator'] for z in read(B/'records/C2_METHOD_1/METHOD_CREDITS.tsv')if z['precedent']==x['key']))
for x in rows:
 k=x['key']
 if k in old:
  for f in ['access_tier','reading_record','scope','how_used']:x[f]=old[k][f]
 if k in sources:
  ptxt=' / '.join(dict.fromkeys('records/'+n+'/SOURCE_RECEIPTS.tsv. '+a for n,a in sources[k]))
  if ptxt not in x['reading_record']:
   if k not in old:
    x.update(access_tier='a',reading_record=ptxt,scope=ptxt,how_used='See PROVENANCE.tsv and '+ptxt)
   else:x['reading_record']+=' '+ptxt
 if k in manual and k not in old:
  tier,where=manual[k]
  x.update(access_tier=tier,reading_record=where,scope=where,how_used='See PROVENANCE.tsv, METHOD_CREDITS.tsv and '+where)
 if k not in old and k not in sources and k not in manual:print('NEED MANUAL READING LINK',k)
write(B/'LITERATURE.tsv',rows);print('current bibliography',len(rows))
