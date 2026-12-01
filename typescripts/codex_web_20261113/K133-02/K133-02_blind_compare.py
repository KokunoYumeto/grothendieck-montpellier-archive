"""Reproduce the location-bound comparison with the first and current page files.
The first-pass passage at each location is retained in the location table.
Run with Python 3 from any directory.
"""
from pathlib import Path
import csv, re, unicodedata
ROOT=Path(__file__).resolve().parent
ID='K133-02'
def norm(text):
    s=unicodedata.normalize('NFC',text)
    # Ignore purely typographic wrappers and spaces. Preserve letters, accents,
    # signs, indices, exponents, candidates and deletions.
    for macro in ('textit','textsc','textbf','textrm','mathrm','mathit','text','mathbf','emph'):
        s=re.sub(r'\\'+macro+r'(?![a-zA-Z])','',s)
    s=s.replace(r'\,','').replace(r'\;','').replace(r'\!','').replace(r'\:','').replace(r'\quad','').replace(r'\ ','')
    return ''.join(s.split()).replace('{','').replace('}','').replace('$','').replace('~','').replace('&','')
def read(name):
    with (ROOT/(ID+name)).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def code(s): return chr(96)+s.replace('|','\\|').replace('\n',' ')+chr(96)
def main():
    entries=read('_locations.tsv'); observations={(r['scan'],r['place']):r['what_the_crop_shows'] for r in read('_blind.tsv')}
    assert len(entries)==len(observations)
    changes=[]; later=[]
    for r in sorted(entries,key=lambda item:(int(item['scan']),int(item['line1']))):
        s,k=r['scan'],r['place']; b=observations[s,k]
        i,j=int(r['line1']),int(r['line2'])
        page=(ROOT/'pages'/f'{ID}_133_scan{int(s):03}.tex').read_text(encoding='utf-8').splitlines()
        current='\n'.join(page[i-1:j])
        if norm(r['first_reading']) not in norm(r['first_pass_lines']): raise ValueError((s,k,'first passage'))
        delta=norm(r['first_reading'])!=norm(b)
        if delta and r['comparison']!='difference': raise ValueError((s,k,'unlisted difference'))
        if not delta and r['comparison']=='difference': raise ValueError((s,k,'identical readings counted as a difference'))
        if r['comparison']=='difference':
            changes.append('| '+' | '.join([s,k,code(r['first_reading']),code(b),r['settlement'].replace('|','\\|'),r.get('witness_result') or '—'])+' |')
        if current!=r['audited_lines']: later.append((s,i,j))
    result=['# Blind collation','',f'{len(entries)} locations compared in their own page passages. The first reading and the same reader’s subsequent blind crop reading differ at {len(changes)} locations, including differences in certainty and in the TeX used to describe the same marks.','',
    '| Scan | Place | First reading | Blind reading | Settlement on the image | Later witness decision at the same place |','|---|---|---|---|---|---|',*changes]
    if later:
        result+=['','The witness check subsequently modified the following audited source lines. The [witness table](K133-02_doubts.md#witness-check) records the individual decisions, including any other marks on the same lines.','',', '.join(f'{s} line {a}'+(f'–{b}' if b!=a else '') for s,a,b in sorted(set(later),key=lambda v:(int(v[0]),v[1],v[2])))]
    (ROOT/(ID+'_blind_compare.md')).write_text('\n'.join(result)+'\n',encoding='utf-8')
    print(len(entries),'locations;',len(changes),'differences.')
if __name__=='__main__': main()
