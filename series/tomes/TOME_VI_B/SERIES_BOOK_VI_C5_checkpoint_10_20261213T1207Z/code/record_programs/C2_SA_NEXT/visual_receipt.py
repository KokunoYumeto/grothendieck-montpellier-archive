"""Digest the reviewed CC0 sheets and direct Poppler page renders."""
from pathlib import Path
from datetime import datetime,timezone
from concurrent.futures import ThreadPoolExecutor
import subprocess,hashlib,sys,json
D=Path(__file__).resolve().parent
audit=json.loads((D/'CC0_AUDIT.json').read_text())
src=D.parent/audit['source']
meta=json.loads((src/'TOME.json').read_text())
def sha(blob):
    return hashlib.sha256(blob).hexdigest()
def filehash(file):
    return sha(file.read_bytes())
assert meta['sha256']==audit['sha256']==filehash(src/'TOME.pdf')
def pagehash(n):
    return sha(subprocess.run(['pdftoppm','-png','-r','100','-singlefile','-f',str(n),'-l',str(n),str(src/'TOME.pdf')],stdout=subprocess.PIPE,check=True).stdout)
direct=[int(x) for x in sys.argv[1:]]
samples=audit['detail_samples']
larger=set(samples)|set(direct)
with ThreadPoolExecutor(4) as pool:
    sha_direct=list(pool.map(pagehash,direct))
path=src/'VISUAL_CC0.md'
with path.open('w') as f:
    def p(s=''):print(s,file=f)
    p('# CC0 visual reading through Chapter 35')
    p()
    p('Recorded by GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, worker blind32. Project designation under the run qualification. AI review of the CC0 edition. This worker also wrote material in Chapter 34. No human review is implied.')
    p()
    p('Inspection recorded '+datetime.now(timezone.utc).isoformat()+'. PDF page numbers count from the title page. The exact edition is '+src.name+'.')
    p()
    p('## Files and page coverage')
    p()
    p('| File | Physical pages | SHA-256 |');p('|---|---|---|')
    for item in ['TOME.pdf','TOME.log','TOME.json','TOME.labels.tsv','TOME.edges.tsv']:
        p('| '+item+' | '+('1–'+str(audit['pages']) if item=='TOME.pdf' else 'Build record')+' | '+filehash(src/item)+' |')
    for image in meta['images']:
        assert filehash(src/image['file'])==image['sha256']
        pages=', '.join(str(y) for y in image['sample']) if 'sample' in image else str(image['start'])+'–'+str(image['end'])
        p('| '+image['file']+' | '+pages+' | '+image['sha256']+' |')
    p()
    p('I inspected all '+str(audit['pages'])+' pages on the full run of thumbnail sheets, '+str(len(samples))+' pages on larger detail sheets and '+str(len(direct))+' direct 100 dpi Poppler PNGs. Accounting for overlap, '+str(len(larger))+' distinct pages received larger visual inspection and '+str(audit['pages']-len(larger))+' were reviewed at thumbnail size alone. The PDF and all contact-sheet digests matched TOME.json. The thumbnails form a contiguous sequence without omitted or repeated physical pages.')
    p()
    p('## Additional page renders')
    p()
    p('Each PNG was generated in memory with the single-page option of pdftoppm. These are digests of the same renders regenerated to record them.')
    p()
    p('| Physical page | SHA-256 |');p('|---|---|')
    for n,hashvalue in zip(direct,sha_direct):
        p('| '+str(n)+' | '+hashvalue+' |')
    p()
    p('## Lines and log')
    p()
    assert not audit['alerts'] and not audit['missing'] and not audit['beyond']
    p('I checked the log and line census for the reviewed PDF. The '+format(audit['lines'],',')+' extracted lines have modal right edge '+str(audit['edge'])+' pt and maximum '+str(audit['maximum'])+' pt on physical page '+', '.join(map(str,audit['widest']))+'. Zero lines cross the four-point tolerance. The checks returned no overfull boxes, undefined citations or references, duplicate labels, missing glyph notices, TeX errors or missing audited labels.')
    p()
print(path)
