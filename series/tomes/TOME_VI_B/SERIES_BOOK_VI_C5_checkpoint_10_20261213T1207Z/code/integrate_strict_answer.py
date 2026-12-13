"""Integrate the strict bifibration answer and its contemporaneous provenance."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,shutil,re,json
B=Path(__file__).resolve().parents[1]
H=Path('/tmp/SERIES_BOOK_VI'); I=H/'source_b/index'; R=B/'records/strict_answer'
F=H/'independent_hopf_review'; A=H/'independent_witness_review'
NOW=datetime.now(timezone.utc).isoformat()
MODEL='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
BASE=MODEL+'; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
assert sha(A/'witness56.txt')==sha(F/'witness56.txt')==sha(B/'records/root_hopf_check/witness56.txt')=='1f0599594b5168d59d9c15d7cb10f453c5712742b7bd3a499751c4d78f28dd51'
assert sha(F/'witness56.tex')=='96000eec13da5c0b4bf2fd193c773df89fcdbd6f78361b835dac2b55a441dccf'
assert sha(A/'proof.md')=='3eccd478bf3f07469545b8474a00b411e41e718ef9c6991d6f703eeb8d5b997c'
assert not (B/'chapters/strict_bifibration_answer.tex').exists()
inv=rows(B/'INVENTORY.tsv');idx={x['source_id']:x for x in inv if x['source']=='index'}
prov=rows(B/'PROVENANCE.tsv');tiers=rows(B/'SOURCE_TIERS.tsv');events=rows(B/'CHECK_EVENTS.tsv')
assert len(tiers)==159 and len(inv)==4857
body='\n\n'.join(p.read_text().rstrip() for p in sorted(R.glob('0[1-4]_*.tex')))+'\n'
matches=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|counterexample|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S))
assert len(matches)==6
human={
 'S':('Sweeney','Sweeney2025vOne','Definition 2.3 and discussion p. 4; Example 8.2 pp. 13–14. First version only.'),
 'F':('Fiedorowicz','Fiedorowicz2002','Lemma, pp. 33–34, rectangular band with identity.'),
 'H':('Hatcher','Hatcher2002','Theorem 4.32 and Corollary 4.33, pp. 366–368, Hurewicz and homology criterion.'),
 'T':('Hatcher','HatcherSerreSS','Theorem 1.3 p. 8 and proof pp. 11–13, only for the alternative finite-dimensional obstruction.'),
 'G':('Grothendieck','GrothendieckStrictQuestion','Chapter VI, Montpellier 157-2, ms. 186, scan 240, archive footer 239, strict presentation question.'),
 'X':('Grothendieck','GrothendieckDerivateursXII',r'Chapter XII, Montpellier 157-3, scans 102–104, ms. 51–53, Theorem 3, Definition 4 and \(W(4\mathrm a)\).'),
 'Q':('Quillen','Quillen1973','§1, proof of Theorem A p. 95 and Theorem B with corollary pp. 96–97, opposite formulation.'),
 'W':('Weibel','WeibelKBook','IV.3.6.1(i), diagonal comparison.'),
 'C':('Chachólski;Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9, pp. 59–63, alternative proof.'),
 'V':('Hovey','Hovey1999','Proposition 4.2.8, pp. 109–110, simplicial path fibration.'),
 'L':('Lurie','Lurie2009HigherTopos','Appendix A.2.7, Kan model structure, right properness.')}
human['Y']=('Grothendieck','GrothendieckDerivateursXI','Chapter XI, Theorems 1 and 2, Montpellier 157-3, ms. 127 and 131, scans 40 and 44, edition pp. 1 and 4. Total/fibre and base-change statements.')
def evidence(keys):
 n,s,l=zip(*(human[k] for k in keys));return ';'.join(dict.fromkeys(';'.join(n).split(';'))),';'.join(s),' '.join(l)
spec=[
 ('k','SFH','Sweeney computes the three-sphere by a projective resolution. The indexing and sign conversion give exactly this seven-element monoid.'),
 ('o','SH',r'Eight simplices forced by cartesian and cocartesian division give a section up to homotopy on each component over \(C_3\).'),
 ('o','F',r'The explicit primitive for \(\omega\smile\omega\) gives a natural secondary class independent of the chosen primitive for the pullback of \(\omega\).'),
 ('o','FTQ',r'Over the five-element band with identity the two lifting properties force either a nonzero class of degree two or an integral period of one in degree three. No total is weakly contractible.'),
 ('k','YXQWC',r'Grothendieck gives the equivalence tests and base change for \(W_\infty\); the homotopy colimit formula follows from the theorem of Thomason. We include the comma calculation for arbitrary maps.'),
 ('o','GYSFQWVLC',r'The path systems on both finite bases answer Grothendieck negatively: essential surjectivity fails after fibrewise localization, even with \(W(4\mathrm a)\). The obstruction persists for coherent diagrams.')]
original={
 'E:CATHOT:G.10':(23,'known, cited','The adjoined identity and reindexed multiplication are exactly those of Sweeney, first version, Example 8.2.'),
 'E:RESIDUE:A.7':(26,'proved','Finite acyclic fibres have a highest homology degree. The corresponding Serre term survives over the two-sphere; the unrestricted obstruction subsumes this case.'),
 'E:BISITE:B.21':(26,'proved','No alternative strict representative with contractible total exists. The eventual endpoint assertion is verified separately by both tail factorizations.'),
 'E:PATHS:E.11':(26,'proved','A contractible total is impossible regardless of the chosen fibre type. This settles the search for a different strict path construction negatively.'),
 'E:STRATA:E.11':(28,'false as stated, with the counterexample and the corrected statement','The universal existence assertion asked as a question is false, so a functorial choice also fails. The corrected negative statement covers two finite bases and the full weakly fibred localization; the manuscript reference is VIc-C022, not VIc-C008.')}
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
rec='records/strict_answer/'; scopefile=rec+'SOURCE_RECORD.json'
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
labels={};notes=[];ln=[];statuscode=[];admitted={}
for n,m in enumerate(matches,23):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-23];names,sources,loci=evidence(h)
 ids=[e for e,a in original.items() if a[0]==n]
 status='known, cited' if o=='k' else 'proved'
 check=WHO+' '+NOW+' targeted proof check. '+scope+' Independent scope, fixed inputs, comparison and controls: '+rec+'COMPARISON.md. Inherited checks where supplied: '+rec+'INHERITED_BY_EID.json.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+['A sphere forced by the two lifting properties','The obstruction over the five-element rectangular band',"Grothendieck’s question on locally constant types"][(n-23)//2],printed_label=label,status=status,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 for eid in ids:
  assert not idx[eid]['status']
  _,st,reason=original[eid];details=dict(data,status=st,reason=reason)
  if eid=='E:RESIDUE:A.7':
   details['statement']=body[body.index('In particular a finite acyclic'):body.index(r'\end{proof}',body.index('In particular a finite acyclic'))].strip()
  if n==26:details['printed_components']=label+'; thm:strict-local-system-negative'
  idx[eid].update(details);admitted[eid]=dict(row=idx[eid]['row_id'],label=label,status=st)
  event(label,eid,'refuted, with the refined statement’s id' if n==28 else 'targeted proof check',reason+' Resolution: '+label+'.')
 credit=scope+' '+WHO+' assembled and checked the argument. '
 if n in (24,25,26,28): credit+=BASE+'blind_hopf supplied the five-lift argument or discovered the period table after comparison with the cochain construction of '+BASE+'free_fibre_cocycle and '+BASE+'editorial_galois. '+BASE+'hopf_witness_independent supplied a four-lift construction, independent table proof from supplied numbers and explicit split model. '
 credit+='Earlier AI material: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' indexed statement only' for e in ids) or 'see comparison record')+'. No priority claim.'
 line=dict(statement=env.capitalize()+' 4.'+str(n)+' ['+label+']',role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Reading limits and source verification: '+scopefile+'.',checked_by=WHO,checked_at=NOW)
 prov.append(line)
 if n==28:
  for who,role,k in [(line['statement'],'completes','G'),('paper','question','G'),('paper','rests_on','SF')]:
   a,b,c=evidence(k);prov.append(dict(line,statement=who,role=role,names=a,sources=b,locators=c))
 tiers.append(dict(printed_label=label,tier=('a' if o=='k' else 'd'),scope=title,human_inputs_access='a: sources and limits in '+scopefile,basis=scope,search_record=rec+'COMPARISON.md'))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec+'COMPARISON.md')
 statuscode.append(label+'|'+o+'|'+scope)
 notes.append('- '+line['statement']+' — '+status+'. '+scope+' '+loci)
 if o!='k':ln.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')
for n,hhmm,why in [(23,'09:30:26','Reconstructed the three-sphere calculation before seeing the candidate.'),(24,'09:30:26','Four-lift proof on each component before comparison.'),(25,'09:24:04','Checked the primitive formula and naturality, including the central comparison.'),(26,'09:21:29','Derived all face cancellations and the period from the statement and numerical witness, not independent discovery of the table.'),(27,'09:30:26','Ordinary fibrations, comma and bar comparisons. Not the enlargement to the full weakly fibred target.'),(28,'09:30:26','Coherent-diagram and ordinary-fibration targets, explicit split model. Full weakly fibred target added separately.')]:
 event(labels[n],labels[n],'independent re-proof',why+' See records/independent_witness_review/.',BASE+'hopf_witness_independent','2026-12-10T'+hhmm+'Z')
event(labels[27],labels[27],'independent re-proof','Full weak-fibration extension from the primary statements before comparison. See '+rec+'WINFTY_INDEPENDENT.tex.',BASE+'editorial_galois',datetime.fromtimestamp((H/'strict_source_review/WINFTY_INDEPENDENT.tex').stat().st_mtime,timezone.utc).isoformat())
for n,p,t,why in [(24,R/'SEVEN_ROOT.json','at','Both lifted cycles, associativity and cocycle, with negative control.'),(26,B/'records/root_hopf_check/ROOT_WITNESS56.json','verified','Four-corner identities and period from the numbers alone before reading the supplied proof.')]:
 event(labels[n],labels[n],'computation or formal certificate',why+' '+str(p.relative_to(B))+'. No formal proof.',WHO,json.loads(p.read_text())[t])
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
v=v.replace('injectivity in degree three remains open.','the total is not contractible by Theorem 4.26.')
v=re.sub(r'^prop:ordinary-free-total-two-connected\|o\|.*$',lambda m:r'prop:ordinary-free-total-two-connected|o|The ordinary free total \(BE_b\) is two-connected. The homotopy-fibre identification gives a three-connected comparison on the component of \(b\). Theorem 4.26 excludes weak contractibility over the rectangular band.',v,flags=re.M)
bib=B/'TOME_references.bib'
entries=r"""
@misc{GrothendieckStrictQuestion,
 author={Grothendieck, Alexander},title={Les D\'erivateurs, chapitre {VI}},
 howpublished={Montpellier, cote 157-2, manuscript p.~186, scan 240},
 url={https://grothendieck.umontpellier.fr/157-2.pdf},keywords={verified}}
@misc{GrothendieckDerivateursXI,
 author={Grothendieck, Alexander},title={Les D\'erivateurs, chapitre {XI}},
 howpublished={Montpellier, cote 157-3, manuscript pp.~127 and 131, scans 40 and 44},
 note={Electronic edition, 28 May 2002, Theorems 1 and 2, pp.~1 and 4},
 url={https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXI-890.pdf},keywords={verified}}
@misc{Sweeney2025vOne,author={Sweeney, Dennis},title={Homotopy Types of Small Semigroups},
 year={2025},eprint={2502.05276v1},archivePrefix={arXiv},url={https://arxiv.org/abs/2502.05276v1},
 note={Version 1, 7 February 2025. Definition 2.3 p.~4 and Example 8.2 pp.~13--14},keywords={verified}}
"""
ex=bib.read_text()
assert not set(re.findall(r'@\w+\{([^,]+),',entries))&set(re.findall(r'@\w+\{([^,]+),',ex))
t=(B/'TOME.tex').read_text()
t=t.replace('The strict bifibration question remains open; the path chapter proves\nthe stated construction and its precise obstruction.',r"""We answer Grothendieck's strict bifibration question negatively.
The two lifting properties force a nonzero integral cohomology class
on every nonempty total over either of two finite bases.""")
t=t.replace('injectivity in degree three and the higher homotopy comparison remain open.',r"""over the rectangular band the ordinary total nevertheless has
nonzero third homology. On the sphere monoids of Fiedorowicz and
Sweeney we construct explicit cycles by repeated division through lifts.
The path system has contractible total, so neither base allows the
bifibration presentation asked for by Grothendieck.""")
t=t.replace('comparisons and separate remaining acyclicity gates.',r"""comparisons. On the sphere monoids of Fiedorowicz and Sweeney,
explicit integral cycles exclude strict bifibration representatives
of the path system, answering Grothendieck negatively.""")
t=t.replace('The strict-bifibration, strict-intermediate, and stronger stable-separation','The strict-intermediate and stronger stable-separation')
t=t.replace(r'\input{chapters/free_bifibration_two_connectivity}',r'''\input{chapters/free_bifibration_two_connectivity}
\input{chapters/strict_bifibration_answer}''',1)
t=t.replace(r'\section*{New findings}',r'''\section*{New findings}
\noindent\textit{Strict bifibrations.}
'''+'\n\n'.join(ln)+'\n\n',1)
t=t.replace('These are AI checks.',r'''A separate worker checked the fifty-six interchanges from the
numerical data before seeing their derivation, and independently
reconstructed a section over the seven-element base. These are AI checks.''',1)
files={}
def ed(name,a,z):
 p=B/'chapters'/(name+'.tex');q=files.get(p,p.read_text());assert a in q,a;files[p]=q.replace(a,z,1)
ed('strict_paths','A categorical path construction can have',r"""Grothendieck's question has a negative answer. An ordinary
bifibration must admit factorizations in both directions. Over two
finite monoids the uniqueness of those factorizations closes a cycle
which cannot bound. The path system, whose total is contractible,
therefore admits no such representative.

\begin{enumerate}
\item Insert identity cospans on the left to obtain a path
fibration. Padding preserves cartesian pullbacks at its right end.
\item Contract its total by the path homotopies. Quillen's theorem
identifies its fibre with the loop space.
\item Use the rectangular band to obstruct an adjoint, even after
the indicated completion: a required factorization has no solution.
\item Identify the free total with a homotopy fibre and use passage
to the homotopy category to show it is two-connected.
\item Over the seven-element base join two pairs of vertices to
a circle. Division through lifts makes all eight tetrahedra agree
on their faces, and an integral cocycle detects degree one.
\item Over the five-element base interchange left and right lifts.
The resulting three-cycle has period one whenever the class in
degree two vanishes.
\item Compare strict fibres with comma categories. The total
homotopy type descends through fibrewise localization and separates
the path system from every bifibration.
\end{enumerate}

A categorical path construction can have""")
ed('strict_paths',"""not a nonexistence theorem for all strict bifibrations over this
base.""",r"""while Theorem~\ref{thm:rectangular-no-bifibration} excludes every
bifibration with contractible total over this base.""")
ed('free_adjoint_homotopy_fibre',"""The proposition proves this equivalence of conditions; it does not establish
the condition itself.  The unrestricted existence of a strict bifibration
with contractible total category is a separate question.""",r"""Theorem~\ref{thm:rectangular-no-bifibration} below disproves this
condition by excluding every bifibration with contractible total.""")
ed('free_adjoint_degree_two',"""Injectivity in degree three and the
higher homotopy comparison remain open; neither acyclicity of the
ordinary free total nor the existence question for arbitrary strict
bifibrations is settled.""",r"""Despite this connectivity, the ordinary free total has nonzero
third homology by Theorem~\ref{thm:rectangular-no-bifibration}:
the two-connectivity kills the primary class.""")
ed('free_bifibration_two_connectivity',"""The remaining
comparison in degree three is its injectivity; the argument supplies no
such injectivity and no vanishing in higher degrees.  The ordinary free
total is consequently not declared weakly contractible.""",r"""The total is nevertheless not weakly contractible.
Its two-connectivity gives vanishing of cohomology in degree two by
Hurewicz and universal coefficients. The second alternative of
Theorem~\ref{thm:rectangular-no-bifibration} therefore applies.""")
hi=rows(B/'HIS_PASSAGES.tsv');ha=rows(B/'HIS_ALIGNMENTS.tsv')
common=dict(id='strict-question',cote='157-2',page_file='157-2_scan240.tex')
hi.append(dict(common,first_line='28',last_line='46',why='The original question specifies both universal lifting properties and asks for essential surjectivity even with the strongest fibre axiom.',commentary=r"""The inclusion here is the one for ordinary bifibrations. The missing comparison would have to preserve the fibre homotopy types. Theorem~\ref{thm:strict-local-system-negative} excludes it already over either of two finite bases. The last display is continued on manuscript page~187."""))
ha.append(dict(common,french_first_line='28',french_last_line='46',english_first_line='28',english_last_line='50',why='Both displays and the definition occur in both selections. The English line breaks within the displays differ from the French.'))
front=B/'HIS_FRONT.tex';files[front]=front.read_text().replace('two short','three short').replace("author's own correction of the finite sphere example.","author's own correction of the finite sphere example. The third gives\nhis question on ordinary bifibrations.")
for src in [F,A]:
 for f in src.rglob('*'):
  if f.is_file() and not set(f.relative_to(src).parts)&{'texbuild','texmfvar','texmfcache','texmfconfig','__pycache__','probe'} and (f.suffix in ['.py','.cpp','.txt','.md','.sh','.tsv','.out','.sig','.pub','.json','.tex'] or 'SHA256SUMS' in f.name):
   dest=B/'records'/src.name/f.relative_to(src);dest.parent.mkdir(exist_ok=True,parents=True)
   if not dest.exists():shutil.copy2(f,dest)
   elif sha(f)!=sha(dest):
    assert not ('SHA256' in f.name or f.suffix in ['.pub','.sig'])
    shutil.copy2(f,dest)
for f in [H/'hopf_primary/range_receipt.json',H/'strict_source_review/WINFTY_INDEPENDENT.tex',H/'strict_source_review/P3_HISTORICAL_PROOF.tex']:shutil.copy2(f,R/f.name)
for lab in labels.values():
 event(lab,lab,'targeted proof check','Second reading of the typeset source including the expanded weakly fibred target. See records/independent_witness_review/referee/report.md for scope and file hashes.',BASE+'hopf_witness_independent',datetime.fromtimestamp((A/'referee/report.md').stat().st_mtime,timezone.utc).isoformat())
js(R/'INHERITED_BY_EID.json',old)
assert len(admitted)==5 and len(tiers)==165
for p,x in files.items(): p.write_text(x)
(B/'chapters/strict_bifibration_answer.tex').write_text(body)
(B/'TOME.tex').write_text(t);bib.write_text(ex+'\n'+entries+'\n')
s.write_text(v.replace(marker,'\n'+'\n'.join(statuscode)+marker,1))
for name,a in [('INVENTORY.tsv',inv),('SOURCE_TIERS.tsv',tiers),('PROVENANCE.tsv',prov),('CHECK_EVENTS.tsv',events),('HIS_PASSAGES.tsv',hi),('HIS_ALIGNMENTS.tsv',ha)]:save(B/name,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Strict bifibrations — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
with (B/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## Strict bifibrations — '+NOW+'\n\nSix numbered statements 4.23–4.28 and five individual decisions. The universal presentation problem is answered negatively by both examples, and the free total over the rectangular band has a nonzero third homology summand. The broader enumeration of pseudo-actions in E:RESIDUE:A.8 is not decided. No whole chapter admission. See records/strict_answer/ADMISSION_RECEIPT.json.\n')
js(R/'ADMISSION_RECEIPT.json',dict(at=NOW,who=WHO,numbered=165,original_changes=admitted,whole_chapter=False,whole_tome=False,production='separate pass',sha256=sha(B/'chapters/strict_bifibration_answer.tex')))
print(NOW,len(inv),len(tiers),len(admitted))

