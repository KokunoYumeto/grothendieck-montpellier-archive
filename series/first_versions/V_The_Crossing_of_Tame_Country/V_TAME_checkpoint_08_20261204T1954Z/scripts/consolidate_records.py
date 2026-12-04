"""Consolidate authored records without inventing reading or mathematical content."""
from pathlib import Path
import csv,re,json,collections,unicodedata
base=Path(__file__).resolve().parents[1];source=base.parent/'source'
owners=['root','v2','forms','v3']
def read(p):
 return list(csv.DictReader(p.open(newline=''),delimiter='\t'))
def write(name,rows,header):
 with (base/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=header,delimiter='\t');w.writeheader();w.writerows(rows)
def labels(s):return re.findall(r'(?<!\w)sec:[A-Za-z0-9._:-]*[A-Za-z0-9_-]',s)
report={}
# Reading rows retain their authors' wording and follow the map's first-occurrence order.
order=[]
for r in read(source/'map/MAP_BOOK_V.tsv'):
 c=r.get('cote','')
 if c and c not in order:order.append(c)
rd=[]
for c in order:rd+=read(base/'reading_rows'/f'{c}.tsv')
if len(rd)!=1257:raise ValueError(('reading count',len(rd),order))
keys=[(r['cote'],r['page_file']) for r in rd]
if len(set(keys))!=len(keys):raise ValueError('duplicate primary rows')
write('READING.tsv',rd,list(rd[0]))
flags=[]
for p in sorted((base/'flags').glob('*.tsv')):flags+=read(p)
write('READING_FLAGS.tsv',flags,list(flags[0]))
report['primary_pages']=len(rd);report['flags']=len(flags)
for kind,key in [('IDEAS','id'),('RESULTS_CITED','id'),('LITERATURE','work'),('FIELD','source')]:
 rows=[];origin=[]
 for own in owners:
  p=base/f'records_parts/{own}_{kind}.tsv'
  if not p.exists():raise ValueError(f'not ready: {p}')
  rr=read(p);rows+=rr;origin += [own]*len(rr)
  for extra in sorted((base/'records_parts').glob(f'{own}_*_{kind}.tsv')):
   rr=read(extra);rows+=rr;origin += [own]*len(rr)
 if kind in ['IDEAS','RESULTS_CITED']:
  dup=[k for k,n in collections.Counter(r[key] for r in rows).items() if n>1]
  if dup:raise ValueError((kind,'duplicate ids',dup))
 else:
  def identity(r):
   s=r[key]
   if kind=='FIELD':
    m=re.match(r'(?:hexagon:)?(\d{4}\.\d{5}(?:v\d+)?)',s)
    if m:return 'hexagon:'+m.group(1)
    return s
   n=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
   for token in ['an introduction to o-minimal geometry','pl and differential topology in o-minimal','foundational essays on topological','moduli stack of stable curves','separation, retractions and homotopy extension']:
    if token in n:return token
   return s
  grouped={}
  for r,o in zip(rows,origin):grouped.setdefault(identity(r),[]).append((r,o))
  merged=[]
  for ident,group in grouped.items():
   if len(group)==1:merged.append(group[0][0]);continue
   rr={}
   for col in rows[0]:
    values=[]
    for r,o in group:
     if r[col] not in values:values.append(r[col])
    if col==key:rr[col]=group[0][0][col]
    elif col in ['section','section_or_why']:rr[col]='; '.join(dict.fromkeys(l for x in values for l in labels(x))) or ' / '.join(values)
    else:rr[col]=' | '.join(values)
   merged.append(rr)
  report[kind+'_merged_groups']=[{'identity':i,'owners':[o for r,o in g]} for i,g in grouped.items() if len(g)>1]
  rows=merged
 for r in rows:
  if any(v is None or not str(v).strip() for v in r.values()):raise ValueError((kind,'empty',r))
 write(f'{kind}.tsv',rows,list(rows[0]));report[kind]=len(rows)
checks=[];searches=[]
for own in owners:
 for kind,target in [('CHECK_EVENTS',checks),('SEARCHES',searches)]:
  p=base/f'records_parts/{own}_{kind}.tsv'
  if p.exists():target+=read(p)
primary_check_paths={base/f'records_parts/{own}_CHECK_EVENTS.tsv' for own in owners}
for p in sorted((base/'records_parts').glob('*_CHECK_EVENTS.tsv')):
 if p not in primary_check_paths:checks+=read(p)
if checks:write('CHECK_EVENTS.tsv',checks,list(checks[0]))
# Search tables have common scientific content but historically different column names.
with (base/'SEARCHES.md').open('w') as f:
 f.write('# Recorded literature searches\n\nEvery query below was actually run; its author reports the scope read and the disposition. The authored TSV segments are retained.\n\n')
 for own in owners:
  p=base/f'records_parts/{own}_SEARCHES.tsv'
  if p.exists():
   f.write(f'## {own} reader\n\n')
   for i,r in enumerate(read(p),1):
    f.write(f'### Search {i}\n\n')
    for k,v in r.items():f.write(f'**{k}:** {v}\n\n')
anchors=read(source/'index/ANCHORS_V.tsv');got={r['id'] for r in read(base/'RESULTS_CITED.tsv')}
report['anchor_relations']=len(anchors);report['anchor_result_ids']=len(set(r['our_id'] for r in anchors));report['missing_anchor_ids']=sorted(set(r['our_id'] for r in anchors)-got)
(base/'audit/consolidation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
