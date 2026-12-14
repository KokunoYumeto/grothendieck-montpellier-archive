"""Compile a chosen tome driver with the recorded local TeX configuration."""
from pathlib import Path
import os,sys,subprocess,re,json,datetime
book=Path(__file__).resolve().parents[1]
# C2 restoration keeps the authored series beside, rather than beneath, work/.
# Locate the supplied input tree without changing historical proof records.
workspace=next(p for p in book.parents if (p/'inputs/TOME_III_B/tools').is_dir())
name=sys.argv[1] if len(sys.argv)>1 else 'TOME'
rounds=int(sys.argv[2]) if len(sys.argv)>2 else 3
runtime=workspace/'work/agents/alpoge/tex_environment'
env=os.environ.copy()
env['TEXMFVAR']=str(runtime/'texmf-var');env['TEXMFCACHE']=str(runtime/'texmf-var')
env['TEXMF']='{'+','.join([str(runtime/'texmf-local'),str(runtime/'texmf-var'),'/usr/share/texlive/texmf-dist','/usr/share/texmf','/etc/texmf'])+'}'
env['TEXINPUTS']='.:'+str(workspace/'inputs/TOME_III_B/tools')+'//:'
out=book/'records/builds';out.mkdir(exist_ok=True,parents=True)
results=[]
if '--bib-first' in sys.argv[3:]:
    cmd=['bibtex',name]
    result=subprocess.run(cmd,cwd=book,env=env,capture_output=True,text=True)
    log=out/(name+'_0_bibtex.txt');log.write_text(result.stdout+result.stderr)
    results.append({'command':cmd,'exit_code':result.returncode,'log':str(log.relative_to(book))})
    if result.returncode:
        print((result.stdout+result.stderr)[-3500:]);sys.exit(result.returncode)
for i in range(rounds):
    commands=[['lualatex','-interaction=nonstopmode','-halt-on-error',name+'.tex']]
    if i==0 and rounds>1:commands.append(['bibtex',name])
    for cmd in commands:
        result=subprocess.run(cmd,cwd=book,env=env,capture_output=True,text=True)
        log=out/(name+'_'+str(i+1)+'_'+cmd[0]+'.txt');log.write_text(result.stdout+result.stderr)
        results.append({'command':cmd,'exit_code':result.returncode,'log':str(log.relative_to(book))})
        if result.returncode:
            print((result.stdout+result.stderr)[-3500:]);sys.exit(result.returncode)
log=(book/(name+'.log')).read_text(errors='replace')
report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'driver':name,'runs':results,
        'overfull':re.findall(r'Overfull [^\n]+',log),'missing_characters':re.findall(r'Missing character:[^\n]+',log),
        'undefined':re.findall(r'[^\n]*undefined[^\n]*',log)}
(out/(name+'_BUILD_SUMMARY.json')).write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'driver':name,'overfull':report['overfull'],'missing_characters':report['missing_characters'],'undefined_count':len(report['undefined']),'first_undefined':report['undefined'][:5]},indent=2))
