#!/usr/bin/env python3
"""Inspect/initialize a scratch-only LuaLaTeX environment; no tome files written."""
from pathlib import Path
import datetime, hashlib, json, os, subprocess

R = Path(__file__).resolve().parents[1]
W = R.parents[1]
TMP = W/'work/tome_a_stop_build_readiness'
TMP.mkdir(parents=True, exist_ok=True)
def utc(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
env = os.environ.copy()
env['TEXMF'] = '{/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
env['TEXMFVAR'] = str(TMP/'texmf-var')
env['TEXMFCONFIG'] = str(TMP/'texmf-config')
env['TEXMFCACHE'] = str(TMP/'texmf-cache')
events = []
def run(command, name):
    start=utc()
    result=subprocess.run(command,cwd=TMP,env=env,text=True,capture_output=True,timeout=50)
    (TMP/(name+'.stdout.txt')).write_text(result.stdout)
    (TMP/(name+'.stderr.txt')).write_text(result.stderr)
    events.append({'start':start,'finished':utc(),'command':command,'returncode':result.returncode,
                   'stdout_sha256':sha(TMP/(name+'.stdout.txt')),'stderr_sha256':sha(TMP/(name+'.stderr.txt'))})
    return result

fmt=TMP/'lualatex.fmt'
if not fmt.exists():
    r=run(['luahbtex','--ini','--jobname=lualatex','--progname=lualatex',
           '--interaction=nonstopmode','--halt-on-error','lualatex.ini'],'format_initialization')
    assert r.returncode==0,r.stdout[-2000:]

probe = TMP/'runtime_probe.tex'
probe.write_text(r'''\documentclass[11pt]{article}
\usepackage[margin=30mm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[hidelinks]{hyperref}
\begin{document}
\section*{Build support check}
This is a technical font and engine probe. It is not a volume page.
Accents: \'{e}tale; schemes, descent, duality.
\end{document}
''')
r=run(['lualatex','--fmt='+str(fmt),'--interaction=nonstopmode','--halt-on-error',probe.name],'runtime_probe')
record={'created':utc(),'role':'scratch technical runtime probe only; no tome text or status changed',
        'environment_overrides':{k:env[k] for k in ['TEXMF','TEXMFVAR','TEXMFCONFIG','TEXMFCACHE']},
        'format_file':str(fmt),'format_sha256':sha(fmt),'probe_source_sha256':sha(probe),
        'events':events,'probe_passed':r.returncode==0,
        'probe_log':str(TMP/'runtime_probe.log')}
out=R/'records/TOME_A_STOP_BUILD_ENVIRONMENT.json'
assert not out.exists(),out
out.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
print(r.stdout[-4000:])
