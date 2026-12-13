from pathlib import Path
import json,hashlib,shutil
B=Path.cwd();v=B/'records/finite20'
d=B/'chapters/finite_models.tex';t=d.read_text();assert t.count('index.html#')==26
shutil.copy2('TOME.log',v/'first_pass_unescaped_url.log')
d.write_text(t.replace('index.html#',r'index.html\#'))
p=v/'FINITE_RECEIPT.json';a=json.loads(p.read_text());a['pre_escape_sha256']=a['sha256'];a['sha256']=hashlib.sha256(d.read_bytes()).hexdigest();p.write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
