"""Build both editions with the restored LuaLaTeX runtime and retain the evidence."""
from pathlib import Path
import os, subprocess, json, hashlib, datetime, re, shutil
ROOT=Path(__file__).resolve().parents[1]
RUNTIME=Path('/tmp/series_book_i_c2/tex_runtime_B')
BUILD=ROOT/'records/C2_INTEGRATION/build'
BUILD.mkdir(parents=True,exist_ok=True)
env=os.environ.copy()
env.update({'TEXMF':'{/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}',
 'TEXMFVAR':str(RUNTIME/'texmf-var'),'TEXMFCONFIG':str(RUNTIME/'texmf-config'),
 'TEXMFCACHE':str(RUNTIME/'texmf-cache'), 'TEXINPUTS':str(ROOT)+':'+str(ROOT/'tools')+':'})
events=[]
for name in ['TOME','TOME_WITH_HIS_TEXT']:
    for passno in range(1,4):
        started=datetime.datetime.now(datetime.timezone.utc).isoformat()
        cmd=['lualatex','--fmt='+str(RUNTIME/'lualatex.fmt'),'--interaction=nonstopmode',
             '--halt-on-error','--file-line-error','--output-directory='+str(BUILD),name+'.tex']
        result=subprocess.run(cmd,cwd=ROOT,env=env,capture_output=True,text=True)
        (BUILD/(name+f'.pass{passno}.stdout')).write_text(result.stdout+result.stderr)
        events.append({'name':name,'pass':passno,'start_utc':started,'returncode':result.returncode,
          'command':cmd,'end_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
        print(name,passno,'returncode',result.returncode,flush=True)
        if result.returncode:
            print((result.stdout+result.stderr)[-6000:],flush=True)
            break
    log=(BUILD/(name+'.log')).read_text(errors='replace')
    over=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([-0-9.]+)pt',log)]
    warning={'overfull_all':len(over),'overfull_over_2pt':sum(x>2 for x in over),
       'max_overfull_pt':max(over,default=0),'missing_characters':log.count('Missing character:'),
       'undefined_references':len(re.findall(r'(?:Reference|Citation) .*? undefined',log)),
       'latex_errors':len(re.findall(r'^!|LaTeX Error:',log,re.M))}
    print(name,warning,flush=True)
    events[-1]['diagnostics']=warning
    for ext in ['pdf','aux','log']:
        p=BUILD/(name+'.'+ext)
        if p.exists():
            shutil.copyfile(p,ROOT/p.name)
    if result.returncode: break
receipt={'events':events,'environment':{k:env[k] for k in ['TEXMF','TEXMFVAR','TEXMFCONFIG','TEXMFCACHE','TEXINPUTS']},
 'format_sha256':hashlib.sha256((RUNTIME/'lualatex.fmt').read_bytes()).hexdigest()}
(BUILD/'BUILD_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
