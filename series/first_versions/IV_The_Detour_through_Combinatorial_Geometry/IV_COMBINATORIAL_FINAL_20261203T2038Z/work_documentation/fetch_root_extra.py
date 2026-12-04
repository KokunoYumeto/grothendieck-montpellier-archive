import urllib.request,json,hashlib,concurrent.futures,subprocess
from pathlib import Path
root=Path('work/external');root.mkdir(exist_ok=True)
jobs={
 'OpenAIHirsch2026.pdf':'https://raw.githubusercontent.com/openai/math/main/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf',
 'OpenAIHirschScope.md':'https://raw.githubusercontent.com/openai/math/main/lean/docs/380.md',
 'OpenAIHirschReadme.md':'https://raw.githubusercontent.com/openai/math/main/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/README.md',
 'Lev2001.pdf':'https://math.haifa.ac.il/seva/Papers/lineqs.pdf',
}
def fetch(job):
 name,url=job
 try:
  data=urllib.request.urlopen(url,timeout=35).read();p=root/name;p.write_bytes(data)
  if name.endswith('.pdf'):subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],check=True)
  return dict(name=name,url=url,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),ok=True)
 except Exception as e:return dict(name=name,url=url,ok=False,error=str(e))
rows=list(concurrent.futures.ThreadPoolExecutor(4).map(fetch,jobs.items()));(root/'retrieval_extra.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows,indent=2))
