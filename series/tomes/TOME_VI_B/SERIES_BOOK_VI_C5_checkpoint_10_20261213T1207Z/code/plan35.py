"""Current chapter sequence, printed labels, source assignments and pending groups from the compiled contents and live inventory."""
from pathlib import Path
from collections import defaultdict
import csv,re,json,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
def rows(p):
 with (B/p).open() as f:return list(csv.DictReader(f,delimiter='\t'))
iv=rows('INVENTORY.tsv')
orig=[x for x in iv if x['source'] in ['index','idea']]
ty={x['printed_label']:x for x in rows('SOURCE_TIERS.tsv')}
prn={x['printed_label']:x for x in iv if x['source'] not in ['index','idea']}
aux=(B/'TOME.aux').read_text()
toc=(B/'TOME.toc').read_text()
lst=re.findall(r'^\\contentsline \{(chapter|section)\}\{\\numberline \{([^}]+)\}(.*?)\}\{([0-9]+)\}\{[^{}]*\.(\d+)\}',toc,re.M)
assert len(orig)==4729 and len(lst)>100
labs={m[1]:(m[2],int(m[3]),int(m[4])) for m in re.finditer(r'^\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}.*?\}\{[a-zA-Z@*]+\.(\d+)\}\{',aux,re.M)}
marker='## Chapter order and row assignments from the current editions'
txt=(B/'TOME_PLAN.md').read_text().split('\n'+marker)[0].rstrip()
out=[txt,'',marker,'',datetime.now(timezone.utc).isoformat(),'',
'This list supersedes earlier prospective chapter numbers. Page numbers are those of the public edition. The primary label places each admitted source row once. The inventory records additional components and related proofs. Each by-subject list at the end is a working queue. Membership there carries no decision.','']
done=defaultdict(list);groups=defaultdict(list);untied=[]
for x in orig:
 k=x['source_id']
 if not x['status']:groups['Draft ideas' if x['source']=='idea' else ':'.join(k.split(':')[:2])].append(k);continue
 if x['printed_label'] not in ty:untied.append((x['row_id'],k,x['printed_label'],x['status']));continue
 done[x['printed_label']].append(k+(' (open)' if x['status'].startswith('open') else ''))
missing=set(ty)-set(labs);assert not missing,missing
bucket=defaultdict(list)
for k in sorted(ty,key=lambda n:labs[n][2]):
 num,p,anchor=labs[k]
 j=max(i for i,m in enumerate(lst) if int(m[-1])<=anchor)
 bucket[j].append((num,k,p))
for j,(kind,n,title,p,anchor) in enumerate(lst):
 out+=['',('### ' if kind=='chapter' else '#### ')+n+' '+title+' — p. '+p,'']
 for num,k,p in bucket[j]:
  out.append('- '+num+' · '+k+' · '+prn[k]['row_id']+' · p. '+str(p)+' · '+prn[k]['source_title'].replace('\n',' ')+(' — '+', '.join(done[k]) if done[k] else ''))
if untied:
 out+=['','### Decisions without a separate numbered statement','']+['- '+' · '.join(z) for z in untied]
out+=['','### Remaining original rows by source group','']
for k,ids in sorted(groups.items()):out+=['#### '+k+' ('+str(len(ids))+')','',', '.join(ids),'']
assert sum(map(len,done.values()))+sum(map(len,groups.values()))+len(untied)==4729
assert sum(map(len,bucket.values()))==len(ty)
(B/'TOME_PLAN.md').write_text('\n'.join(out)+'\n')
print(len(lst),len(ty),len(untied),sum(map(len,done.values())),sum(map(len,groups.values())))
