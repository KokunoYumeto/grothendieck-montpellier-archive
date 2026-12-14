#!/usr/bin/env python3
"""Measure every PDF line and refresh compiled locations of printed results."""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, re
import fitz

TOME=Path(__file__).resolve().parents[1]


def labels(text):
    return {k:(n.strip('{}'),p) for k,n,p in re.findall(
        r'^\\newlabel\{([^}]+)\}\{\{((?:[^{}]|\{[^{}]*\})*)\}\{([^}]*)\}',text,re.M)}


def main():
    target=TOME/'records/build_current';target.mkdir(parents=True,exist_ok=True)
    results={}
    for stem in ['TOME','TOME_WITH_HIS_TEXT']:
        p=TOME/(stem+'.pdf')
        with p.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        ends=Counter();pages=[];lines=[]
        with fitz.open(p) as doc:
            for number,page in enumerate(doc,1):
                values=[]
                for block in page.get_text('dict',flags=fitz.TEXTFLAGS_DICT & ~fitz.TEXT_PRESERVE_IMAGES)['blocks']:
                    for line in block.get('lines',[]):
                        x=line['bbox'][2];values.append(x);ends[round(x,1)]+=1
                        lines.append((number,x,''.join(s['text'] for s in line['spans'])))
                pages.append((number,len(values),max(values,default=0)))
            edge=ends.most_common(1)[0][0]
            violations=[dict(pdf_page=n,right_end=x,text=t) for n,x,t in lines if x>edge+4]
            result=dict(pdf=p.name,pdf_sha256=sha,pages=len(doc),lines=len(lines),
                        modal_right_edge_pt=edge,maximum_right_end_pt=max(x for _,x,_ in lines),
                        violations_beyond_4pt=violations,
                        empty_pages=[n for n,k,_ in pages if not k])
        (target/(stem+'.edges.tsv')).write_text('pdf_page\tlines\tmax_line_end\n'+''.join(f'{n}\t{k}\t{x:.4f}\n' for n,k,x in pages))
        (target/(stem+'.measurement.json')).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
        results[stem]={k:v for k,v in result.items() if k!='violations_beyond_4pt'}
        results[stem]['flagged_lines']=len(violations)
        results[stem]['flagged_pages']=sorted(set(x['pdf_page'] for x in violations))
        for ext in ['pdf','log','aux','bbl','blg','toc','out']:
            src=TOME/(stem+'.'+ext);dest=target/src.name
            if src.exists():
                # The build pair is required here by the brief. Hard links avoid a
                # second working copy while ZIP writes the requested member bytes.
                if dest.exists():dest.unlink()
                try:dest.hardlink_to(src)
                except OSError:
                    import shutil
                    shutil.copyfile(src,dest)
    lab=labels((TOME/'TOME.aux').read_text())
    fn=TOME/'LIBRARY_LINKS.tsv'
    with fn.open() as f:
        reader=csv.DictReader(f,delimiter='\t');header=reader.fieldnames;rows=list(reader)
    missing=[]
    for row in rows:
        if row['label'] in lab:row['theorem_number'],row['page']=lab[row['label']]
        else:missing.append(row['label'])
    with fn.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=header,delimiter='\t');w.writeheader();w.writerows(rows)
    (target/'compiled_labels.tsv').write_text('label\tnumber\tpage\n'+''.join(f'{k}\t{n}\t{p}\n' for k,(n,p) in lab.items()))
    results['missing_library_labels']=missing
    print(json.dumps(results,indent=2,ensure_ascii=False))


if __name__=='__main__':main()
