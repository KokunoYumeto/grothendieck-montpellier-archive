from pathlib import Path
import csv,json,hashlib,re,collections
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
R=B/'records/patches';H=B.parents[1];S=H/'input/B'
P=H/'editorial_primary';A=H/'recovery_after_outage/editorial_galois/editorial_ii6/primary'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)

lib={r['eid']:r for r in rows(S/'index/LIBRARY.tsv')}
aux={k:(num,page) for k,num,page in re.findall(r'^\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}',(B/'TOME.aux').read_text(),re.M)}
redirect={a['eid']:a['library_number'] for a in rows(B/'records/C2_FINMON_1/LIBRARY_VERIFIED.tsv')}
def number(e):
 row=lib[e]
 if row['library_number']:return row['library_number']
 if row['survivor']in lib:return lib[row['survivor']]['library_number']
 assert e=='E:FINMON:C:trivial-biset-side-H2' and redirect[e]=='608.5'
 return redirect[e]
res=[]
for x in rows(B/'INVENTORY.tsv'):
 eid=x['source_id'];label=x['printed_label']
 if x['source']=='index' and eid in lib and label in aux:
  num,page=aux[label];res.append(dict(eid=eid,library_number=number(eid),tome='TOME_VI_B',label=label,theorem_number=num,page=page))
import sys
assert len(res)==int(sys.argv[1]),len(res)
save(B/'LIBRARY_LINKS.tsv',res)
print(len(res),'links with current labels')

