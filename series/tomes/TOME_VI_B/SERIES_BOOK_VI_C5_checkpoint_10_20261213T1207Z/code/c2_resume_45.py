from pathlib import Path
import shutil
B=Path('b')
for t,last,stopped in [('TOME',71,72),('TOME_WITH_HIS_TEXT',70,71)]:
 for ext in ['out','log','aux','toc']:
  shutil.copy2(B/(t+'.'+ext),B/'build/C2'/(t+'.'+str(stopped)+'.interrupted.'+ext))
 shutil.copy2(B/'build/C2'/(t+'.'+str(last)+'.aux'),B/(t+'.aux'))
 shutil.copy2(B/'records/C2_production44'/(t+'.out'),B/(t+'.out'))
 toc=[]
 for line in (B/(t+'.aux')).read_text().splitlines():
  if line.startswith(r'\@writefile{toc}{') and line.endswith('}'):
   toc.append(line[len(r'\@writefile{toc}{'):-1])
 print(t,len(toc),toc[-1][-90:])
 (B/(t+'.toc')).write_text('\n'.join(toc)+'\n')
