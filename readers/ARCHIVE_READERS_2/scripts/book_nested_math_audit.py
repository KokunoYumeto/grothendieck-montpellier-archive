#!/usr/bin/env python3
r"""Compare explicit mathematics nested inside prose editorial arguments.

Unlike a text-command mask, the mode-aware projection descends into $...$,
\(...\), \[...\] and mathematical environments inside prose wrappers.
This supplements the main book math-mark comparison.
"""
import json,re
from build_readers import OUT,Annotator,patched,normalize_tikz,rows
from other_math_guard import project

def main():
    source=OUT.parent/'archive_work'
    patches=json.loads((OUT/'scripts/typesetting_patches.json').read_text())
    cotes={c for b in rows(source/'records/BOOKS.tsv') for c in b['cotes'].split()}
    pages=[p for p in rows(source/'records/PAGES.tsv') if p['cote'] in cotes]
    tested=0;candidates=[];errors=[]
    for p in pages:
        data={}
        for language,base in [('FR',source/'french'),('EN',OUT/'english_new')]:
            try:
                t=(base/p['cote']/(p['page']+'.tex')).read_text()
                t=patched(t,p['page'],language,patches)
                t=re.sub(r'\\(deleted|uline|uuline|dashuline|uwave)\s+(\\[A-Za-z]+|[A-Za-z])',r'\\\1{\2}',t)
                t=normalize_tikz(t)
                an=Annotator(p['page'],t,language);an.walk(t)
                data[language]={x['source_id']:x for x in an.raw_records if x['macro'] in {'unsure','deleted','inserted'}}
            except Exception as e:errors.append({'page':p['page'],'language':language,'error':str(e)})
        if len(data)!=2:continue
        for sid,fr in data['FR'].items():
            en=data['EN'].get(sid)
            if en is None:continue
            # Explicit subformula delimiters select nested mathematics without
            # pretending that every short natural-language fragment is a symbol.
            if not any(re.search(r'(?<!\\)\$|\\[\[(]|\\begin\{(?:aligned|array|matrix|tikzcd)',x['raw']) for x in [fr,en]):continue
            fp=project(fr['raw'],fr['math']);ep=project(en['raw'],en['math']);tested+=1
            if fp!=ep:candidates.append({'source_id':sid,'page':p['page'],'macro':fr['macro'],'French line after layout patches':fr['line'],'English line after layout patches':en['line'],'French':fr['raw'],'English':en['raw'],'French projection':fp,'English projection':ep})
    report={'pages':len(pages),'explicit_nested_math_records_compared':tested,'candidates':candidates,'errors':errors}
    (OUT/'reports/BOOK_NESTED_MATH_AUDIT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'pages':len(pages),'records':tested,'candidates':len(candidates),'errors':errors},indent=2))

if __name__=='__main__':main()
