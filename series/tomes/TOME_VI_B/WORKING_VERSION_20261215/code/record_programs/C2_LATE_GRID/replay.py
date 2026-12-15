"""11 December 2026 UTC. GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
Replay unchanged JS after space normalization, adding only a text() console binding where required.
"""
from pathlib import Path
import json,subprocess,datetime,hashlib
D=Path(__file__).resolve().parent
source=D.parents[3]/'input/new/txt'
print(datetime.datetime.now(datetime.timezone.utc),subprocess.check_output(['node','-v'],text=True).strip())
for pat,lo,hi,expected,name in [('02*Proof*',3399,3443,3447,'grid44'),('02*Proof*',3453,3497,None,'negative44'),('05*registre*',865,943,947,'sa48')]:
 f=next(source.glob(pat));lines=f.read_text().splitlines()
 js='\n'.join(t.replace('\xa0',' ') for t in lines[lo-1:hi] if t.strip())+'\n'
 if name!='sa48':js='const text = x => console.log(JSON.stringify(x));\n'+js
 path=D/(name+'.js');path.write_text(js)
 proc=subprocess.run(['node',path],text=True,capture_output=True)
 print(f.name,lo,hi,'sha256',hashlib.sha256(path.read_bytes()).hexdigest())
 if expected:
  assert proc.returncode==0,proc.stderr
  out=json.loads(proc.stdout)
  assert out==json.loads(lines[expected-1])
  (D/(name+'.json')).write_text(proc.stdout)
  print('PASS',proc.stdout.rstrip())
 else:
  assert proc.returncode!=0 and 'Error: corner' in proc.stderr
  print('Expected failure',next(k for k in proc.stderr.splitlines() if k.startswith('Error:')))
