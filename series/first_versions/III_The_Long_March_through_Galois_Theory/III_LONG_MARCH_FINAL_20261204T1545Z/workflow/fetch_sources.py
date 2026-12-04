from concurrent.futures import ThreadPoolExecutor
import urllib.request, hashlib, json
from pathlib import Path
from time import sleep
base=Path(__file__).resolve().parent/'web'
commit='c108c2d9dafc621ea46450418bf107d6d94b440c'
files={s:f'https://raw.githubusercontent.com/KokunoYumeto/grothendieck-longue-marche/{commit}/reader/{s}' for s in [*(f'LM_reader_draft_140-{i}.tex' for i in range(1,5)),'LaLongueMarche_English.tex','READER_SOURCES.md']}
files['tinytex.tar.xz']='https://github.com/rstudio/tinytex-releases/releases/download/v2026.12.04/TinyTeX-1-linux-x86_64-v2026.12.04.tar.xz'
def fetch(entry):
 name,url=entry
 for trial in range(3):
  try:
   data=urllib.request.urlopen(url,timeout=40).read()
   path=base/name
   path.write_bytes(data); print(name,len(data),hashlib.sha256(data).hexdigest(),flush=True);return
  except Exception as e: print(name,repr(e),flush=True)
with ThreadPoolExecutor(max_workers=6) as pool: list(pool.map(fetch,files.items()))
