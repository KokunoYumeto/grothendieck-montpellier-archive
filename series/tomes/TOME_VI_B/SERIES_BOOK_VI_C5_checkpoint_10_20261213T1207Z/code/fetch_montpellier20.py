from pathlib import Path
import urllib.request,hashlib
d=Path('/tmp/SERIES_BOOK_VI/fence_primary');d.mkdir(exist_ok=True)
for name,url in [('montpellier','https://grothendieck.umontpellier.fr/157-3.pdf')]:
 try:
  with urllib.request.urlopen(url,timeout=60) as response:
   data=response.read()
  print(name,len(data),flush=True)
  if data[:4]==b'%PDF':(d/(name+'.pdf')).write_bytes(data);print(hashlib.sha256(data).hexdigest(),flush=True)
 except Exception as e:print(str(e)[:115])
