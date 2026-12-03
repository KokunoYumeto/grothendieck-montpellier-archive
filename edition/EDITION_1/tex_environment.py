"""Optional execution-host repair: ordinary TeX Live users need no overrides.
The task host has no system ls-R database. Its fonts are readable but kpsewhich's
!! database-only defaults miss them. If a probe fails, use direct path searches.
"""
from pathlib import Path
import os,subprocess

def tex_environment():
    env=os.environ.copy()
    if not subprocess.run(['kpsewhich','cmr10.tfm'],capture_output=True,text=True,env=env).stdout.strip():
        user=Path.home()/'texmf'
        if (user/'ls-R').exists():
            env['TEXMFDBS']=str(user)+':'+env.get('TEXMFDBS','')
        if not subprocess.run(['kpsewhich','cmr10.tfm'],capture_output=True,text=True,env=env).stdout.strip():
            dirs=[Path.home()/'.texlive2025/texmf-var',user,Path('/usr/share/texmf'),Path('/usr/share/texlive/texmf-dist'),Path('/etc/texmf')]
            env['TEXMF']='{'+','.join(str(p) for p in dirs if p.exists())+'}'
    return env

# Public alias used by the edition builder.
environment = tex_environment
