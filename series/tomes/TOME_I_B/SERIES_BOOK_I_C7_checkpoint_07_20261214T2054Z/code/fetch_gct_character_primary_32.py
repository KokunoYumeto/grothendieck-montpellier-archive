#!/usr/bin/env python3
"""Fetch the identified primary version for literature placement, outside the ZIP."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import urllib.request,json
ROOT=Path('/workspace/scratch/318630248380')
W=ROOT/'work/gct_character_kernel_primary_32';W.mkdir(parents=True,exist_ok=True)
R=ROOT/'SERIES_BOOK_I/TOME_I_B/records'
def fetch(kind):
    url='https://arxiv.org/'+kind+'/2610.07929v2'
    row={'url':url,'kind':kind,'started_at_utc':datetime.now(timezone.utc).isoformat()}
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=20) as response:
            data=response.read();row.update(status=response.status,final_url=response.url,content_type=response.headers.get('Content-Type'))
        path=W/('Sarkar_2610_07929v2.'+kind);assert not path.exists()
        path.write_bytes(data);row.update(path=str(path),bytes=len(data),sha256=sha256(data).hexdigest())
        if kind=='pdf':
            assert data.startswith(b'%PDF')
            import fitz
            doc=fitz.open(path);row['pages']=len(doc)
            text=''.join('\n===== PDF PAGE '+str(i+1)+' =====\n'+page.get_text(sort=True) for i,page in enumerate(doc))
            textpath=W/'Sarkar_2610_07929v2_pdf.txt';textpath.write_text(text)
            row.update(text_path=str(textpath),text_sha256=sha256(textpath.read_bytes()).hexdigest())
        row['success']=True
    except Exception as e:row.update(success=False,error=type(e).__name__+': '+str(e))
    row['finished_at_utc']=datetime.now(timezone.utc).isoformat();return row
with ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(fetch,['pdf','html']))
out=R/'GCT_CHARACTER_KERNEL_PRIMARY_ACQUISITION_32.json';assert not out.exists()
out.write_text(json.dumps({'acquisition_only':True,'sources':rows,'primary_text_already_read_through_web':'arXiv HTML v2, Lemma1.4 and section6.1–6.4; download does not itself establish reading'},ensure_ascii=False,indent=2)+'\n')
print(json.dumps(rows,ensure_ascii=False,indent=2))
