#!/usr/bin/env python3
"""Merge a redundant factor lemma into the already printed stronger result."""
from pathlib import Path
from datetime import datetime, timezone
import csv, io, json, hashlib, re, ast, os
B=Path(__file__).resolve().parents[1]
R=B/'records/C3_FINMON_B05_FACTOR_CONSOLIDATION'
OLD='lem:finmon-five-sphere-resolution'; NEW='par:finmon-five-factor'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def enc(fields,rows):
 s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);return s.getvalue().encode()
assert not R.exists()
now=datetime.now(timezone.utc).isoformat();writes={};retired={};changes=[]
chapter=B/'chapters/finmon_b05_completed.tex';oldtex=chapter.read_text()
assert sha(chapter)=='8a62392eb96bdd724ba5ddd835bae3414fa2eeda257b0cacd6b86f69af395d9a'
start=oldtex.index('\\begin{lemma}[The five-element sphere and its resolution]')
end=oldtex.index('\\end{proof}',start)+len('\\end{proof}')
specialization=r'''\paragraph{The factor in the existing rectangular-band resolution.}
\label{par:finmon-five-factor}
Put
\[
 N=\{1\}\sqcup\{a_{ij}:i,j\in\{0,1\}\},\qquad
 a_{ij}a_{k\ell}=a_{i\ell},
\]
with a new two-sided identity. This is the case $r=c=2$ of
Proposition~\ref{prop:band31-wedge}, already stated there with the exact
Fiedorowicz and Steinberg source locators, so $BN\simeq S^2$.
For the tensor calculation fix the left-module form of the first
resolution in the paragraph on two integral resolutions
(\ref{par:band31-resolutions}). In the notation
\[
 A=\Z[N],\qquad e=a_{00},\qquad E=Ae,\qquad
 K=\bigoplus_{i,j\in\{0,1\}}\Z a_{ij},\qquad v=a_{10}-a_{00},
\]
its terms and maps are
\[
 P_2=K\xrightarrow{d_2}P_1=A\xrightarrow{d_1}P_0=E
 \xrightarrow{\varepsilon}\Z,
 \qquad d_2(k)=k,\quad d_1(x)=xv,\quad
 \varepsilon(a_{00})=\varepsilon(a_{10})=1.
\]
The preceding proof in Section~\ref{sec:band31} supplies exactness and
projectivity. This choice of column basis fixes the signs in the product
differentials below; it introduces no additional sphere or resolution theorem.
'''
tex=oldtex[:start]+specialization+oldtex[end:]
tex=tex.replace('The monoid $M=N\\times N$, with $N$ as in\nLemma~\\ref{lem:finmon-five-sphere-resolution}, has exactly $25$ elements',
                'The monoid $M=N\\times N$, with $N$ defined above, has exactly $25$ elements')
assert OLD not in tex
assert len(re.findall(r'\\begin\{(?:theorem|lemma)\}',tex))==2
writes['chapters/finmon_b05_completed.tex']=tex.encode()
bp=B/'chapters/band_ideal.tex';band=bp.read_text();anchor='\\paragraph{Two integral resolutions.}'
assert band.count(anchor)==1 and 'par:band31-resolutions' not in band
writes['chapters/band_ideal.tex']=band.replace(anchor,anchor+'\n\\label{par:band31-resolutions}').encode()
fields,rows=read(B/'INVENTORY.tsv');oldrow=next(r for r in rows if r['row_id']=='B-PRINTED-C3-FINMON-B05-02')
retired['INVENTORY.tsv']=[oldrow];rows=[r for r in rows if r is not oldrow]
formal={m[0]:' '.join(m[1].split()) for m in re.findall(r'\\begin\{theorem\}\[[^]]+\]\s*\\label\{([^}]+)\}([\s\S]*?)\\end\{theorem\}',tex)}
for r in rows:
 before=dict(r)
 if r['row_id']=='B-01198':r['printed_components']='prop:band31-wedge;par:band31-resolutions;thm:finmon-product25'
 if r['row_id']=='B-PRINTED-C3-FINMON-B05-03':
  r['statement']=formal['thm:finmon-product25'];r['place']='Chapter 4, expected Theorem 4.261; fresh production must confirm'
 if r['row_id'] in ['B-01195','B-01198','B-PRINTED-C3-FINMON-B05-01','B-PRINTED-C3-FINMON-B05-03']:
  r['checks']+=' Factor consolidation after full existing Section band31 read: records/C3_FINMON_B05_FACTOR_CONSOLIDATION.'
 if r!=before:changes.append(dict(table='INVENTORY.tsv',before=before,after=dict(r)))
writes['INVENTORY.tsv']=enc(fields,rows)
for name,key in [('PROVENANCE.tsv','statement'),('SOURCE_TIERS.tsv','printed_label'),('METHOD_CREDITS.tsv','label'),('CHECK_EVENTS.tsv','statement_id')]:
 fields,rows=read(B/name)
 for r in rows:
  before=dict(r)
  if OLD in r[key]:
   r[key]=('Unnumbered factor specialization ['+NEW+']') if key=='statement' else NEW
   if name=='CHECK_EVENTS.tsv':r['outcome']+=' This factor-component check is keyed to the printed unnumbered specialization after removal of the redundant numbered lemma; its complete checked proof remains in the immutable FIRST and comparison, while the book uses the earlier stronger result and resolution.'
   if name=='PROVENANCE.tsv' and r['role']=='new':r['new_and_whose']+=' The redundant numbered re-proof is retained only in the sealed derivation; the tome now uses the earlier general result and resolution, with this unnumbered basis specialization.'
  elif name=='PROVENANCE.tsv' and 'thm:finmon-product25' in r[key]:r[key]='Theorem 4.261 (expected) [thm:finmon-product25]'
  if r!=before:changes.append(dict(table=name,before=before,after=dict(r)))
 writes[name]=enc(fields,rows)
fields,rows=read(B/'STATEMENT_STATUS.tsv');retired['STATEMENT_STATUS.tsv']=[r for r in rows if r['printed_label']==OLD]
assert len(retired['STATEMENT_STATUS.tsv'])==1
writes['STATEMENT_STATUS.tsv']=enc(fields,[r for r in rows if r['printed_label']!=OLD])
builder=(B/'code/build_statement_status.py').read_text();lines=builder.splitlines(keepends=True)
removed=[l for l in lines if l.startswith(OLD+'|')];assert len(removed)==1
builder=''.join(l for l in lines if not l.startswith(OLD+'|'));ast.parse(builder);writes['code/build_statement_status.py']=builder.encode()
R.mkdir();before={n:sha(B/n) for n in writes}
(R/'REVIEW.json').write_text(json.dumps(dict(at_utc=now,attribution=ATTR,
 reason='Operative prompt585--603 requires one strongest checked scope and exact citation of known results. Root read all168lines of existing band_ideal.tex: its general wedge proposition and full integral resolutions already contain the new factor lemma. The factor re-proof is therefore retained in the sealed independent record, not duplicated as a new numbered book result.',
 scope='Both original decisions and both full main proofs remain. The product still prints all five modules and four differentials; its factor is the explicitly chosen column specialization of the already proved general resolution. No mathematical claim or hypothesis weakened.',
 old_formal_label=OLD,new_unnumbered_label=NEW,existing_labels=['prop:band31-wedge','par:band31-resolutions'],
 prior_admission='C3_FINMON_B05_COMPLETED_ADMISSION; immutable three-component intermediate state, later consolidated here',
 historical_review='Review06 captured the preceding integrated state at its actual scheduled time; this subsequent editorial consolidation is not additional mathematical movement.',
 before_sha256=before,retired_rows=retired,metadata_changes=changes,removed_builder_decision=removed[0]),indent=2)+'\n')
for n,data in writes.items():
 p=B/n;t=p.with_name(p.name+'.factor-merge.tmp');assert not t.exists();t.write_bytes(data);os.replace(t,p)
(R/'AFTER_SHA256.json').write_text(json.dumps({n:sha(B/n) for n in writes},indent=2)+'\n')
for name in ['README.md','REPORT.md']:
 p=B/name;old=p.read_text()
 intro=('## C3 current state \u2014 '+now+'\n\n'
 'The two completed FINMON05 original results remain admitted. Their section now contains two new numbered theorems, expected4.260--4.261, and an unnumbered factor specialization. The five-element factor uses the already printed stronger rectangular-band result and its full integral resolutions; its independent re-proof remains in the sealed companion. This consolidation implements the instruction to print a known result once at its strongest scope. The original inventory remains2994determinate /28open or partial /1601pending out of4623. There are1802numbered statements plus three registered open discussions;55of106ideas are placed;50source findings have matching appendix fields.\n\n'
 'Production10 is pending: the accepted Production09 PDFs predate this section and the three newest source findings. The complete current proof retains the unconditional corner obstruction, the explicitly conditional homology table, and every module and differential of the integral product resolution. Exact correction and current hashes: records/C3_FINMON_B05_FACTOR_CONSOLIDATION.\n\n'
 'Review06 ran at13:18:51UTC on its stable prior snapshot and recorded continued movement. This subsequent duplicate removal adds no mathematical movement. Checkpoint11 is due13:33:51UTC; the next formal review14:18:51UTC. TomeB remains incomplete and active; TomeA remains unopened. Earlier blocks below are historical.\n\n')
 p.write_text(intro+old)
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n### '+now+' \u2014 redundant factor consolidated\n\nThe full existing general band result and its resolutions absorb the repeated known factor lemma. Both new original decisions remain. Current formal total1802plus3open discussions; original counts2994/28/1601. The immutable FIRST and post comparison retain the complete independent factor proof. Editorial consolidation, not new mathematical movement. Record C3_FINMON_B05_FACTOR_CONSOLIDATION.\n')
(R/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.name+'\n' for p in sorted(R.iterdir()) if p.is_file()))
print(json.dumps(dict(at_utc=now,chapter_sha256=sha(chapter),band_sha256=sha(bp),originals='2994/28/1601',numbered=1802,open_discussions=3),indent=2))
