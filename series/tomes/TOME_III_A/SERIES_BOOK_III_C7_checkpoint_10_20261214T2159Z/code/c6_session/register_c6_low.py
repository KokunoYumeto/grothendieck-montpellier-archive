from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,hashlib,collections
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat();rel='chapters/01am_low_exponent_tame_criterion.tex'
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
native={'A-263777e7e2dbf7c86fc3':'lem:aq-cm-low-exponent-fields','A-92c214afac5dd362333e':'lem:c6tame-cubic-field','A-0279b4d1f2baba84e273':'lem:c6tame-quartic-field','A-e785e20f4722e0cdaea9':'lem:c6tame-wild-three','A-0cc82f6e053a630c172b':'lem:c6tame-wild-three','A-0354e712376eb8f2057b':'thm:c6tame-cubic','A-aee18838bb46aade39ad':'thm:c6tame-full'}
nums=dict(zip(native,['101.127','152.185','152.234','101.130','152.198','152.212','101.132']))
inf,inv=load('INVENTORY.tsv');byid={r['row_id']:r for r in inv}
for rid in native:assert not byid[rid]['status'],rid
s=(A/rel).read_text()
assert r'\begin{proposition}\label{prop:c6tame-quadratic-identification}' in s
aux=['thm:c6-low-fresh-cubic-field','thm:c6-low-fresh-quartic-field','lem:c6-low-fresh-gaussian-dyadic','lem:c6-low-fresh-three-cubes','cor:c6tame-three-coordinate','lem:c6tame-local-powers','prop:c6tame-quadratic-identification']
labels=list(dict.fromkeys(native.values()))+aux;alternates=['thm:c6-low-fresh-local-three','thm:c6-low-fresh-cubic-criterion','thm:c6-low-fresh-combined'];alllabels=labels+alternates
stm={}
for label in alllabels:
 ms=[m for m in re.finditer(r'\\begin\{(lemma|theorem|proposition|corollary)\}.*?\\end\{\1\}',s,re.S) if r'\label{'+label+'}' in m.group()];assert len(ms)==1,label;stm[label]=(ms[0].group(1),ms[0].group())
ef,es=load('CHECK_EVENTS.tsv');created=[]
def event(cid,actor,typ,outcome,which,scope,record,date=now):
 assert not any(e['check_id']==cid for e in es)
 e=dict(statement_id='; '.join(which),date=date,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type=typ,outcome=outcome,scope=scope,record=record,check_id=cid);es.append(e);created.append(e)
post=['cor:c6tame-three-coordinate','prop:c6tame-quadratic-identification']
event('C6-A-LOW-TAME-SOURCE','cubic_independent','targeted proof check','PASS: complete source-aware low-exponent and tame derivation',labels,r'The received target proofs were exposed. Both low-exponent CM fields, exact cyclotomic primary idempotents and local ramification characters, two wild-three arguments, every small coefficient prime, simultaneous power images, actual discrepancy restrictions, and pointwise/universal residue criteria were derived. Additional full \(d_3\) and ordinary quadratic-character identifications are explicit consequences. No universal tame test or whole relative quotient vanishing is asserted.','records/work_in_progress/C6_remaining_tame_gate.tex; '+rel)
event('C6-A-LOW-TAME-INDEPENDENT','low_exponent_fresh','independent re-proof','PASS: separate same-model complete statement-led proof',[l for l in alllabels if l not in post],r'The seven target statements and established canonical Kummer, frame, field-intersection and actual-quotient interfaces were permitted. The current source-aware low-exponent note, received target proofs and new coordinate-two proof were not read before the freeze. The supplied statement \(d_2=0\) is an explicit input to the combined criterion, not independently reconstructed. The separate method extends cubic characters directly by \(c-1\), uses Gaussian reciprocity and actual ramification, derives the dyadic character by good reduction, and proves \(B_{g,3}\equiv1\pmod9\) by the exact cyclic specialization and a first-order expansion. Full \(d_3\) and quadratic-identification additions receive no pre-freeze independent credit.','records/work_in_progress/C6_low_exponent_tame_fresh.tex; '+rel,'2026-12-13T18:53:07.493310+00:00')
event('C6-A-LOW-TAME-ROOT','root','targeted proof check','PASS: both whole proofs and complete native scopes',alllabels,r'Root read all 898 source-aware and 776 separate-proof lines, all seven complete original statements, the control program, and the added conductor/Weber proof. Both field containments and infinite simultaneous images, the actual reciprocity/Tate distinction, local cube group \(\mu_2(N\cap(1+9O))\), all four small-prime reductions and residue-only tests were checked. The source pair of wild-three arguments and fresh argument are all printed; their shared algebra is disclosed. The full coordinate-three proof retains the diagonal sign and supplies actual field inclusion via conductor nine. The quadratic character equality is formalized with its existing complete proof.',rel+'; records/work_in_progress/C6_remaining_tame_gate.tex; records/work_in_progress/C6_low_exponent_tame_fresh.tex')
event('C6-A-LOW-TAME-CONTROLS','root','computation or formal certificate','PASS: root rerun, 23 exact controls',alllabels,r'Root read the entire standard-library program and reran it successfully. Exact local norm groups, cube/square images and tame tests were checked at the stated finite levels. Negative controls reject using only congruence modulo three, using ambient-field squares instead of norm-one squares, and dropping the exceptional order-four input. These controls do not establish an infinite field equality or universal GT identity.','code/c6_low_exponent_tame_fresh_controls.py; records/work_in_progress/C6_low_exponent_tame_fresh_controls.json')
event('C6-A-LOW-THREE-CONDUCTOR','root','targeted proof check','PASS: source-aware exact conductor and actual Weber action',['cor:c6tame-three-coordinate'],r'After the independent freeze, the added proof was read and rederived: for \(\pi=\omega-1\), \(\beta=\pi/3^{1/3}\), one has \(\beta^3=-\omega\pi=1+2\omega\); the Eisenstein basis is integral, its trace determinant is \(81\), and its different exponent is eight. The two faithful cyclic cubic characters have equal conductor exponent four, giving conductor \((9)\). The modulus-nine Weber field lies in \(K_3(E_3[9])\); the actual raw Tate action is \(\pm1\) modulo nine and both signs fix Weber values. This proves actual fixing of \(3^{1/3}\), not a conclusion from an abstract product isomorphism. The five bounded arithmetic equalities were recomputed directly by root.',rel+'; records/work_in_progress/C6_low_exponent_tame_postfreeze_controls.json')
event('C6-A-LOW-TAME-PRIMARY','root','targeted proof check','PASS: bounded Kummer and reciprocity interfaces',alllabels,r'Root read Milne FT Corollary 5.25 and Propositions 5.27–5.28 with their displayed proofs and the Kummer pairing, pp. 73–75; local Artin Theorem III.3.4 with its printed proof, p. 108; CFT V.4.12(c), p. 177, V.5.1–5.2 with proofs, pp. 177–178, and V.5.3–5.5 statements, pp. 178–179. The local proof omissions, acknowledged tower-compatibility gap and literal slips are documented in the source-findings appendix. No complete class-field-theory proof is claimed. Prior finite CM, different and conductor locators are reused at their exact recorded scopes.','LITERATURE.tsv; SOURCE_FINDINGS.tsv; '+rel)
received=set(native)
for label in aux:
 sid='C6:TOME_III_A:'+label;rid='A-'+hashlib.sha256(sid.encode()).hexdigest()[:20];assert rid not in byid
 r={k:'' for k in inf};r.update(row_id=rid,source='ours',source_locator=rel,source_id=sid,id_namespace='C6',kind=stm[label][0],origin='ours',source_statement=stm[label][1],source_classification_as_received=json.dumps({'supporting_result':True,'exact_whole_result_human_attribution':False}),inherited_check_count='0',checks=json.dumps({'this_run':[]}));inv.append(r);byid[rid]=r;native[rid]=label
for rid,label in native.items():
 scope='Complete printed statement, with actual arithmetic restrictions and all stated local/global domains. No universal tame residue identity is asserted.'
 if label=='cor:c6tame-three-coordinate':scope=r'Actual \(d_3=0\) in \(\mathbb Z/12\) on full \(G\), with arithmetic-support and conductor/Weber proofs; post-freeze source-aware scope only.'
 if label=='prop:c6tame-quadratic-identification':scope=r'For every odd rational prime, the actual ordinary quadratic coordinate \(d_q\bmod2\) equals the canonical harmonic relative character; vanishing for other primes is not inferred.'
 r=byid[rid];r.update(statement=stm[label][1],printed_label=label,status='proved',place='Chapter 1; '+rel+'; '+r'\pageref{'+label+'}; integrated after the 377-page checkpoint04 build.',credited_to='Human inputs and methods: Milne on Kummer and local/global class-field theory; Ghate and Milne on finite CM reciprocity and Weber fields; Conrad on the different. GPT-6 Astra (OpenAI), ChatGPT Pro mode: cubic_independent source-aware reconstruction, low_exponent_fresh separate same-model main derivation with supplied inputs, root complete checking and control rerun, at their recorded scopes.',reason=scope,statement_faithfulness='Complete received statements compared; source_statement retained unchanged. Residue reductions, simultaneous images and exceptional coordinates are explicit.',formal_or_ai_check='Two complete methods for main field/criterion results, with shared prior inputs disclosed. Full coordinate-three and quadratic-identification additions are source-aware post-freeze deductions. Exact controls have bounded scope.',human_expert_review='No human expert review of the manuscript claimed.',processing_state='Integrated; checkpoint04 PDFs contain sources only through 01al. Next scheduled build includes this section.',publication_boundary=scope)
 c=json.loads(r['checks']) if r['checks'] else {};c.setdefault('this_run',[]).extend(e for e in created if label in e['statement_id'].split('; '));r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
save('INVENTORY.tsv',inf,inv);save('CHECK_EVENTS.tsv',ef,es)
tf,tiers=load('HUMAN_ACCESS_TIERS.tsv');pf,prov=load('PROVENANCE.tsv')
for label in alllabels:
 assert not any(r['statement_id']==label for r in tiers)
 tiers.append(dict(statement_id=label,tier='d',scope='Complete assembled arithmetic/GT assertion, or alternate presentation of the same criterion. Bounded human inputs and methods are read; no inspected human proof of this whole formulation and no absence or priority claim.',evidence=rel+'; LITERATURE.tsv',recorded_at=now))
 prov.append(dict(statement=label,role='Human inputs/methods and complete AI derivation'+('; alternate proof presentation, not an additional inventory decision' if label in alternates else ''),names='Milne; Ghate; Conrad; Ihara; Nakamura; Tsunogai; Yasuda',sources='C5AMilneFT2022; MilneCFT; C6AMilneMF1997; C6AGhateCM2000; C6AConradDifferent; earlier precise integral-beta/frame sources',locators='Milne FT 5.27–5.28 pp. 74–75; CFT III.3.4 p. 108, V.3.5–3.8 p. 158, V.3.27–3.28 p. 165, V.5.2–5.5 pp. 178–179; Milne MF 12.27 p. 124; Ghate 7.2 p. 14, 8.1 p. 15, 8.3 p. 16/proof pp. 18–20; Conrad 3.7 pp. 6–7, 4.3/4.8 pp. 9/11, 4.26 p. 18',new_and_whose='Both whole field arguments, the source wild-three arguments and the separately frozen local proof are printed. Shared algebra is acknowledged. The complete coordinate-three consequence and quadratic identification are post-freeze source-aware work, not new independent credit. No universal residue identity or priority claim.',read='Both complete current mathematical proofs, seven whole received statements, exact finite controls and the added conductor/Weber derivation checked by root. Exact human reading and source omissions are recorded at bounded scopes.',checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / actors at their individual CHECK_EVENTS scopes',checked_at=now))
save('HUMAN_ACCESS_TIERS.tsv',tf,tiers);save('PROVENANCE.tsv',pf,prov)
lf,links=load('LIBRARY_LINKS.tsv')
for rid in received:
 assert not any(r['eid']==byid[rid]['source_id'] for r in links)
 links.append(dict(eid=byid[rid]['source_id'],library_number=nums[rid],tome='TOME_III_A',label=native[rid],theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lf,links)
lf,lit=load('LITERATURE.tsv')
for r in lit:
 if r['identifier'] in ['C5AMilneFT2022','MilneCFT']:
  r['where_used']+=' | '+rel
  r['verification']+=' Root additionally read the exact Kummer and reciprocity passages listed in C6-A-LOW-TAME-PRIMARY; acknowledged source proof omissions and new literal slips are separately documented. No complete underlying class-field proof is claimed.'
save('LITERATURE.tsv',lf,lit)
b=(A/'TOME_BODY.tex').read_text();target='\\input{'+rel+'}';assert target not in b;b=b.replace('\\input{chapters/02_relation_IV_outer_reduction.tex}',target+'\n\\input{chapters/02_relation_IV_outer_reduction.tex}');(A/'TOME_BODY.tex').write_text(b)
with (A/'chapters/00_new_findings.tex').open('a') as f:f.write(r'''

\paragraph{The exact remaining tame criterion.}
The low-exponent field identifications in
Corollary~\ref{lem:aq-cm-low-exponent-fields} and the local cube in
Lemma~\ref{lem:c6tame-wild-three} give the pointwise and universal
criteria in Theorems~\ref{thm:c6tame-cubic} and~\ref{thm:c6tame-full}.
Corollary~\ref{cor:c6tame-three-coordinate} removes the entire coordinate
at three, including its cubic part through the conductor-nine Weber
field. Thus the exceptional coordinates at two and three vanish.
The remaining image lies in \(\prod_{q\ne2,3}\mathbb Z/6\), and
vanishes exactly when the two displayed norm-one residue tests hold at
every coefficient prime at least five. Their universal validity is not
asserted. Proposition~\ref{prop:c6tame-quadratic-identification}
identifies the ordinary quadratic components with the harmonic characters.
''')
msg='\n## Low-exponent fields and exact tame criterion integrated — '+now+'\n\nSeven whole native occurrences and seven supporting statements are proved and printed in 01am. Both complete main methods are preserved; root read both entire proofs and reran all 23 controls. The additional full \\(d_3=0\\) consequence has arithmetic-support and exact-conductor/Weber proofs checked after the fresh freeze, without new pre-exposure independence credit. Both exceptional coordinates now vanish, and the exact remaining gate is the pair of norm-one residue tests at every coefficient prime at least five. Their universal validity and the full ordinary relative quotient remain undecided. This is one connected section integration; alternate criterion presentations are provenance records, not additional inventory decisions. Integration occurs after the validated 377-page build through01al, whose precise source hashes and 33-findings scope are unchanged.\n'
with (B/'PROGRESS_LEDGER.md').open('a') as f:f.write(msg)
with (A/'NEW_FINDINGS.md').open('a') as f:f.write(msg)
with (A/'records/current_build/BUILD_SCOPE.md').open('a') as f:f.write('\n## Post-build source integration — '+now+'\n\nThe completed and checked01am was included after installation and source-hash validation. Current source/body/frontmatter therefore extend the captured377-page scope. Its proofs and status changes are in the checkpoint sources; they are not represented as appearing in these PDFs. The stored build hashes remain the exact compiled hashes.\n')
# Update the existing conversion check record in place; no before/after copy.
p=A/'records/work_in_progress/C6_low_exponent_tame_canonical_checks.json'
r=json.loads(p.read_text());r['root_formalization']='Existing quadratic-character assertion and full proof enclosed as a proposition/proof; no mathematical change.';r['canonical_sha256_after_root_formalization']=hashlib.sha256(s.encode()).hexdigest();p.write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(collections.Counter(r['status'] for r in inv)),'checks':len(es),'tiers':len(tiers),'provenance':len(prov),'links':len(links)},indent=2))
