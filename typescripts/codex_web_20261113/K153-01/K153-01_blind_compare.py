"""Collate the independent crop readings with the indicated first-pass page lines.
Run with no arguments to regenerate the report. --capture N reads the page file
before any edit, using the working folder's per-page line selections.
"""
from pathlib import Path
import csv, re, sys, hashlib

out = Path(__file__).resolve().parent
key = 'K153-01'
log = out / (key+'_blind_alignment.tsv')
fields = ['scan','place','line','first_excerpt','first_line','page_sha256','settlement']

def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def primary(text):
    text = re.sub(r'\\le(?![A-Za-z])',lambda _:r'\leq',text)
    tag = r'\unsure{'
    while tag in text:
        i = text.rfind(tag)
        j = i + len(tag)
        depth = 1
        while depth and j < len(text):
            depth += (text[j]=='{') - (text[j]=='}')
            j += 1
        text = text[:i] + text[i+len(tag):j-1].split('|')[0] + text[j:]
    text = re.sub(r'\\(?:quad|qquad|left|right|text|displaystyle|big[lrg]?)\b','',text)
    text = text.replace('\\ ', '').replace(r'\dfrac',r'\frac').replace(r'\longmapsto',r'\mapsto').replace(r'\longrightarrow',r'\to')
    return re.sub(r'[\s~{}$]','',text).replace('&','').replace(r'\,','').replace(r'\;','')

blind = rows(out / (key+'_blind.tsv'))
if len(sys.argv)>1 and sys.argv[1]=='--capture':
    n = int(sys.argv[2])
    page = out/'pages'/f'{key}_153_scan{n:03}.tex'
    lines = page.read_text(encoding='utf-8-sig').splitlines()
    spec = rows(out.parent/f'collate{n:03}.tsv')
    places = [r for r in blind if int(r['scan'])==n]
    if len(places)!=len(spec): raise ValueError(f'{len(places)} readings and {len(spec)} selections')
    captured = []
    for r,s in zip(places,spec):
        line_no = int(s['line'])
        line = lines[line_no-1]
        excerpt = s['excerpt'] or r['what_the_crop_shows']
        if excerpt != '∅' and primary(excerpt) not in primary(line):
            raise ValueError(f"scan {n} line {line_no} / {r['place']}: {excerpt} absent from {line}")
        captured.append([n,r['place'],line_no,excerpt,line,hashlib.sha256(page.read_bytes()).hexdigest(),s['settlement']])
    existing = rows(log) if log.exists() else []
    if any(int(r['scan'])==n for r in existing): raise ValueError('page already captured')
    with log.open('a',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        if not existing: w.writerow(fields)
        w.writerows(captured)

lookup = {(r['scan'],r['place']):r for r in blind}
items = rows(log)
def cell(s): return s.replace('|','&#124;').replace('\n',' ')
parts=['# Blind collation','',
       'Each first-pass line was captured against its page file before the audit edits. The alignment TSV gives the line and that page’s digest. The comparison uses primary readings, disregarding TeX spacing and delimiters. Changes in confidence and other full-page corrections are in the audit.','',
       '| Scan | Place | First pass | Independent crop reading | Settlement on the scan |','|---|---|---|---|---|']
diffs=0
for r in items:
    b=lookup[r['scan'],r['place']]['what_the_crop_shows']
    if r['first_excerpt'] != '∅' and primary(r['first_excerpt']) not in primary(r['first_line']): raise ValueError('lost source alignment')
    if primary(b)!=primary(r['first_excerpt']):
        parts.append('| '+' | '.join(map(cell,[r['scan'],r['place'],'\x60'+r['first_excerpt']+'\x60','\x60'+b+'\x60',r['settlement']]))+' |')
        diffs+=1
parts += ['',f'{len(items)} aligned places. {diffs} differences before settlement.']
if 'witness check done' in (out/'progress.log').read_text(encoding='utf-8'):
    parts += ['', '## Later readings at disputed places', '',
              'The table above records the second reading in chronological order. Before the freeze, a closer view of the raised adjective on scan 6 settled monoïde. The subsequent witness comparison settled the live T before élément and the struck F on scan 2. At other disputed places the final alternatives include a comma for the last separator on 2, F(x) without the outer pair on 4, de composition in the first crossed wording on 6, and ses and standards in their respective groups on 8. The doubts file gives the marked reading, the witness and the crop for each.']
(out/(key+'_blind_compare.md')).write_text('\n'.join(parts)+'\n',encoding='utf-8')
print(f'{len(items)} aligned places, {diffs} differences.')
