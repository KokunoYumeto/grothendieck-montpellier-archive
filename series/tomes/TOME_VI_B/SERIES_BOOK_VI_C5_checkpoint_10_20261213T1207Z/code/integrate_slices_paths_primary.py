"""Admit B7 and add the reviewed path and primary-acyclicity chapters.

This is a one-shot integration, not a bulk completion of unrelated inventory rows.
"""
from pathlib import Path
import csv,re,json,datetime,hashlib,shutil
b=Path(__file__).resolve().parents[1]
w=Path('/workspace/scratch/09f3b1492ff9/work')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
 with p.open('w',newline='') as f:
  z=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');z.writeheader();z.writerows(rows)
def math(t):
 parts=re.split(r'(?<!\\)\$',t);assert len(parts)%2==1
 return ''.join(v if i%2==0 else r'\('+v+r'\)' for i,v in enumerate(parts))
pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|remark)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
def statements(s):return {m[2]:dict(env=m[0].title(),title=m[1],body=m[3].strip()) for m in pat.findall(s)}

assert not (b/'chapters/recognition_slices.tex').exists()
s=math((w/'localizers_b7/recognition_by_slices.tex').read_text())
s=s.replace('Cisinski, Example~1.3.8, p.~26.',r'Cisinski, Example~1.3.8, p.~26, \cite{Cisinski2006}.')
(b/'chapters/recognition_slices.tex').write_text(s)

t=math((w/'localizers_next/strict_bifibration_section.tex').read_text())
t=t.replace(r'\section{Positive-length paths and strict bifibrations}',r'\chapter{Categorical paths and the strict bifibration question}',1)
t=t.replace(r'\subsection{',r'\section{')
t=t.replace('arXiv:1412.0317v4, \\S\\S1.5 and 2.1, pp.~13--17.',r'arXiv:1412.0317v4, \S\S1.5 and 2.1, pp.~13--17, \cite{Shoikhet2016v4}.')
t=t.replace('\\emph{Higher algebraic K-theory: I}, \\S1, p.~97.',r'\emph{Higher algebraic K-theory: I}, \S1, p.~97, \cite{Quillen1973}.')
t=t.replace('Tag~05PW,\n',r'Tag~05PW, \cite{StacksInd05PW}'+'\n')
t=t.replace('\\emph{Algebraic Topology}, p.~523, and Theorem~A.6, p.~524.',r'\emph{Algebraic Topology}, p.~523, and Theorem~A.6, p.~524, \cite{Hatcher2002}.')
(b/'chapters/strict_paths.tex').write_text(t)

u=math((w/'supplementary/LEVY_REVLOC_BRIDGE.tex').read_text())
u=u.replace(r'\section{Primary spectra and reversible acyclicity}',r'''\chapter{Levy's theorem and reversible primary acyclicity}
\label{chap:primary-reversible}

Connected primary infinite loop spaces already lie in the pointed
cofiber closure of \(B\mathbb Z/p\). Levy's connective theorem and
Bousfield's comparison with ordinary nullification supply the human
inputs. We give the explicit cofiber-tower bridge and the elementary
examples, and distinguish this closure statement from the further
recognition of a class of categorical weak equivalences.

\section{Connective closure and Levy's theorem}''')
u=u.replace('We use the following theorem of Levy:\n\\begin{equation}',r'''We use the following theorem of Levy \cite{Levy2025}.
\begin{theorem}[Levy's connective equality]
\label{thm:levy-connective-primary}
For every prime \(p\),
\begin{equation}''')
u=u.replace('\\end{equation}\nIts source is Theorem~1.5', '\\end{equation}\n\\end{theorem}\nIts source is Theorem~1.5',1)
u=u.replace('arXiv:2510.00262v1, with proofs on pages~4--5.',r'''arXiv:2510.00262v1, p.~3, with proofs on pages~4--5.
The following Moore-cell argument makes explicit the connected primary
containment used in Levy's Theorem~3.2, p.~5.''')
u=u.replace('Section~1, page~34. Equivalently, the cellular inequality in\nChach\\\'olski--Dror Farjoun--Flores--Scherer, Proposition~3.3(10),\napplied to \\(X\\to *\\to\\Sigma X\\), gives the same implication.',r'Section~1, page~34, \cite{Bousfield1996ULP}.')
u=u.replace('Bousfield\'s Proposition~3.1 in \\emph{Unstable localization and',r'''Levy's Lemma~2.3, p.~4, identifies this connective closure
with the kernel of spectral nullification using nonnegative shifts.
Bousfield's Proposition~3.1 in \emph{Unstable localization and''')
u=u.replace('periodicity}, page~38, says precisely',r'periodicity}, page~38, \cite{Bousfield1996ULP} says precisely')
u=u.replace('The class of pointed spaces with vanishing reduced',r'''The Serre finiteness statement is recalled by Hatcher, p.~339,
and the needed stable range is his Corollary~4.24, pp.~360--361,
\cite{Hatcher2002}.

The class of pointed spaces with vanishing reduced''')
u=u.replace(r'\begin{remark}[Scope of the obstruction]',r'\section{Scope of the conclusion}')
u=u.replace(r'\end{remark}','')
u+=r'''
Here \(\mathcal A_{\mathrm{rev}}\) denotes exactly the pointed
cofiber closure \(\mathcal A_2\) defined above. Identifying it with
the aspherical class of a least reversible fundamental localizer
requires a separate recognition theorem. No such identification is
used to prove the statements of this chapter.
'''
(b/'chapters/primary_reversible.tex').write_text(u)

p=b/'TOME.tex';body=p.read_text()
body=body.replace(r'\input{chapters/aspherical_core}',r'''\input{chapters/aspherical_core}
\input{chapters/recognition_slices}
\input{chapters/strict_paths}
\input{chapters/primary_reversible}''')
body=body.replace('volume is incomplete: its remaining material on coefficients, paths,\nand further localizer and finite-model questions has not been integrated\nor checked here.', 'volume is incomplete: its remaining material on coefficients, further\nlocalizer questions, and finite models has not all been integrated or checked.\nThe strict bifibration question remains open; the path chapter proves\nthe stated construction and its precise obstruction.')
body=body.replace('\\(\\Sigma\\) & Unreduced suspension. All uses here are on nonempty connected spaces.', '\\(\\Sigma\\) & Unreduced suspension in the excision chapter; reduced suspension of pointed spaces or spectra in the primary-acyclicity chapter.')
body=body.replace(r'\backmatter',r'''\backmatter''')
p.write_text(body)

all_stmts={};specs=[]
for source,chapter,start,prefix in [(s,3,21,'INTERVAL'),(t,4,1,'PATH'),(u,5,1,'PRIMARY')]:
 q=statements(source)
 assert len(q)=={3:2,4:9,5:6}[chapter],(chapter,len(q))
 for n,(label,st) in enumerate(q.items(),start):
  st.update(chapter=chapter,number=f'{chapter}.{n}',prefix=prefix,ordinal=n)
  all_stmts[label]=st

inv=tab(b/'INVENTORY.tsv');fields=list(inv[0]);byid={r['source_id']:r for r in inv}
label='thm:b7-two-recognition-conditions'
byid['E:DER_LOCALIZERS:B7'].update(statement=all_stmts[label]['body'],place='Chapter 3',printed_label=label,status='proved',checks='Root distinct-worker full proof and exact source review '+now+'; records/intervals/slices/ROOT_REVIEW.md',credited_to='Cisinski at the exact anodyne, slice and completeness statements; current AI proof assembly',reason='Both cylinder axioms and set generation are proved. Cisinski slice completeness and mono/TF factorization separate identification of V with W from completeness. B1 already supplies the localizer axioms.',processing_state='decided at literal mathematical scope; whole-chapter admission pending')
reasons={
'lem:b7-interval-anodyne-class':'The boundary set gives An0, both endpoints give An1, and the associative pushout-product identity gives An2; Cisinski1.4.2 identifies the generated localizer.',
'thm:b7-two-recognition-conditions':'The induced slice criterion is proved both ways using a fibrant terminal target; mono/TF factorization recovers the intended localizer.',
'prop:path-degree-zero':'Over[1] starting at1, an arrow into the length-zero object must have length-zero source and cannot lie over0→1.',
'prop:path-cartesian-lifts':'Precomposing the last arrow gives the unique cartesian factorization at every allowed length and satisfies the splitting identities.',
'prop:path-total-contractible':'Each fence category contracts by truncation; finite-length truncations retract by padding and the filtered union has trivial homotopy groups.',
'lem:path-sliding':'Insertion indices counted from the right commute with left padding; bridge transformations stabilize on every simplex, making the limiting homotopy continuous.',
'prop:path-transport-equivalence':'Appending a cospan gives the homotopy inverse through two explicitly oriented natural transformations and the sliding lemma.',
'cor:path-fibre-type':'The split fibration and homotopically invariant transports satisfy QuillenB; the proved contractible total space gives the based loop-space fibre.',
'prop:path-column-obstruction':'The last-edge naturality equation would equate disjoint columns of the rectangular-band monoid, at every target length.',
'prop:path-ind-adjoint-obstruction':'The empty represented Hom set remains empty under every filtered-colimit presentation; an adjoint would turn it into an endomorphism set containing an identity.',
'prop:path-ind-comparison':'Each comma category of representables into a filtered-colimit presheaf is filtered; the dual QuillenA criterion gives the claimed equivalence.',
'thm:levy-connective-primary':'Levy Theorem1.5 is used at its exact connective-closure scope; its first proof was read step by step and the primary pages inspected.',
'lem:connected-primary-spectral-closure':'Moore sources kill each primary homotopy class successively; the resulting fibre tower builds E by extensions and filtered homotopy colimits.',
'lem:nullity-contained-reversible-closure':'The cofibres of the ordinary cone-nullification tower lie in the specified closure, whose reverse suspension implication then recovers X.',
'prop:primary-infinite-loop-reversible':'Levy connective generation and his kernel lemma combine with Bousfield connective nullification comparison and the explicit cofiber bridge.',
'cor:revloc-eilenberg-maclane-and-sphere':'The specified connected primary spectra give the positive examples; reduced Z[1/2]-homology excludes the discrete two-point space.',
'prop:projective-generator-stable-class':'Taking localizing closure of Levy gives the first equality; the multiplication-by-p telescope proves the primary-inversion kernel description.'}
for label,q in all_stmts.items():
 status='known, cited' if label=='thm:levy-connective-primary' else 'proved'
 inv.append(dict(zip(fields,[f"B-PRINTED-{q['prefix']}-{q['ordinal']:02d}",'printed statement',label,q['env'].lower(),q['body'],f"Chapter {q['chapter']}",label,status,'Distinct-worker targeted checks recorded in the corresponding chapter review; root final integration '+now,'Named human inputs at exact source loci; current AI exposition separately credited',reasons[label],'mathematically checked; whole-chapter admission pending',q['title']])))
# The corollary application has now received its distinct-worker correction and pass.
for r in inv:
 if r['source_id'] in {'E:DER_LOCALIZERS:B11','cor:single-core-interval'}:
  r['checks']='Distinct-worker corrected-delta PASS '+json.loads((w/'localizers_nontotal/ROOT_COROLLARY_DELTA_RECEIPT.json').read_text()).get('completed_at_utc','2026-12-10T02:35:27.266426+00:00')+'; records/intervals/nontotal/ROOT_COROLLARY_DELTA_REFEREE.md'
  r['processing_state']='decided at exact scope; whole-chapter admission pending'
write(b/'INVENTORY.tsv',inv)

prov=tab(b/'PROVENANCE.tsv');pf=list(prov[0])
def displayed(label):
 q=all_stmts[label];return f"{q['env']} {q['number']} ({q['title']}) [{label}]"
for r in tab(w/'localizers_b7/PROVENANCE.tsv'):
 label=r['statement'].split('/')[0]
 if label not in all_stmts:label='thm:b7-two-recognition-conditions'
 r['statement']=displayed(label);r['role']='uses'
 r['checked_by']=who+', distinct from writer derivator_primary_sources';r['checked_at']=now
 r['new_and_whose']+=' Writer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; derivator_primary_sources.'
 r['read']+=' Root read the full proof, the added B1-to-L1–L3 sentence and the exact Cisinski1.3.34–35,1.3.52–54,1.3.61,1.4.1–2 passages and printed arguments.'
 prov.append(r)
for r in tab(w/'localizers_next/STRICT_BIFIBRATION_PROVENANCE.tsv'):
 label=re.search(r'\[([^]]+)\]$',r['statement']).group(1)
 r['statement']=displayed(label)
 if r['role']=='idea;uses':r['role']='uses'
 r['new_and_whose']+=' Writer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; alpoge_source_audit. Root also read the full proof; no additional blind check claimed.'
 prov.append(r)
for r in tab(w/'supplementary/LEVY_PROVENANCE.tsv'):
 if 'Chach' in r['names']:continue # This alternative is not used in the printed proof.
 label=r['statement'];r['statement']=displayed(label)
 r['new_and_whose']=r['new_and_whose'].replace('ChatGPT agent supplementary_inventory','GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; supplementary_inventory')
 r['checked_by']=who+', distinct from writer supplementary_inventory';r['checked_at']=now
 r['read']+=' Root read the full application proof and Levy Theorem1.5/Lemma2.3/Theorem3.2 with the first proof, and Bousfield Sections1–3 at the used loci. Root visually inspected Levy4–5 and Bousfield37–38. The original Serre proof and Mitchell–Priddy input are not newly audited.'
 prov.append(r)
for label,role,names,source,loc,new in [
 ('thm:levy-connective-primary','uses','Levy','Ishan Levy, The spectral Sullivan conjecture, arXiv2510.00262v1 (2025)','Def1.4 andTh1.5p3;firstproofpp4–5','Exact human theorem, not a result of this run.'),
 ('lem:connected-primary-spectral-closure','uses','Levy','Ishan Levy, The spectral Sullivan conjecture, arXiv2510.00262v1 (2025)','Th3.2p5, final proof paragraph;Lem2.3p4','The primary containment used by Levy is expanded into a full Moore-cell argument by GPT-6 Astra (OpenAI), ChatGPT Pro mode; supplementary_inventory; no novelty claim.')]:
  prov.append(dict(zip(pf,[displayed(label),role,names,source,loc,new,'Exact primary statements and first proof read; application proof fully checked',who+', distinct from application writer',now])))
for r in prov:
 if '[cor:single-core-interval]' in r['statement']:
  r['checked_by']='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; derivator_primary_sources, distinct from root writer'
  r['checked_at']='2026-12-10T02:35:27.266426+00:00'
  r['new_and_whose']+=' Total case corrected after review to the discrete two-point interval; the generator set J_n is a set of arrows, not intervals.'
write(b/'PROVENANCE.tsv',prov)
tiers=tab(b/'SOURCE_TIERS.tsv');tf=list(tiers[0])
for label in all_stmts:
 tiers.append(dict(zip(tf,[label,'a' if label=='thm:levy-connective-primary' else 'd','current printed statement only','a: primary Cisinski, Shoikhet, Quillen, Hatcher, Stacks, Levy or Bousfield sources at the individual credited loci','Exact human source theorem' if label=='thm:levy-connective-primary' else 'Explicit proof assembly or construction from individually credited human results; no novelty claim',f"records/{'intervals/slices' if all_stmts[label]['chapter']==3 else 'paths' if all_stmts[label]['chapter']==4 else 'primary_reversible'}"])))
write(b/'SOURCE_TIERS.tsv',tiers)
events=tab(b/'CHECK_EVENTS.tsv');ef=list(events[0])
for label,q in all_stmts.items():events.append(dict(zip(ef,[label,now,who,'targeted proof and source integration',reasons[label],''])))
events.append(dict(zip(ef,['cor:single-core-interval','2026-12-10T02:35:27.266426+00:00','GPT-6 Astra (OpenAI), ChatGPT Pro mode; derivator_primary_sources','distinct-worker corrected-delta check','Non-total wedge application passes. Total case corrected to the single two-point interval, then reread and passed.',''])))
write(b/'CHECK_EVENTS.tsv',events)

for src,dest in [(w/'localizers_b7',b/'records/intervals/slices'),(w/'localizers_next',b/'records/paths'),(w/'supplementary',b/'records/primary_reversible')]:
 dest.mkdir(parents=True,exist_ok=True)
 for p in src.iterdir():
  if p.is_file() and (src.name=='localizers_b7' or src.name=='localizers_next' and ('STRICT_BIFIBRATION' in p.name or p.name=='strict_bifibration_section.tex') or src.name=='supplementary' and p.name.startswith('LEVY_')):shutil.copy2(p,dest/p.name)
shutil.copy2(w/'localizers_convention/STRICT_BIFIBRATION_REFEREE.md',b/'records/paths/STRICT_BIFIBRATION_REFEREE.md')
for p in (w/'localizers_nontotal').glob('ROOT_COROLLARY_DELTA*'):shutil.copy2(p,b/'records/intervals/nontotal'/p.name)
(b/'records/intervals/slices/ROOT_REVIEW.md').write_text(f'''# Recognition through slices: distinct-worker review

Completed {now} by {who}, distinct from derivator_primary_sources. The complete proof and the added opening B1-to-localizer sentence were read. Root checked Cisinski1.3.34–35,1.3.52–54,1.3.61 and1.4.1–2, including the printed proofs. The earlier reading covers the precise elementary-cylinder and An0–An2 axioms.

PASS. The set hypothesis genuinely supplies a generating set. The composite pushout-product factorization extends An2 from horns to their cellular saturation; the separating two endpoints are used for An1. Cisinski1.4.2, not an automatic-completeness assertion, identifies the generated localizer. In each slice, the class An/Y and trivial-fibration class are justified by1.3.52/53. The completeness converse uses the fibrant terminal object of the slice and the exact fibrant-target lemma1.3.34/Cor1.3.35. Mono/TF factorization proves the separate comparison with W. Under B1, all L1–L3 already hold, so the opening localizer terminology adds no hypothesis. Both left conventions coincide by the set-based weak factorization system. No accessibility of W was assumed.

This is the exact inherited B7 scope. It is an expanded application of Cisinski's stated results, without a novelty claim. A targeted proof/source check is claimed, not a blind reconstruction or human peer review.
''')
(b/'records/primary_reversible/ROOT_REVIEW.md').write_text(f'''# Levy and the reversible cofiber closure: distinct-worker review

Completed {now} by {who}, distinct from supplementary_inventory. Root read the entire application proof and Levy2510.00262v1 Definition1.4, Theorem1.5, Lemmas2.3–2.5 and the first proof pp4–5, and Proposition3.1/Theorem3.2p5. Root visually inspected Levy4–5 and Bousfield1996 pp37–38, read the cone construction p34, spectral conventions, Theorem2.10 and Proposition3.1. The alternative Mitchell–Priddy argument was read, but its external input was not independently audited; Serre's original paper was not read. No full-source verification beyond these boundaries is claimed.

PASS for the printed cofiber-closure statements. The Moore-cell tower kills each primary element by a suitable power of p and its successive fibres lie in connective closure. The increasing-connectivity colimit vanishes. The ordinary-nullification bridge uses cofibres of maps from the original X, so successor stages remain actual pointed pushouts; the final cofiber is Sigma X. The spectral-kernel identification uses Levy Lemma2.3 explicitly before the Bousfield comparison. The examples have the required1-connectivity; the disconnected example is excluded by reduced Z[1/2]-homology. The stable telescope proof uses localizing, not merely connective, closure, and accounts for the desuspension and tensor-ideal steps.

Exact scope caution: C.tex's identification of this least pointed cofiber class with the aspherical objects of a least reversible fundamental localizer has not yet been established in the integrated book. Thus E:REVLOC:C.2 is not marked decided by this integration, despite the matching explicit examples. A3/B4/C1/A5/C3/D2.9/D3.2/D3.3 are likewise not promoted en bloc. This limitation appears in the chapter itself. The current inherited text is treated as AI material, not human provenance.
''')

with (b/'TOME_references.bib').open('a') as f:f.write(r'''
@misc{Shoikhet2016v4,
 author={Boris Shoikhet}, title={On Evrard's homotopy fibrant replacement of a functor},
 year={2016}, eprint={1412.0317v4}, archivePrefix={arXiv},
 url={https://arxiv.org/abs/1412.0317v4}, keywords={verified},
 note={Version4, 7 November2016; exact arXiv convention inspected, not the later published PDF},
 annotation={Primary TeX and arXiv text at Sections1.5,2.1,2.3,3.1–3.2; exact reading boundary in records/paths.}
}
@incollection{Quillen1973,
 author={Daniel Quillen}, title={Higher algebraic K-theory: I},
 booktitle={Algebraic K-Theory I: Higher K-Theories},
 series={Lecture Notes in Mathematics}, volume={341},
 publisher={Springer}, year={1973}, pages={85--147},
 url={https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Quillen-Higher-I.pdf},
 keywords={verified}, annotation={Section1 Proposition3, TheoremsA andB with corollaries, pp92–93 and97; primary text and scan checked at these loci.}
}
@misc{StacksInd05PW,
 author={{The Stacks Project Authors}},title={The Stacks Project: Ind-objects},
 year={2026},url={https://stacks.math.columbia.edu/tag/05PW},
 note={Remark4.22.4, Tag05PW, read 10 December2026},keywords={verified}
}
@misc{Levy2025,
 author={Ishan Levy},title={The spectral Sullivan conjecture},
 year={2025},eprint={2510.00262v1},archivePrefix={arXiv},
 url={https://arxiv.org/abs/2510.00262v1},
 note={Version1, 30 September2025; Theorem1.5 and its first proof, Lemma2.3, Theorem3.2},
 keywords={verified},annotation={Exact primary text read and pp4–5 visually inspected; no audit of the alternative Mitchell–Priddy input.}
}
@incollection{Bousfield1996ULP,
 author={A. K. Bousfield},title={Unstable localization and periodicity},
 booktitle={Algebraic Topology: New Trends in Localization and Periodicity},
 series={Progress in Mathematics},volume={136},publisher={Birkh\"auser},
 year={1996},pages={33--50},
 url={https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/bousfield-ulp.pdf},
 keywords={verified},annotation={Section1p34, Section2 convention, Theorem2.10pp37–38 and Proposition3.1p38 read; pp37–38 visually inspected.}
}
''')
with (b/'LITERATURE.tsv').open('a') as f:
 for key in ['Shoikhet2016v4','Quillen1973','StacksInd05PW','Levy2025','Bousfield1996ULP']:f.write(key+'\ta\tTOME_references.bib\tPROVENANCE.tsv\tExact primary loci and reading boundaries recorded per statement\n')
receipt={'at_utc':now,'new_index_decisions':['E:DER_LOCALIZERS:B7'],'new_printed_statements':len(all_stmts),'total_printed_statements':sum(x['source']!='index' and bool(x['status']) and x['printed_label']!='not printed' for x in inv),'index_decisions':sum(bool(x['status']) for x in inv if x['source']=='index'),'revloc_C2':'still pending recognition of the lower class','chapter_admissions':'awaiting final chapter-level gates and production','sha256':{n:hashlib.sha256((b/'chapters'/n).read_bytes()).hexdigest() for n in ['recognition_slices.tex','strict_paths.tex','primary_reversible.tex']}}
(b/'records/SLICES_PATHS_PRIMARY_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
