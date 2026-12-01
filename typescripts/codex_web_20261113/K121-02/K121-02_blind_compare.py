"""Compare each sealed crop reading with its identified line(s) in the page source."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREFIX = 'K121-02'
def records(name):
    with (ROOT / (PREFIX + name)).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def first_reading(s):
    # Preserve scripts, indices, primes, arrows, strikes and insertions.
    # Compare the first alternative of a doubt; other alternatives are in the page file.
    key = '\\unsure{'
    while key in s:
        a = s.rfind(key)
        p = a + len(key)
        depth = 1
        for end in range(p, len(s)):
            if s[end] == '{' and s[end-1] != '\\':
                depth += 1
            elif s[end] == '}' and s[end-1] != '\\':
                depth -= 1
            if not depth:
                break
        if depth:
            break
        s = s[:a] + s[p:end].split('|',1)[0] + s[end+1:]
    for a,b in [(r'\qquad',''),(r'\quad',''),(r'\,',''),(r'\;',''),('$',''),(r'\ ',''),
                ('“',chr(34)),('”',chr(34)),(chr(96)*2,chr(34)),("''",chr(34))]:
        s=s.replace(a,b)
    s=re.sub(r'(?<!\\)&','',s)
    s=re.sub(r'(\\(?:bar|hat|tilde|overline|mathbb|mathcal|mathscr|mathfrak))\s*\{(\\[A-Za-z]+|[A-Za-z])\}',r'\1\2',s)
    s=re.sub(r'([_^])\{([A-Za-z0-9*]|\\[A-Za-z]+)\}',r'\1\2',s)
    return re.sub(r'\s+','',s)

def match(ink, region):
    return first_reading(ink) in first_reading(region)

def source_range(lines, span):
    ends = [int(s) for s in span.split('-')]
    return ' '.join(lines[ends[0]-1:ends[-1]])

def render():
    from html import escape
    blind = {(r['scan'],r['place']):r['what the crop shows'] for r in records('_blind.tsv')}
    baseline = records('_blind_lines.tsv')
    answers = {(r['scan'],r['place']):r for r in records('_blind_decisions.tsv')}
    result = ['# Blind reading compared with the page files','',
              'Each row below is a difference between the sealed crop reading and its specified first-pass lines. Spaces, mathematical spacing and the presentation of quotation marks are ignored. Doubts compare by their first candidate. Each location is tested again against the current page. A later witness decision is documented separately in the doubts file.','']
    differences=0
    for row in baseline:
        key=(row['scan'],row['place'])
        ink=blind[key]
        if match(ink,row['first-pass lines']):
            continue
        differences+=1
        lines=(ROOT/'pages'/f'{PREFIX}_121_scan{int(key[0]):03}.tex').read_text(encoding='utf-8').splitlines()
        current=source_range(lines,row['lines'])
        answer=answers.get(key,{'decision':'Open','accepted fragment':''})
        test='present' if answer['accepted fragment'] and match(answer['accepted fragment'],current) else 'see current page'
        result.extend([f'## {int(key[0])} · {key[1]}','',f'Page source line(s) {row["lines"]}. Blind reading <code>{escape(ink)}</code>.', '',
                       answer['decision']+f' Audited fragment <code>{escape(answer["accepted fragment"])}</code> ({test}).',''])
    result.insert(4,f'{len(baseline)} localized comparisons. {differences} first-pass differences.')
    (ROOT/(PREFIX+'_blind_compare.md')).write_text('\n'.join(result)+'\n',encoding='utf-8',newline='\n')
    return differences
if __name__=='__main__':
    print(render())
