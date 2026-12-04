"""Audit long exact prose overlap; mathematical wording still receives human review.

This mechanical screen reports only coordinates/counts, never copied source phrases.
It is not a semantic paraphrase detector or a copyright certification.
"""
from pathlib import Path
import re,json,hashlib
out=Path(__file__).resolve().parents[1]
source=out.parent/'sources/his_english'
def words(s):
    s=re.sub(r'%[^\n]*',' ',s)
    s=re.sub(r'\$\$.*?\$\$|\$[^$]*\$|\\\[.*?\\\]|\\\(.*?\\\)',' ',s,flags=re.S)
    s=re.sub(r'\\begin\{(?:align\*?|equation\*?|gather\*?|array|matrix|pmatrix)\}.*?\\end\{[^}]+\}',' ',s,flags=re.S)
    s=re.sub(r'\\(?:cite|label|ref|Result)(?:\[[^]]*\])?\{[^}]*\}',' ',s)
    s=re.sub(r'\\[A-Za-z]+\*?',' ',s)
    return re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?",s.lower())
n=12;post=words((out/'POST.tex').read_text());need={tuple(post[i:i+n]) for i in range(len(post)-n+1)}
found=[];scanned=0
for p in source.rglob('*.tex'):
    scanned+=1;ws=words(p.read_text(errors='replace'))
    for i in range(len(ws)-n+1):
        phrase=tuple(ws[i:i+n])
        if phrase in need:
            found.append({'source':str(p.relative_to(source)),'word_offset':i,'phrase_sha256':hashlib.sha256(' '.join(phrase).encode()).hexdigest()})
report={'word_window':n,'source_files_scanned':scanned,'post_prose_tokens':len(post),'exact_overlap_windows':len(found),'locations':found,'scope':'Mechanical exact-word screen after TeX/math removal; fresh composition and direct editorial review remain the basis for avoiding sentence-following paraphrase.'}
(out/'audit/archive_language_screen.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
