from c2_stage import *
from difflib import SequenceMatcher
A=doc(3);src=Path('input/pog')
g=(src/'G.tex').read_text().splitlines()
data={v['eid']:v for v in read('input/B/index/ENTRIES_TOME.tsv')}
index={v['source_id']:v for v in read('b/INVENTORY.tsv') if v['source']=='index'}
AG={v['id']:v for v in json.loads((src/'AG_results.json').read_text())}
po={v['id']:v for v in csv.DictReader(open(src/'POLES_results.csv'))}
place={k:(co,why) for k,co,why in [l.split('|') for l in A.split('POG41 · placement.txt\n')[1].split('POG41 · scope.txt')[0].strip().splitlines()]}
M=[]
for line in A.splitlines():
 if line.startswith('E:POLES:G.') and '|' in line:
  e,lab,number,status,span=line.split('|')
  v=data[e];key=e.split(':')[-1];start,end,ps,pe=map(int,re.split('[-/]',span))
  assert flat(' '.join(g[start-1:end]))==flat(v['text']),e
  assert v['statement_at'].endswith(f':{start}-{end}') and v['proof_at'].endswith(f':{ps}-{pe}' if key!='G.25' else ':334-336'),v['proof_at']
  a,b=AG[key],po[key]
  assert status.lower()==a['status'].lower()==b['status'].lower(),(key,status,a['status'],b['status'])
  title=g[start-1].split('}{',3)[-1][:-1]
  body=flat(' '.join(g[start:end-1]))
  for i,t in enumerate([a,b]):
   assert flat(t['statement']).replace(title+'. ',title+' ')==title+' '+body,key
  comps,why=place[key.split('.')[1]]
  assert lab==comps.split()[0],(lab,comps)
  M.append(dict(eid=e,row_id=index[e]['row_id'],label=lab,original_status=status,statement_at=v['statement_at'],proof_at=v['proof_at'],reviewed_span=span,printed_components=comps,comparison=why))
assert len(M)==22
write(r/'MAPPING.tsv',M)
print('verified',len(M))
markers=json.loads((src/'ag_source_inventory.json').read_text())
def norm(u):return re.sub('[^a-zA-Z0-9]','',u.replace('\\mathrm','').replace('\\text','').replace('\\uline','').replace('\\unsure','').replace('\\inserted','').replace('\\deleted',''))
pages={}
for p in Path('input/B/his_french').glob('157-[34]/*tex'):
 t=p.read_text()
 for n in re.findall(r'\\mspage\{(.*?)\}',t):pages.setdefault((p.parent.name,n),[]).append(p)
matches=[]
for m in markers:
 key='157-4' if 'XVI' in m['file'] else '157-3'
 n=m['manuscript_page'];line=m['text'].split('\n')[1]
 k=int(n.split('$')[0])
 if key=='157-3':scan=k+(336 if 'app' in m['file'] else 51 if k<=208 else 50)
 else:scan={1:269,16:290 if '$' in n else 288,17:293,18:294}.get(k,k+276)
 p=Path('input/B/his_french')/key/f"{key}_scan{scan:03}.tex"
 assert p.exists()
 raw=p.read_text()
 # Edited print and archival transcription differ. Compare longest common normalized substring, never infer a quotation from it.
 a=norm(line).lower();b=norm(raw).lower()
 z=SequenceMatcher(None,a,b,autojunk=False).find_longest_match().size
 matches.append(dict(source=m['file'],line=m['line'],page=n,leaf=p.stem,sha256=digest(p),longest_match=z,characters=len(a)))
write(r/'MARKERS.tsv',matches)
print('located',len(matches),'on',len({m['leaf'] for m in matches}),'leaves, text not identical')
