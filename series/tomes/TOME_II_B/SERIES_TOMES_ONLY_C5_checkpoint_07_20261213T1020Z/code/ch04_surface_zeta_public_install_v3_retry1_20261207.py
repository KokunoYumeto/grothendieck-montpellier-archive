"""Install reviewed public sources; retain every beforeimage; never promote masters."""
from pathlib import Path
import datetime,difflib,hashlib,json,re,shutil
B=Path('/workspace/scratch/5bf771930fc0')
R=B/'TOME_II_B'
C=B/'offline_exact_20261206/root/surface_public_candidate_v3_20261207T0013Z'
D=R/'records/CH04_SURFACE_ZETA_PUBLIC_INSTALL_V3_20261207'
assert not D.exists()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def ident(p):
 v=p.read_bytes();return {'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()}
def retain(src,dest):
 dest.parent.mkdir(parents=True,exist_ok=True)
 assert not dest.exists();shutil.copy2(src,dest);assert ident(src)==ident(dest)
 return {'source':str(src),'path':str(dest.relative_to(R)),**ident(dest)}
manifest=json.loads((C/'CANDIDATE_CENSUS.json').read_text())
for row in manifest['files']:assert ident(C/row['path'])=={k:row[k] for k in ('bytes','sha256')}
main_names=['04_surface_zeta_sieve.tex','04_surface_prime_to_covers.tex','04_surface_prescribed_zeta.tex']
labels=[x for n in main_names for x in re.findall(r'\\label\{([^}]+)\}',(C/n).read_text())]
assert len(labels)==len(set(labels))==11
old_public='\n'.join(p.read_text() for p in (R/'chapters').glob('*.tex'))
old_labels=set(re.findall(r'\\label\{([^}]+)\}',old_public))
assert not old_labels.intersection(labels)
new_bib=(C/'BIBLIOGRAPHY_ADDITIONS.bib').read_text()
new_keys=re.findall(r'@\w+\{([^,]+),',new_bib)
old_bib=(R/'TOME_references.bib').read_text()
assert len(new_keys)==len(set(new_keys))==4
assert not set(new_keys).intersection(re.findall(r'@\w+\{([^,]+),',old_bib))
hooks=(C/'RESULT_LINKS_ADDITIONS.tex').read_text()
for cmd in re.findall(r'\\newcommand\{(\\[^}]+)\}',hooks):assert cmd not in (R/'tools/resultslinks.sty').read_text()
final_review=B/'offline_exact_20261206/prime_to_cover_physical_v3_receipt_20261207T001440Z/PHYSICAL_V3_FINAL_RECEIPT.md'
assert ident(final_review)['sha256']=='068f8251e8ed823e14d5e4a108d21de980505b1d5be3af2d04d4562e776bce8d'
master_names=['INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv','records/INVENTORY_AMENDMENTS.jsonl']
masters={n:ident(R/n) for n in master_names}
D.mkdir()
retained=[]
packets=[
 ('candidate_v2',B/'offline_exact_20261206/root/surface_public_candidate_v2_20261206T2359Z'),
 ('candidate_v3',C),
 ('exposed_v1',B/'offline_exact_20261206/prime_to_cover_exposed_public_audit_20261207T000322Z'),
 ('exposed_v2_scope',B/'offline_exact_20261206/prime_to_cover_exposed_v2_delta_20261207T000838Z'),
 ('physical_v3',final_review.parent),
 ('publication_mapping',B/'offline_exact_20261206/s2/post_return_20261206T2319Z/surface_publication_mapping_v1_20261207T0005Z')]
for name,src in packets:
 for p in sorted(src.rglob('*')):
  if p.is_file():
   assert p.stat().st_size<2000000
   retained.append(retain(p,D/'reviewed_inputs'/name/p.relative_to(src)))
for src in [
 B/'offline_exact_20261206/root/make_surface_public_candidate_v2_20261206.py',
 B/'offline_exact_20261206/root/install_surface_zeta_public_v3_20261207.py',
 Path(__file__).resolve()]:
 retained.append(retain(src,D/'programs'/src.name))
source_receipt={
 'actual_receipt_utc':now(),
 'root_read_scope':'Full independent first derivations, full25,712-byte cover supplement, full35,483-byte v1 exposed audit, full20,174-byte v2 delta audit, full3,155-byte scope addendum, full10,031-byte publication plan, actual physicalv3 receipt and all final changes. A truncated first audit display was completed by a separate exact tail read.',
 'tate_definition':'Canonical04_surface_reduction.tex defines T_ell as divisor cycle-class surjectivity over the stated ground field; no extra semisimplicity clause is being substituted.',
 'lang_weil_original':{
  'url':'https://archive.org/download/sim_american-journal-of-mathematics_1954_76/sim_american-journal-of-mathematics_1954_76.pdf',
  'doi':'10.2307/2372655','bytes':160541708,
  'sha256':'554f3a88e0d2e1932e08e7801c65c2b4374c3b1c3a333c35fc0c5c6802960f49',
  'actual_download_completed_utc':'2026-12-06T23:59:03.072759+00:00',
  'actual_selected_render_completed_utc':'2026-12-07T00:00:55.501026+00:00',
  'actual_root_visual_read':'2026-12-07 approximately00:05UTC; rendered physical823 and827, printed819 and823.',
  'scope':'Theorem1 point estimate and Section2 extension-field asymptotic; only these selected pages, not a full-paper proof review.',
  'external_bytes_excluded':True},
 'other_primary_reads':[
  {'source':'Stacks0BEM,0BEP,0BEV,0BEL','scope':'Polynomiality, intersection definition/positivity and Hilbert leading term afterDef33.45.10; actual root primary opens/find.'},
  {'source':'Codorniu–Urzua arXiv1509.05260v2','scope':'Primary abstract and journal metadata; no full-paper proof review.'},
  {'source':'Yuan arXiv1808.03960v1','scope':'Theorem1.6 original-field H1=0 reduction, printedp7; supplementary comparison only. Existing2021 bibliography retains its separately verified38-page author-manuscript locators.'},
  {'source':'SGA2 supplied LaTeX','scope':'XII Cor3.5; actual supplied file SHA dd4c7483c1ed9cfbde1a614452cbbf6473fc09e9b530b22eaad1d1a01fb0a774; no scan fetched.'}],
 'claims_not_made':['No novelty/priority claim from bounded literature search','No full global BK error theorem refutation','No human verification','No public admission of pointed-fibration07309'],
 'authorship':'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed'}
(D/'ROOT_COMPLETE_READ_AND_PRIMARY_LOCATORS.json').write_text(json.dumps(source_receipt,indent=2,ensure_ascii=False)+'\n')
changed=['chapters/04_standard_conjectures.tex','chapters/00_ch04_new_findings.tex','TOME_references.bib','tools/resultslinks.sty']
before={}
for n in changed:
 before[n]=(R/n).read_text();retained.append(retain(R/n,D/'before'/n))
for n in main_names:
 assert not (R/'chapters'/n).exists()
 shutil.copy2(C/n,R/'chapters'/n)
 assert ident(C/n)==ident(R/'chapters'/n)
s=before['chapters/04_standard_conjectures.tex']
anchor='\\input{chapters/04_surface_cyclic_quotients}\n'
assert s.count(anchor)==1
s=s.replace(anchor,anchor+''.join('\\input{chapters/'+n[:-4]+'}\n' for n in main_names))
anchor='and~\\ref{prop:ch04-surface-cyclic-quotients}.\n'
assert s.count(anchor)==1
s=s.replace(anchor,anchor+r'''Prime-to-degree separable covers control the Chern slope and exclude
all small-degree points. A conjugate-sum divisor calculation also gives
arbitrary prescribed initial closed-point counts; see
Theorem~\ref{thm:ch04-prime-to-slope-covers} and
Corollary~\ref{cor:ch04-prescribed-zeta-tate-tests}.
''')
anchor='amplification give the surface tests over the original field.\n'
assert s.count(anchor)==1
s=s.replace(anchor,anchor+r'''Simultaneous smooth flags control the multidegrees and finite point
conditions; primitive conjugate sums and a constant-field norm descend
the divisor classes.
''')
(R/'chapters/04_standard_conjectures.tex').write_text(s)
(R/'chapters/00_ch04_new_findings.tex').write_text(before['chapters/00_ch04_new_findings.tex'].rstrip()+'\n\n'+(C/'NEW_FINDINGS_ADDITION.tex').read_text())
(R/'TOME_references.bib').write_text(old_bib.rstrip()+'\n\n'+new_bib)
(R/'tools/resultslinks.sty').write_text(before['tools/resultslinks.sty'].rstrip()+'\n\n'+hooks)
for n in changed:
 (D/(n.replace('/','__')+'.diff')).write_text(''.join(difflib.unified_diff(before[n].splitlines(True),(R/n).read_text().splitlines(True),fromfile='before/'+n,tofile='installed/'+n)))
assert masters=={n:ident(R/n) for n in master_names}
code=R/'code/ch04_surface_zeta_public_install_v3_retry1_20261207.py'
assert not code.exists();shutil.copy2(Path(__file__),code)
receipt={'actual_installed_utc':now(),'source_candidate':str(C),'installed_files':[{'path':n,**ident(R/n)} for n in changed]+[{'path':'chapters/'+n,**ident(R/'chapters'/n)} for n in main_names],
 'labels':labels,'new_bibliography_keys':new_keys,'beforeimages_and_reviewed_records':retained,
 'masters_unchanged':masters,'public_build_status':'PENDING; no theorem/page or inventory promotion','chapter4_admitted':False}
(D/'INSTALLATION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
note=f'\n\n## Surface public source integration — {receipt["actual_installed_utc"]}\n\nWe installed the reviewed smooth-flag proof (including curve endpoints), prime-to-degree covers, prescribed-zeta and zero-point Tate criteria, explicit source corrections, the Hilbert alternative and conjugate-sum descent. Full independent/exposed proof records and all source beforeimages are retained in records/CH04_SURFACE_ZETA_PUBLIC_INSTALL_V3_20261207. Canonical masters remain unchanged. Actual dual builds, visual inspection and printed-label publication remain pending. IDX07309 and IDX05652 are unchanged. Chapter4 is not admitted.\n'
for n in ['REPORT.md','TOME_PLAN.md','PROGRESS_LEDGER.md','OPEN_DECISIONS.md','TOME_II_B_checkpoint_27_out.md']:
 with (R/n).open('a') as f:f.write(note)
print(json.dumps({'actual_utc':receipt['actual_installed_utc'],'installed_files':len(receipt['installed_files']),'retained_records':len(retained),'masters_unchanged':True,'receipt':str(D/'INSTALLATION_RECEIPT.json')}))
