#!/usr/bin/env python3
"""Fetch pinned source texts outside the deliverable; never copy originals in it."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import urllib.request, hashlib, json, datetime

base = Path(__file__).resolve().parents[2]
sources = [
 ('ch03_milne_svi.pdf','https://www.jmilne.org/math/xnotes/svi.pdf'),
 ('ch03_deligne82_2003.pdf','https://www.jmilne.org/math/Documents/Deligne82_2003.pdf'),
 ('ch03_demailly2012.pdf','https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf'),
 ('ch03_grauert1960.pdf','https://www.numdam.org/article/PMIHES_1960__5__5_0.pdf'),
 ('ch03_grauert1963_correction.pdf','https://www.numdam.org/article/PMIHES_1963__16__35_0.pdf'),
 ('ch03_serre_gaga1956.pdf','https://www.numdam.org/article/AIF_1956__6__1_0.pdf'),
 ('ch03_ehresmann_kms.pdf','https://www.mat.univie.ac.at/~michor/kmsbookh.pdf'),
 ('ch03_fulton_harris.pdf','https://raw.githubusercontent.com/maploon/Math-603-Representation-Theory/master/fulton-harris-representation-theory.pdf'),
 ('ch03_demailly2012_author.pdf','https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf'),
]
def get(pair):
 name,url=pair
 p=base/'tmp_sources'/name
 try:
  if not p.exists(): p.write_bytes(urllib.request.urlopen(url,timeout=60).read())
  return {'path':str(p.relative_to(base)),'url':url,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
 except Exception as e:
  return {'path':str(p.relative_to(base)),'url':url,'error':str(e)}
with ThreadPoolExecutor(max_workers=7) as pool:
 rows=list(pool.map(get,sources))
receipt={'downloaded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sources':rows,'reading_status':'Download only; exact opened scopes recorded separately.'}
(base/'tmp_sources/ch03_ks_classical_fetch_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
