#!/usr/bin/env python3
"""Adopt the separately sealed whole-factorization retract proof."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json
B=Path(__file__).resolve().parents[1]
R=B/'records/C3_NET_ADMISSION'
P=B/'chapters/slices.tex'
assert not (R/'RETRACT_SIMPLIFICATION.json').exists()
s=P.read_text()
start=s.index('\\emph{The missing object of a retract.}')
end=s.index('For the\nlast two assertions,',start)
# This includes the previous general-sufficiency conclusion, but not the
# special cases. Preserve the exact old source in the admission record.
(R/'slices_before_retract_simplification.tex').write_text(s)
fragment=(B/'records/C3_NET_SECOND_INDEPENDENT/optional_retract_simplification.tex').read_text()
fragment=fragment[fragment.index('\\emph{Sources in the image and retracts.}'):]
old=r'''\[
 d\xrightarrow{i}u(c)\xrightarrow{r}d,\qquad ri=1_d,
 \qquad
 x\xrightarrow{j}z\xrightarrow{h}x,\qquad hj=1_x,
 \qquad pj=si,\quad ph=sr.
\]'''
new=r'''\[
\begin{gathered}
 d\xrightarrow{i}u(c)\xrightarrow{r}d,\qquad ri=1_d,\\
 x\xrightarrow{j}z\xrightarrow{h}x,\qquad hj=1_x,\\
 pj=si,\qquad ph=sr.
\end{gathered}
\]'''
assert old in fragment
fragment=fragment.replace(old,new)
s=s[:start]+fragment+'\n'+s[end:]
oldcredit=r'''The general sufficiency argument has also been independently reconstructed
in this continuation using the comma categories of the projection of
factorization categories. In that proof a fibre with an initial object
starts the propagation of constants; a genuine one-sided retract reduces
the remaining sources to this case. This alternative derivation is due to
GPT-6 Astra (OpenAI), ChatGPT Pro mode,
\texttt{SERIES\_BOOK\_VI\_C3}, \texttt{TOME\_VI\_B}.
The earlier proof above and the alternative agree without assuming that
the other composite of a retract is an identity.'''
newcredit=r'''The whole-factorization retract step in the preceding proof comes from
an independent reconstruction by GPT-6 Astra (OpenAI), ChatGPT Pro mode,
\texttt{SERIES\_BOOK\_VI\_C3}, \texttt{TOME\_VI\_B}.
A fibre with an initial object starts the propagation of constants;
a genuine one-sided retract reduces the remaining sources to this case.
The earlier proof, preserved in the records, instead propagated over a
category of factorizations of the retract idempotent. Both arguments
keep the other composite distinct from an identity.'''
assert oldcredit in s
s=s.replace(oldcredit,newcredit)
P.write_text(s)
now=datetime.now(timezone.utc).isoformat()
p=B/'CHECK_EVENTS.tsv'
with p.open() as f:
 z=csv.DictReader(f,delimiter='\t'); fields=z.fieldnames; rows=list(z)
rows.append(dict(statement_id='thm:net-suspension',date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B; coordinator',type='targeted proof check',outcome='Adopted and checked the separately sealed alternative: initial fibre for source in image, then an exact retract of entire factorization categories. Explicit strict-base-change isomorphism added. The longer valid C2 proof is preserved; this is a simplification, not a repair. Exact text/hashes in records/C3_NET_ADMISSION/RETRACT_SIMPLIFICATION.json.',original_statement_id='thm:net-suspension'))
with p.open('w',newline='') as f:
 z=csv.DictWriter(f,fieldnames=fields,delimiter='\t'); z.writeheader(); z.writerows(rows)
receipt=dict(at_utc=now,source='records/C3_NET_SECOND_INDEPENDENT/optional_retract_simplification.tex',first_derivation_sha256='4c1ad906993b13b556edb132d80a7fe5adcaa257dee3879909e922d7f931ba2f',before_sha256=hashlib.sha256((R/'slices_before_retract_simplification.tex').read_bytes()).hexdigest(),after_sha256=hashlib.sha256(P.read_bytes()).hexdigest(),statement_changed=False,layout_change='Split the two retract diagrams into a gathered display.',scope='The alternative after exposure instantiates the argument already sealed independently; the original valid proof remains in records.')
(R/'RETRACT_SIMPLIFICATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
