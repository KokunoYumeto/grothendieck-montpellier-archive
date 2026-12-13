"""Admit the Chapter 1 action continuation once, before the production pass."""
from pathlib import Path
from datetime import datetime, timezone
import csv,re,shutil,hashlib,json
B=Path(__file__).resolve().parents[1]
H=Path('/tmp/SERIES_BOOK_VI'); I=H/'source_b/index'; R=B/'records/total_action_chapter'
F=H/'independent_totality_review'; A=H/'recovery_after_outage/editorial_galois/editorial_ii6'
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
fr=json.loads((F/'INDEPENDENT_FREEZE.json').read_text())
for f,d in fr['hashes_sha256'].items():assert sha(F/f)==d
assert not (B/'chapters/total_action_criterion.tex').exists()
prefix='E:TOTAL_ASPHERICITY:';lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') if prefix in l for u in [json.loads(l)] if u['id'].startswith(prefix)}
inv=rows(B/'INVENTORY.tsv');idx={x['source_id']:x for x in inv if x['source']=='index'}
prov=rows(B/'PROVENANCE.tsv');tiers=rows(B/'SOURCE_TIERS.tsv');events=rows(B/'CHECK_EVENTS.tsv')
assert len(tiers)==140
c='\n\n'.join(p.read_text().rstrip() for p in sorted(R.glob('0*.tex')))+'\n'
c=c.replace('Thus common successors exist, also for every nonempty finite family.',r'''Thus common successors exist, also for every nonempty finite family.
Equivalently, the two maps into the constant diagram become
isomorphisms on colimits. Exactness preserves their pullback, since
a pullback is the kernel of a difference on a finite direct sum.
The intersection diagram therefore has colimit \(R\), which would
be impossible for an empty intersection.''')
c=c.replace(r'''The distinction between one pair and
finite simultaneous equalization is essential''',r'''Equalizing one pair of ordinary arrows by an affine
arrow is weaker than equalizing all finite families of ordinary
pairs at once. After one step the next pair is in general affine;
a hypothesis for all affine pairs, by contrast, can be iterated.
For the distinction see''')
c=c.replace(r'''We verify that the same \(t\) equalizes every parallel
pair into \([n]\).''',r'''We prove more generally by induction on \(n\) that any integral
combination \(t\) of injections with source \([n]\) and a fixed
arbitrary target, constant on the cofaces, equalizes all parallel
injections into \([n]\). No augmentation condition is needed here.''')
c=c.replace('To implement the affine criterion',r'''Here \(\mathbb Z[S]\) is the free abelian group on \(S\);
augmentation is the sum of coefficients.
To implement the affine criterion''')
c=c.replace('category, including the empty one, is totally',r'''functor is a homology equivalence. Every
category, including the empty one, is totally''')
c=c.replace(r'We use a nonzero commutative ring',r'''\paragraph{Action components.}\label{par:total-action-definitions}
We use a nonzero commutative ring''')
c=c.replace(r'We write \(\operatorname{Aff}_R(A)\)',r'''\label{par:total-affine-definitions}
We write \(\operatorname{Aff}_R(A)\)''',1)
c=c.replace('If \\(R\\) is the zero ring,',r'''\paragraph{Zero coefficients.}\label{par:total-zero-coefficients}
If \(R\) is the zero ring,''')
c=c.replace(r'Let \(\Delta_{\mathrm{inj}}\) have',r'''\label{par:total-ordinal-definitions}
Let \(\Delta_{\mathrm{inj}}\) have''',1)
c=c.replace(r'\(W_R\)-aspherical.'+'\nEvery module colimit is exact as well.',r'''\(W_R\)-aspherical.
Every unital module vanishes, since \(m=1_R m=0m=0\).
Every module colimit is exact as well.''')
matches=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|counterexample|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}\s*%LIB:(\S+)',c,re.S))
assert len(matches)==19
def results(m):
 r=lib[prefix+m[1]]
 return '\\resultslibrary{'+r['library_number']+'}{'+r['url'].replace('#',r'\#')+'}'+(('\n\\integratedlabel{'+r['as_tag']+'}') if r['as_tag'] else '')
body=re.sub(r'^%LIB:(\S+)$',results,c,flags=re.M)
assert body.count('\\resultslibrary')==19
human={
 'K':('Street;Walters;Kelly','Kelly1982Enriched','Theorem 4.67 and §4.7 pp. 70, 73–75; corrected component argument, dualized. Original Street–Walters paper not directly consulted.'),
 'G':('Grothendieck','GrothendieckDerivateursIIEdition','Chapter II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23.'),
 'X':('Grothendieck','GrothendieckDerivateursXII','Chapter XII, cote 157-3, scans 139–144; final-target formulation.'),
 'S':('Grothendieck;Verdier','SGA4IAction','Exposé I, Lemma 2.8.1, Proposition 2.8, Corollaries 2.9–2.10 and Proposition 8.1.3(b).'),
 'Q':('Quillen','Quillen1973','§1, Proposition 1 and Theorem A, covering actions and comma comparison.'),
 'W':('Weibel','WeibelKBook','IV.3.5–3.7, chapter pp. 28–30, simplicial replacement and the bisimplicial proof of Theorem A.'),
 'H':('Hatcher','Hatcher2002','Proposition 0.16 and §4.G, CW gluing; Theorem 4.32, pp. 366–367, Hurewicz.'),
 'I':('Isbell','Isbell1968Exact','§1 pp. 569–571, integral finite-family equalization; not the general coefficient statement.'),
 'M':('Mitchell','Mitchell1973Oberwolfach','Abstract pp. 9–10, integral affine criterion and ordered injections; attribution to the joint work with Isbell.'),
 'A':('Adámek;Koubek;Reiterman','AKR1981Action','§§A.4–A.5 p. 370, quasi-filteredness and the Isbell–Mitchell example.'),
 'D':('Maszczyk','MaszczykCRT','§3 Corollary 5, diagram (38), distributive-lattice interpolation.')}
decisions=r"""A:comprehensive|k|KG|The component description gives the final and discrete-fibration factors and their unique comparison, in the dual of the corrected Street–Walters theorem.
A:filtered-final|k|S|The image of a filtered domain under an ordinary final functor is filtered, by the finite zigzag criterion for equality.
B:collage|o|GH|The cone attached by the action projection gives the actual homotopy pushout, including the empty action and the variance of the new arrows.
B:acyclic-test|o|HX|The mapping cone reduces to an unreduced suspension under the stated hypotheses; this tests every connected action component with integral or nonzero ring coefficients.
C:inherit-elements|o|QW|Disjoint unions over fibres turn actions on an action component back into actions on the base, with an isomorphism of the element categories.
C:cyclic-covers|o|QH|A cyclic subgroup of the fundamental group gives another connected action; first homology detects the subgroup even when the original abelianization vanishes.
C:homology-A|r|QW|The homological variant of Quillen's comparison gives an isomorphism below \(d\) and surjectivity in degree \(d\), by both a cone filtration and the edge map.
D:R-action|o|GXQW|The nonzero commutative coefficient criterion requires both a nonempty connected base and acyclicity of every covariant action component.
C:classification|o|GXQWH|Integral and weak totality coincide with the two connected action tests. Inheritance gives totality of each individual action component.
B:homotopical-colimits|o|XW|For a nonempty connected base the simplicial replacement comparison is tested degreewise on discrete actions. Objectwise weak equivalences are also preserved under the stated hypothesis.
D:exact-R-sufficient|o|WS|Exact module colimits kill positive derived colimits of the free action module; the bar resolution gives the same conclusion by dimension shifting.
C:exact-sufficient|o|WQ|The component criterion gives weak totality from exact integral colimits on a nonempty connected base; extension along the action projection also proves inherited exactness.
D:disconnected-counterexample|r|GS|Two discrete points and the empty category have exact abelian colimits. Their degree-zero augmentations disprove unrestricted totality. Michel Hua, Counterexample 73.4, gives the related presheaf example.
D:affine-exactness|r|IMSA|We extend the integral affine argument to every nonzero commutative unital ring, including disconnected bases. Kernels and explicit finite relations give two equalizer constructions.
B:lead2|o|WI|For the action quotient of a representable by a parallel pair, the first group is the quotient by the augmentation ideal of equalizers. The second group is the kernel on the colimit of relations.
C:directed-affine|r|ASIH|Vanishing of first homology alone gives successors, commutative squares and individual integral affine equalizers. Compare the common-target obstruction of Michel Hua, Theorem 73.5(1), with opposite variance.
C:interpolation|k|D|Coordinate interpolation is the graded coordinate-ideal specialization of the distributive-lattice congruence theorem. The two explicit constructions preserve homogeneous degree.
C:affine-cones|r|DIM|Two integral recurrences construct simultaneous cones for increasing injections with target \([2^{n+1}-2]\). This is an explicit bound, with no assertion of optimality.
C:counterexample|r|IMAG|The Isbell–Mitchell category has exact colimits but is not filtered. We deduce totality and compute all three components of the marked-point cospans, excluding siftedness."""
spec={k:(z,h,s) for k,z,h,s in (x.split('|') for x in decisions.splitlines())}
assert set(spec)==set(fr['outcomes'])
def evidence(h):
 a=[human[i] for i in h]
 return ';'.join(dict.fromkeys(y for x in a for y in x[0].split(';'))),';'.join(x[1] for x in a),' '.join(x[1]+': '+x[2] for x in a)
statuscode=[];old={};added={};ln=[];notes=[];rec='records/total_action_chapter/'
search='See '+rec+'ROOT_COMPARISON.md and SOURCE_RECORD.json for searches and reading boundaries.'
def event(label,k,kind,outcome,who=WHO,when=NOW):
 events.append(dict(statement_id=label,date=when,who=who,type=kind,outcome=outcome,original_statement_id=prefix+k))
def finding(t,l):
 return t+' (proved, '+r'\ref{'+l+r'}, p.~\pageref{'+l+'}).'
for n,m in enumerate(matches,19):
 env,title,label,stmt,k=m.groups();eid=prefix+k
 assert not idx[eid]['status'],eid
 origin,h,scope=spec[k];names,sources,loci=evidence(h);u=units[eid]
 old[eid]={key:u.get(key) for key in ['id','model','date','run','checks','label','line','title','same_as']}
 old[eid]['proof_sha256']=hashlib.sha256(str(u['proof']).encode()).hexdigest() if u.get('proof') else None
 status='known, cited' if origin=='k' else 'proved'
 check=(WHO+' '+NOW+' targeted proof check of the complete printed argument. '+BASE+'blind_totality, '+fr['freeze_utc']+
 ' independent re-proof from the supplied statement alone; shared model. Stronger conclusions outside the supplied statement were separately checked, not automatically part of that freeze. Inherited dated checks with original model, setting and exact scope: '+rec+'INHERITED_BY_EID.json, '+eid+'.')
 credit=(names if origin=='k' else 'ours; '+('refinement of ' if origin=='r' else 'inputs: ')+names)
 if k in ['C:directed-affine','D:disconnected-counterexample']:credit+='; related AI work: Michel Hua, Hexagon 2611.00125v3 §73'
 data=dict(statement=stmt.strip(),place='Chapter 1, Total asphericity, action categories and exact colimits',printed_label=label,status=status,checks=check,credited_to=credit,reason=scope+' '+search,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 idx[eid].update(data);inv.append(dict(row_id='B-PRINTED-CH1-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 added[eid]=label
 tiers.append(dict(printed_label=label,tier=('a' if origin=='k' else 'd'),scope='Current printed form of '+title,human_inputs_access='a: exact open texts and statement-level limits in '+rec+'SOURCE_RECORD.json',basis=scope,search_record=search))
 credit2=scope+' Earlier '+str(u['run'])+', '+str(u['date'])+', '+str(u['model'])+'. Current synthesis and full review: '+WHO+'. Contributing proofs by '+BASE+'editorial_galois; same-model reproof frozen by '+BASE+'blind_totality before seeing candidates. '+search
 line=dict(statement=env.capitalize()+' 1.'+str(n)+' ['+label+']',role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit2,read='Local theorem and proof readings with exact limits by source: '+rec+'SOURCE_RECORD.json. Reading the inputs does not imply a whole-work check.',checked_by=WHO,checked_at=NOW)
 prov.append(line)
 if k=='C:counterexample':
  prov.append(dict(line,role='completes',names=human['G'][0],sources=human['G'][1],locators=human['G'][2],new_and_whose='The question whether total asphericity entails filteredness is answered negatively by the action criterion applied to the Isbell–Mitchell example. '+credit2))
 event(label,k,'targeted proof check',scope+' '+search)
 event(label,k,'independent re-proof','PASS at the exact input statement; no inspection of candidates, human sources or inherited proofs before freeze. SHA256 '+fr['hashes_sha256'][fr['proof_file']]+'.',BASE+'blind_totality',fr['freeze_utc'])
 if k in ['C:affine-cones','C:counterexample','D:disconnected-counterexample']:
  event(label,k,'computation or formal certificate','Finite controls only: '+rec+'FINITE_CONTROLS.json; discrete composition and augmentation, or all restrictions of the constructed cones through dimension four. No formal certificate.',WHO,json.loads((R/'FINITE_CONTROLS.json').read_text())['utc'])
 statuscode.append(label+'|'+origin+'|'+scope)
 if origin!='k':
  ln.append(finding(scope.rstrip('.'),label))
 notes.append('- '+env.capitalize()+' 1.'+str(n)+' ['+label+'] — '+status+'. '+scope+' '+loci)
def block(start,stop):
 i=body.index(start);return body[i:body.index(stop,i)].strip()
false='false as stated, with the counterexample and the corrected statement'
extra=[
 ('C.1','par:total-action-definitions',block('We use a nonzero commutative ring',r'\begin{proposition}'),'proved','The covariant definition gives the arrow equation, both component tests and the empty-action convention. Composition follows from functoriality.','Q'),
 ('C.7','par:total-ordinal-definitions',block(r'Let \(\Delta_{\mathrm{inj}}\) have','To implement the affine criterion'),'proved','The countability proof specifies the objects and all increasing injections, composition, free group and augmentation conventions.','MA'),
 ('D.3','par:total-affine-definitions',block(r'We write \(\operatorname{Aff}_R(A)\)',r'\begin{theorem}'),'proved','Bilinearity gives associative composition and the ordinary identity. A nonzero unit forces a nonempty support, giving precisely the original components.','IM'),
 ('D.6','ex:total-disconnected-exact',block('For the discrete category '+r'\(D=\{0,1\}\)',r'\end{proof}'),'proved','The recorded counterexample is true; it refutes the unrestricted equivalence about exact colimits, not its own conclusion. The same two examples occur in the numbered counterexample.','GS'),
 ('D.15','par:total-zero-coefficients',block('If '+r'\(R\) is the zero ring,',r'\begin{proposition}'),false,'The claim of necessity for the bare affine equivalence is too broad. For the zero ring each hom-set of the affine category is a singleton. The two-point example loses its components, but both sides of the exactness equivalence hold. Nonzeroness is needed for the component identification and the totality connectedness test.','IM'),
 ('C.14','thm:total-ordered-injections',block('For siftedness one needs',r'\end{proof}'),'proved','The three comparison types of a marked ordered pair are invariant and each has a distinguished object mapping to all others of that type. Thus the diagonal is not final.','MAS')]
for k,label,stmt,status,scope,h in extra:
 eid=prefix+k;assert not idx[eid]['status']
 names,sources,loci=evidence(h); added[eid]=label
 check=WHO+' '+NOW+' targeted proof check. '+scope+' '+search
 idx[eid].update(statement=stmt,printed_label=label,status=status,place='Chapter 1, Total asphericity, action categories and exact colimits',checks=check,credited_to=names+'; original supporting entry '+eid+'; current argument: '+MODEL,reason=scope,printed_components=label,processing_state='individual supporting entry admitted in its exact paragraph')
 event(label,k,'targeted proof check' if status!=false else 'refuted, with the refined statement’s id',scope+' Printed resolution: '+label+'.')
 if k=='D.6':event(label,k,'computation or formal certificate','Finite discrete categories checked from their composition laws, including the singleton positive control: '+rec+'FINITE_CONTROLS.json.')
assert len(added)==25 and len(inv)==4857
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
t=(B/'TOME.tex').read_text(); intro=r'''We answer Grothendieck's filteredness question by combining
the Isbell--Mitchell example with Quillen's comma comparison and a
test by cyclic covers. We also compare Michel Hua's two-point test
and common-target argument \cite[\S73, Counterexample~73.4 and
Theorem~73.5(1)]{Hua2026Montpellier} with the covariant action test:
vanishing of first homology suffices for the latter obstruction.
'''
t=t.replace('The Kan-extension chapter proves',intro+'The Kan-extension chapter proves',1)
t=t.replace(r'\input{chapters/total_asphericity}',r'''\input{chapters/total_asphericity}
\input{chapters/total_action_criterion}''',1)
t=t.replace('These are the proved deductions and constructions supplied in this text.', '\n\\medskip\n\\noindent\\textit{Action categories and exactness.}\n'+'\n\n'.join(ln)+'\n\nThese are the proved deductions and constructions supplied in this text.',1)
t=t.replace('These are AI checks.',r'''A separate worker reconstructed the nineteen action and exactness
statements before comparing their proofs with the text.
These are AI checks.''',1)
x=B/'chapters/excision.tex';ch=x.read_text().replace('The proof has six steps.',r'''Total asphericity admits a positive test by action components.
Cyclic covers recover weak contractibility from integral acyclicity
of all these components. The ordered injections of Isbell and Mitchell
then answer Grothendieck's filteredness question negatively.

The argument has seven steps.''',1)
ch=ch.replace(r'\end{enumerate}',r'''\item Test final targets by categories of elements. Use the integral
 affine cones for ordered injections to obtain exact colimits and
 totality, although two point inclusions cannot be equalized.
\end{enumerate}''',1)
bib=B/'TOME_references.bib';entries=(R/'action_bibliography.bib').read_text().replace(r"Ji\v{r}\'i Reiterman","Jan Reiterman")
ex=bib.read_text()
assert not set(re.findall(r'@\w+\{([^,]+),',entries))&set(re.findall(r'@\w+\{([^,]+),',ex))
for f in F.iterdir():
 if f.is_file():
  (R/'independent').mkdir(exist_ok=True);shutil.copy2(f,R/'independent'/f.name)
assert sha(F/'POST_FREEZE_COMPARISON_SIGNED.tex')=='7ef0a60b4d72a642bccdccddfa19902c55e1a5ee144a385e90ce2ee2bd7d21aa'
for k,label in added.items():
 event(label,k,'targeted proof check','Review after independent freeze: checked the complete submitted argument, including the supplementary arguments bearing on this entry. See '+rec+'independent/POST_FREEZE_COMPARISON_SIGNED.tex. No external bibliography verification by this reviewer.',BASE+'blind_totality','2026-12-10T09:09:56Z')
js(R/'INHERITED_BY_EID.json',old)
(B/'chapters/total_action_criterion.tex').write_text(body)
(B/'TOME.tex').write_text(t);x.write_text(ch);bib.write_text(ex+'\n'+entries+'\n')
s.write_text(v.replace(marker,'\n'+'\n'.join(statuscode)+marker,1))
for name,a in [('INVENTORY.tsv',inv),('SOURCE_TIERS.tsv',tiers),('PROVENANCE.tsv',prov),('CHECK_EVENTS.tsv',events)]:save(B/name,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Action tests, exactness and the filteredness question — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
with (B/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## Action criterion — '+NOW+'\n\nThe nineteen numbered results 1.19–1.37 and six supporting entries change twenty-five individual original rows. The result is 125 original decisions, one open original row, and 159 numbered statements. Details by original ID and label: records/total_action_chapter/ADMISSION_RECEIPT.json. The editorial question II.6 in its full archival scope is not adjudicated. No whole chapter admission. No change to the open primary or free bifibration questions.\n')
js(R/'ADMISSION_RECEIPT.json',dict(at=NOW,who=WHO,numbered=159,original_changes={e:dict(label=lab,status=idx[e]['status'],row=idx[e]['row_id']) for e,lab in added.items()},independent_freeze=fr['freeze_utc'],whole_chapter=False,whole_tome=False,production='separate pass',sha256=sha(B/'chapters/total_action_criterion.tex')))
print(NOW,len(inv),len(tiers),len(added))

