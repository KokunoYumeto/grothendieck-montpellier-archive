from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,re,collections
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat();rel='chapters/01al_complete_two_coordinate.tex'
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
s=(A/rel).read_text();labels=['lem:c6two-gaussian-division','thm:c6two-complete','lem:c6two-beta-degree','lem:c6two-cubic-mod3'];stm={}
for label in labels:
 ms=[m for m in re.finditer(r'\\begin\{(lemma|theorem|proposition|corollary)\}.*?\\end\{\1\}',s,re.S) if r'\label{'+label+'}' in m.group()];assert len(ms)==1,label;stm[label]=(ms[0].group(1),ms[0].group())
bib=A/'TOME_references.bib';bs=bib.read_text();assert 'C6AConradDifferent' not in bs
bib.write_text(bs+r'''

@misc{C6AConradDifferent,
 author = {Conrad, Keith},
 title = {The Different Ideal},
 howpublished = {University of Connecticut mathematical expository notes},
 url = {https://kconrad.math.uconn.edu/blurbs/gradnumthy/different.pdf},
 note = {Undated version retrieved 13 December 2026; Theorem 3.7, pp. 6--7; Theorems 4.3 and 4.8, pp. 9 and 11; Remark 4.26, p. 18. Bounded corrections to p. 11 are given in the source-findings appendix}
}
''')
lf,lit=load('LITERATURE.tsv');lit.append(dict(identifier='C6AConradDifferent',authors='Conrad, Keith',title='The Different Ideal',date='n.d.; retrieved 2026-12-13',where_used=rel,how_used='Human trace-dual method for a monogenic different and its norm; the relative discrete-valuation-ring argument and the three explicit integral generators are fully derived in the chapter.',verification='Root read Theorem 3.7 and its entire interpolation/triangular-basis proof, Theorem 4.3 and its proof, Theorem 4.8 and its whole proof, and Remark 4.26. Actual p. 11 image viewed; two literal slips recorded. No whole-source reading or original Dedekind/Hilbert reading claimed.',locator='Theorem 3.7, pp. 6–7; Theorem 4.3, p. 9; Theorem 4.8, p. 11; Remark 4.26, p. 18',url='https://kconrad.math.uconn.edu/blurbs/gradnumthy/different.pdf'))
for r in lit:
 if r['identifier']=='C5ANakamuraTsunogaiYasuda2010':
  r['verification']+=' Root additionally read the positive-root convention after (1.2), p. 432, and the complete definitions and displayed actions in §§4.1 and 4.3, pp. 441–442, in the indexed primary paper for the positive sextic deck normalization; no new whole-paper proof reading claimed.'
save('LITERATURE.tsv',lf,lit)
ef,events=load('CHECK_EVENTS.tsv');created=[]
def event(cid,actor,typ,outcome,which,scope,record,date=now):
 assert not any(e['check_id']==cid for e in events)
 e=dict(statement_id='; '.join(which),date=date,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type=typ,outcome=outcome,scope=scope,record=record,check_id=cid);events.append(e);created.append(e)
items=[('conrad-determinant-sign','Theorem 4.8, p. 11, final determinant sentence',r'The determinant of the trace matrix is identified with \(|\operatorname{disc}(K)|\).','omitted absolute value on determinant',r'For \(K=\mathbb Q(i)\), basis \(1,i\) has trace matrix \(\operatorname{diag}(2,-2)\), whose determinant is \(-4\), whereas \(|\operatorname{disc}(K)|=4\).',r'Write \(\det(\operatorname{Tr}(e_i e_j))=\operatorname{disc}(K)\); its absolute value is \(|\operatorname{disc}(K)|\).','The ideal index already uses the absolute determinant, so the theorem and its proof with this corrected sentence remain valid.'),('conrad-discriminant-factor','Example 4.11, p. 11, first discriminant calculation',r'The printed factorization is \(-104=-8\cdot23\).','arithmetic typographical error',r'\(-8\cdot23=-184\), whereas \(-4(-1)^3-27(-2)^2=4-108=-104=-8\cdot13\). The later line in the same example correctly gives \(-2^3\cdot13\).',r'Replace \(-8\cdot23\) by \(-8\cdot13\).','The square factor remains four and the later displayed discriminant and ramified primes use the correct value. Only this bounded arithmetic slip is checked; no review of the remainder of the example is claimed.')]
ff,findings=load('SOURCE_FINDINGS.tsv')
for slug,loc,claim,kind,evidence,repair,boundary in items:
 fid='err:'+slug;cid='C6-A-'+slug.upper()+'-ROOT';assert not any(f['finding_id']==fid for f in findings)
 event(cid,'root','targeted proof check','PASS: bounded literal source finding',[fid],evidence+' '+repair+' Actual primary p. 11 image viewed.', 'SOURCE_FINDINGS.tsv; chapters/99_source_findings.tex')
 findings.append(dict(finding_id=fid,source='Keith Conrad; C6AConradDifferent',version='The Different Ideal, undated official PDF retrieved 13 December 2026',locator=loc,source_claim=claim,kind=kind,evidence=evidence,corrected_statement=repair,unaffected_results=boundary,check_events=cid,check_scope='Root alone; bounded source-aware mathematical check and actual primary-page image. No human expert review and no whole-source reading claimed.'))
save('SOURCE_FINDINGS.tsv',ff,findings)
with (A/'chapters/99_source_findings.tex').open('a') as f:f.write(r'''

\section{Two bounded slips in Conrad's different-ideal notes}
The undated official PDF of \cite{C6AConradDifferent}, retrieved
13 December 2026, has the following two slips on p.~11. Both were
checked by one AI reader, including the actual printed page image;
no human expert review or complete review of the notes is claimed.

\paragraph{The sign of the trace determinant.}
\label{err:conrad-determinant-sign}
The last determinant sentence in the proof of Theorem~4.8 identifies
the determinant of \((\operatorname{Tr}_{K/\mathbb Q}(e_i e_j))\)
with \(|\operatorname{disc}(K)|\). Its determinant is instead
\(\operatorname{disc}(K)\); one must take its absolute value for
the positive ideal index. For \(K=\mathbb Q(i)\) and basis \(1,i\),
the trace matrix is \(\operatorname{diag}(2,-2)\), with determinant
\(-4\), while the absolute discriminant is \(4\). The index formula
in the preceding sentence already takes the absolute determinant,
so the theorem \(N(\mathfrak D_K)=|\operatorname{disc}(K)|\)
and the rest of that proof remain valid.

\paragraph{A factor in the cubic example.}
\label{err:conrad-discriminant-factor}
The opening calculation in Example~4.11 prints
\(-104=-8\cdot23\). Directly,
\[
 \operatorname{disc}(X^3-X-2)
   =-4(-1)^3-27(-2)^2=-104=-8\cdot13,
\]
whereas \(-8\cdot23=-184\). Replace \(23\) by \(13\).
The later line in that example already gives the correct
\(-2^3\cdot13\) and uses the primes \(2\) and \(13\).
The largest square divisor remains \(4\). This finding checks
that arithmetic correction only, not the remainder of the example.
''')
event('C6-A-TWO-COMPLETE-SOURCE','cubic_independent','targeted proof check','PASS: complete source-aware derivation',labels,r'The entire received target proof was exposed. Cyclic Gaussian radical extensions, integral quadratic-tower discriminants, conductors \(4,6,8\), exact ray-field levels, norm-one residue degrees, the GT three-cycle on \(N\), and the direct \(\mathrm{SL}_2(\mathbb F_3)\) abelianization give the whole normalized \(\mathbb Z/12\) character and \(d_2=0\) on \(G\).','records/work_in_progress/C6_complete_two_coordinate.tex; '+rel)
event('C6-A-TWO-COMPLETE-INDEPENDENT','proof_programs','independent re-proof','PASS: separate same-model statement-led complete theorem',labels,r'Target statements and already proved CM, Kummer, raw-beta and integral-frame interfaces were supplied. No current source-aware note or received target proof was read before the approximately 18:42 UTC freeze. Explicit Gaussian integral generators give the three differents; the integral norm-one centralizer kills the harmonic value modulo sixteen on \(D\); the positively oriented cubic three-division action gives the half-coordinate. Prior interfaces are shared inputs, not independently re-proved in this procedure. The first note was read only after freezing, for comparison and conversion.','records/work_in_progress/C6_complete_two_coordinate_fresh.tex; '+rel,'2026-12-13T18:42:00+00:00')
event('C6-A-TWO-COMPLETE-ROOT','root','targeted proof check','PASS: both complete proofs and whole native scopes',labels,r'Root read all 626 source-aware and 695 separate-proof lines and rederived every mathematical step. Complete original native statements 101.84 and 101.96 are retained. The source and fresh ternary signs agree: the R-exponent is the full Kummer coordinate, whereas its negative is the half-coordinate modulo three. Both discriminant arguments, the full-N class-two proof and the D centralizer/norm proof are printed. Conversion preserves all 44 original labels and all distinct proof methods. The whole-product domain and the extension from \(M\) to \(G\) are explicit.',rel+'; records/work_in_progress/C6_complete_two_coordinate.tex; records/work_in_progress/C6_complete_two_coordinate_fresh.tex')
event('C6-A-TWO-SOURCE-CONTROLS','root','computation or formal certificate','PASS: exact source controls rerun',labels,r'Root read the entire source program and reran its exact identities and finite matrix checks, all passed. These support the displayed discriminants and finite groups and do not replace the field or profinite arguments.','code/c6_two_coordinate_controls.py; code/c6_two_coordinate_controls.json')
event('C6-A-TWO-FRESH-CONTROLS','root','computation or formal certificate','PASS: 29 exact controls rerun',labels,r'Root read and executed the whole fresh program. All 29 controls passed: integral-generator polynomial identities, Eisenstein and derivative valuations, cyclic conductor arithmetic, order-eight action, Gaussian residue degrees, integral norm rejection of \(9I\), positive sextic deck and ternary Kummer orientation. Negative controls reject a fixed \(\zeta_8\), omission of the integral norm condition, and the unreversed half-coordinate sign. No global class-field conclusion is inferred from finite experimentation.','code/c6_complete_two_coordinate_controls.py; code/c6_complete_two_coordinate_controls.json')
event('C6-A-TWO-PRIMARY-ROOT','root','targeted proof check','PASS: bounded different and positive-cover sources',labels,r'Conrad Theorem 3.7 and entire interpolation/triangular-basis proof, Theorem 4.3 and its proof, Theorem 4.8 and whole proof, and Remark 4.26 were read. Primary p. 11 image was actually viewed. NTY positive-root convention after (1.2), p. 432, and §§4.1,4.3, pp. 441–442, were read at their complete bounded definitions and deck-action statements. The relative DVR argument is explicitly derived in the chapter; no uninspected whole-source proof is credited.','LITERATURE.tsv; '+rel)
inf,inv=load('INVENTORY.tsv');byid={r['row_id']:r for r in inv};native={'A-e99c9a0c1b34d30135f6':labels[0],'A-f9c22a7f3db06ec0adfb':labels[1]};received=set(native)
for rid in native:assert not byid[rid]['status'],rid
for label in labels[2:]:
 sid='C6:TOME_III_A:'+label;rid='A-'+hashlib.sha256(sid.encode()).hexdigest()[:20];assert rid not in byid
 r={k:'' for k in inf};r.update(row_id=rid,source='ours',source_locator=rel,source_id=sid,id_namespace='C6',kind=stm[label][0],origin='ours',source_statement=stm[label][1],source_classification_as_received=json.dumps({'supporting_result':True,'exact_whole_result_human_attribution':False}),inherited_check_count='0',checks=json.dumps({'this_run':[]}));inv.append(r);byid[rid]=r;native[rid]=label
scopes={labels[0]:r'All three cyclic degrees and conductors, and both actual Gaussian division-field equalities over \(k\).',labels[1]:r'The continuous character on the entire product \(N_3(4)\times N_4(4)\), its exact positive arithmetic normalization and its formula for every \(g\in M\), implying \(d_2=0\) on all \(G\).',labels[2]:r'The class-two coefficient of \(\beta_g\) is zero on \(N\), yielding the harmonic congruence modulo sixteen.',labels[3]:r'Exact normalized ternary character and its half-Kummer sign, not an unspecified choice up to inversion.'}
for rid,label in native.items():
 r=byid[rid];r.update(statement=stm[label][1],printed_label=label,status='proved',place='Chapter 1; '+rel+'; '+r'\pageref{'+label+'}; next scheduled checkpoint build.',credited_to='Human inputs and methods: Milne and Ghate on class fields and complex multiplication; Conrad on trace duality and the different; Nakamura, Tsunogai and Yasuda on the positive cubic marking. Complete source-aware reconstruction: cubic_independent. Separate same-model statement-led proof: proof_programs. Complete checking and exact control reruns: root. All AI actors are GPT-6 Astra (OpenAI), ChatGPT Pro mode, at their distinct recorded scopes.',reason=scopes[label],statement_faithfulness='Complete received statements checked; original source_statement retained. The main character is defined on the whole product, as received.',formal_or_ai_check='Two full methods; separate main proof with shared prior inputs disclosed; exact controls corroborate bounded identities, not a formal proof certificate.',human_expert_review='No human expert review of the manuscript claimed.',processing_state='Integrated; PDF scope is recorded in records/current_build/BUILD_SCOPE.md.',publication_boundary=scopes[label])
 c=json.loads(r['checks']) if r['checks'] else {};c.setdefault('this_run',[]).extend(e for e in created if label in e['statement_id'].split('; '));r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
save('INVENTORY.tsv',inf,inv);save('CHECK_EVENTS.tsv',ef,events)
tf,tiers=load('HUMAN_ACCESS_TIERS.tsv');pf,prov=load('PROVENANCE.tsv')
for label in labels:
 assert not any(r['statement_id']==label for r in tiers)
 tiers.append(dict(statement_id=label,tier='d',scope='Complete assembled arithmetic/GT statement; bounded human inputs and methods read, with no inspected human proof of this whole formulation and no absence or priority claim.',evidence=rel+'; LITERATURE.tsv',recorded_at=now))
 prov.append(dict(statement=label,role='Human methods and input theorems; complete AI reconstruction with separate main procedure',names='Milne; Ghate; Conrad; Nakamura; Tsunogai; Yasuda',sources='MilneCFT; C6AMilneMF1997; C6AGhateCM2000; C6AConradDifferent; C5ANakamuraTsunogaiYasuda2010',locators='Milne CFT V.3.27/3.28 p. 165 and V.3.5–3.6 p. 158; Milne MF 12.27 p. 124; Ghate 7.2 p. 14, 8.1 p. 15, 8.3 p. 16/proof pp. 18–20; Conrad 3.7 pp. 6–7, 4.3 p. 9, 4.8 p. 11, 4.26 p. 18; NTY (1.2) p. 432 and §§4.1/4.3 pp. 441–442',new_and_whose='Both full proof methods are preserved. Classical different, conductor, ray-field and deck-action methods are credited to the human sources. The complete marked GT comparison and exact global coordinate are AI derivations of the received statements, with no human expert review or priority claim.',read='Root read both entire current proofs and complete native statements, reran both control programs, and read the new bounded primary sources at the exact scopes in CHECK_EVENTS. Previously proved interfaces remain disclosed inputs.',checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / actors at their individual check scopes',checked_at=now))
save('HUMAN_ACCESS_TIERS.tsv',tf,tiers);save('PROVENANCE.tsv',pf,prov)
lf,links=load('LIBRARY_LINKS.tsv')
for rid,num in [('A-e99c9a0c1b34d30135f6','101.84'),('A-f9c22a7f3db06ec0adfb','101.96')]:
 assert not any(r['eid']==byid[rid]['source_id'] for r in links)
 links.append(dict(eid=byid[rid]['source_id'],library_number=num,tome='TOME_III_A',label=native[rid],theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lf,links)
b=(A/'TOME_BODY.tex').read_text();target='\\input{'+rel+'}';assert target not in b;b=b.replace('\\input{chapters/02_relation_IV_outer_reduction.tex}',target+'\n\\input{chapters/02_relation_IV_outer_reduction.tex}');(A/'TOME_BODY.tex').write_text(b)
with (A/'chapters/00_new_findings.tex').open('a') as f:f.write(r'''

\paragraph{The complete rational-two coordinate.}
Lemma~\ref{lem:c6two-gaussian-division} proves the three exact
Gaussian conductors and both division-field equalities.
Theorem~\ref{thm:c6two-complete} constructs the character on
\(N_3(4)\times N_4(4)\), identifies it with \(\rho_2/2\)
modulo twelve throughout the multiplier kernel, and proves
\(d_2=0\) on full GT. Both the quadratic-tower/class-two argument
and the integral-generator/norm-one-centralizer argument are printed.
The new bounded source findings concern two slips on p.~11 of
Conrad's different-ideal notes and do not change the stated theorem.
''')
with (A/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Complete rational-two coordinate — '+now+'\n\n'+scopes[labels[0]]+' '+scopes[labels[1]]+' Both full methods and their distinct exact arithmetic calculations are printed in 01al. Two bounded Conrad source slips are documented in the appendix.\n')
with (B/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## C6 complete rational-two coordinate integrated — '+now+'\n\nTwo complete native occurrences, 101.84 and 101.96, and two supporting statements are proved and printed in 01al. Root read both entire derivations, compared the full native statements and reran both control programs. The two modulo-three conventions agree after taking the half-coordinate. Both methods are preserved. The exact character gives \\(d_2=0\\) on full GT; the remaining tame conditions are not asserted universally. One connected section integration; no multiplication of procedures by native bindings. The source-findings appendix has 33 bounded findings. Resources before checkpoint04: approximately 14 GiB disk available and 9,406,220 kB memory available; cgroup memory.max absent at the queried path. Telegram folder checked at 18:49 UTC: no message after 001.\n')
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(collections.Counter(r['status'] for r in inv)),'checks':len(events),'tiers':len(tiers),'provenance':len(prov),'links':len(links),'literature':len(lit),'source_findings':len(findings)},indent=2))
