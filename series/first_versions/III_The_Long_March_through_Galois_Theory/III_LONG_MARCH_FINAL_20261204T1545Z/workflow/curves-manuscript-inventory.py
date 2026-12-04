from pathlib import Path
import csv,re,hashlib
def tsv(p):
 return list(csv.DictReader(open(p),delimiter='\t'))
d=Path('deliver')
res=tsv(d/'RESULTS_CITED.tsv');reg={r['id']:r for r in res}; post={r['source_key']:r for r in tsv(d/'TO_POST.tsv')};pub={r['key']:r for r in tsv(d/'PUBLICATION_STATUS.tsv')}
stand=tsv('source/ours/PAPERS.tsv'); va=Path('source/volumes/VOL_I_A_TOWER/papers');vb=Path('source/volumes/VOL_I_B_SECTIONS/papers')
body=(d/'POST.tex').read_text()
def pre(*starts):
 return [r['id'] for r in res if r['id'].startswith(starts)]
def envs(s,kind=r'theorem|maintheorem'):
 return re.findall(r'\\begin\{(?:'+kind+r')\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}',s)
def hashf(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()
def mapped(ids,labs):
 assert len(ids)==len(labs),(ids,labs)
 return dict(zip(ids,labs))
def bodylabs(q):
 return set(re.findall(r'\\label\{([^}]+)\}',q))
S={}
def st(k,ids,labels,why):
 S[k]=(mapped(ids,labels),why)
st('A6_PI1',pre('A6-'),'thm:criteria prop:hidden prop:kernel prop:nocurves'.split(),'The directory records a v3 working folder. Its public identifier is v2. The attributed valuation-tame theorem precedes the authors’ original-boundary theorem.')
for k,p in [('E_IA_00_GT2','GT2-'),('E_IA_00B_SHADOWS','SH-')]:
 ids=pre(p);paths=sorted((Path('source/ours')/k/'src').glob('*.tex'))
 prev=['%s [%s]'%(x.name,','.join(i.removeprefix('thm:') for i in envs(x.read_text()) if re.fullmatch('thm:[A-F]',i))) for x in paths if x.name!='paper.tex']
 st(k,ids,['thm:'+i.split('-')[-1] for i in ids],'Current paper.tex controls. Historical source snapshots: '+' / '.join(prev)+('. Theorem W is a credited input.' if p=='GT2-' else '.'))
st('E_IA_01_QUADRATIC',pre('GENT-A','GENT-B'),'thm-qc-main-quadratic thm-qc-main-lifting'.split(),'The expanded gentle_characters includes both A and B and adds odd and top-weight quotient theorems C and D.')
for k in ('E_IB_01_FERMAT','E_IB_02_TANGENTS','E_IB_03_NILPOTENT','E_IB_05_LEGENDRE','E_IB_06_ORDINARY','E_IB_07_PUNCTURES','E_IB_08_CUBIC','E_IB_09_FINFERMAT'):
 ids=(['WB-0068.000'] if 'TANGENTS' in k else [])+pre(k+':')
 st(k,ids,[('thm-tangents-twohom' if i=='WB-0068.000' else i.split(':')[-1]) for i in ids],{
 'E_IB_01_FERMAT':'The expanded 02_fermat combines the Selmer result with additional nilpotent and descent statements.',
 'E_IB_02_TANGENTS':'The standalone Theorem A is the library-indexed result WB-0068.000. The finite étale and unmarked variants have their own entries.',
 'E_IB_03_NILPOTENT':'The 01_selmer version adds individual discussions of infinite support, later obstruction and the fixed fibre.',
 'E_IB_05_LEGENDRE':'The 01_selmer version expands the recognition argument, including the two-prime and 5/14 cases.',
 'E_IB_06_ORDINARY':'01_selmer also treats the full congruence quotient and the explicit order-512 obstruction.',
 'E_IB_07_PUNCTURES':'The standalone has six headline theorems, with two shared with 01_selmer.',
 'E_IB_08_CUBIC':'See also the expanded 02_fermat norm-289 Frobenius-word proof and its alternative cubic at seven.',
 'E_IB_09_FINFERMAT':'The same pair of finite-field theorems reappears at the end of 02_fermat.'}[k])
st('E_IB_04_CHARP',pre('thm-charp-','charp-','WB-0069.000'),'thm-charp-count thm-charp-dichotomy thm-charp-finite thm-charp-fg thm-charp-second prop-charp-primitive cor-charp-separating-maps prop-charp-tower thm-charp-dichotomy'.split(),'The current count, dichotomy and applications are v3. The older v2 proper-field dichotomy is separately indexed as WB-0069.000.')
rr=pre('thm-recon-','recon-slim','E:VOL_I_B_SECTIONS_papers:relative-field-faithfulness')
st('E_IB_04_RECON',rr,[{'thm-recon-fixed':'thm-recon-jardenreconstructionintro','recon-slim':'prop-recon-central-obstruction + cor-recon-one-generator-negative','thm-recon-faithful':'thm-recon-fieldfaithful','thm-recon-orbit':'thm-recon-orbitcriterion','E:VOL_I_B_SECTIONS_papers:relative-field-faithfulness':'thm-recon-fieldfaithful'}.get(i,i) for i in rr],'The public reconstruction posting supersedes the input manifest’s preparation status. The relative-field-faithfulness library number points to the same theorem.')
rr=pre('thm-theta-')
st('E_IB_05_THETA',rr,[i+'-small' if i.endswith('rankone') else i for i in rr],'The v2 posting supersedes the input manifest’s preparation status. The seven theorem environments include the supersingular pencil and the rank-one quintic locus.')
V={}
def volume(key,ids,labels,provenance,why):
 V[key]=(mapped(ids,labels),provenance,why)
for name,head,fn,n,why in [
 ('peripheral_automorphisms','PER-','introduction.tex',4,'The v1 filling, normalizer, lifting and nonnormality statements survive under renamed perv2 labels.'),
 ('peripheral_automorphisms_v2','PER-','introduction.tex',5,'Extends A–D by the all-prime integral tripod symmetry theorem E.'),
 ('positive_powers','POW-','introduction.tex',5,'The first edition contains A–E. The current queue lists its revision.'),
 ('positive_powers_v2','POW-','introduction.tex',7,'Carries A–E and adds F and G on generic additive parameters and generic quasi-unipotence.'),
 ('integral_modular','IM-','introduction.tex',8,'Eight separate introductory statements, 1.1–1.8.'),
 ('teichmuller_tower','TOWER-','statements.tex',3,'Comparison, completed flag stabilizers and automorphisms are Theorems 1.3, 1.4 and 1.6.'),
 ('solvable_surface','SOLV-','introduction.tex',2,'Both statements in the introduction are represented.'),
 ('covering_loops','COVER-','introduction.tex',4,'The covering comparison, peripheral recognition, cyclotomic-power criterion and class-two counterexample have individual entries.'),
 ('mixed_curve_topoi','thm-mixed-main','paper.tex',4,'The four displayed introductory results specify the effective defect, local Galois groups, arithmetic form and discrete shape.')]:
 ids=pre(head)[:n];f=va/name/fn;labs=envs(f.read_text())[:n];volume(name,ids,labs,[f],why)
for name in ('anderson_ihara','anderson_ihara_v2'):
 f=va/name/'paper.tex';ids=pre('AI-')[:5];labs=envs(f.read_text())[:5];fs=[f]
 if name.endswith('_v2'):ids+=['AI-252'];labs+=['thm-ihara-adjacent-weights'];fs+=[va/name/'adjacent_weights.tex']
 volume(name,ids,labs,fs,'The five principal detection and generation theorems occur in both editions. '+('This revision adds the sharply conditioned adjacent-weight theorem 25.2.' if name.endswith('_v2') else 'The earlier edition has no adjacent-weight Theorem 25.2.'))
q=va/'gentle_characters';fs=[q/'paper.tex',q/'odd_main_statements.tex'];volume(q.name,pre('GENT-'),sum((envs(f.read_text(),'maintheorem') for f in fs),[]),fs,'Theorems A–B overlap the standalone quadratic paper. C–D are specific to this volume treatment.')
q=va/'fermat_actions';f=q/'setup_results.tex';volume(q.name,pre('FER-'),[r['latex_label'] for r in tsv(q/'FORMAL_STATEMENT_CROSSWALK.tsv') if r['type']=='theorem'],[f],'All seven main statements match the volume’s independent formal statement crosswalk. The auxiliary Kummer lemma supports Theorem G.')
q=va/'apposition';f=q/'paper.tex';s=f.read_text();ids=pre('APP-');labs=envs(s,'maintheorem');a=s.index('\\section',s.index('\\begin{maintheorem}')+1)
print('apposition ten',re.findall(r'\\(?:label)\{([^}]+)\}',s)[-30:])
volume(q.name,ids,labs+['thm-app-short-orbit','thm-app-sixty'],[f],'Five introductory statements plus the exceptional short-orbit and sixty-degree controls.')
q=va/'arithmetic_quotient'; alt=Path('working/source-recovery/original-arithmetic')
fs=[alt/i for i in ('introduction.tex','introduction_refinements.tex','introduction_additional.tex')]
ls=sum((envs(x.read_text(),'proposition|theorem') for x in fs),[]);print('AQ inventory',ls)
assert len(ls)==13
volume(q.name,pre('AQ-'),ls+['Case (0,7), 4 December addendum'],fs,'Proposition 1.1 and Theorems 1.2–1.13 of the 187-page version. AQ-C07 is subsequent to the manuscript and is explicitly attributed to its dated addendum. Introduction recovered from original public source, checksums recorded here.')
for p in vb.iterdir():
 f=next(p.glob('*.tex'))
 if p.name in ('01_selmer','02_fermat'):
  prefix='VOL_I_B:'+p.name+':'; ids=pre(prefix);ls=envs(f.read_text());assert set(ls)=={i.removeprefix(prefix) for i in ids}
  volume(p.name,ids,[i.removeprefix(prefix) for i in ids],[f],str(len(ids))+' theorem environments, all with individual result IDs. '+('Expands the standalone Legendre, ordinary, puncture and nilpotent studies under the standalone Legendre title.' if p.name=='01_selmer' else 'Includes material from the standalone Fermat, cubic and finite-field papers and additional arithmetic descent.'))
 else:
  k={'03_charp':'E_IB_04_CHARP','04_reconstruction':'E_IB_04_RECON','05_theta':'E_IB_05_THETA'}[p.name]
  m,why=S[k]; a=Path('source/ours')/k/'src/paper.tex';assert bodylabs(f.read_text())==bodylabs(a.read_text())
  V[p.name]=(m,[f],why+' The standalone and volume texts have identical sets of TeX labels.')
catalog={}
for k in S:
 f=Path('source/ours')/k/'src/paper.tex';m,why=S[k];catalog[k]=(m,[f],why,'Standalone manuscript',str(f.parent.parent))
for k in V:
 m,fs,why=V[k];p=(va if (va/k).is_dir() else vb)/k;catalog[k]=(m,fs,why,p.parent.parent.name,str(p))
assert len(catalog)==35
a=d/'audits/manuscript-coverage.tsv'
with a.open('w') as h:
 w=csv.writer(h,delimiter='\t',lineterminator='\n');w.writerow(['source_kind','source_key','source_directory','publication_status_or_related_deposit','to_post_disposition','verified_source_locators_to_results_cited_ids','book_sections','edition_and_overlap','inspected_theorem_sources_sha256','major_result_check'])
 for k in [*sorted(S),*sorted(p.name for p in va.iterdir()),*sorted(p.name for p in vb.iterdir())]:
  m,fs,why,kind,directory=catalog[k];t='\n'.join(x.read_text() for x in fs)
  for result,src in m.items():
   assert result in reg and ('\\label{proof:'+result+'}' in body or '\\label{result:'+re.sub('[^A-Za-z0-9:-]+','-',result)+'}' in body),(k,result)
   for label in src.split(' + '):
    if not label.startswith('Case '):assert '{'+label+'}' in t,(k,label)
  pk=k
  if k in S:status=pub[k]['current_status']+' — '+pub[k]['identifier']
  elif k in ('03_charp','04_reconstruction','05_theta'):
   pk={'03_charp':'E_IB_04_CHARP','04_reconstruction':'E_IB_04_RECON','05_theta':'E_IB_05_THETA'}[k]
   status='Companion text of '+pk+' — '+pub[pk]['identifier']
  elif k=='01_selmer':
   pk='E_IB_05_LEGENDRE';status='In preparation. Expanded text shares the queued standalone title.'
  else:
   if k in ('anderson_ihara','peripheral_automorphisms','positive_powers'):pk=k+'_v2'
   status='Volume manuscript in preparation. '+('First edition, superseded by '+pk+'.' if pk!=k else 'No separate public deposit claimed.')
  if pk in post:
   q=('Queued by exact source key' if k==pk else 'Represented by queued '+pk)+' — '+post[pk]['title']
  else:
   assert pk in pub and pub[pk]['current_status']=='Posted on Hexagon';q='Omitted from posting queue, public identifier verified in PUBLICATION_STATUS.'
  w.writerow([kind,k,directory,status,q,' | '.join(l+' → '+i for i,l in m.items()),', '.join(dict.fromkeys(reg[i]['section'] for i in m)),why,' | '.join(str(x)+' '+hashf(x) for x in fs),'All advertised main theorem groups located in the cited results and compiled proof labels.'])
print('Written',len(tsv(a)),'complete source records',len(post),'queue entries,',len(pub),'publication records')
