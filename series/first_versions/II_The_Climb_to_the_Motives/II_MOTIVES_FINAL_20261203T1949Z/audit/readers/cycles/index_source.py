"""Internal indexing aid. Its raw source extraction is written only to sources_external and must never be packaged."""
from pathlib import Path
import re,json
names=['02_HEIGHTS','03_INCIDENCE','04_SURFACES','07_LOCAL','08_CHOW','09_BRAUER','10_HEIGHTS']
out={}
for name in names:
 p=Path('sources/ours')/('E_IIIA_'+name)/'src/paper.tex';s=p.read_text();sec=0;counter=0;main=0;arr=[]
 for m in re.finditer(r'\\section(\*)?\{|\\begin\{(mainthm|maincor|theorem|proposition|lemma|corollary|definition|example|remark|question)\}',s):
  if m.group(0).startswith('\\section'):
   if not m.group(1):sec+=1;counter=0
   continue
  env=m.group(2);end=s.find('\\end{'+env+'}',m.end());block=s[m.start():end+len(env)+6];label=re.search(r'\\label\{([^}]+)\}',block)
  if env.startswith('main'):main+=1;number=chr(64+main)
  else:counter+=1;number=f'{sec}.{counter}'
  arr.append({'env':env,'number':number,'label':label.group(1) if label else '', 'text':block,'offset':m.start()})
 out[name]=arr
Path('sources_external/cycles/source_statement_inventory.json').write_text(json.dumps(out,indent=2))
for name,arr in out.items():
 print(name,'main',sum(x['env'].startswith('main') for x in arr))
 for x in arr:
  if x['label'] in ['prop-height-three-nodes','lem-height-radical','lem-integral-translation','lem-integral-twotorsion','cor-local-integral-divisor-classification','prop-height-stabilization','lem-height-truncated-log','prop-height-seed','prop-height-stienstra']: print(x['number'],x['label'])
