"""Recover a library number from the actual public chapter if missing from the crosswalk."""
from urllib.request import urlopen
import concurrent.futures,re,hashlib
from html.parser import HTMLParser
base='https://kokunoyumeto.github.io/results-library/'
def scan(s):
 try:
  d=urlopen(base+s,timeout=15).read()
  t=d.decode()
  print(s,hashlib.sha256(d).hexdigest(),len(t),t[:120])
  for m in list(re.finditer(r'trivial-biset-side-h2|finmon.cp2|cancelling a trivial action|cancelling a trivially acting',t,flags=re.I))[:2]:print(t[m.start()-210:m.start()+260])
 except Exception as e: print(s,e)
if __name__=='__main__':
 list(concurrent.futures.ThreadPoolExecutor(4).map(scan,['','c/0593/index.html','c/0592/index.html','search.json','search-index.json']))
