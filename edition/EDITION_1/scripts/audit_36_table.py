#!/usr/bin/env python3
"""Check the exact layout-only preservation and four proofs for table 36/36."""
from pathlib import Path
import argparse,csv,hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from promote_layout_candidates import canonical

def layout_erasure(text):
    text=re.sub(r'\\\\(?:\[[^]]*\])?','',text)
    text=re.sub(r'\\(?:begin|end)\{landscape\}','',text)
    text=re.sub(r'\\leftskip\s*=\s*\.8em','',text)
    text=re.sub(r'(\\parbox(?:\[[^]]*\])*)\{[^}]*\}',r'\1{WIDTH}',text)
    def coords(m):
        return re.sub(r'\((-?(?:\d+(?:\.\d*)?|\.\d+)),(-?(?:\d+(?:\.\d*)?|\.\d+))\)','(COORD)',m[0])
    text=re.sub(r'\\begin\{tikzpicture\}[\s\S]*?\\end\{tikzpicture\}',coords,text)
    return canonical(text)

def main():
    p=argparse.ArgumentParser();p.add_argument('--before-root',type=Path,required=True);p.add_argument('--after-root',type=Path,required=True);p.add_argument('--before-proof',type=Path,required=True);p.add_argument('--after-proof',type=Path,required=True);p.add_argument('--visual-review-note',default='Not recorded by this script; rendering is not visual inspection.');a=p.parse_args();report=[]
    for lang in ['fr','en']:
        rel=Path(lang)/'36/36_scan036.tex';before=(a.before_root/rel).read_text();after=(a.after_root/rel).read_text()
        assert layout_erasure(before)==layout_erasure(after)
        assert before.count(r'\draw')==after.count(r'\draw')==24
        row={'file':'pages/'+rel.as_posix(),'before_sha256':hashlib.sha256(before.encode()).hexdigest(),'after_sha256':hashlib.sha256(after.encode()).hexdigest(),'layout_erasure_equal':True,'drawing_commands_before':24,'drawing_commands_after':24,'proofs':[]}
        for form in ['reading','full']:
            name=f'{lang}_36_scan036_{form}';proof={}
            for phase,root in [('before',a.before_proof),('after',a.after_proof)]:
                folder=root/name;log=(folder/'test.log').read_text();result=json.loads((folder/'result.json').read_text())
                scales=list(csv.DictReader((folder/'test.archive-scales.tsv').open(),delimiter='\t'))
                over=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt',log)]
                proof[phase]={'pdf_sha256':hashlib.sha256((folder/'test.pdf').read_bytes()).hexdigest(),'status':result['status'],'scale':min(float(x['scale_x']) for x in scales),'maximum_overfull_pt':max(over,default=0),'missing_characters':log.count('Missing character')}
            assert proof['after']['status']=='pass' and proof['after']['scale']>=.7 and proof['after']['maximum_overfull_pt']<=2 and proof['after']['missing_characters']==0
            row['proofs'].append({'form':form,**proof})
        report.append(row)
    result={'source':'36/36, three-column cohomology table','repair':'Landscape; compact blank column widths and indents; two formula line breaks; a monotone coordinate map re-anchors the existing table rules to the new column edges.','preservation':'Exact lexical equality after removing only row/paragraph breaks, widths/indents, landscape wrappers and drawing coordinate dimensions. All 24 drawing commands and their path/control-command order remain.','visual_review':a.visual_review_note,'pages':report,'limitations':'Layout preservation and compilation, not a new reading or mathematical verification.'}
    (ROOT/'reports/LAYOUT_36_TABLE.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print('PASS: two sources, four before/after proof pairs, lexical layout preservation and 24 drawing commands per source.')
if __name__=='__main__':main()
