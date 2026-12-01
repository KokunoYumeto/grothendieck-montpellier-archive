"""Compare crop readings with their aligned first-pass and current page passages."""
import csv
import difflib
import re
from pathlib import Path

BASE=Path(__file__).resolve().parent
ID='K131-01'
def rows(name):
    p=BASE/f'{ID}_{name}.tsv'
    if not p.exists():return []
    with p.open(encoding='utf8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def stripgroup(s,i):
    j=i+1; depth=1
    while j<len(s) and depth:
        if s[j]=='\\':j+=2;continue
        depth+=int(s[j]=='{')-int(s[j]=='}');j+=1
    return s[i+1:j-1],j
def normal(s):
    out=[]; i=0
    while i<len(s):
        if s[i]=='%':
            if 'archive sheet number:' in s[i:]:out.append(s[i+1:])
            break
        if s[i]!='\\':
            if s[i] not in '$ {}~':out.append(s[i])
            i+=1;continue
        m=re.match(r'\\([A-Za-z]+)',s[i:])
        if not m:
            if s[i:i+2] in [r'\{',r'\}']:out.append(s[i+1])
            i+=2;continue
        cmd=m[1]; i+=len(m[0]);here=i
        if i<len(s) and s[i]=='{' and cmd in {'unsure','deleted','inserted','margin','uline','uuline','handwritten','text','mathrm','operatorname','textcircled','textsuperscript'}:
            v,i=stripgroup(s,i)
            if cmd=='unsure':v=v.split('|',1)[0]
            out.append(normal(v));continue
        aliases={'longrightarrow':'→','rightarrow':'→','to':'→','longleftarrow':'←','leftarrow':'←','ne':'≠','neq':'≠','leq':'≤','geq':'≥','in':'∈','circ':'°','ldots':'…','dots':'…','times':'×','subset':'⊂','subseteq':'⊆','cap':'∩','cup':'∪','sim':'∼','widehat':'hat','scriptsize':'','limits':'','quad':'','qquad':''}
        out.append(aliases.get(cmd,'\\'+cmd+' '))
    return ''.join(out).replace(' ','').replace('^°','°').replace("’","'").replace("``",'“').replace("''",'”')
def closest(v,lines):
    needle=normal(v); assert needle, v
    best=(-1,0,'')
    for ln,line in enumerate(lines,1):
        line=normal(line)
        at=line.find(needle)
        if at!=-1:return 1,ln,line[at:at+len(needle)]
        if not line:continue
        blocks=difflib.SequenceMatcher(None,needle,line,autojunk=False).get_matching_blocks()
        block=max(blocks,key=lambda b:b.size)
        start=max(0,block.b-block.a); k=len(needle)
        end=min(len(line),start+k)
        for da in (-2,0,2):
            for db in (-2,0,2):
                a=max(0,start+da);b=min(len(line),end+db)
                if b<=a:continue
                q=line[a:b];score=difflib.SequenceMatcher(None,needle,q,autojunk=False).ratio()
                if score>best[0]:best=(score,ln,q)
    return best
def esc(v):return v.replace('|',r'\|').replace('\n',' ')
def current(n):return (BASE/'pages'/f'{ID}_131_scan{n:03d}.tex').read_text(encoding='utf8').splitlines()
def make_report():
    blind=rows('blind'); historical={(r['scan'],r['place']):r for r in rows('blind_baseline')}
    decisions={(r['scan'],r['place']):r['result'] for r in rows('blind_decisions')}
    lines=['# Blind readings compared with the page files','','The blind TSV records readings made from the ink before the page file was reopened. The alignment TSV retains the first-pass excerpt and line for each comparison. Manually located passages are shown in their original TeX. Other excerpts are normalized. ∅ denotes that no label was written in the first pass. Formatting, math delimiters and equivalent LaTeX arrow names are ignored. Accents, case, primes, indices, punctuation and arrow direction remain significant. Only the leading reading of a doubt is compared. The decision column records the reinspection before the witness check. The last column compares the blind string with the final page near the aligned line. It does not test the placement of a deletion or insertion. The audit records those placements. Subsequent witness decisions appear by line and crop in the doubts file.','','| Scan and crop | First-pass line and reading | Blind reading | Result on reinspection | Current page |','|---|---|---|---|---|']
    count=0
    for r in blind:
        key=(r['scan'],r['place'])
        if key not in historical:continue
        old=historical[key]; match=normal(r['what the crop shows']); n=int(r['scan'])
        arr=current(n);idx=int(old['line'])-1
        local=[normal(s) for s in arr[max(0,idx-1):idx+2]]
        live=any(match in line for line in local)
        if r['place']=='section title boundary':live=r['what the crop shows'] in arr[idx]
        first=old['first-pass excerpt']==match
        if first and live and key not in decisions:continue
        count+=1
        lines.append(f"| {n} · {esc(r['place'])} | {idx+1} · {esc(old.get('original text') or old['first-pass excerpt'])} | {esc(r['what the crop shows'])} | {esc(decisions.get(key,'Pending crop decision'))} | {'blind string occurs locally' if live else 'local text differs'} |")
    lines+=['',f'{len(historical)} aligned crop readings. {count} rows are shown, including disagreements of text, layout or qualification.']
    (BASE/f'{ID}_blind_compare.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
if __name__=='__main__':make_report()
