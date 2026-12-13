"""Split one overwide display with an exact symbol-preservation receipt."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re
R=Path(__file__).resolve().parents[1]
P=R/'chapters/07_profinite.tex'
dest=R/'records/PROFINITE_LAYOUT_REPAIR.json'
assert not dest.exists()
before=P.read_text()
old=r''' \operatorname{Hom}(F_2,G)\longrightarrow G^2
 \longrightarrow\{(a,b,c)\in G^3:abc=1\},
 \qquad \pi\longmapsto(\pi(x),\pi(y))
 \longmapsto(a,b,(ab)^{-1}).'''
new=r''' \begin{gathered}
 \operatorname{Hom}(F_2,G)\longrightarrow G^2
 \longrightarrow\{(a,b,c)\in G^3:abc=1\},\\
 \pi\longmapsto(\pi(x),\pi(y))
 \longmapsto(a,b,(ab)^{-1}).
 \end{gathered}'''
def symbols(s):
    for token in [r'\begin{gathered}',r'\end{gathered}',r'\qquad',r'\\']:
        s=s.replace(token,'')
    return re.sub(r'\s','',s)
def clean(s):
    return ''.join(x for x in s.splitlines(keepends=True) if not x.lstrip().startswith(r'\resultid{'))
def h(s): return hashlib.sha256(s.encode()).hexdigest()
assert before.count(old)==1
assert symbols(old)==symbols(new)
after=before.replace(old,new)
P.write_text(after)
record={'at':datetime.now(timezone.utc).isoformat(),
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
 'before_chapter_sha256':h(before),'after_chapter_sha256':h(after),
 'before_mathematical_text_sha256':h(clean(before)),
 'after_mathematical_text_sha256':h(clean(after)),
 'before_display':old,'after_display':new,
 'exact_symbol_identity':True,
 'identity_map':'Delete only gathered wrappers, row separators, qquad spacing and whitespace from the two recorded display strings; the remaining symbol strings are byte-identical.',
 'reason':'The shared-volume log identified a 67.50708pt overwide Hom/pair/triple display.',
 'review':'Root read the complete before and after display. All maps, element images, domains, quantifiers and surrounding proof text are unchanged.'}
dest.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(record,ensure_ascii=False,indent=2))
