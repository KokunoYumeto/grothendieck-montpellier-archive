#!/usr/bin/env python3
"""Inventory aligned material enclosed by source cancellations.

Counts are source macro occurrences before projection, not assertions of visible
ink. This is a bounded structural audit for the observed canceled-math loss.
"""
from pathlib import Path
import argparse,csv,hashlib,json,re,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from archive_walker import occurrences,group_end

def masked(text):
    return re.sub(r'(?<!\\)%[^\n]*',lambda m:' '*len(m[0]),text)

def alignment_ranges(text):
    clean=masked(text);stack=[];out=[]
    for m in re.finditer(r'\\(begin|end)\{(aligned\*?|alignedat\*?)\}',clean):
        if m[1]=='begin':stack.append(m)
        elif stack and stack[-1][2]==m[2]:
            start=stack.pop();out.append((start.start(),m.end(),m[2]))
    return out

def fit_ranges(text):
    out=[]
    for m in re.finditer(r'\\ArchiveFit(?:Math)?\s*\{',masked(text)):
        opening=m.end()-1;end=group_end(text,opening)
        if end>=0:out.append((m.start(),end+1,m[0].split('{')[0]))
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--pages',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();rows=[];errors=[];files=0
    for path in sorted(a.pages.rglob('*.tex')):
        text=path.read_text();files+=1
        if r'\begin{aligned' not in text or not any(m in text for m in (r'\deleted',r'\xout')):continue
        try:all_nodes=occurrences(text)
        except Exception as exc:errors.append(dict(file=str(path),error=str(exc)));continue
        cancellations=[o for o in all_nodes if o['macro'] in ('deleted','xout')]
        marks=[o for o in all_nodes if o['macro'] in ('unsure','illegible')]
        fits=fit_ranges(text)
        for start,end,env in alignment_ranges(text):
            containing=sorted([o for o in cancellations if o['start']<start and end<=o['end']],key=lambda o:o['start'])
            if not containing:continue
            outer=containing[0];inside=[o for o in cancellations if start<=o['start'] and o['end']<=end]
            contained_marks=[o for o in marks if start<=o['start'] and o['end']<=end]
            nested_marks=[m for m in contained_marks if any(c['start']<m['start'] and m['end']<=c['end'] for c in inside)]
            relative=path.relative_to(a.pages);lang=relative.parts[0]
            row=dict(file=str(relative),page=path.stem,language=lang,environment=env,line=text.count('\n',0,start)+1,
                     start_offset=start,end_offset=end,outer_macro=outer['macro'],outer_mode=outer['mode'],
                     outer_line=outer['line'],outer_start_offset=outer['start'],outer_end_offset=outer['end'],
                     enclosing_deletion_depth=len(containing),outer_inside=';'.join(outer['inside']),
                     nested_cancellations=len(inside),nested_math_cancellations=sum(o['mode']=='math' for o in inside),
                     unsure_marks=sum(o['macro']=='unsure' for o in contained_marks),illegible_marks=sum(o['macro']=='illegible' for o in contained_marks),
                     marks_inside_nested_cancellations=len(nested_marks),outer_total_marks=sum(outer['start']<o['start'] and o['end']<=outer['end'] for o in marks),
                     enclosing_fit=';'.join(kind for s,e,kind in fits if s<start and end<=e),
                     outer_contains_minipage=r'\begin{minipage}' in outer['arg'],
                     source_sha256=hashlib.sha256(text.encode()).hexdigest(),aligned_sha256=hashlib.sha256(text[start:end].encode()).hexdigest(),
                     outer_scope_excerpt=text[outer['start']:min(outer['end'],outer['start']+180)],aligned_source=text[start:end])
            rows.append(row)
    a.output.mkdir(exist_ok=True,parents=True)
    (a.output/'CANCELED_ALIGNMENT_CENSUS.json').write_text(json.dumps(dict(files=files,errors=errors,scope='All supplied current FR/EN sources; source-macro counts before presentation projection, not a visibility assertion.',alignments=rows),ensure_ascii=False,indent=2)+'\n')
    fields=[k for k in rows[0] if k not in ('aligned_source','outer_scope_excerpt')] if rows else []
    with (a.output/'CANCELED_ALIGNMENT_CENSUS.tsv').open('w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=fields,delimiter='\t',lineterminator='\n',extrasaction='ignore');w.writeheader();w.writerows(rows)
    summary=dict(files=files,errors=errors,alignment_environments=len(rows),unique_pages=len({r['page'] for r in rows}),without_uncertainty_marks=sum(r['unsure_marks']+r['illegible_marks']==0 for r in rows),without_nested_cancellations=sum(r['nested_cancellations']==0 for r in rows),already_fitted=sum(bool(r['enclosing_fit']) for r in rows))
    (a.output/'CANCELED_ALIGNMENT_SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary))

if __name__=='__main__':main()
