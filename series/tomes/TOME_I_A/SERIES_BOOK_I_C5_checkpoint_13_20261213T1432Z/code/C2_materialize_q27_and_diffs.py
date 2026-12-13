#!/usr/bin/env python3
"""Editorial derivative of the sealed Q27 proof; immutable sources stay intact."""
from pathlib import Path
import datetime,difflib,hashlib,json,re
root=Path(__file__).resolve().parents[1]
rec=root/'records/C2_INTEGRATION'
def sha(b):return hashlib.sha256(b).hexdigest()
receipts=[]
for key,initial,final in [('Q27','Q27_INITIAL_CLOUD.txt','Q27_FINAL_CLOUD.txt'),('PD_ABSOLUTE','PD_ABSOLUTE_INITIAL.md','PD_ABSOLUTE_FINAL_CLOUD.txt')]:
 a=(rec/initial).read_bytes();b=(rec/final).read_bytes()
 diff=''.join(difflib.unified_diff(a.decode().splitlines(keepends=True),b.decode().splitlines(keepends=True),fromfile=initial,tofile=final))
 target=rec/(key+'_INITIAL_FINAL.actual.diff')
 target.write_text(diff)
 receipts.append({'candidate':key,'initial_path':initial,'initial_sha256':sha(a),'final_path':final,'final_sha256':sha(b),'diff_path':target.name,'diff_sha256':sha(diff.encode()),'diff_lines':len(diff.splitlines()),'interpretation':'Actual unified text difference, including native-document headers and seals; not a mathematical test.'})
final=(rec/'Q27_FINAL_CLOUD.txt').read_text()
assert sha(final.encode())=='2bc62df3d85d9026d90ed7797b5bc9cabf269619624fa9de654d4b097aa3844d'
body=final[final.index('\\section*{1. Statement and conventions}'):final.index('\\section*{9. Human primary-source ledger')]
removed=[]
patterns=[
 r'This resolves the first source obligation left open in INITIAL\. ',
 r'The disk-complex resolution construction recalled in INITIAL.*?(?=\n\n)',
 r'This replaces the tentative universal-contravariant-delta-functor route left open in INITIAL\..*?(?=\n\n)',
 r' These are explicit symbolic hand controls, not executed matrix computations\.',
 r'The exact statement has now been proved under the explicitly supplied second-total definitions\..*?(?=\n\n|\Z)'
]
for pattern in patterns:
 body,n=re.subn(pattern,lambda m:(removed.append(m.group(0)) or ''),body,flags=re.S)
body=body.replace('The claim to prove is: ',r'\begin{theorem}[Derived lower shriek]\label{thm:c2q27:derived-lower-shriek}'+'\n')
closing='The proof below uses no general preservation of flatness by transition left adjoints.'
body=body.replace(closing,r'\end{theorem}'+'\n'+closing)
body=re.sub(r'\\section\*\{([1-8])\. ([^}]+)\}',lambda m:r'\subsection{'+m.group(2)+'}'+r'\label{subsec:c2q27:'+m.group(1)+'}',body)
tags=re.findall(r'\\tag\{([0-9.]+)\}',body)
for tag in tags:
 body=body.replace(r'\tag{'+tag+'}',r'\tag{Q27.'+tag+'}'+r'\label{eq:c2q27:'+tag.replace('.','-')+'}')
 body=body.replace('('+tag+')',r'\eqref{eq:c2q27:'+tag.replace('.','-')+'}')
for n in range(1,9):body=body.replace('§'+str(n),r'Section~\ref{subsec:c2q27:'+str(n)+'}')
body=body.replace('Section18.28','Section~18.28').replace('Lemma13.','Lemma~13.').replace('Lemmas13.','Lemmas~13.').replace('Proposition13.','Proposition~13.').replace('Theorem19.','Theorem~19.').replace('Section13.','Section~13.')
for tag in ['01DQ','07A5','05T7','06XN','06XW','05T3','015F','0FNC','070J']:
 body=body.replace('Tag'+tag,'Tag~'+tag)
body=body.replace('Lemma10','Lemma~10').replace('Lemmas2–3','Lemmas~2--3')
prefix=r'''% Editorial derivative of the immutable Q27 FINAL, 2026-12-11.
% Exact assertion: E:OQ1022_Q27:thm-4.1. No extra collected theorem is asserted.
\section{Derived lower shriek on second total categories}
\label{sec:c2q27}
Throughout this section the rings are commutative, as in the exact
statement reconstructed here.
The distinction between levelwise flatness and acyclicity for a total left
adjoint is essential in this construction. The standard resolution of
induction preserves the transition data needed to compute the derived
functor. The general inputs on derived functors and modules on ringed
sites are from the Stacks Project, at the individual locators specified
below; see also \citep[Tags~05T7, 06XN, 0FNC, 03EQ]{Stacks}.

'''
body=prefix+body.strip()+'\n'
out=root/'chapters/10_q27_derived_lower_shriek.tex';out.write_text(body)
receipt={'created_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':'Q27_FINAL_CLOUD.txt','source_sha256':sha(final.encode()),'derivative_path':str(out.relative_to(root)),'derivative_sha256':sha(body.encode()),'bytes':len(body.encode()),'editorial_changes':['Added theorem and section labels, retained all eight mathematical sections.','Changed local equation tags to globally unique Q27 tags and references.','Removed only explicit reconstruction/process commentary listed below; immutable FINAL and its chronological qualifications remain in records.','Added existing Stacks bibliography key; no new mathematical claim or independent method.'],'removed_process_text':removed,'exact_inventory_binding':'pending; this derivative does not itself admit a collected theorem','build_status':'not yet compiled','diffs':receipts}
(rec/'Q27_DERIVATIVE_AND_DIFF_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'derivative_bytes':receipt['bytes'],'sha256':receipt['derivative_sha256'],'equation_tags':len(tags),'diffs':receipts},indent=2))
