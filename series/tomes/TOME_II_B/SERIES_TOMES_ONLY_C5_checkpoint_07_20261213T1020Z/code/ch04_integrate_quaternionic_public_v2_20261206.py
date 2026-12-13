"""Install the reviewed quaternionic text, retaining all prior/candidate bytes."""
import csv, datetime, difflib, hashlib, json, os, re, shutil
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PACK=ROOT.parent/'offline_exact_20261206/s1/public_quaternionic_integration_v1_20261206'
RETAIN=ROOT/'records/CH04_QUATERNIONIC_PUBLIC_INTEGRATION_V1_20261206'
AUDIT=ROOT/'records/CH04_QUATERNIONIC_ROOT_PUBLIC_INTEGRATION_V2_20261206'

def sha(b): return hashlib.sha256(b).hexdigest()
def ident(p): return {'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())}
def once(s,a,b):
 assert s.count(a)==1, a
 return s.replace(a,b)
def write_new(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)

def main():
 started=datetime.datetime.now(datetime.timezone.utc).isoformat()
 receipt=PACK/'PUBLIC_INTEGRATION_RECEIPT.json'
 assert sha(receipt.read_bytes())=='a7f3715bf5ad31f9b04036c9cc0c7f8d7ac8ed3278bae171d1ad8a95d4aa833d'
 manifest=json.loads(receipt.read_text())
 expected={x['path']:x for x in manifest['files']}
 actual={str(p.relative_to(PACK)) for p in PACK.rglob('*') if p.is_file()}
 assert actual==set(expected)|{'PUBLIC_INTEGRATION_RECEIPT.json'} and len(actual)==38
 for name,r in expected.items():assert ident(PACK/name)=={'bytes':r['bytes'],'sha256':r['sha256']}
 assert not RETAIN.exists() and not AUDIT.exists()
 for p in (PACK/'baseline/canonical').rglob('*'):
  if p.is_file():assert (ROOT/p.relative_to(PACK/'baseline/canonical')).read_bytes()==p.read_bytes()
 candidates={str(p.relative_to(PACK/'candidates')):p.read_text() for p in (PACK/'candidates').rglob('*') if p.is_file()}
 assert len(candidates)==9
 for name in candidates:
  if name.startswith('chapters/04_quaternionic_'):assert not (ROOT/name).exists()
 style=(ROOT/'tools/resultslinks.sty').read_text()
 assert 'quaternionicconeresultlink' not in style
 with (ROOT.parent/'source/index/LIBRARY.tsv').open() as f:
  links=[x for x in csv.DictReader(f,delimiter='\t') if x['eid']=='E:VOL_III_A_MOTIVES_papers:thm-axes-quaternionic-cone']
 assert len(links)==1 and links[0]['library_number']=='465.38' and not links[0]['survivor']
 url=links[0]['url']
 assert url=='https://kokunoyumeto.github.io/results-library/c/0465/index.html#e-vol-iii-a-motives-papers-thm-axes-quaternionic-cone'

 setup=candidates['chapters/04_quaternionic_setup.tex']
 setup=once(setup,r'\citet[Theorem~1.1.15 and Corollary~1.1.16]',r'\citet[Theorem~1.1.15 and Corollary~1.1.16, p.~13]')
 setup=once(setup,r'\citet[Theorems~6.2--6.3]',r'\citet[Theorems~6.2--6.3, pp.~17--19]')
 setup=once(setup,r'\citep[\S\,5]',r'\citep[\S\,5, pp.~22--27]')
 setup=once(setup,r'\citet[Corollary~1.11 and \S\S\,3.4.1, 4.3--4.4]',
     r'\citet[Corollary~1.11, p.~6; Lemma~4.5, p.~30;'+'\n'+
     r'\S\,3.4.1, pp.~22--26; \S\S\,4.3--4.4, pp.~31--32]')
 setup=once(setup,r'\citet[Theorems~3.2, 4.2 and 4.4]{CH04quatCattani2008}.',
     r'\citet[Theorems~3.2, 4.2 and 4.4, pp.~8--9, 11--12]{CH04quatCattani2008}.'+'\n'+
     r'His Theorem~4.4 states primitive positivity in the range \(m+2\leq k\)'+'\n'+
     r'in his notation. The image quotients above supply the terminal weights'+'\n'+
     r'used here.')
 outline=r"""The normalization is determined by the metric adjoint and the
Hodge star. The proof has three steps.
\begin{enumerate}
\item The adjoint commutator decomposes the exterior algebra into
Lefschetz strings and identifies the primitive kernel.
\item The four basis vectors in each quaternionic pair determine
the Hodge star as a signed Weyl operator.
\item That operator reverses a primitive string; its factorial
coefficient gives the asserted norm and sign.
\end{enumerate}

"""
 setup=once(setup,'\\end{lemma}\n\n\\begin{proof}','\\end{lemma}\n\n'+outline+'\\begin{proof}')
 setup+=r"""

\paragraph{The initial mixed case.}
The same calculation applies to every positive definite quaternionic
form, after choosing its orthonormal basis; the fixed volume differs
by a positive scalar. Thus the ordinary exterior algebra is polarized
by the physical positive cone. Let \(C_1,\ldots,C_q\) belong to that
cone, where \(q=d-k\). Successive image quotients remain polarized and
have weights \(d-1,\ldots,d-q=k\). Before the \(i\)-th quotient,
the weight is \(d-i+1>k\), so hard Lefschetz makes multiplication
by \(C_i\) injective in degree \(k\). The terminal degree-\(k\)
space is therefore the original \(\Lambda^kW\), and its middle
pairing is \(Q_{1,C_1\cdots C_q}^k\). Its Poincaré duality gives
the mixed Lefschetz isomorphism, and its ordinary primitive
positivity gives the mixed primitive inequality for every further
physical positive direction. This initializes the empty-prefix case.
"""
 candidates['chapters/04_quaternionic_setup.tex']=setup
 candidates['chapters/04_quaternionic_boundary.tex']=once(
     candidates['chapters/04_quaternionic_boundary.tex'],
     r'\label{thm:ch04-quaternionic-boundary}',
     r'\label{thm:ch04-quaternionic-boundary}'+'\n'+r'\quaternionicconeresultlink{}')
 candidates['tools/resultslinks.sty']=style+'\n'+r'\newcommand{\quaternionicconeresultlink}{\resultlibrary{465.38}{'+url.replace('#',r'\#')+'}}\n'
 base=(PACK/'baseline/canonical/TOME_references.bib').read_text()
 bib=candidates['TOME_references.bib'];assert bib.startswith(base)
 extra=bib[len(base):]
 assert extra.count('  note = {')==6
 extra=extra.replace('  note = {','  note = {Verified: primary version opened and cited locators matched; ')
 extra=extra.replace('Theorem~1.1.15 and Corollary~1.1.16;', 'Theorem~1.1.15 and Corollary~1.1.16, p.~13;')
 extra=extra.replace('Section~5; version 7','Section~5, pp.~22--27; version 7')
 extra=extra.replace('Corollary~1.11, Section~3.4.1 and Sections~4.3--4.4;',
     'Corollary~1.11, p.~6; Lemma~4.5, p.~30; Section~3.4.1, pp.~22--26; Sections~4.3--4.4, pp.~31--32;')
 extra=extra.replace('preprint pp.~8, 11--12;', 'preprint pp.~8--9, 11--12;')
 candidates['TOME_references.bib']=base+extra
 assert not re.search(r'author\s*=',extra.split('@misc{CH04quatOwnPositiveForms2026,',1)[1].split('\n}',1)[0])

 # Every input to the failed v25 encoding is already routed away from
 # the four masters and from the mutable build/public files it needs.
 replay=json.loads((ROOT/'records/CHECKPOINT25_V25_SIZE_REJECTION_20261206/REPLAY_INPUT_MAP_V2.json').read_text())
 build_paths=['records/BUILD_REPORT.json']
 for edition in ('TOME','TOME_WITH_HIS_TEXT'):
  build_paths += [edition+'.'+ext for ext in ('aux','bbl','blg','log','out','toc','pdf')]
  build_paths += ['logs/'+edition+'_full_parallel_'+str(i)+'.txt' for i in range(1,6)]
  build_paths += ['logs/bibtex_'+edition+'.txt']
 build_paths += ['logs/fill_his.txt','logs/passage_headers.txt']
 mutable=set(candidates)|set(build_paths)|{'INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','records/INVENTORY_AMENDMENTS.jsonl'}
 for row in replay['files']:
  assert not (row['path'] in mutable and row['retained_path']==row['path']),row['path']

 shutil.copytree(PACK,RETAIN)
 for name in actual:assert (RETAIN/name).read_bytes()==(PACK/name).read_bytes()
 AUDIT.mkdir()
 before={}
 for name in sorted(set(candidates)|set(build_paths)):
  p=ROOT/name
  if p.exists():
   before[name]=ident(p)
   target=AUDIT/'before'/name
   target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,target)
   assert ident(target)==before[name]
  else:before[name]=None
 installed=[]
 for name,text in sorted(candidates.items()):
  b=text.encode()
  write_new(AUDIT/'candidates'/name,b)
  reference=(PACK/'candidates'/name)
  old=reference.read_text() if reference.exists() else (ROOT/name).read_text()
  delta=''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='reviewed_v1/'+name,tofile='root_v2/'+name))
  if delta:write_new(AUDIT/'diffs'/(name.replace('/','__')+'.diff'),delta.encode())
  p=ROOT/name
  if before[name] is None:assert not p.exists()
  else:assert ident(p)==before[name]
  tmp=p.with_name(p.name+'.quaternionic_v2.tmp')
  write_new(tmp,b);os.replace(tmp,p)
  assert p.read_bytes()==b
  installed.append({'path':name,**ident(p)})
 notes="""Root reviewed the complete S1 handoff, all nine exact diffs and the primary-locator ledger before installation. The accepted five mathematical bodies and earlier proof/source audits supply the mathematical basis; this is editorial integration, not another independent reproof. The root overlay adds explicit verified bibliography notes, precise primary pages, a three-step ordinary-normalization outline, the initial mixed case from already polarized image quotients, Cattani's actual primitive range, and the exact 465.38 library hook. Its initial mixed argument uses only the ordinary normalization, image descent and low-degree Lefschetz injectivity, without invoking the boundary theorem. All old drafts and the frozen S1 packet remain byte-exact. Both builds, their visual inspection, the scoped master transaction and whole-chapter admission are separate pending gates. The apolar example is not yet inserted."""
 record={'started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
  'review':notes,'source_packet_sha256':sha(receipt.read_bytes()),'source_packet_files':38,
  'before':before,'installed':installed,'library_identity':links[0],
  'primary_pages_newly_confirmed':{'AHL':'Corollary 1.11 p.6; Section 3.4.1 pp.22–26; Theorem 3.10 p.23; Lemma 4.5 p.30; Sections 4.3–4.4 pp.31–32','own_positive_forms':'Section 5 pp.22–27; version7,3 December2026'},
  'public_compile':'pending','visual_review':'pending','master_mutation':False,'chapter_4_admitted':False}
 write_new(AUDIT/'ROOT_REVIEW_AND_INSTALLATION.json',(json.dumps(record,indent=2,ensure_ascii=False)+'\n').encode())
 with (ROOT/'REPORT.md').open('a') as f:
  f.write('\n\n### Quaternionic public integration, '+record['completed_utc']+'\n\n'+notes+'\n')
 print(json.dumps({'record':str(AUDIT/'ROOT_REVIEW_AND_INSTALLATION.json'),'installed':installed,'build_inputs_preserved':len(before)},indent=2))

if __name__=='__main__':main()
