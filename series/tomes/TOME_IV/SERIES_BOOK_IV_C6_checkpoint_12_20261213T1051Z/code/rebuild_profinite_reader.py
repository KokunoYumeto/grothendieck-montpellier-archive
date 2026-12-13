"""Use the established build stages for the reader alone, preserving CC0."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=(R/'code/build.py').read_text()
assert s.count('summary={}\n')==1
s=s.replace('summary={}\n',"summary=json.loads((record/'BUILD_CHECK.json').read_text())\n")
assert s.count("for stem in ('TOME','TOME_WITH_HIS_TEXT'):")==1
s=s.replace("for stem in ('TOME','TOME_WITH_HIS_TEXT'):","for stem in ('TOME_WITH_HIS_TEXT',):")
exec(compile(s,str(R/'code/build.py'),'exec'),{'__file__':str(R/'code/build.py'),'__name__':'__main__'})
