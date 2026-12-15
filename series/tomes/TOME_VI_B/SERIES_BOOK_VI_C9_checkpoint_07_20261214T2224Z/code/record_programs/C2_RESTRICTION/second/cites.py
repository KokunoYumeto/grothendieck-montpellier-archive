"""Inspect primary page targets of the mathematical audit. No paper text is retained.
GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
"""
from urllib.request import urlopen
import concurrent.futures as cf,subprocess,hashlib,re,sys,json
from pathlib import Path
urls={
'Cisinski2009LocallyConstant':('https://www.math.univ-toulouse.fr/~dcisinsk/lcmodcat3.pdf',r'(Corollary 3.8|Proposition 3.10|Corollary 3.11|Theorem 3.13|3.13\.|3.10\.)'),
'Groth2012v2':('https://arxiv.org/pdf/1112.3840v2',r'Theorem 1.34'),
'NunesWk27':('https://link.springer.com/content/pdf/10.1007/s10485-026-09887-7.pdf',r'Remark 6.16'),
'ZhangWk27':('https://arxiv.org/pdf/2609.18617v2',r'Proposition 2.5|Example 3.3|Theorem 5.1')}
def read(k):
 url,pattern=urls[k]
 try:
  data=urlopen(url,timeout=19).read()
  sha=hashlib.sha256(data).hexdigest()
  pages=subprocess.run(['pdftotext','-','-'],input=data,capture_output=True,check=True).stdout.decode().split('\f')
  loc=[]
  for i,p in enumerate(pages):
   text=' '.join(p.split())
   for m in re.finditer(pattern,text,flags=re.IGNORECASE):
    print(k,i+1,text[m.start():m.start()+410])
    loc.append(i+1)
  return {'key':k,'url':url,'sha256':sha,'pdf_pages':sorted(set(loc))}
 except Exception as e:return {'key':k,'url':url,'exception':str(e)}
if __name__=='__main__':
 data=list(cf.ThreadPoolExecutor(4).map(read,urls))
 Path(__file__).with_name('sources.json').write_text(json.dumps(data,indent=2)+'\n')
 print(data)
