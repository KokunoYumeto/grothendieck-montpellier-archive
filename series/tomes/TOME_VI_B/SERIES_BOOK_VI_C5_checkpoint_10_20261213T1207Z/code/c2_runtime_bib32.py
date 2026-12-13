"""Recover unique chapter 32 references from exported tabs and reconcile old keys.
Run in workspace root with d/ symlink to the exported plaintext directory, b/ to tome.
"""
from pathlib import Path
import re,hashlib,json,csv
book=Path('b')
folder=book/'records/C2_32'
master=(book/'TOME_references.bib').read_text()
chapter=(folder/'32_cocones.tex').read_text()
working=next(Path('d').glob('19_*')).read_text().replace('\xa0',' ')
aliases=dict(GHNSA42='GHNRect33',HORRSA42='HackneyRect34',MalSA42='Maltsiniotis2011ExactSquares',
 SchwedeShipleyFB42='SchwedeShipleyMonoidalCoeff30', CisinskiDwyer45='Cisinski1999Dwyer',
 TotalAI47='ExactTotal2026',DKLT47='DKLTLocal',Stacks44Fractions='StacksLeftWk28')
def items(s):
 for a in re.finditer(r'(?m)^@\w+\{([^, \n]+),',s):
  level=1
  for i in range(a.end(),len(s)):
   if s[i]=='{' and s[i-1]!='\\':level+=1
   if s[i]=='}' and s[i-1]!='\\':level-=1
   if level==0:break
  yield a[1],(s.count('\n',0,a.start())+1,'\n'.join(line.rstrip() for line in s[a.start():i+1].splitlines() if line.strip()))
canonical=dict(items(master))
candidate=dict(items(working))
cites={}
reverse={val:key for key,val in aliases.items()}
for m in re.finditer(r'\\cite\w*(?:\[([^\]]*)\])?\{([^\}]+)\}',chapter):
 for k in m[2].split(','):
  k=reverse.get(k.strip(),k.strip())
  if k in candidate or k in aliases or k not in canonical:
   cites.setdefault(k,[]).append((chapter.count('\n',0,m.start())+1,' '.join((m[1] or '').split())))
def make():
 assert all(k in canonical for k in aliases.values())
 with (folder/'aliases.tsv').open('w') as f:
  print('reconstructed_key','current_key',sep='\t',file=f)
  for a,b in aliases.items():print(a,b,sep='\t',file=f)
 with (folder/'bibliography_reconciliation.tsv').open('w') as f:
  print('restored_key','key','working_doc19_line','chapter_cites','original_locators',sep='\t',file=f)
  for k,v in cites.items(): print(k,aliases.get(k,k),candidate.get(k,('See Hexagon 2611.01026v1',))[0],len(v),' | '.join(dict.fromkeys(p[1] for p in v)),sep='\t',file=f)
 out=[]
 for k,v in cites.items():
  if k in aliases: continue
  n,bib=candidate[k]
  bib=bib.replace('keywords={verified}', 'keywords={verified},annotation={Reading documented by the previous session, working document 19, line '+str(n)+r'. For the renewed locator checks see records/C2\_32/bibliography\_reconciliation.tsv and the reading report}')
  if k=='Stacks45':
   bib=bib.replace('title={The Stacks Project}','title={{The Stacks Project}},year={2026}').replace('Tags 00GH, 00H9, 062D','Commutative algebra, homological algebra, and simplicial methods. Individual tags are specified at the uses in the text')
  if k=='FN44': bib=bib.replace('note={Author manuscript','year={2011},note={Author manuscript')
  if k=='CisinskiSA42': bib=bib.replace('pages={317--393}', 'url={https://www.numdam.org/item/BSMF_2010__138_3_317_0/},pages={317--393}')
  if k=='Lazard45': bib=bib.replace('doi={','url={https://www.numdam.org/item/BSMF_1969__97__81_0/},doi={')
  if k=='Cohn45': bib=bib.replace('doi={','url={https://www.maths.ed.ac.uk/~v1ranick/papers/cohnfr.pdf},doi={')
  if k=='BHS44':bib=bib.replace('Stratification and comparison','Stratification and the comparison').replace('doi={','url={https://arxiv.org/abs/2106.16011},doi={')
  if k=='BR44':bib=bib.replace('doi={','url={https://arxiv.org/abs/1010.1488},doi={')
  if k=='Matsuda46':bib=bib.replace('Ry\\^uki','Ryuki').replace('doi={','url={https://www.jstage.jst.go.jp/article/bfsiu1968/9/0/9_0_1/_pdf},doi={')
  if k=='GildenhuysStrebel47':bib=bib.replace('doi={','url={https://doi.org/10.4153/CMB-1981-060-x},doi={')
  if k=='Bass44':bib=bib.replace('keywords={','url={https://doi.org/10.2307/1993294},keywords={')
  if k=='BauesSA42':bib=bib.replace('Hans-Joachim','Hans Joachim')
  if k=='FN44':bib=bib.replace('year={2011},note={Author manuscript','year={2011},doi={10.1007/s13373-011-0009-0},note={Pagination of the author manuscript')
  out.append(bib)
 (folder/'extra.bib').write_text('\n\n'.join(out)+'\n')
 print(len(cites),len(aliases),len(out))
if __name__=='__main__':make()
