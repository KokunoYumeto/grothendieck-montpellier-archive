#!/usr/bin/env python3
"""Search every archive/family glossary entry against aligned French and English.

This is a concordance, not an automatic semantic certificate. Editorial judgment
is recorded separately in TERMS_CHANGED, TERMS_ADDED, and OPEN_DECISIONS.
"""
import argparse,csv,re,unicodedata
from collections import Counter
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]
def read(path):
    with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(path,head,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
def normalize(s):
    s=re.sub(r'(?<!\\)%.*','',s)
    s=s.replace('’',"'")
    s=re.sub(r'\\[A-Za-z@]+\*?', ' ',s)
    s=re.sub(r'[{}$_~^]',' ',s)
    return re.sub(r'\s+',' ',s).strip().casefold()
def forms(french):
    if french.startswith('$=$'):
        return ['$=$',r'\={m}',r'\bar m',r'\bar{m}',r'\overline m',r'\overline{m}',r'\overline{\mathrm m}',r'\overline{\mathrm{m}}']
    simple=re.sub(r'\([^)]*\)','',french).split(':')[0]
    values=[x.strip() for x in re.split(r'[,;]',simple) if x.strip()]
    expanded=[]
    for v in values:
        expanded.append(v)
        if '/' in v and not '$' in v:
            expanded.extend(x.strip() for x in v.split('/') if x.strip())
    return list(dict.fromkeys(expanded))
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--source',type=Path,default=OUT.parent/'archive_work');a=ap.parse_args()
    pages=read(a.source/'records/PAGES.tsv');entries=[]
    for n,g in enumerate(read(a.source/'terms/GLOSSARY_EN_ARCHIVE.tsv'),2):
        entries.append((f'GLOSSARY_EN_ARCHIVE.tsv:{n}',g['french'],g['english'],None))
    for f in sorted((a.source/'terms').glob('glossary_of_family_*.txt')):
        lines=f.read_text().splitlines();m=re.search(r'cotes ([^)]+)',lines[0]);cotes=set(m[1].split()) if m else None
        for n,line in enumerate(lines,1):
            if line.startswith('- ') and ' -> ' in line:
                fr,en=line[2:].split(' -> ',1);entries.append((f'{f.name}:{n}',fr,en,cotes))
    corpus=[]
    own={'13_scan014','13_scan015','13_scan016','13_scan017','13_scan018','13_scan019','13_scan020','12_scan100','12_scan102','12_scan119','12_scan160','12_scan162','12_scan164','12_scan166','12_scan168'}
    spelling=[];spell=re.compile(r'\b(?:fibres?|fibred|neighbourhoods?|centres?|normalisation|specialisation|generalisation|polarisation|realisation|symmetricisation)\b',re.I)
    for p in pages:
        rel=Path(p['cote'])/(p['page']+'.tex');fl=(a.source/'french'/rel).read_text().splitlines();el=(OUT/'english_new'/rel).read_text().splitlines()
        for n,fr in enumerate(fl,1):
            if fr.lstrip().startswith('%'):continue
            en=el[n-1] if n<=len(el) else ''
            corpus.append((p['page'],p['cote'],n,fr,en,normalize(fr),normalize(en)))
            for m in spell.finditer(en):
                status='original English — preserve' if p['state of the English']=='already English' or p['page'] in own else 'inspect context / protected notation or untranslated wording'
                if p['page']=='13_scan006' and n==20 and m[0]=='Centre':
                    status='preserved mathematical object name; notation is unchanged'
                if p['page']=='63_scan084' and n==24 and m[0]=='Fibre':
                    status='preserved original English bibliographic title'
                spelling.append([p['page'],n,m[0],status,fr,en])
    matches=[];summary=[]
    for locator,fr,en,cotes in entries:
        ff=forms(fr);patterns=[]
        for form in ff:
            if form.startswith('$') or '\\' in form:patterns.append((form,None))
            else:
                norm=normalize(form)
                if norm:patterns.append((form,re.compile(r'(?<![\w])'+re.escape(norm)+r'(?:e|s|x|es)?(?![\w])',re.I)))
        hits=0;epages=set()
        for page,cote,line,ft,et,fn,enorm in corpus:
            if cotes is not None and cote not in cotes:continue
            found=[form for form,pat in patterns if (form in ft if pat is None else bool(pat.search(fn)))]
            if found:matches.append([locator,fr,en,'; '.join(found),page,line,ft,et]);hits+=1;epages.add(page)
        summary.append([locator,fr,en,'; '.join(ff),' '.join(sorted(cotes)) if cotes else 'all',hits,len(epages)])
    out=OUT/'reports'
    write(out/'GLOSSARY_MATCHES.tsv',['glossary locator','French term','English term','French forms found','page','line','French','English'],matches)
    write(out/'GLOSSARY_SEARCH_SUMMARY.tsv',['glossary locator','French term','English term','forms searched','cotes searched','matched lines','matched pages'],summary)
    write(out/'AMERICAN_SPELLING_AUDIT.tsv',['page','line','form','status','French','English'],spelling)
    print(f'{len(entries)} glossary entries searched; {len(matches)} aligned matches; {len(spelling)} spelling occurrences for contextual review.')
if __name__=='__main__':main()
