"""Prepare Chapter 8 for the shared build only when root explicitly executes.
Usage: python code/prepare_conformal_master.py EXPECTED_PRIVATE_CHAPTER_SHA256
No inventory or admission is changed. The existing visual snapshot is reused.
"""
from pathlib import Path
from datetime import datetime,timezone
from collections import defaultdict
import csv,hashlib,io,json,os,re,shutil,sys
csv.field_size_limit(10**9)
R=Path(__file__).resolve().parents[1];W=R.parent/'work_analysis/conformal_chapter'
C=R/'chapters/08_conformal.tex';PRIVATE=W/'08_conformal.tex'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def digest(s):return hashlib.sha256(s.encode()).hexdigest()
def clean(s):return ''.join(x for x in s.splitlines(True) if not x.lstrip().startswith(r'\resultid{'))
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def atomic(p,s):
 q=p.with_name(p.name+'.conformal-tmp');q.write_text(s);os.replace(q,p)
def main():
 assert len(sys.argv)==2,'Pass the root-reviewed private chapter hash.'
 expected=sys.argv[1];assert sha(PRIVATE)==expected
 assert not C.exists(),'Do not replace an existing chapter.'
 receipt=R/'records/CONFORMAL_MASTER_ASSEMBLY.json';assert not receipt.exists()
 assert (R/'records/PROFINITE_ADMISSION_RECEIPT.json').is_file()
 candidate_path=W/'CHAPTER_CANDIDATE_RECEIPT.json';candidate=json.loads(candidate_path.read_text())
 assert candidate['chapter_sha256']==expected
 assert candidate['formal_count']==94 and candidate['candidate_row_count']==339
 for name,h in candidate['files'].items():assert sha(W/name)==h,name
 snapshot=W/'pre_chapter8_build';snap=json.loads((snapshot/'SNAPSHOT_BINDING.json').read_text())
 assert snap['source_binding_sha256']==sha(R.parent/snap['source_binding'])
 for stem,entry in snap['pdfs'].items():
  assert sha(R/(stem+'.pdf'))==sha(snapshot/(stem+'.pdf'))==entry['pdf_sha256']
  assert sha(R/(stem+'.log'))==sha(snapshot/(stem+'.log'))==entry['log_sha256']
 chapter=PRIVATE.read_text();assert r'\resultid{' not in chapter
 assert digest(clean(chapter))==candidate['chapter_mathematical_sha256']
 formal=json.loads((W/'CHAPTER_PRINTED_STATEMENTS.json').read_text());labels={x['label'] for x in formal};assert len(labels)==94
 library=rows(W/'CHAPTER_LIBRARY_LINK_CANDIDATES.tsv');integrations=rows(W/'CHAPTER_INTEGRATION_LINK_CANDIDATES.tsv')
 lib=defaultdict(list);integ=defaultdict(list)
 for x in library:
  assert x['label'] in labels and x['url'].startswith('https://kokunoyumeto.github.io/results-library/')
  v=(x['url'].replace('#',r'\#'),x['library_number'])
  if v not in lib[x['label']]:lib[x['label']].append(v)
 for x in integrations:
  sid=x['integration_id'];assert not any(c in sid for c in '{}\r\n')
  for label in x['printed_labels'].split(';'):
   assert label in labels
   if sid not in integ[label]:integ[label].append(sid)
 annotated=chapter;annotations=[]
 for f in formal:
  label=f['label'];extra=[]
  if integ[label]:extra.append(r'\resultid{'+ '; '.join(r'AI-integrated Stacks \path{'+x+'}' for x in integ[label])+'}')
  if lib[label]:extra.append(r'\resultid{'+ '; '.join(r'\href{'+u+'}{results library '+n+'}' for u,n in lib[label])+'}')
  if extra:
   marker=r'\label{'+label+'}';assert annotated.count(marker)==1;at=annotated.index('\n',annotated.index(marker))+1
   annotated=annotated[:at]+'\n'.join(extra)+'\n'+annotated[at:]
   annotations.append({'label':label,'lines':extra,'library_links':len(lib[label]),'integration_links':len(integ[label])})
 assert clean(annotated)==chapter
 assert sum(x['library_links'] for x in annotations)==candidate['library_links']
 assert sum(x['integration_links'] for x in annotations)==candidate['integration_label_links']
 master=R/'TOME.tex';old_master=master.read_text();assert r'\input{chapters/08_conformal}' not in old_master
 macros=r'''
% Chapter 8 notation; existing operators retain their definitions.
\providecommand{\D}{\mathbb D}
\providecommand{\HH}{\mathbb H}
\providecommand{\PP}{\mathbb P}
\providecommand{\TT}{\mathbb T}
\providecommand{\T}{\mathcal T}
\providecommand{\WP}{\mathrm{WP}}
\providecommand{\area}{\operatorname{Area}}
\providecommand{\grad}{\operatorname{grad}}
\providecommand{\diag}{\operatorname{diag}}
\providecommand{\supp}{\operatorname{supp}}
\providecommand{\Sch}{\mathcal S}
\providecommand{\sech}{\operatorname{sech}}
\providecommand{\arsinh}{\operatorname{arsinh}}
\providecommand{\E}{\mathcal E}
\providecommand{\Lop}{\mathcal L}
'''
 new_master=old_master.replace(r'\begin{document}',macros+'\n'+r'\begin{document}',1)
 paragraph=r'''
Chapter~\ref{ch:cs-working} answers Grothendieck's conformal-surgery questions using Mondello's infinite grafting, Arbarello and Cornalba's account of the Jenkins--Strebel extremal problem, and F\i rat's local cap formulas. The energy and area identities give the exact radius and tensor domains; finite Schwarzian jets recover all lengths. Hubbard and Koch's plumbing, Wolpert's twist formula and Brock and Margalit's isometry theorem supply the precise surface comparisons. Bishop, Younsi, Marshall, Rohde and Lind give the welding inputs, while Rupflin and McMullen supply the bordered metric and collar estimates. The earlier AI conformal papers retain their mathematical and checking credit. The separate original questions, imported human theorems and current explicit proof refinements are stated at each use.
'''
 marker=r'\section*{Authorship and checking}';assert new_master.count(marker)==1;new_master=new_master.replace(marker,paragraph+'\n'+marker,1)
 findings=r'''
\item Theorems~\ref{thm:cs-working-radius-domain}--\ref{thm:cs-working-radius-graph}, with proofs beginning on page~\pageref{thm:cs-working-radius-domain:proof}, give the exact logarithmic-radius and graph-sewing images, including every zero-weight cap limit. Proposition~\ref{prop:cs-working-radius-orange-obstruction}, proved on page~\pageref{prop:cs-working-radius-orange-obstruction:proof}, retains the extremal-length proof and the independent area-defect proof of the finite-length obstruction.
\item Theorems~\ref{thm:cs-working-cap-finite-jets} and~\ref{thm:cs-working-cap-exact}, with proofs on pages~\pageref{thm:cs-working-cap-finite-jets:proof} and~\pageref{thm:cs-working-cap-exact:proof}, recover all lengths from finite cap data and compute the exact one-cut tensor image. The failure of holomorphicity is proved in Theorem~\ref{thm:cs-working-cap-nonholomorphic}.
\item Theorems~\ref{thm:cs-working-toric-fibers}--\ref{thm:cs-working-toric-isotopy}, with proofs beginning on page~\pageref{thm:cs-working-toric-fibers:proof}, give the toric vector fibers, the cubic plumbing calculation and isotopic cuts with different canonical tensors. Corollary~\ref{cor:cs-working-toric-dimensions-disks}, proved on page~\pageref{cor:cs-working-toric-dimensions-disks:proof}, retains the full external-domain equations and the explicit same-fiber canonical witness.
\item Theorems~\ref{thm:cs-working-collar-nonorder} and~\ref{thm:cs-working-collar-explicit}, with proofs beginning on pages~\pageref{thm:cs-working-collar-nonorder:proof} and~\pageref{thm:cs-working-collar-explicit:proof}, establish the collar response and its fixed nonlinear sign-changing example. The componentwise and orientation-cover transports are proved on pages~\pageref{thm:cs-working-collar-components:proof} and~\pageref{cor:cs-working-nonorientable-shape:proof}.
'''
 marker=r'\end{itemize}'+'\n'+r'\tableofcontents';assert new_master.count(marker)==1;new_master=new_master.replace(marker,findings+marker,1)
 marker=r'\input{chapters/07_profinite}';assert new_master.count(marker)==1;new_master=new_master.replace(marker,marker+'\n'+r'\input{chapters/08_conformal}',1)
 bib=R/'TOME_references.bib';old_bib=bib.read_text();addition=(W/'CHAPTER_REFERENCES.bib').read_text();keys=re.findall(r'@\w+\{([^,]+),',addition)
 assert len(keys)==len(set(keys))==27 and addition.count('Verified:')==27
 assert not set(keys)&set(re.findall(r'@\w+\{([^,]+),',old_bib));new_bib=old_bib.rstrip()+'\n\n'+addition
 his=R/'HIS_PASSAGES.tsv';old_his=his.read_bytes();assert old_his.endswith(b'\n');old_rows=rows(his);new_rows=rows(W/'CHAPTER_HIS_PASSAGE_CANDIDATES.tsv')
 assert len(new_rows)==1 and not {x['id'] for x in old_rows}&{x['id'] for x in new_rows}
 assert all(x['commentary'].strip() and r'\hispassage{'+x['id']+'}' in annotated for x in new_rows)
 buff=io.StringIO(newline='');q=csv.DictWriter(buff,fieldnames=list(old_rows[0]),delimiter='\t',lineterminator='\n');q.writerows(new_rows);new_his=old_his+buff.getvalue().encode()
 overlay=json.loads((W/'BUILD_READER_OVERLAY_RECEIPT.json').read_text());assert sha(R/'code/build.py')==overlay['after_sha256']
 stage=W/'master_assembly_before';assert not stage.exists();stage.mkdir()
 for p in [master,bib,his]:shutil.copyfile(p,stage/p.name)
 literature=R/'LITERATURE.tsv';old_literature=literature.read_bytes() if literature.exists() else None
 try:
  atomic(C,annotated);atomic(master,new_master);atomic(bib,new_bib);his.write_bytes(new_his)
  support=R/'code/record_support.py';prefix=support.read_text().split('\nmetadata={}',1)[0];exec(compile(prefix,str(support),'exec'),{'__file__':str(support)})
  rec={'at':datetime.now(timezone.utc).isoformat(),'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root','chapter_before_sha256':expected,'chapter_sha256':sha(C),'mathematical_text_sha256':digest(chapter),'annotation_identity':'Removing complete resultid lines gives the reviewed private chapter byte for byte.','annotations':annotations,'master_before_sha256':digest(old_master),'master_after_sha256':sha(master),'bibliography_before_sha256':digest(old_bib),'bibliography_after_sha256':sha(bib),'new_bibliography_keys':keys,'his_passages_added':new_rows,'his_before_sha256':hashlib.sha256(old_his).hexdigest(),'his_after_sha256':sha(his),'candidate_receipt_before_annotation_sha256':sha(candidate_path),'unchanged_prior_visual_snapshot_sha256':sha(snapshot/'SNAPSHOT_BINDING.json'),'approved_previous_page_hashes':str((snapshot/'APPROVED_PAGE_PIXELS.json').relative_to(R.parent)),'inventory_mutated':False,'admission_approved':False}
  atomic(receipt,json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
 except Exception:
  if C.exists():C.unlink()
  atomic(master,old_master);atomic(bib,old_bib);his.write_bytes(old_his)
  if old_literature is not None:literature.write_bytes(old_literature)
  raise
 print(json.dumps({k:v for k,v in rec.items() if k!='annotations'},indent=2))
if __name__=='__main__':main()
