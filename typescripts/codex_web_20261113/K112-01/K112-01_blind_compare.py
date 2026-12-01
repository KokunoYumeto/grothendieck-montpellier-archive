"""Compare the independent crop readings with the indicated spans of editable page text.

Run from any directory to reproduce the archived first-pass comparison.
With the final pages, the recorded initial lines restore the precise input in
memory and its SHA-256 is verified. Use --current --out OTHER.md to compare
the supplied text as it stands. --pages selects a different page directory.
"""
import argparse
import csv
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

READING_STAGES = {'002': ('fba91aa8edc70235c1cfef1fb864b2f49baa824739bfc8c76f20b4261d78612c',
         'fba91aa8edc70235c1cfef1fb864b2f49baa824739bfc8c76f20b4261d78612c',
         {}),
 '003': ('9aca57d2ba96f047da5d631d64dd1b56c0372d0e6e9a8cb984f3b5f99d79b51c',
         '324114529e813d97abcfd436552daa63732124ce638c8b9739d3a6506229bf61',
         {24: "\\margin{\\(\\flat\\)-isos\\\\ \\(L\\to L'\\)}\n",
          35: '\\deleted{\\mathrm{Lisse}} W^{-1}_{\\unsure{?|\\eta}}\\mathrm{Lisse}_{Z}(A) \\arrow[r] \\& '
              'D_{\\bullet}^{\\mathrm{l.c.}}(B^{\\wedge}_{\\unsure{ab|Ab}})\\\\\n',
          43: 'par \\unsure{ailleurs|Ailleurs}, peut on définir ceci comme \\(M_{\\bullet}\\mapsto M_{\\bullet}^{\\flat}\\)\n',
          50: '\\margin{\\uline{NB} Si \\(A\\) est tot. \\unsure{asph|asph.}, alors \\uline{tout} objet de \\(A^\\wedge_{ab}\\) '
              'est lisse.}\n',
          64: '&\\mathrm{Ext}^{i}_{\\mathbb{Z}}\\left(\\int_A L,\\int_{\\unsure{A|a}} M\\right)\\ \\text{si }A\\text{ asph}\n'}),
 '004': ('18a411608553dbdc9392414502f70cb378b5b7b58cfdc82b282e48de4f71fbe5',
         'e2c1600f632344f69a59f9ccc0fd724140c4963816f7a246a7b1e623cc088472',
         {13: 'D_{lc}^{-}(A^{\\wedge}_{\\unsure{k|h}})\\arrow[r,shift left=.55ex] \\& D_{lc}^{-}(B^{\\wedge}_{k})\\arrow[l,shift '
              'left=.55ex]\n',
          17: '\\uline{NB} On a \\(=\\) \\(D^{-}(A^{\\wedge}_{k})\\to D^{-}(B^{\\wedge}_{k})\\)\n',
          19: 'C) Objets \\uline{lisses} de \\(A^{\\wedge}_{\\unsure{k|K}}\\) (plus gén, ds \\(D^{-}(A^{\\wedge}_{k})\\), mais '
              "c'est moins intéressant)\n",
          22: '\\deleted{\\mathrm{Lisse}_{k}}\\ \\cdot\\ A^{\\unsure{\\wedge}}_{k\\text{-lisse}}\n',
          23: '\\qquad \\unsure{\\mathbf{W}|\\mathbb{W}}\\qquad W_{\\mathrm{lisse}}^{-1}\n',
          32: '\\deleted{\\mathbb{Z}^{(X)}\\times Y\\simeq\\mathbb{Z}}\n',
          49: "\\unsure{L'|\\vDash}\\,H_{\\bullet}(L\\mid A_{/a})\n"}),
 '005': ('c71ec43ee9097b575e895b105b347cbe27f4a6ab442519938b0868d1d75c1d94',
         'aeeb8cd48a9e7dc5a436b8cfab23dc1d73ea80e9d8fc274f483c2aeefb2ece88',
         {96: '\\& \\displaystyle\\bigoplus_{i,\\alpha,\\beta}\n',
          99: 'b\\unsure{\\mapsto|\\vdash} M_{i,\\beta}^{(b)} \\& \\& L_i(b_\\beta)^{(a_\\alpha)}\n',
          104: 'k^{(a_{\\unsure{\\alpha|a}})}\\ast\n',
          105: '\\bigl[\\underbrace{a\\mapsto\\bigl(L_i^{(a)}\\ast '
               'k^{(b_{\\beta}^{\\unsure{o|\\bullet}})}\\bigr)}_{M_{i\\beta}}\n'})}


def page_bytes(path, scan, current):
    data = path.read_bytes()
    if current:
        return data
    initial_hash, final_hash, first_pass_lines = READING_STAGES[scan]
    digest = hashlib.sha256(data).hexdigest()
    if digest == initial_hash:
        return data
    if digest != final_hash:
        raise ValueError(f'{path.name} differs from both recorded stages. Use --current for an edited file.')
    # The original and final pages have the same line numbering.
    lines = data.decode('utf-8').splitlines(keepends=True)
    for line_no, content in first_pass_lines.items():
        lines[line_no - 1] = content
    first = ''.join(lines).encode('utf-8')
    if hashlib.sha256(first).hexdigest() != initial_hash:
        raise ValueError('Reconstructed first-pass hash does not match')
    return first

def first_choices(s):
    while (i := s.find(r'\unsure{')) >= 0:
        start = i + len(r'\unsure{')
        level = 1
        stop = start
        while stop < len(s) and level:
            if s[stop] == '{' and s[stop-1] != '\\':
                level += 1
            if s[stop] == '}' and s[stop-1] != '\\':
                level -= 1
            stop += 1
        if level:
            raise ValueError('Incomplete uncertainty in selected lines')
        value = s[start:stop-1].split('|')[0]
        s = s[:i] + value + s[stop:]
    return s

def normalized(s):
    s = first_choices(s).replace(r'\!', '').replace(r'\,', '')
    s = re.sub(r'\\begin\{tikzcd\}\[[^\]]*\]', '', s)
    s = re.sub(r'\\arrow\[[^\]]*\]', '', s)
    # Styling, formula delimiters and grouping are checked visually in the audit.
    s = re.sub(r'\\(?:mathrm|mathbf|mathbb|mathscr|mathcal|underline|uline|deleted|inserted|text|displaystyle|left|right|bigl|bigr|quad|,|!)(?![A-Za-z])', '', s)
    s = s.replace(r'\to ',r'\longrightarrow ').replace(r'\to'+'\\',r'\longrightarrow'+'\\')
    s = s.replace(r'\(', '').replace(r'\)', '').replace('$','')
    s = re.sub(r'\\(?:longrightarrow|rightarrow|to)(?![A-Za-z])','→',s)
    s = re.sub(r'\\(?:longmapsto|mapsto)(?![A-Za-z])','↦',s)
    s = re.sub(r'\\(?:bullet)(?![A-Za-z])','•',s)
    return re.sub(r'[\s{}]','',s)

def escaped(s):
    return s.replace('|',r'\|').replace('\n',' ')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pages',type=Path,default=ROOT/'pages')
    parser.add_argument('--out',type=Path,default=ROOT/'K112-01_blind_compare.md')
    parser.add_argument('--scan',type=int,help='Report only a single scan')
    parser.add_argument('--current',action='store_true',help='Compare the supplied text without restoring first-pass readings')
    args=parser.parse_args()
    with (ROOT/'K112-01_blind.tsv').open(encoding='utf-8-sig',newline='') as f:
        blind=list(csv.DictReader(f,delimiter='\t'))
    with (ROOT/'K112-01_blind_loci.tsv').open(encoding='utf-8-sig',newline='') as f:
        loci={ (r['scan'],r['place']):r for r in csv.DictReader(f,delimiter='\t') }
    lines=['# Blind crop readings compared with the page files','',
           'The reading column in the blind TSV was recorded from the images before reopening the corresponding page. Each ∥ separates independently readable portions of one place. The script checks those portions against the indicated lines of the page file, using the first choice at an uncertainty. It ignores TeX grouping, spacing and font wrappers. The audit records visual differences in letterforms, confidence and line geometry, which string matching cannot test.','']
    for scan in sorted({b['scan'] for b in blind}):
        if args.scan is not None and int(scan)!=args.scan: continue
        path=args.pages/f'K112-01_112_scan{scan}.tex'
        data=page_bytes(path,scan,args.current)
        page=data.decode('utf-8-sig').splitlines()
        lines+=['## Scan '+scan,'',f'Compared file SHA-256 \x60{hashlib.sha256(data).hexdigest()}\x60.','',
                '| Place | File lines | Blind spans missing from first-choice text | Page text at that place |','|---|---|---|---|']
        differences=0
        checked=0
        for row in (r for r in blind if r['scan']==scan):
            locus=loci[(scan,row['place'])]
            lo,hi=map(int,(locus['from'],locus['through']))
            source=' '.join(page[lo-1:hi])
            clean=normalized(source)
            missing=[p.strip() for p in row['what_the_crop_shows'].split('∥') if normalized(p.strip()) not in clean]
            checked+=1
            if missing:
                differences+=1
                lines.append(f"| {row['place']} | {lo}–{hi} | "+escaped(' ∥ '.join(missing))+' | '+escaped(source)+' |')
        if not differences: lines.append('| No lexical difference | | | |')
        lines+=['',f'{checked} places compared. {differences} places have a lexical or encoding difference.','']
    args.out.write_text('\n'.join(lines)+'\n',encoding='utf-8')
if __name__=='__main__':
    main()

