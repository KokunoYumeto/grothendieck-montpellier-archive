"""Recheck the recorded blind readings at their manuscript loci. No external dependencies."""
from pathlib import Path
import csv
import difflib
import re

P = 'K156-2-01'
ROOT = Path(__file__).resolve().parent
def table(path):
    with path.open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
def grouped(s,start):
    depth=1;i=start
    while depth and i<len(s):
        if s[i]=='\\' and i+1<len(s) and s[i+1] in '\\{}':i+=2;continue
        depth += (s[i]=='{')-(s[i]=='}')
        i+=1
    return s[start:i-1],i
def flattened(s,live=False,baseline=False):
    """Select the first ink candidate. Keep or omit cancelled forms, and optionally read the display baseline."""
    pat=r'\\(unsure|deleted|underbrace|underset)\{'
    pieces=[];i=0
    while m:=re.search(pat,s[i:]):
        start=i+m.start();pieces.append(s[i:start]);inner,i=grouped(s,i+m.end())
        if m[1]=='unsure': pieces.append(flattened(inner.split('|')[0],live,baseline))
        elif m[1]=='deleted':pieces.append('' if live else flattened(inner,live,baseline))
        elif m[1]=='underset' and baseline and s[i:i+1]=='{':
            top,i=grouped(s,i+1);pieces.append(flattened(top,live,baseline))
        elif m[1]=='underbrace' and baseline and s[i:i+2]=='_{':
            _,i=grouped(s,i+2);pieces.append(flattened(inner,live,baseline))
        else:pieces.append(flattened(inner,live,baseline))
    pieces.append(s[i:])
    return ''.join(pieces)
def canon(s,live=False,baseline=False):
    s=flattened(s,live,baseline)
    s=s.replace(r'\{','⦃').replace(r'\}','⦄').replace(r'\&',' ').replace('\\\\',' ')
    s=re.sub(r'\\(?:inserted|margin|uuline|uline|underline|text|mathrm|mathord|mathrel|quad|qquad|substack)(?![A-Za-z])','',s)
    s=s.replace(r'\,','').replace(r'\!','')
    return re.sub(r'[{}\s$]','',s)
def pick(blind,part):
    target=canon(blind)
    options=[canon(part,l,b) for l in (False,True) for b in (False,True)]
    if any(target and target in q for q in options):return True,blind
    best=(-1,'')
    for s in options:
        matches=difflib.SequenceMatcher(None,target,s,autojunk=False).get_matching_blocks()
        for a,b,n in matches:
            if not n:continue
            start=max(0,b-a);end=min(len(s),start+len(target))
            span=s[start:end];score=difflib.SequenceMatcher(None,target,span,autojunk=False).ratio()
            if score>best[0]:best=(score,span)
    return False,best[1]
def selection(txt,loc):
    nums=[int(i) for i in loc.split('-')]
    return ' '.join(txt.splitlines()[nums[0]-1:nums[-1]])
def code(s):
    return '<code>'+s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('|','&#124;')+'</code>'
def main():
    ins=table(ROOT/f'{P}_blind.tsv'); evidence=table(ROOT/f'{P}_blind_alignment.tsv')
    key={(r['scan'],r['place']):r for r in evidence}
    assert len(ins)==len(key)==len({(r['scan'],r['place']) for r in ins})
    lines=['# Blind readings compared with the page files','',
           'The original TSV entries preserve the words recorded before each page was opened. Four entries labelled supplement record a later crop-only return to a longer passage; they are not counted as first blind trials. The alignment gives the corresponding TeX line or lines and the first-pass comparison. This script checks those locations again in the supplied page files. It compares primary readings, including a separate reading of the live text and of the baseline of a display. It preserves accents, letter case, indices and mathematical operators. The crop decisions in column five are those of the second reading, before the witness. The last column is recalculated from the final page. The Witness check in the doubts file gives the later decisions. These include the unaccented symetrique on scan 9, line 2, and the settled denses on scan 5, line 3. The table also includes differences in scope, abbreviated forms, layout and layers when a literal comparison would hide them.','',
           '| Scan and TeX line | Crop or place | Blind | Reading at the first pass | Crop decision at the second reading | Current match |','|---|---|---|---|---|---|']
    count=0
    for row in ins:
        n,place,blind=(row[k] for k in ('scan','place','what_the_crop_shows'))
        r=key[(n,place)];tex=(ROOT/'pages'/f'{P}_156-2_scan{int(n):03}.tex').read_text('utf-8')
        ok,_=pick(blind,selection(tex,r['lines']))
        if r['decision'] or not ok or r['first_match']!='yes':
            count+=1
            lines.append(f"| {n}, {r['lines']} | {place} | {code(blind)} | {code(r['first_reading'])} | {r['decision']} | "+('yes' if ok else 'see decision')+' |')
    lines.insert(4,f'{len(ins)} blind entries checked. {count} places are itemised below. Remaining entries match at the recorded location on both passes.');lines.insert(5,'')
    (ROOT/f'{P}_blind_compare.md').write_text('\n'.join(lines)+'\n','utf-8',newline='\n')
    print(f'{len(ins)} blind entries. {count} itemised places.')
if __name__=='__main__':main()
