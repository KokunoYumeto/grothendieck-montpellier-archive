#!/usr/bin/env python3
"""Compare mathematical marker contents without discarding unsure/deleted text.

This supplements, and does not modify, the supplied structural checker. Natural
language inside mathematical text commands is masked; the remaining candidates
require explicit contextual disposition before final certification.
"""
import csv,json,re
from pathlib import Path
from build_readers import OUT, Annotator, group_end, patched, normalize_tikz, rows

SOURCE=OUT.parent/'archive_work'
TEXT={'text','textrm','textnormal','textit','textbf','mbox','parbox'}

def mask(s):
    out=[];i=0
    while i<len(s):
        if s[i]=='%':
            n=s.find('\n',i);i=len(s) if n<0 else n+1;continue
        m=re.match(r'\\([A-Za-z@]+|.)',s[i:]) if s[i]=='\\' else None
        if m:
            cmd=m[1];j=i+len(m[0])
            while j<len(s) and s[j].isspace():j+=1
            if cmd in TEXT and j<len(s) and s[j]=='{':
                z=group_end(s,j);out.append('TEXT');i=z+1;continue
            out.append(m[0]);i+=len(m[0]);continue
        if not s[i].isspace():out.append(s[i])
        i+=1
    return ''.join(out)

def main():
    patches=json.loads((OUT/'scripts/typesetting_patches.json').read_text())
    books=rows(SOURCE/'records/BOOKS.tsv');cotes={c for b in books for c in b['cotes'].split()}
    pages=[p for p in rows(SOURCE/'records/PAGES.tsv') if p['cote'] in cotes]
    candidates=[];modes=[];errors=[];count=0
    for p in pages:
        data={}
        for language,base in [('FR',SOURCE/'french'),('EN',OUT/'english_new')]:
            text=(base/p['cote']/(p['page']+'.tex')).read_text()
            try:
                text=patched(text,p['page'],language,patches)
                text=re.sub(r'\\(deleted|uline|uuline|dashuline|uwave)\s+(\\[A-Za-z]+|[A-Za-z])',r'\\\1{\2}',text)
                text=normalize_tikz(text)
                an=Annotator(p['page'],text,language);an.walk(text)
                data[language]={x['source_id']:x for x in an.raw_records if x['macro']!='graphicdeleted'}
            except Exception as e:errors.append({'page':p['page'],'language':language,'error':str(e)})
        if len(data)!=2:continue
        if set(data['FR'])!=set(data['EN']):errors.append({'page':p['page'],'error':'FR/EN variant ID sets differ'})
        for sid,fr in data['FR'].items():
            if sid not in data['EN']:continue
            en=data['EN'][sid]
            if fr['math'] or en['math']:
                count+=1
                if mask(fr['raw'])!=mask(en['raw']):
                    candidates.append({'source_id':sid,'page':p['page'],'macro':fr['macro'],'French line':fr['line'],'English line':en['line'],'French math':fr['math'],'English math':en['math'],'French':fr['raw'],'English':en['raw'],'French masked':mask(fr['raw']),'English masked':mask(en['raw'])})
                if fr['math']!=en['math']:modes.append({'source_id':sid,'French':fr['raw'],'English':en['raw']})
    report={'pages':len(pages),'mathematical_records_compared':count,'candidates':candidates,'mode_changes':modes,'errors':errors}
    (OUT/'reports/MATH_MARK_AUDIT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    if candidates:
        with (OUT/'reports/MATH_MARK_CANDIDATES.tsv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(candidates[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(candidates)
    print(json.dumps({'pages':len(pages),'math_records':count,'candidates':len(candidates),'mode_changes':len(modes),'errors':errors},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
