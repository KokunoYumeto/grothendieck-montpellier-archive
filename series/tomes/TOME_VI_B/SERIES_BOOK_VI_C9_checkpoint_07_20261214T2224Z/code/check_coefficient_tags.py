from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
import hashlib
def check(t):
 u='https://stacks.math.columbia.edu/tag/'+t
 try:
  b=urlopen(u,timeout=12).read()
  print(t,u,len(b),hashlib.sha256(b).hexdigest())
 except Exception as e:print(t,str(e))
with ThreadPoolExecutor(max_workers=3) as e:list(e.map(check,['002P','00DB','01D7']))
