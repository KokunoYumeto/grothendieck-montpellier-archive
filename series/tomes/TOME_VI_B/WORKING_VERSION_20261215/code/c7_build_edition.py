#!/usr/bin/env python3
"""Build one current edition, preserving complete command and log evidence."""
import argparse,hashlib,json,re,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
import fitz
from c6_runtime import TOME,RT,environment

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def source_hashes():
    paths=list(TOME.glob('*.tex'))
    for folder in ['chapters','his']:
        paths.extend((TOME/folder).rglob('*.tex'))
    paths.extend(TOME.glob('*.sty'))
    paths.append(TOME/'TOME_references.bib')
    return {str(p.relative_to(TOME)):sha(p) for p in sorted(set(paths))}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stem',choices=['TOME','TOME_WITH_HIS_TEXT'],required=True)
    ap.add_argument('--engine',choices=['lua','pdftex'],default='lua')
    ap.add_argument('--checkpoint',type=int,required=True)
    a=ap.parse_args()
    started=datetime.now(timezone.utc).isoformat()
    before=source_hashes()
    dirname=a.stem if a.engine=='lua' else a.stem+'_pdftex'
    build=RT/'build'/dirname
    build.mkdir(parents=True,exist_ok=True)
    env=environment();env['BIBINPUTS']=str(TOME)+':'+env.get('BIBINPUTS','')
    executable,fmt=('luahbtex','lualatex') if a.engine=='lua' else ('pdftex','pdflatex')
    command=[executable,'--fmt='+fmt,'--interaction=nonstopmode','--halt-on-error',
             '--file-line-error','--output-directory='+str(build),a.stem+'.tex']
    report={'stem':a.stem,'engine':a.engine,'checkpoint':a.checkpoint,
            'build':str(build),'started_at_utc':started,'commands':[]}
    def run(cmd,name,cwd):
        target=build/(name+'.stdout')
        with target.open('w') as f:
            proc=subprocess.run(cmd,cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT)
        report['commands'].append({'command':cmd,'exit_code':proc.returncode})
        print(a.stem,a.engine,name,'exit',proc.returncode,flush=True)
        if proc.returncode:
            print(target.read_text(errors='replace')[-6000:],flush=True)
            raise RuntimeError(name+' failed')
    try:
        for n in range(1,4):
            run(command,'pass'+str(n),TOME)
            if n==1:run(['bibtex',a.stem],'bibtex',build)
        log=build/(a.stem+'.log')
        text=log.read_text(errors='replace')
        rerun=bool(re.search(r'Rerun to get|Label\(s\) may have changed|Please rerun',text))
        if rerun:
            run(command,'stabilization',TOME)
            text=log.read_text(errors='replace')
        over=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([-.0-9]+)pt too (?:wide|high)\)',text)]
        report.update(overfull_all=len(over),overfull_gt_2pt=sum(x>2 for x in over),
            largest_overfull_pt=max(over,default=0),missing_characters=text.count('Missing character:'),
            undefined=bool(re.search(r'There were undefined (references|citations)|(?:Reference|Citation) .* undefined',text)),
            errors=len(re.findall(r'^! |^.*:\d+: (?:LaTeX|Package .*?) Error',text,re.M)),
            rerun=bool(re.search(r'Rerun to get|Label\(s\) may have changed|Please rerun',text)),log_sha256=sha(log))
        assert source_hashes()==before,'Included sources changed during build'
        report['source_hashes_unchanged']=True
        report['source_manifest_sha256']=hashlib.sha256(json.dumps(before,sort_keys=True).encode()).hexdigest()
        if a.engine=='lua':
            for ext in ['pdf','log','aux','bbl','blg','toc','out']:
                src=build/(a.stem+'.'+ext)
                if src.exists():shutil.copyfile(src,TOME/src.name)
            pdf=TOME/(a.stem+'.pdf')
            with fitz.open(pdf) as doc:pages=len(doc)
            report.update(pdf=pdf.name,pdf_sha256=sha(pdf),pdf_bytes=pdf.stat().st_size,pages=pages)
        else:
            shutil.copyfile(log,TOME/'records/pdflatex_compatibility.log')
            report['scope']='Current checkpoint source; compatibility PDF remains outside the deliverable.'
        report['build_success']=True
    except Exception as e:
        report.update(build_success=False,error=str(e))
        raise
    finally:
        report['completed_at_utc']=datetime.now(timezone.utc).isoformat()
        out=TOME/'records/build_current'/f'checkpoint{a.checkpoint:02d}_{a.stem}_{a.engine}.json'
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps({k:v for k,v in report.items() if k!='commands'},indent=2),flush=True)

if __name__=='__main__':main()
