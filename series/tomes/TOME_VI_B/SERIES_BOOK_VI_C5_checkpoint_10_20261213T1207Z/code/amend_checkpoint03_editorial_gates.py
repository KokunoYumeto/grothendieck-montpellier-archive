"""Repair three editorial checker findings exposed by checkpoint03.

The immutable checkpoint remains unchanged. No original decision is broadened.
"""
from pathlib import Path
import csv,re,json,datetime,hashlib
b=Path(__file__).resolve().parents[1]
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
inv=tab(b/'INVENTORY.tsv')
old=next(r for r in inv if r['source_id']=='E:DER_LOCALIZERS:B11')
assert old['printed_label']=='prop:interval-wedge; cor:single-core-interval'
p=b/'chapters/aspherical_core.tex';s=p.read_text()
pat=re.compile(r'(\\begin\{corollary\}\[One separating interval for the aspherical core\]\s*\\label\{cor:single-core-interval\})\s*(.*?)(\\end\{corollary\})',re.S)
m=pat.search(s);assert m
# The row already held the exact two printed bodies. Put that complete claim
# in one quotable corollary, whose first part cites the earlier wedge proof.
body=old['statement']
s=s[:m.start()]+m.group(1)+'\n'+body+'\n'+m.group(3)+s[m.end():]
s=s.replace('Apply Proposition~\\ref{prop:interval-wedge} to the set of sectioned',
 '''The assertion for a general set is Proposition~\\ref{prop:interval-wedge}.
For the non-total simplicial application, apply it to the set of sectioned''')
p.write_text(s)
for r in inv:
 if r['source_id'] in ['E:DER_LOCALIZERS:B11','cor:single-core-interval']:
  r['printed_label']='cor:single-core-interval';r['statement']=body
  r['checks']+='; editorial consolidation of the two already-reviewed bodies '+now
write(b/'INVENTORY.tsv',inv)
# Correct the old one-shot template to the reviewed total-case proof, with an
# explicit history note; the original review hashes are not overwritten.
p=b/'code/integrate_aspherical_core.py';t=p.read_text()
start=t.index(r'\begin{corollary}[One separating interval for the aspherical core]')
end=t.index(r'\end{proof}',start)+len(r'\end{proof}')
u=s.index(r'\begin{corollary}[One separating interval for the aspherical core]')
v=s.index(r'\end{proof}',u)+len(r'\end{proof}')
t=t[:start]+s[u:v]+t[end:]
t='# Template amended after the02:35 distinct review and the single-label consolidation; original receipts preserve the earlier hashes.\n'+t
p.write_text(t)
p=b/'TOME.tex';t=p.read_text();assert r'\section*{New findings}' not in t
t=t.replace(r'\tableofcontents',r'''\section*{New findings}
The explicit finite counterexamples and corrected hypotheses are collected
in Chapter~\ref{chap:excision}. The proof of the aspherical-core description
of all simplicial interval horns is Theorem~\ref{thm:all-intervals-aspherical-core},
page~\pageref{thm:all-intervals-aspherical-core}.
The cofiber recognition argument is Theorem~\ref{thm:reversible-cofiber-recognition},
page~\pageref{thm:reversible-cofiber-recognition}.
The finite-primary deduction from the cited periodicity and nullification
theorems is Proposition~\ref{prop:finite-primary-addition},
page~\pageref{prop:finite-primary-addition}; the exact suspension test is
Proposition~\ref{prop:bounded-reversible-nullification},
page~\pageref{prop:bounded-reversible-nullification}.
These are the proved deductions and constructions supplied in this text.
Their source comparisons and credits specify which inputs are human theorems
and which arguments are assembled here; no priority claim is inferred from
the bounded literature searches.

\tableofcontents''')
# Use the actual existing chapter label, if its historical spelling differs.
chapter=(b/'chapters/excision.tex').read_text()
if r'\label{chap:excision}' not in chapter:
 t=t.replace('in Chapter~\\ref{chap:excision}.','in the excision chapter.')
p.write_text(t)
p=b/'TOME_references.bib';t=p.read_text()
for key in ['Shoikhet2016TAC','Kaledin2018Glue']:
 pattern=re.compile(r'(@article\{'+key+r',.*?)(\n\})',re.S)
 m=pattern.search(t);assert m
 assert 'keywords=' not in m.group(1) and 'keywords =' not in m.group(1)
 entry=m.group(1).rstrip()
 if not entry.endswith(','):entry+=','
 entry+='\n  keywords = {verified}'
 t=t[:m.start()]+entry+m.group(2)+t[m.end():]
p.write_text(t)
receipt={'amended_at_utc':now,'snapshot03_unchanged':True,
 'changes':['One literal printed corollary now contains the full B11 scope; its inventory row has one actual TeX label','Required New findings guide with proof page references restored','Published Shoikhet and Kaledin entries marked verified at the actually read loci'],
 'mathematical_status_changes':0,'next_build':'pending','aspherical_core_sha256':hashlib.sha256((b/'chapters/aspherical_core.tex').read_bytes()).hexdigest()}
(b/'records/CHECKPOINT03_EDITORIAL_AMENDMENT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
