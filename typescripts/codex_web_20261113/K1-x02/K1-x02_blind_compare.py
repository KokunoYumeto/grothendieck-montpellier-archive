"""Reproduce the second-reading collation. Run with Python 3."""
from pathlib import Path
import csv
import difflib
import hashlib
import html
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent
PID = 'K1-x02'

def rows(suffix):
    with (ROOT / (PID + suffix)).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))

def glyphs(s):
    """Match glyph sequences without requiring the same editorial wrapper."""
    s = re.sub(r'(?m)^%[^\n]*', '', s)
    pattern = re.compile(r'\\(unsure|deleted|inserted|margin|uline|uuline|text|ensuremath|fbox|boxed|textcircled)\{')
    while True:
        m = pattern.search(s)
        if not m:
            break
        depth = 1
        for end in range(m.end(), len(s)):
            depth += int(s[end] == '{') - int(s[end] == '}')
            if not depth:
                break
        part = s[m.end():end]
        if m[1] == 'unsure' and '|' in part and not part.startswith('|'):
            part = part.split('|', 1)[0]
        s = s[:m.start()] + part + s[end+1:]
    s = re.sub(r'\\(?:begin|end)\{[^}]+\}|\\(?:qquad|quad|left|right)\b|\\[,;!: ]|\\\[|\\\]|\\\\','',s)
    return re.sub(r'[\s{}&$]', '', unicodedata.normalize('NFC', s))

def audited_page(n):
    path = ROOT / 'pages' / f'{PID}_1_scan{n}.tex'
    body = path.read_text(encoding='utf-8')
    log = (ROOT / 'progress.log').read_text(encoding='utf-8')
    if '\nwitness check done ' not in log:
        return body
    # Undo the subsequent witness changes in memory using frozen character offsets.
    table = (ROOT / (PID + '_doubts.md')).read_text(encoding='utf-8').rsplit('\n## Witness check\n', 1)[1]
    result = []
    end_of_previous = shift = 0
    for line in table.splitlines():
        if not line.startswith(f'| {n}, TeX L'):
            continue
        location, original, witness, evidence, decision = line[2:-2].split(' | ')
        if decision == 'unchanged':
            continue
        start, end = map(int, re.search(r'chars (\d+)–(\d+)', location).groups())
        original = html.unescape(re.fullmatch(r'<code>(.*)</code>', original)[1])
        new = html.unescape(re.search(r'<code>(.*)</code>$', decision)[1])
        assert len(original) == end-start, location
        start += shift
        assert body[start:start+len(new)] == new, location
        result.extend([body[end_of_previous:start], original])
        end_of_previous = start + len(new)
        shift += len(new)-len(original)
    result.append(body[end_of_previous:])
    audited = ''.join(result)
    expected = re.search(r'^freeze SHA-256 ([0-9a-f]{64})  pages/'+re.escape(path.name)+r'$', log, re.M)
    assert expected and hashlib.sha256(audited.encode()).hexdigest() == expected[1], path.name
    return audited

def evaluate(scan=None):
    records = rows('_blind.tsv')
    decisions = {(r['scan'], r['place']):r for r in rows('_collation.tsv')}
    pages, result = {}, []
    for r in records:
        n, p, raw = r['scan'], r['place'], r['what the crop shows']
        if scan and int(n) != scan:
            continue
        if n not in pages:
            pages[n] = glyphs(audited_page(n))
        sample, body = glyphs(raw), pages[n]
        old = decisions.get((n, p))
        if old:
            result.append((n,p,raw,old['page reading at collation'],old['decision on ink']))
        elif sample not in body:
            match = difflib.SequenceMatcher(None, sample, body, autojunk=False).find_longest_match()
            at = max(0, match.b-match.a)
            result.append((n,p,raw,body[max(0,at-2):at+len(sample)+3],'compare on crop'))
    return result

def render():
    def code(s):
        return '<code>'+html.escape(s).replace('|', '&#124;')+'</code>'
    def safe(s):
        return s.replace('|', '&#124;').replace('\n',' ')
    blind = rows('_blind.tsv')
    locations = {(r['scan'],r['place']) for r in blind}
    ledger = rows('_collation.tsv')
    extra = [r for r in ledger if (r['scan'],r['place']) not in locations]
    records = evaluate()
    counts = {n:sum(row[0]==n for row in records) for n in sorted({r['scan'] for r in blind})}
    report = [
        '# Blind collation', '',
        'The blind entries were written from the images before each page file was reopened. The comparison disregards typographic spacing and editorial wrappers. It compares the first reading of a doubt mark. The page audit also covers placement, deletion and writing above or below the line.',
        '',
        'The fourth column preserves the page reading at the time of collation. The decisions here belong to the blind audit. The doubts file records any later witness decisions. When run on the final return, this script reconstructs each frozen page in memory and verifies its recorded hash.',
        '',
        f'{len(blind)} blind entries. {len(records)} comparisons received an explicit decision, including differences of encoding or editorial layer. Counts by scan are '+', '.join(f'{n} ({c})' for n,c in counts.items())+'.',
        '', '| Scan | Place | Blind reading | Page reading at collation | Decision on the crop |',
        '|---|---|---|---|---|'
    ]
    for n,p,raw,old,decision in records:
        report.append('| '+' | '.join([n,safe(p),code(raw),code(old),safe(decision)])+' |')
    report.extend(['', '## Additional observations during the page audit', '',
        'These crop decisions were recorded at collation. They have no separately entered blind row under these labels.',
        '', '| Scan | Place | Page reading at collation | Decision on the crop |','|---|---|---|---|'])
    for r in extra:
        report.append('| '+' | '.join([r['scan'],safe(r['place']),code(r['page reading at collation']),safe(r['decision on ink'])])+' |')
    (ROOT / (PID+'_blind_compare.md')).write_text('\n'.join(report)+'\n', encoding='utf-8', newline='\n')

if __name__ == '__main__':
    if len(sys.argv)>1:
        for record in evaluate(int(sys.argv[1])):
            print('\t'.join(record))
    else:
        render()
