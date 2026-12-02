#!/usr/bin/env python3
"""Inventory changed arguments of mathematical font/operator commands."""
import csv,json,re
from collections import Counter,defaultdict
from pathlib import Path
from build_readers import OUT,group_end,rows

COMMANDS={'mathrm','operatorname','mathsf','mathit','mathbf','mathcal','mathscr','mathbb'}
TOKEN=re.compile(r'\\([A-Za-z@]+|.)',re.S)

def inventory(s):
    result=defaultdict(list);i=0
    while i<len(s):
        if s[i]=='%':
            n=s.find('\n',i);i=len(s) if n<0 else n+1;continue
        if s[i]!='\\':i+=1;continue
        m=TOKEN.match(s,i)
        if not m:i+=1;continue
        j=m.end()
        if m[1] in COMMANDS:
            while j<len(s) and s[j].isspace():j+=1
            if j<len(s) and s[j]=='{':
                z=group_end(s,j);result[(m[1],s[j+1:z])].append(s.count('\n',0,i)+1)
        i=m.end()
    return result

def main():
    source=OUT.parent/'archive_work';candidates=[];errors=[]
    for row in rows(source/'records/PAGES.tsv'):
        page=row['page'];rel=Path(row['cote'])/(page+'.tex')
        try:
            f=inventory((source/'french'/rel).read_text());e=inventory((OUT/'english_new'/rel).read_text())
        except Exception as ex:errors.append({'page':page,'error':str(ex)});continue
        fc=Counter({k:len(v) for k,v in f.items()});ec=Counter({k:len(v) for k,v in e.items()})
        removed=[[[cmd,arg],n,f[(cmd,arg)]] for (cmd,arg),n in (fc-ec).items()]
        for (cmd,arg),n in (ec-fc).items():
            candidates.append({'page':page,'command':cmd,'English argument':arg,'English lines':e[(cmd,arg)],'count':n,'French-only':removed})
    decisions=[]
    decisions+=json.loads((OUT/'reports/motives_NOTATION_ARGUMENT_DECISIONS.json').read_text())['decisions']
    decisions+=json.loads((OUT/'reports/topology_NOTATION_DISPOSITIONS.json').read_text())
    for r in rows(OUT/'reports/other_NOTATION_ARGUMENT_REVIEW.tsv'):
        decisions.append({'page':r['page'],'command':r['command'],'English argument':r['English_argument_before_audit'],'decision':r['disposition'],'reason':r['reason']})
    lookup={(d['page'],d['command'],d.get('English argument now',d['English argument'])):d for d in decisions}
    unresolved=[]
    for c in candidates:
        d=lookup.get((c['page'],c['command'],c['English argument']))
        if d:c['decision']=d['decision'];c['reason']=d['reason']
        else:unresolved.append(c)
    result={'pages':1168,'commands_searched':sorted(COMMANDS),'final_candidate_groups':len(candidates),'original_reviewed_candidate_groups':36,'candidates':candidates,'parse_errors':errors,'unresolved':unresolved,'passed':not errors and not unresolved}
    (OUT/'reports/NOTATION_ARGUMENT_FINAL.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['candidates','commands_searched']},ensure_ascii=False,indent=2))
    if not result['passed']:raise SystemExit(1)

if __name__=='__main__':main()
