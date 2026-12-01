"""Reproduce the indexed comparison of the prior blind readings with the page text."""
from pathlib import Path
from collections import Counter
import csv
import runpy

base = Path(__file__).resolve().parent
ident = 'K122-01'
def read_table(name):
    with (base / name).open(encoding='utf-8',newline='') as source:
        return list(csv.DictReader(source,delimiter='\t'))
def esc(value):
    return value.replace('|',r'\|').replace('\n',' ')
def norm(value):
    return ' '.join(value.split())
def main():
    rows=sorted(read_table(ident+'_blind.tsv'),key=lambda r:int(r['scan']))
    key={(r['scan'],r['place']): r for r in read_table(ident+'_blind_key.tsv')}
    lines=['# Blind readings against the page files','',
           'The blind column was entered from the enlarged images before the page text was opened. The key identifies the corresponding excerpt in the first pass and the reading settled on the image. Re-running the comparison locates each settled excerpt in the current page or reconstructs its earlier wording from the recorded witness substitutions. A difference counts distinct literal spellings or TeX encodings, including cases where the source confirmed the original page text.','',
           '| Scan | Place | First pass | Blind reading | Decision on the image |',
           '|---|---|---|---|---|']
    pages={}; frozen={}; changes=Counter(); unresolved=[]
    wit=base/(ident+'_witness.tsv')
    wrows=read_table(wit.name) if wit.exists() else []
    restore = runpy.run_path(str(base/(ident+'_witness_check.py')))['restore'] if wrows else None
    for row in rows:
        page=row['scan']; place=row['place']
        r=key[page,place]; ink=row['what_the_crop_shows']; start=r['initial_page_excerpt']; end=r['settled_page_excerpt']
        if page not in pages:
            pagefile=base/'pages'/f'{ident}_122_scan{page}.tex'
            data=pagefile.read_bytes()
            pages[page]=norm(data.decode('utf8'))
            witnesses=[w for w in wrows if w['scan']==page]
            if witnesses and 'final_byte_offset' in witnesses[0]:
                frozen[page]=norm(restore(data,witnesses).decode('utf8'))
            else:
                frozen[page]=pages[page]
        if norm(end) not in pages[page] and norm(end) not in frozen[page]:
            unresolved.append(f'{page}, {place}')
        if ink!=start:
            changes[page]+=1
            lines.append('| '+' | '.join((page,esc(place),chr(96)+esc(start)+chr(96),chr(96)+esc(ink)+chr(96),esc(r['decision_on_ink'])))+' |')
    lines+=['','Compared '+str(len(rows))+' places on '+str(len(pages))+' scans. Differences: '+str(sum(changes.values()))+'.',
            '', 'Differences by scan: '+(', '.join(f'{k} ({v})' for k,v in sorted(changes.items())) or 'none')+'.',
            '', 'Settled excerpts absent from the pages after allowing for recorded witness substitutions: '+(', '.join(unresolved) or 'none')+'.']
    if wrows and all('final_byte_offset' in w for w in wrows):
        lines+=['', 'The later witness check settled W−T on scan 7 and isom on 13. It added suppose to peut on 15. The complete occurrence-level decisions are in the [witness table]('+ident+'_doubts.md#witness-check).']
    (base/(ident+'_blind_compare.md')).write_text('\n'.join(lines)+'\n',encoding='utf-8')
    if unresolved:raise SystemExit('Unmatched settled excerpts: '+', '.join(unresolved))
if __name__=='__main__':main()

