"""Reproduce the crop-to-page comparison. Run with Python 3 from any directory."""
from pathlib import Path
import csv
import re
root=Path(__file__).resolve().parent
prefix='K156-2-02_'
def rows(name):
    with (root/(prefix+name)).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE))
def esc(s):
    return s.replace('|',r'\|')
def norm(s):
    # Compare visible letters and signs. Leave indices, primes, endpoints, punctuation and cancellation contents intact.
    for _ in range(12):
        t=re.sub(r'\\unsure\{((?:[^{}]|\{[^{}]*\})*)\}',lambda m:m[1].split('|')[0],s)
        if t==s: break
        s=t
    s=s.replace(r'\longrightarrow',r'\to').replace(r'\leq',r'\le').replace(r'\nearrow','↗').replace(r'\lbrace',r'\{').replace(r'\rbrace',r'\}')
    s=s.replace(r'\{','⦃').replace(r'\}','⦄').replace(r'\[','').replace(r'\]','')
    s=re.sub(r'\\(?:cotefile|scanpage|begin|end)\{[^{}]+\}','',s)
    s=re.sub(r'\\(?:deleted|inserted|uline|uuline|text|operatorname|mathpunct|mathrm|mathrel|margin|qquad|quad)\b','',s)
    s=re.sub(r'\\[,;! ]','',s)
    return re.sub(r'\s|[{}$&]','',s)

def frozen_text(scan):
    page=next((root/'pages').glob(f'*scan{int(scan):03}.tex'))
    s=page.read_text(encoding='utf-8-sig')
    if (root/(prefix+'witness_changes.tsv')).exists():
        for r in reversed(rows('witness_changes.tsv')):
            if r['scan']!=scan:continue
            i=int(r['final_offset'])
            if s[i:i+len(r['final'])]!=r['final']:raise ValueError((scan,i,'witness span'))
            s=s[:i]+r['frozen']+s[i+len(r['final']):]
    return s
def main():
    aligned={(r['scan'],r['place']):r for r in rows('blind_alignment.tsv')}
    blind=rows('blind.tsv')
    if len(blind)!=len({(r['scan'],r['place']) for r in blind}):raise ValueError('duplicate crop row')
    scans={r['scan'] for r in blind}
    pages={n:norm(frozen_text(n)) for n in scans}
    lines=['# Blind readings compared with the nine scans','',
        f'The independent crop list contains {len(blind)} entries. The table gives all passages requiring reconciliation, including punctuation, layers of cancellation and layout. The first-pass column preserves the initial local excerpt. The last column gives the decision on the ink. The other crop readings match the audited text after typographic commands and spacing are removed.','',
        'The comparison uses the audit freeze. When witness decisions have been applied, the script first reverses their recorded spans in memory.','','| Scan | Place | Blind reading | First pass | Audit freeze | Resolution on the crop |','|---:|---|---|---|---|---|']
    for r in blind:
        n,place,reading=r.values()
        a=aligned.get((n,place))
        anchor=reading if a is None else a['page_audited'] or a['page_first']
        if norm(anchor) not in pages[n]:raise ValueError((n,place,anchor))
        if a:
            lines.append('| '+' | '.join(esc(t) for t in (n,place,reading,a['page_first'],anchor,a['crop_resolution']))+' |')
    if set(aligned)-{(r['scan'],r['place']) for r in blind}:raise ValueError('unmatched alignment')
    lines+=['',f'{len(aligned)} passages have explicit alignments. All {len(blind)} audited anchors were found.']
    (root/(prefix+'blind_compare.md')).write_text('\n'.join(lines)+'\n',encoding='utf-8')
if __name__=='__main__':main()
