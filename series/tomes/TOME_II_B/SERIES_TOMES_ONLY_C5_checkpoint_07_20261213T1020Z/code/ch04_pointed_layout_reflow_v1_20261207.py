"""Reflow one overfull proof paragraph without altering either printed statement."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,re
R=Path(__file__).resolve().parents[1]
P=R/'chapters/04_surface_pointed_fibrations.tex'
D=R/'records/CH04_POINTED_FIBRATION_LAYOUT_REFLOW_V1_20261207'
def ident(p):return {'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
assert ident(P)=={'bytes':24927,'sha256':'d50d2f8449a516ebef368b34211251794bcfbe94d5f7eaed6eb8abaa5624ef82'}
old='''Suppose that an intermediate parent \\(T\\) has dimension \\(m\\geq3\\),
is smooth projective geometrically integral, and has the section
\\(C\\), vanishing \\(H^1(\\mathcal O_T)\\), trivial full geometric
fundamental group, and smooth geometrically integral generic
fiber. We write \\(h=H|_T\\).'''
new='''Let \\(T\\) be a smooth projective geometrically integral
intermediate variety of dimension \\(m\\geq3\\). Suppose that it
contains \\(C\\) as a section, has \\(H^1(T,\\mathcal O_T)=0\\)
and trivial full geometric fundamental group, and has a smooth
geometrically integral generic fiber. We write \\(h=H|_T\\).'''
s=P.read_text();assert s.count(old)==1
t=s.replace(old,new)
bindings={}
for env,label,expected in [('corollary','cor:ch04-pointed-surface-tate-tests','69387f8df7c2d417fac2d5072644db87ebdd685a6dbefbd4578bfb322a97d6d5'),('lemma','lem:ch04-pointed-surface-finite-extension-transfer','0465997379e98683fdf710843a6e565be1d92b2f18f1a950146bd780e0562d36')]:
 pattern=r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}'
 before=[x for x in re.findall(pattern,s,re.S) if '\\label{'+label+'}' in x]
 after=[x for x in re.findall(pattern,t,re.S) if '\\label{'+label+'}' in x]
 assert len(before)==len(after)==1 and before==after
 assert hashlib.sha256(after[0].encode()).hexdigest()==expected
 bindings[label]={'bytes':len(after[0].encode()),'sha256':expected,'unchanged':True}
assert not D.exists();D.mkdir()
before=ident(P)
source=R/'records/CH04_POINTED_FIBRATION_PUBLIC_CANDIDATE_V1_20261207/04_surface_pointed_fibrations.tex'
assert ident(source)==before
P.write_text(t)
install=R/'records/CH04_POINTED_FIBRATION_PUBLIC_INSTALL_V1_20261207/INSTALLATION_RECEIPT.json'
prior=json.loads(install.read_bytes())
guards=[]
for row in prior['all_final_source_guards']:
 actual=ident(R/row['path'])
 if row['path']!=str(P.relative_to(R)):assert actual=={k:row[k] for k in ('bytes','sha256')}
 guards.append({'path':row['path'],**actual})
receipt={'actual_utc':datetime.now(timezone.utc).isoformat(),'author':'root; GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B',
 'reason':'Fourth build main edition has one 3.82945pt overflow in proof lines288–296; reflow its first sentence. No theorem, hypothesis, mathematical conclusion or dependency changes.',
 'original_installation_receipt':ident(install),'before':before,'before_preserved_at':str(source.relative_to(R)),
 'after':ident(P),'old_literal':old,'new_literal':new,'exact_statement_bindings':bindings,'all_final_source_guards':guards,
 'publication_status':'Awaiting a fresh successful dual build and visual review.'}
(D/'REFLOW_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
