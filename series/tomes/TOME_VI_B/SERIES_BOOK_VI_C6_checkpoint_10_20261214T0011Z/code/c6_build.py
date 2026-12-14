#!/usr/bin/env python3
"""Build the two current editions without regenerating adopted HIS passages."""
from pathlib import Path
import argparse, concurrent.futures, hashlib, json, os, re, shutil, subprocess
from datetime import datetime, timezone
from c6_runtime import TOME, RT, environment


def diagnostics(path):
    text = path.read_text(errors='replace')
    over = [float(x) for x in re.findall(r'Overfull \\[hv]box \(([-.0-9]+)pt too (?:wide|high)\)',text)]
    return dict(overfull_all=len(over), overfull_gt_2pt=sum(x>2 for x in over),
                largest_overfull_pt=max(over,default=0),
                missing_characters=text.count('Missing character:'),
                undefined_references_or_citations=bool(re.search(r'There were undefined (references|citations)|(?:Reference|Citation) .* undefined',text)),
                tex_errors=len(re.findall(r'^! ',text,re.M)),
                rerun_requested=bool(re.search(r'Rerun to get|Label\(s\) may have changed|Please rerun',text)))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--passes',type=int,default=4)
    parser.add_argument('--only',choices=['TOME','TOME_WITH_HIS_TEXT'])
    parser.add_argument('--no-bibtex',action='store_true')
    args=parser.parse_args()
    env=environment()
    env['BIBINPUTS']=str(TOME)+':'+env.get('BIBINPUTS','')
    stems=[args.only] if args.only else ['TOME','TOME_WITH_HIS_TEXT']
    report={'started_at_utc':datetime.now(timezone.utc).isoformat(),
            'engine':'LuaHBTeX 1.18, LuaLaTeX format',
            'his_passages':'Existing adopted files read unchanged; no fill_his regeneration.',
            'editions':{}}
    if args.only:
        previous=json.loads((TOME/'records/current_build.json').read_text())
        for name, result in previous['editions'].items():
            if name!=args.only:
                current=TOME/(name+'.pdf')
                with current.open('rb') as f: sha=hashlib.file_digest(f,'sha256').hexdigest()
                assert sha==result['pdf_sha256'],name
                report['editions'][name]=result
        report['retained_other_edition_from_utc']=previous['finished_at_utc']
    def one(stem):
        build=RT/'build'/stem;build.mkdir(parents=True,exist_ok=True)
        for ext in ['aux','bbl','toc','out']:
            dest=build/(stem+'.'+ext)
            if not dest.exists() and (TOME/dest.name).exists(): shutil.copyfile(TOME/dest.name,dest)
        commands=[]
        def run(cmd,name,cwd):
            out=build/(name+'.stdout')
            with out.open('w') as f:
                proc=subprocess.run(cmd,cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT)
            commands.append({'command':cmd,'exit_code':proc.returncode})
            print(stem,name,'exit',proc.returncode,flush=True)
            if proc.returncode:
                print(out.read_text(errors='replace')[-6000:],flush=True)
                raise RuntimeError(stem+' '+name+' failed')
        cmd=['luahbtex','--fmt=lualatex','--interaction=nonstopmode','--halt-on-error',
             '--output-directory='+str(build),stem+'.tex']
        for number in range(1,args.passes+1):
            run(cmd,'pass'+str(number),TOME)
            if number==1 and not args.no_bibtex:
                run(['bibtex',stem],'bibtex',build)
        final=diagnostics(build/(stem+'.log'))
        if final['rerun_requested']:
            run(cmd,'stabilization',TOME)
            final=diagnostics(build/(stem+'.log'))
        for ext in ['pdf','log','aux','bbl','blg','toc','out']:
            src=build/(stem+'.'+ext)
            if src.exists():shutil.copyfile(src,TOME/src.name)
        pdf=TOME/(stem+'.pdf')
        with pdf.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        return stem,dict(final,commands=commands,pdf_bytes=pdf.stat().st_size,pdf_sha256=sha)
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(stems)) as pool:
            for stem,result in pool.map(one,stems):report['editions'][stem]=result
        report['build_success']=True
        report['typesetting_log_gate']=all(v['overfull_gt_2pt']==v['missing_characters']==v['tex_errors']==0 and not v['undefined_references_or_citations'] and not v['rerun_requested'] for v in report['editions'].values())
    except Exception as exc:
        report.update(build_success=False,error=str(exc))
        raise
    finally:
        report['finished_at_utc']=datetime.now(timezone.utc).isoformat()
        target=TOME/'records/current_build.json';target.parent.mkdir(exist_ok=True)
        target.write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps(report,indent=2),flush=True)


if __name__=='__main__':main()
