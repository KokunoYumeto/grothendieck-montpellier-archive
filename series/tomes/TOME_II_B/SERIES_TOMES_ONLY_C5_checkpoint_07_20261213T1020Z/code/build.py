"""Build both editions and record mechanical evidence without certifying mathematics."""
from pathlib import Path
import argparse, csv, json, os, re, subprocess, sys, hashlib
from datetime import datetime, timezone
from local_tex import tex_environment

ROOT=Path(__file__).resolve().parents[1]


def run(command, log_name, env):
    with (ROOT/'logs'/log_name).open('w') as stream:
        p=subprocess.run(command,cwd=ROOT,env=env,stdout=stream,stderr=subprocess.STDOUT)
    if p.returncode:
        raise RuntimeError(f'{command[0]} exited with code {p.returncode}; inspect logs/{log_name}')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('source_root',type=Path)
    parser.add_argument('--checker',action='store_true')
    parser.add_argument('--reflow',action='store_true',help='For prose-only reflow: retain the existing bibliography and skip extra passes only if aux bytes are unchanged after the first pass.')
    args=parser.parse_args()
    source=args.source_root.resolve()
    if not (source/'index/ENTRIES_TOME.tsv').is_file():
        raise SystemExit('source_root must be the unpacked attached source archive')
    (ROOT/'logs').mkdir(exist_ok=True)
    report=ROOT/'records/BUILD_REPORT.json'
    history=ROOT/'records/BUILD_REPORT_HISTORY.jsonl'
    if report.exists():
        previous=report.read_text()
        digest=hashlib.sha256(previous.encode()).hexdigest()
        recorded=history.read_text() if history.exists() else ''
        if digest not in recorded:
            with history.open('a') as stream:
                stream.write(json.dumps({'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
                    'stage':'before subsequent rebuild','report_sha256':digest,
                    'report':json.loads(previous)})+'\n')
    env=tex_environment()
    env['TEXINPUTS']=str(ROOT/'tools')+os.pathsep+str(source/'tools')+os.pathsep+env.get('TEXINPUTS','')
    run([sys.executable,str(source/'tools/fill_his.py'),'HIS_PASSAGES.tsv',str(source)],'fill_his.txt',env)
    run([sys.executable,str(ROOT/'code/passage_headers.py')],'passage_headers.txt',env)
    results={}
    for name in ['TOME','TOME_WITH_HIS_TEXT']:
        cmd=['lualatex','-interaction=nonstopmode','-halt-on-error',name+'.tex']
        old_aux=(ROOT/(name+'.aux')).read_bytes() if (ROOT/(name+'.aux')).exists() else None
        run(cmd,name+'_pass1.txt',env)
        stable_reflow=args.reflow and old_aux is not None and (ROOT/(name+'.aux')).read_bytes()==old_aux
        if not stable_reflow:
            if '\\bibdata' in (ROOT/(name+'.aux')).read_text(errors='replace'):
                run(['bibtex',name],'bibtex_'+name+'.txt',env)
            run(cmd,name+'_pass2.txt',env)
            run(cmd,name+'_pass3.txt',env)
        text=(ROOT/(name+'.log')).read_text(errors='replace')
        widths=[float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)',text)]
        heights=[float(x) for x in re.findall(r'Overfull \\vbox \(([\d.]+)pt too high\)',text)]
        missing=[s for s in text.splitlines() if 'Missing character:' in s]
        unresolved=[s for s in text.splitlines() if 'undefined' in s.lower() and ('Reference' in s or 'Citation' in s)]
        results[name]={'horizontal_overflows':widths,'horizontal_overflows_above_2pt':[x for x in widths if x>2], 'vertical_overflows':heights,'missing_characters':missing,'unresolved_references':unresolved,'visual_review':'pending separate rendered-page inspection'}
    report.write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))
    if args.checker:
        run([sys.executable,str(source/'tools/tome_done.py'),str(source)],'tome_done.txt',env)
        print((ROOT/'logs/tome_done.txt').read_text()[-5000:])


if __name__=='__main__':
    main()
