from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,hashlib,collections
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat();rel='chapters/01an_formal_tame_obstructions.tex'
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
native={'A-f569535edb417ecdba38':'prop:tame-harmonic-word-gate','A-0bbc35c20307f0aa34c1':'prop:lr-abstract-countermodel','A-cc90cb362255262a33bd':'prop:lr-formal-beta-obstruction'}
nums=dict(zip(native,['152.67','152.65','152.220']));received=set(native)
aux=['lem:c6obs-arithmetic-exponent'];labels=list(native.values())+aux
inf,inv=load('INVENTORY.tsv');byid={r['row_id']:r for r in inv}
for rid in native:assert not byid[rid]['status'],rid
s=(A/rel).read_text();stm={}
for label in labels:
 ms=[m for m in re.finditer(r'\\begin\{(lemma|theorem|proposition|corollary)\}.*?\\end\{\1\}',s,re.S) if r'\label{'+label+'}' in m.group()];assert len(ms)==1,label;stm[label]=(ms[0].group(1),ms[0].group())
ef,es=load('CHECK_EVENTS.tsv');created=[]
def event(cid,actor,typ,outcome,which,scope,record,date=now):
 assert not any(e['check_id']==cid for e in es)
 e=dict(statement_id='; '.join(which),date=date,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type=typ,outcome=outcome,scope=scope,record=record,check_id=cid);es.append(e);created.append(e)
event('C6-A-FORMAL-SOURCE','cubic_independent','targeted proof check','PASS with explicit canonical marking correction: full source-aware arguments',labels,r'The received target proofs were exposed. The source method proves the harmonic word/field gate, the finite diagonal countermodel, and a coefficient-idempotent obstruction at every prescribed prime at least five. Root and the post-freeze comparison corrected the draft arithmetic-exponent marking: direct \(c_0=\Psi_n=-\rho_n\) gives \(X^{n\rho_n}\); explicit simultaneous inversion gives the retained negative exponent. The frozen draft remains unchanged and is read with the complete canonical correction. No GT realization or universal vanishing assertion follows.','records/work_in_progress/C6_formal_tame_obstructions.tex; '+rel)
event('C6-A-FORMAL-INDEPENDENT','proof_programs','independent re-proof','PASS: complete separate same-model statement-led native proof',list(native.values()),r'Before its 19:07 UTC freeze the worker had not read the source-aware formal note or received target proofs. Previously accepted canonical CM, Kummer, signed-frame and coordinate-two results were permitted; the Gaussian elementary-two field was supplied as a statement input. The new Fourier–Teichmuller construction proves all integral Kummer coordinates zero and every dyadic/logarithmic identity, with failure at coefficient five. This proves the full native nonimplication, not the stronger every-prescribed-prime construction. The profinite diagonal model shares the finite model mechanism; no different mechanism is claimed. The complete harmonic proof uses the stated field interface.','records/work_in_progress/C6_formal_tame_fresh.tex; '+rel,'2026-12-13T19:07:00+00:00')
event('C6-A-FORMAL-MARKING','proof_programs','targeted proof check','PASS: explicit post-freeze comparison and marking repair',labels,r'After the freeze, all 572 lines of the source-aware note were compared with the separate derivation. The accepted Gaussian field replaces the earlier supplied interface in the canonical text. The direct zero Schreier coefficient is not negated by reindexing alone. The simultaneous inversion has \(R^{\mathrm{inv}}=(XY)^{-1}R(X^{-1},Y^{-1})\), \(q^{\mathrm{inv}}=-q(X^{-1})\), and \(B^{\mathrm{inv}}=B^{-1}\), which justifies both completed-variable exponents. The source idempotent construction explicitly uses this inverted data. This correction is to the current draft, not to Furusho; no additional independence credit. Both distinct formal constructions are preserved.','records/work_in_progress/C6_formal_tame_fresh.tex; records/work_in_progress/C6_formal_tame_obstructions.tex; '+rel)
event('C6-A-FORMAL-ROOT','root','targeted proof check','PASS: complete native scopes and every printed argument',labels,r'Root read all 572 source-note lines, all 707 separate-note lines, the 1150-line canonical conversion, the three complete native statements, and the complete 33-control program. The all-prime coefficient patch, direct/inverted Fox marking, arithmetic monomial derivative, full integral Kummer linearity, every dyadic order, all local formal derivatives, denominator reduction at the coefficient prime, Fourier product decomposition, Teichmuller substitution naturality, integral Alexander divisibility and zero Schreier coefficients were checked. Both abstract models and the actual pointwise/universal quartic field gate were checked. The formal and abstract examples are explicitly not GT counterexamples. The auxiliary exponent lemma is source-aware post-freeze work, not an independently reconstructed main theorem.',rel+'; records/work_in_progress/C6_formal_tame_obstructions.tex; records/work_in_progress/C6_formal_tame_fresh.tex')
event('C6-A-FORMAL-CONTROLS','root','computation or formal certificate','PASS: root rerun, 33 exact bounded controls',list(native.values()),r'After reading the entire new program, root reran all 33 controls: the eighteen-element group and all its crossed-law pairs, separate quotients and ordinary relative abelianization; the nontrivial cubic test in the norm-one group over \(\mathbb F_{25}\); all finite beta-shadow cocycle identities; thirteen harmonic residue tori; and liftable dyadic Cayley residues. Negative controls reject treating the finite shadow polynomial as a global beta cocycle and replacing the required square test by the full torus-order test. The infinite completed-ring constructions and universal field claims are proved in the text, not established by these finite controls.','code/c6_formal_tame_fresh_controls.py; code/c6_formal_tame_fresh_controls.json')
event('C6-A-FORMAL-PRIMARY','root','targeted proof check','PASS: bounded primary conventions and arithmetic theorem interface',labels,r'Root personally read Furusho 2003 Section2.2 p100, Section2.3 and Remark2.4 p101, and the completed-variable formula p102 with its continuation p103 from the author PDF. The original Anderson Corollary8.6.3 proof was not read. The formula is imported only for actual arithmetic seeds; its direct/inverted sign is rederived using the Fox marking. The paper does not supply an all-GT Anderson multiplication identity. Other newly inspected Fox proof formulas are under a separate source-finding check and are not inputs to this derivation.','LITERATURE.tsv; '+rel)
for label in aux:
 sid='C6:TOME_III_A:'+label;rid='A-'+hashlib.sha256(sid.encode()).hexdigest()[:20];assert rid not in byid
 r={k:'' for k in inf};r.update(row_id=rid,source='ours',source_locator=rel,source_id=sid,id_namespace='C6',kind=stm[label][0],origin='ours',source_statement=stm[label][1],source_classification_as_received=json.dumps({'supporting_result':True,'exact_whole_result_human_attribution':False}),inherited_check_count='0',checks=json.dumps({'this_run':[]}));inv.append(r);byid[rid]=r;native[rid]=label
for rid,label in native.items():
 scope='Complete printed statement on its literal formal/group-theoretic domain. No GT counterexample, nonzero actual relative quotient, or universal tame identity is asserted.'
 if label=='prop:tame-harmonic-word-gate':scope='Full signed harmonic word, exact norm-one torus and pointwise/universal actual rational-quartic compatibility, retaining every coefficient prime in the stated quantifier.'
 if label==aux[0]:scope=r'Actual arithmetic multiplication in direct and simultaneously inverted completed-variable markings. The original human theorem supplies arithmetic monomiality; the Fox calculation fixes its exponent. No all-GT multiplication theorem is asserted.'
 r=byid[rid];r.update(statement=stm[label][1],printed_label=label,status='proved',place='Chapter 1; '+rel+'; '+r'\pageref{'+label+'}; next scheduled checkpoint05 build.',credited_to='Human inputs: Anderson arithmetic multiplication as stated by Furusho; Ihara Alexander/beta interfaces as precisely reported; accepted prior Kummer and CM/frame theorems. GPT-6 Astra (OpenAI), ChatGPT Pro mode: cubic_independent source-aware reconstruction, proof_programs separate same-model native reproof and post-freeze comparison, root complete checking and control rerun, at their recorded scopes.',reason=scope,statement_faithfulness='Complete received statements compared; source_statement retained unchanged. Stronger every-prime source construction is distinguished from the separate coefficient-five reproof of the native nonimplication.',formal_or_ai_check='Separate same-model native proof, with shared prior interfaces and the supplied Gaussian field disclosed. Both distinct formal constructions retained; finite/profinite diagonal models share a mechanism. Marking lemma source-aware after freeze.',human_expert_review='No human expert review of the manuscript claimed.',processing_state='Integrated; current377-page PDFs precede this section; checkpoint05 build pending.',publication_boundary=scope)
 c=json.loads(r['checks']) if r['checks'] else {};c.setdefault('this_run',[]).extend(e for e in created if label in e['statement_id'].split('; '));r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
save('INVENTORY.tsv',inf,inv);save('CHECK_EVENTS.tsv',ef,es)
tf,tiers=load('HUMAN_ACCESS_TIERS.tsv');pf,prov=load('PROVENANCE.tsv')
for label in labels:
 assert not any(r['statement_id']==label for r in tiers)
 tiers.append(dict(statement_id=label,tier='d',scope='Complete assembled formal, group-theoretic or marked arithmetic statement. Bounded human inputs and methods read; no inspected human proof of this whole formulation and no absence or priority claim.',evidence=rel+'; LITERATURE.tsv',recorded_at=now))
 prov.append(dict(statement=label,role='Human inputs and methods; complete AI reconstruction with actual exposure boundaries',names='Anderson; Ihara; Furusho; prior precisely cited Kummer, finite-CM and signed-frame authors',sources='C5AFurusho2003; C5AIhara1999; accepted prior Kummer/CM/frame source bindings',locators='Furusho Section2.2 p100; Section2.3 and Remark2.4 p101; completed-variable equation p102 and continuation p103. Original Anderson Corollary8.6.3 proof not read.',new_and_whose='Both full coefficient-idempotent and Fourier–Teichmuller methods printed. The full profinite diagonal model and finite model have one shared mechanism. The marked arithmetic-exponent calculation is explicit source-aware post-freeze work; no novel human theorem or GT counterexample is claimed.',read='Three complete native statements, both complete frozen derivations, full canonical proof, and exact finite-control program read by root. Bounded primary text and actual arithmetic scope checked; original Anderson proof not inspected.',checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / actors at their individual CHECK_EVENTS scopes',checked_at=now))
save('HUMAN_ACCESS_TIERS.tsv',tf,tiers);save('PROVENANCE.tsv',pf,prov)
lf,links=load('LIBRARY_LINKS.tsv')
for rid in received:
 assert not any(r['eid']==byid[rid]['source_id'] for r in links)
 links.append(dict(eid=byid[rid]['source_id'],library_number=nums[rid],tome='TOME_III_A',label=native[rid],theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lf,links)
lf,lit=load('LITERATURE.tsv')
for r in lit:
 if r['identifier']=='C5AFurusho2003':
  r['where_used']+=' | '+rel
  r['verification']+=' C6 root additionally read complete printed pp100–103 directly, including the direct completed-variable exponent on p102. Original Anderson Corollary8.6.3 proof not read. Its arithmetic monomial theorem is used only on actual arithmetic seeds; the current explicit Fox inversion repairs the draft marking, not the human source.'
save('LITERATURE.tsv',lf,lit)
p=A/'TOME_BODY.tex';b=p.read_text();target='\\input{'+rel+'}';assert target not in b;b=b.replace('\\input{chapters/02_relation_IV_outer_reduction.tex}',target+'\n\\input{chapters/02_relation_IV_outer_reduction.tex}');p.write_text(b)
with (A/'chapters/00_new_findings.tex').open('a') as f:f.write(r'''

\paragraph{Exact formal obstructions.}
Proposition~\ref{prop:tame-harmonic-word-gate} expresses the actual
quartic compatibility by finite harmonic words.
Proposition~\ref{prop:lr-formal-beta-obstruction} supplies two complete
integral formal constructions satisfying every stated dyadic identity,
all integral Kummer vanishings and the logarithmic consequences, while
failing a cubic tame test. They are formal data, with no claimed GT
realization. Proposition~\ref{prop:lr-abstract-countermodel} shows
separately that an ordinary relative abelian quotient does not determine
a cyclotomically crossed discrepancy.
''')
with (A/'DECISIVE_STEPS.md').open('a') as f:f.write(r'''

## C6: formal tame obstructions and exact harmonic words

The decisive distinction is between a coefficient projection and a projection of the variable exponent. The coefficient-idempotent construction retains the coefficient-\(\ell\) arithmetic beta function while its integral Kummer coordinates become \(e_\ell e_3=0\). Its multiplication ratio is a nontrivial monomial in a torsion direction invisible to coefficient-\(\ell\) formal differentiation. At order \(\ell\), the denominator reduces to one and the numerator gives \(b^{(\ell-\chi_{-3}(\ell))/3}=\omega^{-2\ell}\ne1\). The explicitly inverted Fox marking is essential to this displayed sign; reindexing alone cannot supply it.

The separate Fourier–Teichmuller construction is an integral product over the finite unramified character factors, not a polynomial representative in one finite quotient. It preserves the beta identities and every dyadic identity by functoriality, has an integral Alexander coefficient with zero axes, and therefore has zero actual integral Schreier coordinates. Its coefficient-five cubic value is still a nontrivial cube root. The thirty-three executed controls in `code/c6_formal_tame_fresh_controls.py` reject the finite-shadow polynomial as a global cocycle and reject the full-order harmonic test as a replacement for the square test. The finite diagonal crossed-defect model has nonzero order-three discrepancy but zero ordinary relative abelian quotient; its full profinite multiplier version retains the same mechanism. These are formal/abstract obstructions, not GT examples. The complete harmonic field gate uses the accepted actual maximal elementary-two Gaussian field and all local square conditions. All arguments appear in `01an_formal_tame_obstructions.tex`.
''')
with (A/'NOTATION.md').open('a') as f:f.write(r'''

## Direct and simultaneously inverted Anderson markings

For the direct Fox row, \(q(X)=D_yf(X,1)=(X-1)R(X,1)\), the zero cyclic Schreier coefficient is \(c_0=\Psi_n^{(0)}=-\rho_n\). Thus the actual arithmetic completed-variable ratio is \(\mathcal E_n=X^{n\rho_n}\). Simultaneous inversion \(x\mapsto x^{-1},y\mapsto y^{-1}\) gives \(R^{\mathrm{inv}}(X,Y)=(XY)^{-1}R(X^{-1},Y^{-1})\), \(q^{\mathrm{inv}}(X)=-q(X^{-1})\), and \(B^{\mathrm{inv}}=B^{-1}\). Its ratio is \(X^{-n\rho_n}\). Replacing only the index \(j\) by \(-j\) does not negate \(c_0\). Lemma `lem:c6obs-arithmetic-exponent` prints and proves both conventions; all frozen draft notes are read with this explicit correction.
''')
msg='\n## Formal obstructions and harmonic word gate integrated — '+now+'\n\nThree whole native occurrences and one supporting marked-arithmetic lemma are proved and printed in01an. Root read both entire frozen derivations and the complete canonical chapter and reran all33controls. The coefficient-idempotent method works at every prescribed prime at least five; the separately frozen Fourier–Teichmuller method proves the native nonimplication at five. The direct/inverted arithmetic exponent is reconciled explicitly, correcting the current draft marking without alleging a Furusho error. Finite and profinite diagonal models share their mechanism. The full actual harmonic word/field gate retains its pointwise and universal scopes. None is a GT counterexample or a universal tame identity. This is one connected section integration; current377-page PDFs precede it.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md']:
 with p.open('a') as f:f.write(msg)
with (A/'records/current_build/BUILD_SCOPE.md').open('a') as f:f.write('\nPost-build source integration '+now+': checked01an is now included in the body. The stored377-page build remains exactly through01al/33findings; checkpoint05 will compile the current sources.\n')
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(collections.Counter(r['status'] for r in inv)),'checks':len(es),'tiers':len(tiers),'provenance':len(prov),'links':len(links)},indent=2))
