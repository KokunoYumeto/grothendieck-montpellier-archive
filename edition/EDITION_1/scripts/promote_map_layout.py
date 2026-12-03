#!/usr/bin/env python3
"""Verify and promote the cote 34/36 local layout repairs.

This is a source-token and actual compilation check, not a reading or proof
check. The two approved note widths are restored before lexical comparison;
equation tags are compared separately because fitting places them outside a box.
"""
from pathlib import Path
import argparse,csv,difflib,hashlib,io,json,os,re,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'scripts'))
from promote_layout_candidates import canonical
from mark_projection import annotate

def digest(text):return hashlib.sha256(text.encode()).hexdigest()
def lexical(text):
    text=text.replace(r'\begin{minipage}[t]{.85\linewidth}',r'\begin{minipage}[t]{1.85cm}').replace(r'\begin{tabular}{|p{.85\linewidth}}',r'\begin{tabular}{|p{2cm}}')
    return canonical(re.sub(r'\\tag\*?\{[^}]*\}','',text))

def main():
    p=argparse.ArgumentParser();p.add_argument('--candidates',type=Path,required=True);p.add_argument('--pages',type=Path,required=True);p.add_argument('--proof',type=Path,action='append',required=True);p.add_argument('--apply',action='store_true');p.add_argument('--report',type=Path,default=ROOT/'reports/LAYOUT_34_36.json');a=p.parse_args()
    report=[];edits=[]
    for candidate in sorted(a.candidates.rglob('*.tex')):
        rel=candidate.relative_to(a.candidates);target=a.pages/rel;old=target.read_text();new=candidate.read_text()
        assert lexical(old)==lexical(new),('lexical',rel)
        assert re.findall(r'\\tag\*?\{[^}]*\}',old)==re.findall(r'\\tag\*?\{[^}]*\}',new),('tags',rel)
        row={'file':'pages/'+rel.as_posix(),'before_sha256':digest(old),'after_sha256':digest(new),'lexical_layout_erasure_equal':True,'equation_tags_equal':True,'proofs':[]}
        for form in ['reading','full']:
            name=rel.parts[0]+'_'+candidate.stem+'_'+form;projected,_=annotate(new,candidate.stem,form)
            options=[q/name for q in a.proof if (q/name/'result.json').exists() and projected in (q/name/'test.tex').read_text()]
            assert options,(rel,form,'no matching proof');proof=max(options,key=lambda q:(q/'result.json').stat().st_mtime_ns)
            result=json.loads((proof/'result.json').read_text());log=(proof/'test.log').read_text()
            over=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt',log)]
            scale_rows=list(csv.DictReader((proof/'test.archive-scales.tsv').open(),delimiter='\t'));scales=[float(x['scale_x']) for x in scale_rows]
            assert result['status']=='pass' and max(over,default=0)<=2 and 'Missing character' not in log and min(scales,default=1)>=.7,(rel,form,result['status'],over,scales)
            row['proofs'].append({'form':form,'folder':str(proof),'pdf_sha256':hashlib.sha256((proof/'test.pdf').read_bytes()).hexdigest(),'style_sha256':hashlib.sha256((proof/'archive.sty').read_bytes()).hexdigest(),'max_overfull_pt':max(over,default=0),'minimum_scale':min(scales,default=1),'missing_characters':0})
        if old!=new:
            old_lines=old.splitlines(keepends=True);new_lines=new.splitlines(keepends=True)
            for tag,i,j,k,l in difflib.SequenceMatcher(a=old_lines,b=new_lines,autojunk=False).get_opcodes():
                if tag!='equal':edits.append([row['file'],i+1,''.join(old_lines[i:j]),''.join(new_lines[k:l]),'Source-local layout only: audited fit wrapper (minimum scale 0.7), paragraph boundary before an existing full-width overlay, display boundary for an inline formula, or expansion of an originally narrow marginal-note box. Exact lexical comparison erases only these layout constructs and separately verifies all equation tags; both projected forms compile without overfull boxes above 2 pt or missing characters. No textual, mathematical or manuscript-reading correction.'])
        report.append(row)
    if a.apply:
        buf=io.StringIO();csv.writer(buf,delimiter='\t',lineterminator='\n').writerows(edits);fd=os.open(ROOT/'FIXES.tsv',os.O_WRONLY|os.O_APPEND)
        try:os.write(fd,buf.getvalue().encode())
        finally:os.close(fd)
        for candidate in sorted(a.candidates.rglob('*.tex')):
            rel=candidate.relative_to(a.candidates);new=candidate.read_text();(a.pages/rel).write_text(new);target=ROOT/'pages_changed'/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(new)
    result={'scope':'Local source layout repair; exact layout-erasure and equation-tag comparison plus both projected-form compilations.','applied':a.apply,'files':len(report),'exact_edit_spans':len(edits),'pages':report,'limitations':'Not a scan rereading or mathematical proof check. Visual geometry is checked separately on the rendered pages.'}
    a.report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='pages'}))
if __name__=='__main__':main()
