"""Assemble literal authored sections and compile both reviewable editions.

No text is summarized or generated from source pages by this script.
Run with --assemble-only while writing, then without it to typeset.
"""
from pathlib import Path
import argparse, csv, json, re, subprocess, sys
from tex_environment import environment

base = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--assemble-only', action='store_true')
parser.add_argument('--partial', action='store_true')
args = parser.parse_args()
manifest = json.loads((base/'sections_support/section_manifest.json').read_text())
missing = [r['file'] for r in manifest if not (base/r['file']).exists()]
front = base/'sections_support/frontmatter.tex'
back = base/'sections_support/backmatter.tex'
if not args.partial and (missing or not front.exists() or not back.exists()):
    raise SystemExit('Unwritten units: '+', '.join(missing + ([] if front.exists() else ['frontmatter']) + ([] if back.exists() else ['backmatter'])))
body = [(base/'sections_support/preamble.tex').read_text(), '\\begin{document}\n']
if front.exists():
    body.append(front.read_text())
chapter = None
for r in manifest:
    p = base/r['file']
    if not p.exists():
        continue
    if r['chapter'] != chapter:
        chapter = r['chapter']
        if chapter != 'Front':
            if not any(x == '\\mainmatter\n' for x in body): body.append('\\mainmatter\n')
            body.append('\\chapter{'+r['chapter_title']+'}\n')
    body.append('\n% Authored section: '+r['file']+'\n'+p.read_text()+'\n')
if back.exists():
    body.append(back.read_text())
body.append('\\bibliographystyle{apacite}\n\\bibliography{POST}\n\\end{document}\n')
text = '\n'.join(body)
# Canonical keys for works read independently by several writers.
aliases = {
    'V2Hua2026':'formsHua2026v3', 'v3Hua2026':'formsHua2026v3',
    'V2KirbySiebenmann1977':'formsKirbySiebenmann1977',
    'v3Volpe2025':'formsVolpe2025',
}
for old,new in aliases.items():
    text = re.sub(r'(?<=[{,])'+re.escape(old)+r'(?=[},])',new,text)
(base/'POST.tex').write_text(text)
(base/'POST_WITH_HIS_TEXT.tex').write_text('\\PassOptionsToPackage{on}{hislayer}\n\\input{POST}\n')
pieces = [base/'sections_support/POST_root.bib',base/'sections_support/POST_forms.bib',base/'sections_support/POST_v2.bib',base/'records_parts/v3_bibliography.bib']
entries = []
seen = set()
for p in pieces:
    content = p.read_text()
    for m in re.finditer(r'(?m)^@([A-Za-z]+)\s*\{\s*([^,]+),',content):
        start=m.start(); i=m.end(); level=1
        while i<len(content) and level:
            if content[i]=='{' and (i==0 or content[i-1]!='\\'): level+=1
            if content[i]=='}' and (i==0 or content[i-1]!='\\'): level-=1
            i+=1
        key=m.group(2).strip()
        if key in aliases or key in seen: continue
        seen.add(key);entries.append(content[start:i])
(base/'POST.bib').write_text('% Consolidated bibliography; exact reading scopes are in the records.\n\n'+'\n\n'.join(entries)+'\n')
print(json.dumps({'sections_present':len(manifest)-len(missing),'sections_missing':missing,'bibliography_entries':len(entries)},indent=2))
if args.assemble_only:
    raise SystemExit(0)
env=environment()
for stem in ['POST','POST_WITH_HIS_TEXT']:
    # Regenerate bibliography before it can feed stale malformed metadata back.
    (base/(stem+'.bbl')).unlink(missing_ok=True)
    commands=[['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex'],['bibtex',stem],['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex'],['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex']]
    for n,cmd in enumerate(commands,1):
        result=subprocess.run(cmd,cwd=base,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (base/'logs'/f'{stem}_build_{n}.txt').write_text(result.stdout)
        if result.returncode:
            print(result.stdout[-7000:]);raise SystemExit(result.returncode)
    print(stem+' compiled')
