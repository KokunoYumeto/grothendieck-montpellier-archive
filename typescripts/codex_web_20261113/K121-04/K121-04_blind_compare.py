from pathlib import Path
from difflib import SequenceMatcher
import csv, re, unicodedata, argparse

HERE=Path(__file__).resolve().parent
PREFIX='K121-04'
def texnorm(text):
    text=unicodedata.normalize('NFC',text)
    text=text.replace(r'\{','⦃').replace(r'\}','⦄')
    text=text.replace(r'\textquotedblleft{}','“').replace(r'\textquotedblright{}','”').replace(chr(96)*2,'“').replace("''",'”')
    def simplify(s):
        pat=re.compile(r'\\(unsure|illegible|deleted|inserted|uline|uuline|margin|mathrm|text|textsuperscript)\s*\{')
        result=[]
        while (m:=pat.search(s)):
            result.append(s[:m.start()]); depth=1; pos=m.end()
            while depth and pos<len(s):
                depth+=(s[pos]=='{')-(s[pos]=='}'); pos+=1
            body=s[m.end():pos-1]
            if m[1]=='unsure': body=body.split('|')[0]
            if m[1]=='illegible': body='◊'+body
            if m[1]=='textsuperscript': body='^'+body
            result.append(simplify(body));s=s[pos:]
        return ''.join(result)+s
    text=simplify(text)
    text=re.sub(r'\\(?:begin|end)\{[^}]+\}(?:\[ampersand replacement=\\&\])?','',text)
    for a,b in [(r'\ldots','…'),(r'\cdots','…'),('...','…'),(r'\longrightarrow',r'\to'),(r'\rightarrow',r'\to'),(r'\geq',r'\ge'),(r'\leq',r'\le'),(r'\neq',r'\ne'),(r'\emptyset',r'\varnothing'),(r'\,',''),(r'\;',''),(r'\ ',' '),('~',' '),(r'\[',''),(r'\]','')]:
        text=text.replace(a,b)
    text=text.replace('$','').replace('{','').replace('}','').replace('⦃',r'\{').replace('⦄',r'\}').replace('’',"'")
    return re.sub(r'\s+','',text)
def nearest(q,lines):
    if not q: raise ValueError('empty comparison string')
    for i,s in enumerate(lines):
        if q in s: return ('match',i+1,q)
    best=(0,0,'')
    for i,s in enumerate(lines):
        if not s: continue
        hit=SequenceMatcher(None,q,s,autojunk=False).find_longest_match()
        if not hit.size: continue
        start=max(0,hit.b-hit.a); end=min(len(s),start+len(q))
        # Permit a few extra letters on either side when the first reading is longer.
        for left in range(max(0,start-3),min(hit.b,start+3)+1):
            for right in range(max(hit.b+hit.size,end-3),min(len(s),end+3)+1):
                cand=s[left:right]
                if not cand: continue
                score=SequenceMatcher(None,q,cand,autojunk=False).ratio()
                if score>best[0]:best=(score,i+1,cand)
    return ('different',best[1],best[2])
def cells(vals):
    return '| '+' | '.join(str(v).replace('|',r'\|') for v in vals)+' |\n'
def readtab(p):
    with p.open(encoding='utf-8',newline='') as f: return list(csv.reader(f,delimiter='\t'))
def manuscript_decisions():
    audit=HERE/f'{PREFIX}_audit.md'
    if not audit.exists(): return {},''
    text=audit.read_text(encoding='utf-8')
    section=text.partition('## Resolution of the blind comparison')[2]
    main,heading,appendix=section.partition('### Local comparisons hidden by a lexical match')
    notes={}
    for line in main.splitlines():
        if re.match(r'^\| \d+ \|',line):
            scan,place,note=line.strip().strip('|').split(' | ',2)
            notes[(scan.strip(),place.strip())]=note.strip()
    return notes, ('\n'+heading+appendix if heading else '')

def main():
    ap=argparse.ArgumentParser(description='Compare independent crop readings with a directory of diplomatic TeX pages.')
    ap.add_argument('--pages',type=Path,default=HERE/'pages')
    ap.add_argument('--scan',type=int);ap.add_argument('--baseline',action='store_true',help='Record first-pass results before making any audit corrections.')
    args=ap.parse_args()
    blind=readtab(HERE/f'{PREFIX}_blind.tsv')[1:]
    reference=HERE/f'{PREFIX}_first_comparison.tsv'
    baseline={(r[0],r[1]):r[2:] for r in readtab(reference)[1:]} if reference.exists() else {}
    decisions,local_comparisons=manuscript_decisions()
    diffs=[];n=0
    for scan in sorted(set(int(r[0]) for r in blind)):
        if args.scan and args.scan!=scan: continue
        p=args.pages/f'{PREFIX}_121_scan{scan:03}.tex'
        ln=p.read_text(encoding='utf-8').splitlines()
        lines=[texnorm(x) for x in ln]
        for ss,place,reading in (r for r in blind if int(r[0])==scan):
            key=(ss,place)
            state,line,span=nearest(texnorm(reading),lines); n+=1
            if args.baseline:
                if key in baseline: raise ValueError('first comparison already recorded '+str(key))
                baseline[key]=[state,str(line),span]
            old,oline,ospan=baseline.get(key,['unrecorded','—','—'])
            if old!='match' or state!='match':
                diffs.append([ss,place,reading,oline,ospan,line,span,state,decisions.get(key,"See the scan audit.")])
                if args.scan: print(f'{place} | L{line} | {span} | {state}')
    if args.baseline:
        with reference.open('w',encoding='utf-8',newline='') as f:
            w=csv.writer(f,delimiter='\t');w.writerow(['scan','place','first_pass_relation','TeX_line','normalized_span']);w.writerows([*k,*v] for k,v in baseline.items())
    if not args.scan:
        header=['Scan','Crop / place','Blind reading','First line','First-pass comparison span','Current line','Current comparison span','Current result','Decision at the manuscript']
        body='# Blind comparison\n\n'+str(n)+' independent crop readings compared with the page files. Each reading is tested within a single TeX source line. A closest span is shown for a difference. The last column gives the disposition at the manuscript, including places where the closest textual match belongs elsewhere. The scan audit records the full second reading. The first-pass column comes from the comparison made before corrections. Layout wrappers, spacing and alternate doubt candidates are ignored in this lexical comparison. The audit separately checks corrections, script, indices, underlining, and arrow geometry.\n\n'+cells(header)+cells(['---']*len(header))+''.join(cells(row) for row in diffs)
        body += local_comparisons
        (HERE/f'{PREFIX}_blind_compare.md').write_text(body,encoding='utf-8')
    print(f'{n} crop readings; {len(diffs)} with a difference at first pass or now.')
if __name__=='__main__': main()

