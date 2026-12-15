from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,hashlib,collections

B=Path('/workspace/scratch/6b8fb456713c/SERIES_BOOK_III_C6');A=B/'TOME_III_A'
now=datetime.now(timezone.utc).isoformat()
def read(name):
 with (A/name).open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(name,fields,rows):
 with (A/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)

sources={n:(A/'chapters'/n).read_text() for n in ['01ae_normalized_cubic_word.tex','01af_harmonic_common_sign.tex','01ag_normalized_cubic_rotation.tex']}
statements={}
for name,text in sources.items():
 for m in re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary)\}.*?\\end\{\1\}',text,re.S):
  labels=re.findall(r'\\label\{([^}]+)\}',m.group())
  assert labels
  statements[labels[0]]=(m.group(1),m.group(),name)
native={
 'A-541d865d50e2b8ef3549':'lem:aq-ncw-other-filling',
 'A-3779f75d3decf4c111d2':'lem:aq-ncw-other-filling',
 'A-bd788182529f9bd084e4':'thm:aq-normalized-cubic-word',
 'A-3641b89151019ae10249':'thm:aq-normalized-cubic-word',
 'A-0e576bd075eab001fc6e':'prop:aq-two-finite-defects',
 'A-503834ffcc94141db2c4':'cor:aq-global-finite-defects-zero',
 'A-f4173298e4c171a52496':'cor:aq-global-finite-defects-zero',
 'A-0f1570562f86f6c7e671':'cor:aq-global-finite-defects-zero',
}
support=[x for x in statements if x not in set(native.values())]
assert len(support)==7,(support,len(support))
ef,events=read('CHECK_EVENTS.tsv')
created=[]
def event(cid,actor,typ,outcome,labels,scope,record,date=now):
 assert not any(e['check_id']==cid for e in events)
 row=dict(statement_id='; '.join(labels),date=date,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type=typ,outcome=outcome,scope=scope,record=record,check_id=cid)
 events.append(row);created.append(row)

main=['lem:aq-ncw-other-filling','thm:aq-normalized-cubic-word','cor:aq-cubic-unnormalized-word']
event('C6-A-NORMALIZED-CUBIC-INDEPENDENT-01','normalized_cubic_fresh','independent re-proof','PASS: separate same-model statement-led derivation completed',main,
 r'Complete fourteen-mark spherical proof, split six-point centralizer, exact orbit character, disk recognition of the original GT parameter, filled abelianization and free-product centralizers. The full signed identity and the general correction on \(M\) are derived. Earlier canonical rotation and harmonic methods were permitted and disclosed; no target proof was opened before the 17:21:39 freeze. One connected procedure, not one procedure per bound label.',
 'records/work_in_progress/C6_normalized_HF1_fresh.tex; chapters/01ag_normalized_cubic_rotation.tex',date='2026-12-13T17:21:39+00:00')
event('C6-A-NORMALIZED-CUBIC-ROOT-FRESH-CHECK','root','targeted proof check','PASS: complete separate derivation and signed lift checked',main,
 r'Root read all798 lines and rederived the adapted representative, full topology of the disk stabilizer and centralizer, oriented pure conjugacy, orbit-character labeling, disk restriction, filling, centralizer identities and full central lift. The two geometric clarifications and the simultaneous vanishing-arc marking are printed. The broader formula retains \(g\in M\) throughout. This is a source-aware review of the new separate proof, not another independent re-proof.',
 'chapters/01ag_normalized_cubic_rotation.tex; records/work_in_progress/C6_normalized_HF1_postfreeze_review.tex')
event('C6-A-NORMALIZED-CUBIC-PEER-COMPARISON','normalized_cubic_fresh','targeted proof check','PASS: post-freeze comparison of both complete methods',main[:2],
 r'After its separate freeze, the worker read all of01ae and checked the eleven-mark proof, primitive integral collision tests, exact full distribution compatibility, both pure corrections, second filling and simultaneous braid marking. No theorem-level gap found. The two methods are distinct and are printed in full. This event is source-aware and does not add another independence claim.',
 'records/work_in_progress/C6_normalized_HF1_postfreeze_review.tex; chapters/01ae_normalized_cubic_word.tex; chapters/01ag_normalized_cubic_rotation.tex')
event('C6-A-NORMALIZED-CUBIC-FRESH-CONTROLS','normalized_cubic_fresh','computation or formal certificate','PASS: all1440 weighted permutations and exact integral controls',main,
 r'From cover monodromy and all six sphere relations: unique orbit character; zero graph \(K_4\sqcup K_2\); all720 permutations at both nonzero weights modulo three. Negative-weight branch swap survives and positive-weight swap fails; all nonidentity mobile permutations fail. Exact filling coefficient \(3\rho_3/2\), nontrivial cyclic abelianization and central degree checked. Finite and linear scope only; no topological formal certificate.',
 'code/C6_normalized_HF1_fresh_controls.py; code/C6_normalized_HF1_fresh_controls.json')
harmonic=['prop:aq-harmonic-finite-common-sign','lem:aq-harmonic-finite-raw-beta','lem:aq-harmonic-finite-arithmetic-word','cor:aq-harmonic-finite-arithmetic-calibration','prop:aq-harmonic-finite-global','prop:aq-two-finite-defects']
event('C6-A-HARMONIC-ROOT-01','root','targeted proof check','PASS: complete harmonic and global-extension derivation checked',harmonic,
 r'Root read both complete derivations and the669-line chapter candidate; rederived the signed finite conjugation, exact centrality domain, actual modular affine lattice, raw beta scalar and removal of the entire \(\mu_6\) factor. Both arithmetic proofs are checked against the human statements and positive based action. Compact quotient descent, invariance, native character definitions and exact defect formulas are checked. The field interpretation is not included in this event.',
 'chapters/01af_harmonic_common_sign.tex; records/work_in_progress/C6_harmonic_common_sign.tex; records/work_in_progress/C6_harmonic_common_sign_fresh.tex')
event('C6-A-HARMONIC-SOURCE-AWARE-01','cubic_independent','targeted proof check','PASS: source-aware reconstruction and raw-normalization derivation',harmonic,
 r'Complete received harmonic proof and global character definitions recovered; exact source scope preserved. The raw beta congruence is explicitly proved modulo four, so zero parity is not incorrectly used by itself to discard an order-three root. Direct main-parameter arithmetic method and explicit global extension are supplied; the different accessory method is printed after reading the other frozen derivation.',
 'records/work_in_progress/C6_harmonic_common_sign.tex; chapters/01af_harmonic_common_sign.tex')
event('C6-A-HARMONIC-INDEPENDENT-01','proof_programs','independent re-proof','PASS: harmonic sign and zero harmonic extension independently derived',
 ['prop:aq-harmonic-finite-common-sign','prop:aq-harmonic-finite-global'],
 r'The target statement and permitted canonical GF1, signed marking, common finite character and joint Kummer image were available. Original target proof, other worker note and pending01ae were excluded. The initial frozen derivation proves \(w=\eta\), the zero harmonic extension and the precise general extension criterion. Its initially missing arithmetic calibration is not retrospectively included in this independence scope; the later append has its own check.',
 'records/work_in_progress/C6_harmonic_common_sign_fresh.tex, initial Sections1–4')
event('C6-A-HARMONIC-ARITHMETIC-APPEND','proof_programs','targeted proof check','PASS: arithmetic calibration and unconditional relative extensions',
 ['lem:aq-harmonic-finite-arithmetic-word','cor:aq-harmonic-finite-arithmetic-calibration','prop:aq-harmonic-finite-global'],
 r'Later bounded-primary append reads LNS Theorem2 and NTY equation(1.1) and Section5, identifies the accessory word with the prescribed inverse pure frame, and applies the human HF1 only on the actual Galois image with \(\lambda=1,\rho_3=0\). Finite interchange gives the arithmetic zero restriction; invariance and compact descent construct the global extensions. No full-GT cubic vanishing was claimed by this append.',
 'records/work_in_progress/C6_harmonic_common_sign_fresh.tex, later Sections5–7',date='2026-12-13T17:17:00+00:00')
event('C6-A-HARMONIC-RAW-CONTROLS','root','computation or formal certificate','PASS:15 exact affine and finite controls',
 ['lem:aq-harmonic-finite-raw-beta','prop:aq-harmonic-finite-common-sign'],
 r'Fresh Sympy affine matrices verify braid relations, the primitive modular basis, commutator translation \(-3\), positive-conjugation raw beta scalar and wrong-orientation control. Root residues separate all six roots modulo four and show why modulo two leaves a sign. Finite harmonic conjugation and odd-exponent negative controls checked. No realization of arbitrary formal coefficients as GT elements is asserted.',
 'code/c6_harmonic_raw_scalar_controls.py; code/c6_harmonic_raw_scalar_controls.json')
event('C6-A-GLOBAL-FINITE-DEFECTS-ROOT','root','targeted proof check','PASS: complete native global consequences integrated',
 ['cor:aq-normalized-cubic-finite-sign','cor:aq-global-finite-defects-zero','prop:aq-two-finite-defects'],
 r'The normalized full braid word is reduced in the fixed signed representation and passed through the exact finite interchange. It gives \(\eta=\tau=\xi_{2,3}\) on \(D\). The checked harmonic comparison gives \(w=\eta\). All defects vanish on \(D\), and the proved unique extension with \(G=DH\) makes all three characters zero on \(G\). The full native harmonic, cubic and two-extension clauses are covered. No eighth-root field-coordinate identification or vanishing of the universal relative quotient follows from this event.',
 'chapters/01ae_normalized_cubic_word.tex; chapters/01af_harmonic_common_sign.tex; chapters/01ag_normalized_cubic_rotation.tex')

inf,inv=read('INVENTORY.tsv')
byid={r['row_id']:r for r in inv}
for rid,label in native.items():
 assert rid in byid and not byid[rid]['status'],(rid,byid.get(rid,{}).get('status'))
for label in support:
 sid='C6:TOME_III_A:'+label;rid='A-'+hashlib.sha256(sid.encode()).hexdigest()[:20]
 assert rid not in byid
 kind,statement,filename=statements[label]
 row={k:'' for k in inf}
 row.update(row_id=rid,source='ours',source_locator='chapters/'+filename,source_id=sid,id_namespace='C6',kind=kind,origin='ours',source_statement=statement,source_classification_as_received=json.dumps({'supporting_result':True,'exact_whole_result_human_attribution':label=='lem:aq-harmonic-finite-arithmetic-word'}),inherited_check_count='0',checks=json.dumps({'this_run':[]}))
 inv.append(row);byid[rid]=row;native[rid]=label

scopes={
 'lem:aq-ncw-other-filling':r'Complete other cubic filling for every \(g\in M\); the same outer GT parameter is proved after filling the two branch points.',
 'thm:aq-normalized-cubic-word':r'Full signed profinite identity for \(g\in\ker\lambda\cap\ker\rho_3\), with the full Kummer coordinate and fixed inverse.',
 'cor:aq-cubic-unnormalized-word':r'General full signed braid formula on all \(M\), with the explicit integral correction \(h_g=\rho_3(g)/2\) and central factor.',
 'cor:aq-normalized-cubic-finite-sign':r'Common finite sign equals the cubic frame and compact character on the entire full radical kernel \(D\).',
 'prop:aq-harmonic-finite-common-sign':r'Exact harmonic evaluation on \(N\), its maximal centrality domain inside \(N\), and equality \(w=\eta\) on \(D\).',
 'lem:aq-harmonic-finite-raw-beta':r'The raw beta value is one modulo four on \(D\); the entire sixth-root factor disappears and its scalar modulo-eight bit equals \(\tau\).',
 'lem:aq-harmonic-finite-arithmetic-word':r'Published arithmetic HF1 specialized to \(\lambda=1,\rho_3=0\), with the exact canonical frame dictionary and two complete arithmetic derivations. No full-GT attribution to the human source.',
 'cor:aq-harmonic-finite-arithmetic-calibration':r'Equality of all three finite signs on the actual arithmetic intersection \(D\cap H\).',
 'prop:aq-harmonic-finite-global':r'Existence and uniqueness of the specified continuous relative extensions on \(G\), with zero restriction to \(H\), harmonic vanishing and equality of the residual and cubic characters.',
 'prop:aq-two-finite-defects':r'Complete native pair of finite defects, both matrix formulas, continuity, arithmetic zero restriction and exact equality criterion for their sum.',
 'cor:aq-global-finite-defects-zero':r'Complete harmonic, cubic and relative-extension native assertions: \(w=\eta=\tau\) on \(D\), and \(\epsilon_h=\epsilon_c=\chi_3=0\) on \(G\). No field-coordinate or universal relative-quotient claim.'
}
for rid,label in native.items():
 r=byid[rid];kind,statement,filename=statements[label]
 r.update(statement=statement,printed_label=label,status='proved',place='Chapter1; chapters/'+filename+'; page '+r'\pageref{'+label+'}; current274-page PDFs precede this integration.',credited_to='Human inputs and methods at the exact printed locators; GPT-6 Astra (OpenAI), ChatGPT Pro mode, C6 inspect_attachments source-aware cubic reconstruction, normalized_cubic_fresh separate fourteen-mark proof, cubic_independent harmonic reconstruction, proof_programs separate harmonic derivation, root checking and finite controls, at their individually recorded scopes.',reason=scopes[label],statement_faithfulness='Complete received statement covered; stronger clauses are printed explicitly. No field interpretation inferred from a finite character alone.',formal_or_ai_check='Full source-aware rederivations and a separate same-model main proof; actual finite computations retained. No formal certification of the topological argument claimed.',human_expert_review='No human expert review of the present manuscript claimed.',processing_state='Integrated; current PDF scope is recorded in records/current_build/BUILD_SCOPE.md.',publication_boundary=scopes[label])
 c=json.loads(r['checks']) if r['checks'] else {}
 own=c.setdefault('this_run',[]);have={e.get('check_id') for e in own}
 for e in events:
  if label in e['statement_id'].split('; ') and e['check_id'] not in have:
   own.append(e);have.add(e['check_id'])
 r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
# Keep the finite-kernel font choice synchronized, with no mathematical status change.
for r in inv:
 if r['printed_label'] in ['prop:aq-finite-frame-interchange','prop:aq-fin-cubic-defect-criterion']:
  r['statement']=r['statement'].replace(r'\mathscr K',r'\mathcal K')
write('INVENTORY.tsv',inf,inv);write('CHECK_EVENTS.tsv',ef,events)

tf,tiers=read('HUMAN_ACCESS_TIERS.tsv')
pf,prov=read('PROVENANCE.tsv')
for label in statements:
 assert not any(r['statement_id']==label for r in tiers)
 arith=label=='lem:aq-harmonic-finite-arithmetic-word'
 tiers.append(dict(statement_id=label,tier='a' if arith else 'd',scope=('The published arithmetic HF1 is stated openly by its human authors in the2002 conference account and in LNS2004 Theorem2; the exact canonical-frame dictionary is proved in the text. No broader full-GT human theorem is inferred.' if arith else 'Compound marked result assembled from openly inspected human theorem and method inputs. No inspected human proof covers the complete full-group statement; no novelty or priority claim.'),evidence='chapters/'+statements[label][2]+'; LITERATURE.tsv; CHECK_EVENTS.tsv; complete method proofs printed',recorded_at=now))
 prov.append(dict(statement=label,role='Human theorem and method inputs; exact arithmetic scope distinguished',names='Lochak; Nakamura; Tsunogai; Yasuda; Schneps; Enriquez; Hoshi; Minamide; Mochizuki; Asada; Boggi; Zalesskii; Herfort; Ribes',sources='LNS2004; NTY2010; Tsunogai–Nakamura2002; NS2000; Enriquez2007; HMM2022; Asada; Boggi2014 and2026; Boggi–Zalesskii2024/2025; Herfort–Ribes1985',locators='LNS Theorems2–3 pp41–42; NTY(1.1)p432, Proposition4.11 pp444–445, Section5p447; Enriquez Theorem8.1 equation50 pp30–32 with explicit square repair; HMM Definition2.7/Corollary2.8 pp31–32; BZ TheoremA/Section6.1; Boggi stabilizer and twist-normalizer locators in LITERATURE; Asada genus-zero congruence statement; HR TheoremsA–B p155',new_and_whose='The exact arithmetic formula is human mathematics. The full-GT marked derivations and their synthesis are C6 work by the actors specified in CHECK_EVENTS. The separate fourteen-mark proof has disclosed earlier-method exposure; the eleven-mark proof reconstructs the received AI argument. Both complete methods and both arithmetic derivations are printed.',read='Whole current derivations read by root; bounded primary theorem statements, needed arguments and images actually inspected at the individually recorded LITERATURE scopes. Original human proofs not actually opened are not claimed read. Whole-result search: received credits, supplied primary library, named primary sources, then public primary web search for equianharmonic HF1/full-GT formulas. The search found the cited arithmetic literature, not an inspected whole full-GT proof.',checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root, with the separate actors and scopes in CHECK_EVENTS',checked_at=now))
write('HUMAN_ACCESS_TIERS.tsv',tf,tiers);write('PROVENANCE.tsv',pf,prov)

lf,links=read('LIBRARY_LINKS.tsv')
catalog={'A-541d865d50e2b8ef3549':'152.248','A-3779f75d3decf4c111d2':'101.101','A-bd788182529f9bd084e4':'152.256','A-3641b89151019ae10249':'101.110','A-0e576bd075eab001fc6e':'152.178','A-503834ffcc94141db2c4':'152.180','A-f4173298e4c171a52496':'152.230','A-0f1570562f86f6c7e671':'152.263'}
for rid,num in catalog.items():
 r=byid[rid];assert not any(x['eid']==r['source_id'] for x in links)
 links.append(dict(eid=r['source_id'],library_number=num,tome='TOME_III_A',label=r['printed_label'],theorem_number='',page=''))
write('LIBRARY_LINKS.tsv',lf,links)

count=collections.Counter(r['status'] for r in inv)
with (B/'PROGRESS_LEDGER.md').open('a') as f:
 f.write('\n## C6 normalized cubic and global finite comparison integrated — '+now+'\n\nEight native occurrences are decided at their complete scopes:152.248,101.101,152.256,101.110,152.178,152.180,152.230,152.263. Seven supporting statements are added. The eleven-mark and fourteen-mark proofs are both printed in full; the required separate main proof is complete with disclosed earlier-method exposure. The harmonic section retains both arithmetic proofs, the raw beta congruence and the actual global extensions. The global character '+r'\(\chi_3\)'+' is zero. The eighth-root field interpretation and the universal relative quotient remain separate. This is one connected completed proof-and-integration work package; multiple bindings do not multiply independent procedures. Current274-page PDFs precede these sections; next scheduled build18:07UTC.\n')
for name in ['README.md','REPORT.md']:
 p=B/name;s=p.read_text()
 start=s.index('The cubic comparison is printed')
 end=s.index('\nC6 incoming message001',start) if '\nC6 incoming message001' in s else s.index('\nC6 incoming message 001',start)
 replacement=r'''The cubic comparison is printed with both distinct geometric proofs, the fixed-orientation correction and the separate arithmetic extension. It proves \(\xi_{2,3}=\nu_3=\tau+\psi_3\) on \(M=\ker\lambda\). The radical cubic consequences, common finite sign and finite interchange are printed. The normalized full signed cubic word is now proved by two complete distinct methods, including a separate same-model statement-led proof. Combining it with the harmonic comparison proves \(\epsilon_h=\epsilon_c=\chi_3=0\) on the full group. The eighth-root field-coordinate interpretation and the universal relative abelian quotient remain separate.

Tome III.A has 10,526 inventory rows:141 proved,23 known and cited, and10,362 without a status decision. There are17 newly decided native occurrences in C6 and15 new supporting rows. Blank rows remain unprocessed. All proof events retain their actual actors, exposure and scopes. Both arithmetic derivations and the raw beta normalization are printed in full.
'''
 s=s[:start]+replacement+s[end:]
 s=s.replace('Pending normalized-cubic and harmonic derivations remain outside this build.','The newly integrated normalized-cubic, harmonic and global-vanishing sections follow this build and are not yet in its PDFs.')
 p.write_text(s)
with (A/'NEW_FINDINGS.md').open('a') as f:
 f.write('\n## C6 normalized cubic word and global finite comparison — '+now+'\n\n'+r'The full signed braid identity \(A_g(u^2,v^2)^{-1}=f_g(u^2,uv)\) is proved for \(g\in\ker\lambda\cap\ker\rho_3\), by two complete methods. The fourteen-mark proof also supplies the explicit correction on all of \(M\). The harmonic comparison gives \(w=\eta\); the cubic word gives \(\eta=\tau\) on \(D\). The exact relative extensions then vanish on all of \(G\). The raw beta scalar is explicitly one modulo four on \(D\), with no unremoved cubic root of unity. Eight complete native occurrences are decided, while the field-coordinate interpretation is not inferred merely from these signs.'+'\n')
with (A/'NOTATION.md').open('a') as f:
 f.write('\n## C6 normalized cubic and finite defects\n\n'+r'\(\mathcal E=\langle r,x\rangle\cong C_3\amalg C_3\) denotes the index-two modular subgroup in the separate rotation proof; \(H\) continues to mean the actual Galois image. Its abelian cyclic matrix is \(J_{\mathrm{cyc}}\), distinct from the harmonic matrix \(S=ULU\). The local word \(P_g=f_g(r,x)\) is the inverse of the first proof’s \(H_g=f_g(x,r)\). The correction parameter \(h_g=\rho_3(g)/2\) is an integral full profinite half-coordinate. The functions \(w,\eta,\tau\) are defined on their printed domains; \(\epsilon_h,\epsilon_c,\chi_3\) globally mean their unique continuous extensions trivial on \(H\), not separate arbitrary extensions of each finite sign.'+'\n')
with (A/'DECISIVE_STEPS.md').open('a') as f:
 f.write('\n## C6 normalized cubic word and global signs — '+now+'\n\n'+r'The decisive step is preservation of the original outer GT parameter after the other cubic filling. Method one proves purity by primitive integral collisions and the full distribution relation before filling. Method two retains a fixed orbit, identifies the parameter on a disk subgroup of the split six-point quotient, and removes the last deck ambiguity on filled abelianization. All1,440 weighted permutation candidates are checked; the branch swap really survives at negative weight and fails only after the actual multiplier is identified. The wrong central correction has nonzero braid degree. The arithmetic specialization agrees with the published HF1 formula at multiplier one. For the raw beta value, a fresh affine calculation gives the commutator translation and shows why reducing sixth roots only modulo two is insufficient. Neither finite testing nor arithmetic equality substitutes for the full topological proof. The global zero conclusion then follows from the actual compact descent formula and '+r'\(G=DH\)'+'.\n')
print(json.dumps({'at':now,'new_native_decisions':len(catalog),'new_supporting_rows':len(support),'inventory':len(inv),'status_counts':dict(count),'check_events':len(events),'tiers':dict(collections.Counter(r['tier'] for r in tiers)),'library_links':len(links)},indent=2))
