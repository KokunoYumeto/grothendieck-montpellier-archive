from c2_31 import *
import zipfile,io
late=B/'records/C2_LATE'
late.mkdir(exist_ok=True)
v=read(B/'INVENTORY.tsv');d={x['source_id']:x for x in v if x['source']=='index'}
docdig=[];files={};counts=[]
for name,k in [('DOCUMENTS_AFTER_1247','003'),('CLOSING','004')]:
 zipf=Path('input/SERIES_BOOK_VI_'+name+'_20261211.zip')
 h=digest(zipf);f=zipfile.ZipFile(zipf);assert not f.testzip()
 for n in f.namelist():
  if not n.startswith('txt/') or not n.endswith('.txt'):continue
  x=f.read(n);a=x.decode('utf8').replace('\r','').replace('\n\n','\n').replace('\xa0'*8,'\t').replace('\xa0',' ').strip()
  docdig.append(dict(message=k,archive=zipf.name,sha256=h,member=n,member_sha256=hashlib.sha256(x).hexdigest(),size=len(x)))
  files[k,n[4:6]]=a
  if 'INVENTORY.tsv' in n:
   data=list(csv.DictReader(io.StringIO(a),delimiter='\t'))
   print(k,len(data),collections.Counter(y['source']for y in data))
   for y in data:
    if y['source']!='index':continue
    e=y['source_id'];z=d[e];assert z['row_id']==y['row_id']
    counts.append(dict(message=k,row_id=z['row_id'],eid=e,earlier_label=y['printed_label'],earlier_verdict=y['status'],current_label=z['printed_label'],current_verdict=z['status'],state='compare proofs'if z['status']else'pending'))
   print(collections.Counter(y['state'] for y in counts if y['message']==k))
write(late/'DOCUMENTS.tsv',docdig);write(late/'CROSSWALK.tsv',counts)
a=files['004','07']
section=a[a.index('6   Open questions'):a.index('7   Evidence by proof')]
section=section.split('B-01898,')[0];orig=set(re.findall(r'B-\d{5}',section));op={x['row_id']for x in v if x['source']=='index'and x['status'].startswith('open')}
print('open',len(orig),len(op),orig-op,op-orig)
def labels(s):return set(re.findall(r'\\label\{([^}]+)\}',s))
old=labels((B/'chapters/32_cocones.tex').read_text())|labels((B/'chapters/33_slices.tex').read_text())
for k,j in [('003','06'),('004','03')]:
 lab=labels(files[k,j])
 print(k,len(lab),sorted(lab-old)[:30])
print([x['row_id'] for x in counts if x['message']=='004'and x['state']=='pending'][:20])
assert op==orig
write(late/'OPEN_MATCH.tsv',[dict(row_id=i,eid=x['source_id'],label=x['printed_label'],state=x['status'],earlier_record='Closing record §6. Same inventory key. No change of verdict inferred.')for i in sorted(op)for x in v if x['row_id']==i])
typed={x['eid']for x in counts if x['message']=='003'}
assert typed=={x['eid']for x in counts if x['message']=='004'}
for n,q in [('003','06'),('004','03')]:
 print(n,'numbered',len(numbered(files[n,q])))
