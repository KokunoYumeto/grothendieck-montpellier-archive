#!/usr/bin/env python3
"""Append the checked minimal-orbit section and close the Chapter49 gates."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,re,shutil
B=Path(__file__).resolve().parents[1];R=B/'records/C3_158_COMPONENT_COORD/MINIMAL_ADMISSION';S=B/'records/C3_MINIMAL_ORBIT_INDEPENDENT'
A='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B';N=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:z=csv.DictReader(f,delimiter='\t');return z.fieldnames,list(z)
def backup(p):
 q=R/'before'/p.relative_to(B);q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();shutil.copy2(p,q)
def write(p,fs,rows):
 backup(p)
 with p.open('w',newline='') as f:z=csv.DictWriter(f,fieldnames=fs,delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(rows)
def textwrite(p,t):backup(p);p.write_text(t)
def cell(t):return t.strip().replace('\n',r'\n')
assert not R.exists();R.mkdir(parents=True)
assert sha(S/'FIRST.tex')=='714d591286d6af9cf3f45728933bb2d1714a0f76c357e26a4c1114cfec61665f'
assert sha(S/'MINIMAL_SECTION.tex')=='2f9636c6465911f3bc23ba029fcb294b5b2e6053377451d1770407f2b4aee1bd'
fragment=(S/'MINIMAL_SECTION.tex').read_text();chapter=(B/'chapters/49_components.tex').read_text()
pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|counterexample|remark)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}',re.S)
printed=[]
for n,m in enumerate(pat.finditer(fragment),17):
 lab=re.search(r'\\label\{([^}]+)\}',m[3]);assert lab
 printed.append(dict(label=lab[1],kind=m[1],title=m[2],number=f'49.{n}',body=re.sub(r'\\label\{[^}]+\}','',m[3]).strip()))
assert len(printed)==8
bylabel={p['label']:p for p in printed}
decisions={
 'prop:min158-least':('k','The manuscript least-orbit assertion follows from DCC and the common-right-suborbit argument; the equivariant image is proved onto at every target.'),
 'prop:min158-local':('k','The source postcomposition local system is proved with finite fibres and mutual reachability retained. Quillen groupoid completion gives equal parallel transports and a coherent cone.'),
 'rem:min158-finiteness':('r','A finite principal orbit suffices for leastness; finite minimal fibres suffice for bijective transport. These are the exact weakened assumptions used by the proof.'),
 'prop:min158-infinite-control':('o','The identity adjoined to the opposite coinfinite-injection semigroup gives a simply connected DCC example with noninjective onto transport and no equalizers. The complete factorization proof is included.'),
 'lem:min158-double':('r','The representable doubling fills the source passage from all connected-presheaf simple connectivity to commuting cospan squares, with a precise integral first-homology obstruction.'),
 'lem:min158-sieve':('k','Finite connectedness and cospan squares give weak initial objects; their full sieve is tested by its characteristic presheaf.'),
 'thm:min158-finite':('r','The finite-category criterion is proved from every required premise, and the missing nonempty connectedness hypothesis is explicit.'),
 'cor:min158-components':('r','The correct componentwise equivalence includes empty and disconnected bases and restricts contractibility to connected nonempty presheaves.')}
assert set(decisions)==set(bylabel)
fs,rows=read(B/'INVENTORY.tsv');oldbyid={x['row_id']:x for x in rows};diff=[]
mapping={
 'B-04219':(['prop:min158-least','prop:min158-local','rem:min158-finiteness'],'proved','Right principal orbits and postcomposition transport are proved at the actual DCC, finiteness, mutual-reachability and simple-connectivity scopes. The crossed-out right-action equation is not reinstated.'),
 'B-04221':(['prop:finite158-category','lem:min158-double','lem:min158-sieve','thm:min158-finite','cor:min158-components'],'false as stated, with the counterexample and the corrected statement','The retained finite weak-initial-open proposition holds. The global corollary requires nonempty connected X, or a componentwise conclusion; its final parenthesis requires connected nonempty presheaves. The arbitrary-localizer parenthesis is not imported into this ordinary-nerve result.')}
oldprinted=json.loads((B/'records/C3_158_COMPONENT_COORD/PRINTED_STATEMENTS.json').read_text());oldlabels={p['label']:p for p in oldprinted}
for ident,(labels,status,reason) in mapping.items():
 old=oldbyid[ident];assert not old['status'];new=old.copy()
 new.update(statement=cell('\n\n'.join((bylabel.get(l) or oldlabels[l])['body'] for l in labels)),place='Chapter49; '+', '.join(labels),printed_label=labels[0],status=status,checks='Immutable separate statement-only proof sealed 08:32:31 UTC, then complete root comparison and precise primary-source reading; see C3_MINIMAL_ORBIT_INDEPENDENT and CHECK_EVENTS.tsv.',credited_to='Alexandre Grothendieck, Montpellier cote158 scans51--54; Daniel Quillen, Higher algebraic K-theory I, §1 Proposition1 p90 and Corollary2 after Proposition3 p93. Current reconstruction and independent check: '+A+'.',reason=reason,processing_state='Admitted at the exact printed ordinary-nerve scope; no human expert review recorded.',printed_components='; '.join(labels));rows[rows.index(old)]=new;diff.append(dict(old=old,new=new))
for p in printed:
 ident='B-PRINTED-C3-MIN-'+p['number'].split('.')[1];assert ident not in oldbyid
 x={k:'' for k in fs};x.update(row_id=ident,source='printed statement',source_id=p['label'],kind=p['kind'],statement=cell(p['body']),place='Chapter49, '+p['number'],printed_label=p['label'],status='proved',checks='Independent complete first proof by minimal_orbit_independent, source comparison after its immutable seal, and complete exposed root check; precise events in CHECK_EVENTS.tsv.',credited_to='Human inputs and exact locators in PROVENANCE.tsv. Current derivation and checks by '+A+'.',reason=decisions[p['label']][1],processing_state='Mathematical scope admitted; fresh matching production required.',source_title=p['title'],printed_components=p['label']);rows.append(x)
old=oldbyid['B-IDEA-T30'];assert old['source']=='idea' and not old['status']
new=old.copy();new.update(statement=r'The return-case bracket comparison computes \(U(\operatorname{End}(e))\). A least right orbit is obtained from DCC or one finite principal orbit. Finite mutually reachable minimal fibres form a postcomposition local system; simple connectivity supplies \(fu=gu\) and a coherent cone. Rational \(H^1\) misses finite stabilizer torsion.',place='Chapters48--49; thm:bracket158-kernel; prop:finite158-rational; prop:min158-least; prop:min158-local; thm:min158-finite',printed_label='prop:min158-local',status='proved',checks='Exact source idea on scans40,45--54 checked against the four full proof mechanisms; first seals, root comparisons and source scope in C3_158_COMPONENT_COORD and C3_MINIMAL_ORBIT_INDEPENDENT.',credited_to='Alexandre Grothendieck, Montpellier cote158; Daniel Quillen, groupoid completion. Reconstruction and checking by '+A+'.',reason='Fractions, least orbits, finite transport, and the rational-torsion boundary are all integrated at separate labelled scopes; no unbounded-cardinal or arbitrary-localizer consequence is assumed.',processing_state='Idea fully placed at checked source scope.',printed_components='thm:bracket158-kernel; prop:finite158-rational; prop:min158-least; prop:min158-local; thm:min158-finite');rows[rows.index(old)]=new;diff.append(dict(old=old,new=new))
ef,events=read(B/'CHECK_EVENTS.tsv')
for p in printed:
 for at,who,kind,msg in [('2026-12-12T08:32:31+00:00','minimal_orbit_independent','independent reproof','Complete statement-only derivation sealed before project and primary-source exposure.'),(N,'root','targeted proof check','Root read the entire first proof and both candidate versions, checked the full infinite factorization and all finite-category passages, and matched primary-source scope. The three requested notation/citation/label repairs are present.')]:
  events.append(dict(statement_id=p['label'],date=at,who=A+'; '+who,type=kind,outcome=msg+' '+decisions[p['label']][1]+' Evidence: C3_MINIMAL_ORBIT_INDEPENDENT/FIRST.tex and POSTSEAL_COMPARISON.md; C3_158_COMPONENT_COORD/MINIMAL_FIRST_ROOT_REVIEW.tex.',original_statement_id=''))
events.append(dict(statement_id='B-IDEA-T30',date=N,who=A+'; root',type='targeted proof check',outcome='All four parts of the source idea mapped to fully proved labelled results; source rational weakening and transport variance retained exactly.',original_statement_id='B-IDEA-T30'))
pf,prov=read(B/'PROVENANCE.tsv');tf,tiers=read(B/'SOURCE_TIERS.tsv');mf,methods=read(B/'METHOD_CREDITS.tsv')
for p in printed:
 label=p['label'];names='Alexandre Grothendieck; Daniel Quillen';sources='Montpellier cote158, working manuscript; Higher algebraic K-theory I'
 loc='Cote158 scans51--54, archive footers50--53; Quillen §1 Proposition1 p90 and Corollary2 after Proposition3 p93.'
 scope='The source least-orbit and finite-category statements are distinguished from the corrected componentwise conclusion. Quillen supplies local-system classification and contractibility of filtered nerves.'
 if label=='prop:min158-infinite-control':
  names+='; Janusz Konieczny';sources+='; Centralizers in the semigroup of injective transformations on an infinite set';loc+=' Konieczny Proposition2.2, Theorem2.3 and Remark2.4 pp307--308, at the composition convention compared in Chapter48.';scope='The coinfinite-injection ideal is a classical transformation-semigroup object. The adjoined-identity DCC control and explicit factorization killing every group image are proved here; no priority is claimed.'
 statement=p['kind'].capitalize()+' '+p['number']+' ('+p['title']+') ['+label+']'
 prov.append(dict(statement=statement,role='uses',names=names,sources=sources,locators=loc,new_and_whose=scope,read='Primary source pages actually inspected after first seal; precise versions and dates in C3_MINIMAL_ORBIT_INDEPENDENT/SOURCE_RECEIPTS.tsv and POSTSEAL_COMPARISON.md. Classical transformation source already checked in the Chapter48 packet.',checked_by=A+'; minimal_orbit_independent and root at their recorded scopes; source audit by source_findings',checked_at=N))
 prov.append(dict(statement=statement,role='new',names='',sources='',locators='',new_and_whose=decisions[label][1]+' Current complete derivation, reconstruction and proof checks: '+A+'; minimal_orbit_independent and root. Prior source questions and classical inputs retain their named credit. No priority claim.',read='Immutable FIRST.tex, sealed 08:32:31 UTC, followed by the separate source-exposed integration fragment.',checked_by=A+'; root',checked_at=N))
 tiers.append(dict(printed_label=label,tier='a' if decisions[label][0]=='k' else 'd',scope=p['title'],human_inputs_access='a. '+names+'; '+loc,basis=decisions[label][1],search_record='Bounded exact-source comparison in C3_MINIMAL_ORBIT_INDEPENDENT/POSTSEAL_COMPARISON.md; the infinite transformation comparison uses the preceding Chapter48 literature packet.'))
 methods.append(dict(label=label,precedent=names,locator=loc,method=scope,status='Full proof and exact source scope checked; '+decisions[label][1]))
statusp=B/'code/build_statement_status.py';status=statusp.read_text();assert status.count('\n"""\n\ndef read(path):')==1
status=status.replace('\n"""\n\ndef read(path):','\n'+'\n'.join(k+'|'+v[0]+'|'+v[1] for k,v in decisions.items())+'\n"""\n\ndef read(path):')
synopsis=r'''
The final two steps identify the precise finite boundary. Descending
chains give least right orbits, and finite mutual reachability turns
onto postcomposition into local-system transport. Doubling a representable
detects a missing commuting square; the characteristic presheaf of the
weak-initial sieve then supplies the simple connectivity required by
the finite-endomorphism theorem. This proves the componentwise finite
presheaf criterion. An infinite coinfinite-injection example shows why
DCC alone cannot replace the finite-cardinality step.

'''
chapter=chapter.replace('All categories are small relative to a fixed universe.',synopsis+'All categories are small relative to a fixed universe.')+'\n'+fragment
front=r'''
The nonempty subset construction forces subterminal component values
when all pullbacks exist; the actual representable-sum comparison has
an exact fullness criterion, and its full essential image need not be
closed under equalizers (\ref{cor:subset158-subterminal}--\ref{ce:subset158-image},
pp.~\pageref{cor:subset158-subterminal}--\pageref{ce:subset158-image}).
Selecting components in a locally connected topos has the stated limit
comparison (\ref{prop:subset158-topos}, p.~\pageref{prop:subset158-topos}).
The weak-initial finite-endomorphism criterion gives a coherent
contraction (\ref{prop:finite158-endomorphism}, p.~\pageref{prop:finite158-endomorphism}).
Least right orbits and finite postcomposition transport yield the
correct finite connected-presheaf criterion, component by component
(\ref{prop:min158-least}, \ref{prop:min158-local},
\ref{thm:min158-finite}--\ref{cor:min158-components},
pp.~\pageref{prop:min158-least}--\pageref{cor:min158-components}).
The infinite DCC control is simply connected but not cofiltered
(\ref{prop:min158-infinite-control}, p.~\pageref{prop:min158-infinite-control});
the representable doubling and characteristic sieve isolate the two
steps that finiteness makes effective
(\ref{lem:min158-double}--\ref{lem:min158-sieve},
pp.~\pageref{lem:min158-double}--\pageref{lem:min158-sieve}).

'''
master=(B/'TOME.tex').read_text().replace('\\tableofcontents',front+'\\tableofcontents')
gates=r'''
## Chapter49 — Grothendieck's component questions and finite categories

One consolidated mathematical gate record covers the completed chapter,
\(49.1\)--\(49.24\). The first sixteen statements were integrated as
soon as ready; the last eight complete the finite and minimal-orbit
development. Exact admission and exposure records are in
`C3_158_COMPONENT_COORD` and `C3_MINIMAL_ORBIT_INDEPENDENT`.

| Gate | Decision and evidence |
|---|---|
| 0. Human provenance | Grothendieck's constructions, questions, retained finite proofs and deleted claims are distinguished at cote158 scans2--16 and40--54. SGA4, Mac Lane–Moerdijk and Quillen supply density, flatness, groupoid and comma comparisons. Isbell and Mitchell supply exact ordered-chain colimits, with the tome's stronger action theorem cited separately. Bénabou's fibration criterion is credited through Streicher. Monoid-action comparisons retain the right-zero convention. Separate primary-source checks and full used proofs have exact receipts; AI contributions occur in their own provenance fields. |
| 1. Use | The reader can decide which component extensions preserve finite or arbitrary limits, which transfers of connectivity hold, and why proposed terminality and local-cofilteredness consequences fail. The finite theorem supplies the exact positive boundary and a coherent contraction. |
| 2. Idea | Finite tuples provide filtered presentations. A triple category separates two homotopy comparisons. Weak-order types give the counterexample. Inverse-image intersections reveal the reindexing hypothesis. Least right orbits yield finite transport; representable doubling and a characteristic sieve recover the premises of the finite theorem. |
| 3. Decisive test | Four same-model first derivations were sealed before their project-proof comparisons. The infinite-product obstruction, two-label equalizer, five-object and empty-shape fibrations, finite rational stabilizers, weak-initial group cone and infinite DCC monoid test each decisive boundary. Root compared complete proofs, not just verdicts. No human expert review or proof-assistant certificate is claimed. |
| 4. Scope | Exactness is on the support. Arbitrary-limit preservation is equivalent to finite values. Full and nonempty powersets are distinct. Reindexing preserves the specified shape, including empty shape. The finite-End theorem tests the weak-initial subcategory. Local-system constancy concerns postcomposition; DCC alone does not give bijectivity. The finite presheaf criterion is componentwise, and contractibility applies to nonempty connected presheaves. General fundamental-localizer assertions are not inferred. |
| 5. Closest work | The general flat-functor criterion is classical; the tuple formula and finite-value boundary are proved explicitly. Streicher records the classical finite-limit fibration criterion, and the fixed-shape proof includes its needed extension. Isbell–Mitchell exactness is not misattributed as the stronger all-action contraction. Modern monoid-action criteria and classical transformation ideals are compared at exact loci. Searches are bounded and no historical priority follows from a missing exact match. |
| 6. Usability | Definitions and multiplication/variance conventions precede use. The opening explains the mechanisms, the front synopsis points to the exact results, and finite failures accompany the hypotheses they test. The scan8 fixed-point notation and author-acknowledged deletions are handled explicitly. |
| 7. Length | The chapter is one coherent answer to the component-to-finite-category route. The full proofs are needed to distinguish support, variance, finite cardinality and the weak-initial sieve. The long infinite control pinpoints the precise missing finite step; its countable refinement stays in the proof record. |
| 8. Reader cost | The component exactness boundary and finite presheaf criterion can be checked independently from their stated inputs. No separate posting is prepared. The reference chapter retains the source repairs and all proof boundaries; broader human review remains absent. |

Matching final PDFs and their actual image review remain a separate
production gate and do not count as additional mathematical movement.
'''
for filename,f,rs in [('INVENTORY.tsv',fs,rows),('CHECK_EVENTS.tsv',ef,events),('PROVENANCE.tsv',pf,prov),('SOURCE_TIERS.tsv',tf,tiers),('METHOD_CREDITS.tsv',mf,methods)]:
 assert all(set(x)==set(f) for x in rs),filename;write(B/filename,f,rs)
textwrite(B/'chapters/49_components.tex',chapter);textwrite(B/'TOME.tex',master);textwrite(statusp,status)
textwrite(B/'GATES.md',(B/'GATES.md').read_text()+gates)
with (B/'DECISIVE_STEPS.md').open('a') as f:f.write(r'''
| Minimal-orbit transport | A minimal principal orbit is least, and equivariant onto images preserve leastness; finiteness and mutual reachability are required before applying the fundamental groupoid. | A finite right-zero monoid gives identity left transports. | The opposite coinfinite-injection monoid retains DCC and simple connectivity but has noninjective onto transport. | C3_MINIMAL_ORBIT_INDEPENDENT/FIRST.tex, full root factorization check and source comparison. |
| Finite connected-presheaf criterion | Doubling the representable creates first homology of rank one if a square is missing; the weak-initial sieve's own presheaf forces its simple connectivity. | Finite cofiltered categories have contractible connected element categories. | The two-object discrete base invalidates a global conclusion, and the constant two-element presheaf invalidates an all-presheaf conclusion. | Separate first proof and exact scan53--54 comparison. |
''')
with (B/'NOTATION.md').open('a') as f:f.write(r'''
In the final section of Chapter49, \(F(x)=\operatorname{Hom}(e,x)\)
is covariant. Its right \(M=\operatorname{End}(e)\)-action is
precomposition, while \(H(a)\) is postcomposition. The least orbit
is \(H_x=\bigcap_f fM\). A constant local system refers to the
postcomposition maps, not to the existing right action. In the infinite
control only, \(f*g=g\circ f\) is explicitly opposite multiplication.
''')
summary=r'''## C3 Chapter49 completed — 12 December 2026

Chapter49 now contains \(24\) checked numbered statements,
\(49.1\)--\(49.24\), deciding \(20\) original rows and placing
idea T30. Current totals are \(2{,}956\) determinate, \(20\) open
and \(1{,}647\) pending original entries; \(1{,}774\) numbered
statements plus three open discussions; \(55\) of \(106\) ideas
placed; and \(38\) source findings with matching appendix fields.

The minimal-orbit section proves the exact finite transport mechanism,
the infinite DCC counterexample and the componentwise finite connected-
presheaf criterion. Four independent first derivations and complete
subsequent comparisons support the chapter; the single consolidated
gate record is in GATES.md. Twelve bibliography verification markers
now reflect their actual bounded primary-read receipts; no source
metadata was invented. The original completion checker is unchanged.

Fresh matching production is required. Production04/build10 remains
the accepted historical pair for source through Chapter48. The new
Chapter49 source must not be represented as already matching it.
Tome B remains incomplete; Tome A is unopened. The source-audited
local-order, cancelled-diagram and cofinal-collage tail is next. A
separate statement-only proof of the new two-cone cohomology target
is in progress; it is not yet admitted. Earlier blocks below are
historical states.

'''
for name in ['README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_FINDINGS.md']:
 textwrite(B/name,summary+(B/name).read_text())
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Chapter49 completion — '+N+'\n\n'+summary.split('\n\n',1)[1])
receipt=dict(at_utc=N,attribution=A,source_rows=list(mapping),idea='T30',numbered_added=8,chapter_number_range='49.1--49.24',first_sha256=sha(S/'FIRST.tex'),candidate_sha256=sha(S/'MINIMAL_SECTION.tex'),full_chapter_sha256=sha(B/'chapters/49_components.tex'),primary_scope='Cote158 scans51--54; Quillen pp90 and93; classical coinfinite-injection background at Chapter48 scope.',human_review='none recorded',production='Fresh matching build required.')
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n');(R/'PRINTED_STATEMENTS.json').write_text(json.dumps(printed,indent=2)+'\n');(R/'INVENTORY_DIFF.json').write_text(json.dumps(diff,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
