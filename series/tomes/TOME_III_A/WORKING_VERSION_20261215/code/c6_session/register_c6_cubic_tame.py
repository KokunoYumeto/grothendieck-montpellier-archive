from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, hashlib, shutil, collections

B=Path('SERIES_BOOK_III_C6'); A=B/'TOME_III_A'; W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat()
rel='chapters/01at_cubic_tame_characters.tex'
main='thm:c6ctame-complete'; arithmetic='lem:c6ctame-arithmetic-zero'
def load(name):
    with (A/name).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def save(name,h,rows):
    with (A/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
expected={
    W/'01at_cubic_tame_characters.tex':'21ce023f45e159c6ca55476fefac06ed72ad2a580fd33d51c0769afc9404d143',
    W/'C6_cubic_tame_kernel_postfreeze.tex':'5b5fafad2133b09ffc8cb1ab3940d5030c97812793b23b9bbc955971dc8a3caf',
    W/'C6_cubic_tame_postfreeze_comparison.tex':'62eeb714045ddafc77c0584363dac9207f4f47c149adb4c5e987909050b667d8',
    W/'C6_cubic_tame_fresh.tex':'41ea590b7d093b8eccaf47fca161068c123b1b0a8daac60e0b12e368290d7c41',
    W/'C6_cubic_tame_main_independent.tex':'00813dc30784734ae4d084be9ab683593688d3f8c7c0f2def55138422943ae42',
    A/'code/c6_cubic_tame_main_independent_control.py':'b32951458db9d3853650372d766ac4b544a326791cb123b35cce34f2313ee6e4'
}
for p,h in expected.items():assert sha(p)==h,p
assert json.loads((W/'C6_cubic_tame_main_root_control_output.json').read_text())['status']=='PASS'
ih,inv=load('INVENTORY.tsv');by={r['row_id']:r for r in inv}
raw={r['row_id']:r['source_statement'] for r in inv}
native={
    'A-0ef3fbc5d2ab1cacbe11':(main,'101.8'),
    'A-159a781f2f2818c265c3':(main,'101.62'),
    'A-cce9152e792ae93ba9b3':(main,'101.50'),
    'A-73952574c9739a68e859':(arithmetic,'101.81'),
}
assert all(not by[r]['status'] for r in native)
with Path('inputs/TOME_III_A/index/LIBRARY.tsv').open() as f:
    lib={r['eid']:r for r in csv.DictReader(f,delimiter='\t')}
src=(W/'01at_cubic_tame_characters.tex').read_text()
old='''The simultaneous-kernel clauses were
deduced after comparison with their complete native statements and
proofs.  They receive no retrospective independent whole-statement
credit from the earlier freeze.
The three native statements are collected in one theorem below; the
common assembly is printed once.'''
new='''The simultaneous-kernel clauses were first deduced after comparison
with their complete native statements and proofs. A different same-model
worker subsequently reconstructed the whole main conjunction from the
checked character theorem, fixed integral marking and stated CM interfaces,
before reading its target proof. This gives a separate check of that
assembly; its accepted component theorems retain their earlier proof credits.
The two kernel derivations use the same local-to-global method. The three
native statements are collected in one theorem below, with that method
printed once and the explicit quotient and topology refinements retained.'''
assert old in src;src=src.replace(old,new,1)
headers=[]
for rid,(lab,num) in native.items():
    if lab!=main:continue
    u=lib[by[rid]['source_id']]['url'].replace('#',r'\#')
    headers.append(r'\href{'+u+'}{results library '+num+'}')
old=r'\begin{theorem}[Cubic residue correction and simultaneous kernel]'
assert old in src
src=src.replace(old,r'\begin{theorem}[Cubic residue correction and simultaneous kernel; '+'; '.join(headers)+']',1)
adds=(W/'C6_cubic_tame_main_lossless_additions.tex').read_text()
add_a=adds[adds.index(r'\paragraph{The finite compact-homology representation.}'):adds.index('% INSERTION B:')].strip()
add_a=add_a.replace(r'\mathcal C_3:v^3',r'\mathcal X:v^3',1)
add_b=adds[adds.index('The original quotient coordinates can be retained explicitly.'):adds.index('% INSERTION C:')].strip()
add_c=adds[adds.index('There is also an exact topological quotient statement.'):].strip()
marker=r'\paragraph{The residue exponent and its reference root.}'
assert src.count(marker)==1;src=src.replace(marker,add_a+'\n\n'+marker,1)
marker=r'Taking every \(\ell\ge5\) proves the first equality in'
assert src.count(marker)==1;src=src.replace(marker,add_b+'\n\n'+marker,1)
marker='For its actual field interpretation, put'
assert src.count(marker)==1;src=src.replace(marker,add_c+'\n\n'+marker,1)
url=lib[by['A-73952574c9739a68e859']['source_id']]['url'].replace('#',r'\#')
src+=r'''

\begin{lemma}[Arithmetic vanishing of the cubic conditions;
\href{'''+url+r'''}{results library 101.81}]
\label{lem:c6ctame-arithmetic-zero}
\label{lem-aq-arithmetic-cubic-conditions}
The specified homomorphism \(d_{(3)}\) vanishes on \(D\cap H\).
\end{lemma}
\begin{proof}
\proofanchor{lem:c6ctame-arithmetic-zero:proof-characters}
For \(h\in D\cap H\), every \(\rho_\ell(h)=0\), and the arithmetic
formula in Theorem~\ref{thm:c6ctame-complete} gives
\(c_{\ell,3}(h)=-\ell\rho_\ell(h)=0\) in \(\mathbb F_3\).
The simultaneous-kernel assertion therefore gives \(d_{(3)}(h)=1\).
\end{proof}

\begin{proof}[Alternative arithmetic proof]
\proofanchor{lem:c6ctame-arithmetic-zero:proof-field}
Put \(k=\mathbb Q^{\rm ab}\) and
\(E_3=k(q^{1/3}:q\text{ rational prime})\).
Lemma~\ref{lem:c6tame-cubic-field} identifies this actual field as
the maximal exponent-three part of the Eisenstein CM extension over
\(k\). The actual normalized Tate identification takes its restriction
kernel to \(N_3(4)^3\). An arithmetic element of \(D\) fixes
\(L_{\rm rad}\), and \(E_3\subset L_{\rm rad}\), so its normalized
cubic value belongs to \(N_3(4)^3\). Every local tame cube class is
therefore trivial. This is the received class-field method, using the
already printed complete field identification at its stated scope;
the first proof instead uses the arithmetic Anderson residue formula.
\end{proof}
'''
# Avoid the actual LuaLaTeX proof-sectioning failure observed at CP07.
src,heading_count=re.subn(r'\\paragraph\{([^{}]*)\}',lambda m:r'\par\medskip\noindent\textbf{'+m[1]+r'}\enspace',src)
new_labels=re.findall(r'\\label\{([^{}]+)\}',src)
assert len(new_labels)==len(set(new_labels))
old_labels=set()
for p in (A/'chapters').glob('*.tex'):
    old_labels.update(re.findall(r'\\label\{([^{}]+)\}',p.read_text()))
assert not old_labels.intersection(new_labels)
assert not (A/rel).exists();(A/rel).write_text(src)
body=A/'TOME_BODY.tex';s=body.read_text()
marker=r'\input{chapters/01au_harmonic_formal_obstruction.tex}'
assert s.count(marker)==1;body.write_text(s.replace(marker,r'\input{'+rel+'}\n'+marker,1))
stm={}
for m in re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary)\}.*?\\end\{\1\}',src,re.S):
    for label in [main,arithmetic]:
        if r'\label{'+label+'}' in m.group():stm[label]=m.group()
assert set(stm)=={main,arithmetic}
eh,events=load('CHECK_EVENTS.tsv');new_events=[]
def event(suffix,actor,kind,scope,record,labels=main):
    cid='C6-A-CUBIC-TAME-'+suffix
    assert not any(e['check_id']==cid for e in events)
    e=dict(statement_id=labels,date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,
           type=kind,outcome='PASS at the exact component/whole-theorem scope stated',scope=scope,record=record,check_id=cid)
    events.append(e);new_events.append(e)
event('SOURCE','inspect_attachments and cubic_tame_fresh','targeted proof check',
      'The original character construction is fully reconstructed in section2 of the514-line arithmetic note. After the character freeze, cubic_tame_fresh read the complete native three statements and standalone679–708,9630–9809, with definitions222–255 and9575–9614, plus bounded actual beta/CM/field/local-power interfaces. The226-line post-freeze kernel deduction covers the full product cube quotient and every R_D clause. This is source-exposed kernel work, not a whole-main independent freeze.',
      'records/work_in_progress/C6_remaining_arithmetic_occurrences.md; records/work_in_progress/C6_cubic_tame_kernel_postfreeze.tex')
event('CHARACTER-INDEPENDENT','cubic_tame_fresh','independent re-proof',
      'The374-line proof froze20:56:49UTC before native proof or source-aware assembly access, and covers every clause of native101.8. Shared input statements were continuous full beta identities, exact arithmetic E_n, semilinear law and actual compact G=NH. It derived the C3 beta table, root independence, precise exponent and negative arithmetic value, then full crossed descent with nonunique factorizations. The initial parent E_n transcription error was corrected as a statement-only input before freeze and remains disclosed. No whole-main kernel credit is assigned to this first procedure.',
      'records/work_in_progress/C6_cubic_tame_fresh.tex; records/work_in_progress/C6_cubic_tame_fresh_exposure.md')
event('MAIN-INDEPENDENT','harmonic_formal_fresh','independent re-proof',
      'A different same-model procedure froze the521-line whole-main derivation21:20:10UTC before the main/kernel target proofs. The complete checked character theorem, one fixed marking, dyadic pro-two structure, wild-three D-image theorem and actual CM gate were supplied as accepted interfaces. It derived surjective norm-one reduction, local cube-quotient isomorphisms, compact product quotients, explicit native-coordinate comparison and continuity, every whole-main kernel equality and all R_D restrictions. Prior harmonic/Fourier/CM statement exposure is disclosed; accepted component proofs receive no new independence.',
      'records/work_in_progress/C6_cubic_tame_main_independent.tex; records/work_in_progress/C6_cubic_tame_main_independent_exposure.md')
event('COMPARISON','cubic_tame_fresh and harmonic_formal_fresh','targeted proof check',
      'The complete281-line character/kernel comparison and later whole-main comparison reconcile all native clauses. The original374-line freeze and521-line whole-main freeze retain distinct scopes. Both kernel proofs use the same reduction/principal-cube/small-prime/product method, printed once. Retained refinements are explicit alpha_ell quotient coordinates, compact quotient topology, the direct inverse-pair associativity derivation and full semilinear cancellation. The short compact C3 homology specialization is post-comparison synthesis from existing01aa/01ao arguments, not a new deep independent proof. Frozen ^{,3} is a typographic comma for the cube subgroup; originals unchanged.',
      'records/work_in_progress/C6_cubic_tame_postfreeze_comparison.tex; records/work_in_progress/C6_cubic_tame_main_postfreeze_comparison.md; records/work_in_progress/C6_cubic_tame_main_lossless_additions.tex')
event('ROOT','root','targeted proof check',
      'Root read every line of the374-line character proof and283-line control before the20:58 rerun; subsequently read all448synthesis lines,226kernel-deduction lines,281comparison lines,521whole-main proof lines,191main-control lines and all93lossless-addition lines plus the entire main comparison. Root read source9575–9815 and663–715 directly, including the complete arithmetic-vanishing proof and all three tame statements/proofs. Re-derived the integral reduction/count, reference-root change, crossed descent, fixed orientation, local/global cube equivalence, actual CM-kernel comparison, explicit quotient topology and cellular matrix on the compact nontrivial deck line. All original source cells remain unchanged.',
      rel+'; records/work_in_progress/C6_cubic_tame_main_postfreeze_comparison.md')
event('CONTROLS','root, cubic_tame_fresh and harmonic_formal_fresh','computation or formal certificate',
      'The definition-based character controls were read and rerun by root at20:58UTC:234torus elements/11primes,6318beta triples,6444character pairs,234root changes,468semilinear cases,234arithmetic cases,54nonunique factorizations,324crossed products and8adverse cases. The new whole-main control was read and rerun once by root21:21:44UTC:12norm-one cube quotients,360integral lifts modp^2,552fixed-orientation comparisons,31104element product with384cubes and10368already-cubic-wild cases. Three adverse cases detect loss of wild-three, wrong dyadic level, and the wrong cube exponent. Finite controls do not establish actual Galois/GT membership or infinite continuity by sampling.',
      'code/c6_cubic_tame_fresh_controls.py; records/work_in_progress/C6_cubic_tame_fresh_controls.txt; code/c6_cubic_tame_main_independent_control.py; records/work_in_progress/C6_cubic_tame_main_root_control_output.json')
event('ARITHMETIC-ZERO','root','targeted proof check',
      'The whole native101.81 statement and complete received class-field proof at standalone9589–9614 were read. Root re-derived its two complete short deductions: c(h)=-ellrho_ell(h)=0 plus the simultaneous kernel, and actual arithmetic fixedness of E3⊂Lrad plus the previously proved class-field/cube-kernel identification. The older complete maximal-exponent-three field proof is cited, not copied. This native lemma adds no new independent main procedure.',
      rel,arithmetic)
for rid,(label,num) in native.items():
    r=by[rid]
    r.update(statement=stm[label],printed_label=label,status='proved',
             place='Chapter1; '+rel+'; '+r'\pageref{'+label+'}; pending scheduled CP08 build.',
             credited_to='Received arithmetic-quotient AI theorem/method; Anderson arithmetic input as stated by Furusho; existing integral CM, class-field and actual compact-product theorems; current separate character and whole-main reconstructions.',
             reason='Every native clause is explicitly proved. The three overlapping main/corollary occurrences share one strongest theorem; arithmetic vanishing has its two distinct short methods.',
             origin='Complete tame residue and actual-kernel deduction from accepted beta/CM interfaces.',
             statement_faithfulness='Complete literal statement and original definitions compared; native tame local cube-class map is preserved. All source_statement bytes unchanged.',
             formal_or_ai_check='Two separately frozen procedures have distinct declared scopes: complete character theorem and complete main assembly from the checked character theorem. Root/source/comparison/control scopes recorded separately.',
             human_expert_review='No human expert manuscript review claimed.',
             processing_state='Whole native occurrence integrated immediately after completed checks; no duplicate main proof.',
             publication_boundary='Exact constructed crossed cocycles and simultaneous kernels. No nonvanishing value, universal tame vanishing or equality of discrepancy-coordinate lists is asserted.')
    c=json.loads(r['checks'])
    applicable=[e for e in new_events if e['statement_id']==label]
    if label==arithmetic:applicable=[e for e in new_events if e['check_id'].endswith(('ROOT','ARITHMETIC-ZERO'))]
    c.setdefault('this_run',[]).extend(applicable)
    r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
save('INVENTORY.tsv',ih,inv);save('CHECK_EVENTS.tsv',eh,events)
lh,links=load('LIBRARY_LINKS.tsv')
for rid,(label,num) in native.items():
    assert not any(r['eid']==by[rid]['source_id'] for r in links)
    links.append(dict(eid=by[rid]['source_id'],library_number=num,tome='TOME_III_A',label=label,theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lh,links)
th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
ph,prov=load('PROVENANCE.tsv')
for label in [main,arithmetic]:
    tiers.append(dict(statement_id=label,tier='d',scope='Full current deduction from previously checked beta, actual CM and class-field interfaces. Human arithmetic Anderson input is used through Furusho p101, with original Anderson proof unread; no new primary-source reading is claimed.',evidence=rel+'; CHECK_EVENTS.tsv',recorded_at=now))
    prov.append(dict(statement=label,role='Complete native scope and distinct procedure/method credit',
                     names='Received arithmetic-quotient AI authors; Anderson as stated by Hidekazu Furusho; existing CM/class-field human inputs; cubic_tame_fresh, harmonic_formal_fresh and root',
                     sources='C5AArithmeticQuotient2026; C5AFurusho2003; existing canonical CM/class-field references',
                     locators='Standalone679–708,9575–9809; native101.8/50/62/81; Furusho Section2.3/Remark2.4 p101; exact internal component labels in chapter.',
                     new_and_whose='One complete character method plus one complete kernel method printed once. Separate character and whole-main freezes are credited only at their actual scopes. Direct associativity/cancellation, integral reduction, explicit quotient topology and compact finite-homology explanation retained. Arithmetic vanishing retains both Anderson and class-field deductions.',
                     read='Root complete source/derivation/program/comparison scopes in seven new CHECK events. Two frozen notes and all original programs retained unchanged; later comparison does not enlarge earlier independent scope.',
                     checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',checked_at=now))
save('HUMAN_ACCESS_TIERS.tsv',th,tiers);save('PROVENANCE.tsv',ph,prov)
bh,literature=load('LITERATURE.tsv')
for r in literature:
    if r['identifier'] in {'C5AArithmeticQuotient2026','C5AFurusho2003'}:
        r['where_used']+=' | '+rel+'.'
        if r['identifier']=='C5AFurusho2003':
            r['how_used']+=' | The arithmetic prime-index Anderson monomial at p101 gives exactly c_{ell,3}(h)=-ell rho_ell(h); integral roots are adjoined before reduction. The formal/crossed/CM deductions are separately proved.'
        else:
            r['how_used']+=' | Native101.8/50/62/81, source character, simultaneous-kernel and arithmetic class-field methods, with complete current proofs.'
save('LITERATURE.tsv',bh,literature)
note='\n## Cubic tame characters and full kernel integrated — '+now+'\n\nFour whole native occurrences101.8/50/62/81 are proved. The first three share one strongest complete theorem; the arithmetic-vanishing lemma retains both Anderson-character and actual class-field proofs. The product of native tame cube classes is preserved, and all closed-kernel equalities, the full global cube quotient, actual discrepancy comparison and R_D restrictions are proved. Both small coefficient factors are treated. Separate character and whole-main freezes retain their exact shared-interface/exposure limits; the common kernel method is printed once. All original native source cells remain unchanged. No universal vanishing of the remaining tame tests is claimed. Post-CP07 sources await the21:52UTC build.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md']:
    with p.open('a') as f:f.write(note)
with (A/'DECISIVE_STEPS.md').open('a') as f:
    f.write(r'''

## C6: exact cubic residues and the native simultaneous kernel

The arithmetic count uses multiplication index and coefficient prime \(\ell\) together: adjoining the \(\ell\)-th roots first makes every denominator factor reduce to one, and the numerator contains exactly \(n_\ell=(\ell-\chi_{-3}(\ell))/3\) surviving factors. The canonical exponent gives \(c_{\ell,3}(h)=-\ell\rho_\ell(h)\). Inverting both the reference root and the evaluated scalar preserves \(c\); holding the reference root fixed during conjugation instead gives the weight \(\lambda\bmod3\). The adverse root/sign/untwisted controls distinguish these operations. Compact descent uses the actual intersection \(N\cap H\), not uniqueness of factorization.

The local quotient is explicitly compared by \(\alpha_\ell([t])=\bar t^{n_\ell}\); it does not redefine the native \(d_{(3)}\). The norm-one condition removes the spurious nine roots in the split ambient unit group. Principal pro-\(\ell\) cube invertibility lifts the exact residue test; the level-four dyadic group and actual wild-three image account for the two omitted coefficients. Adverse product examples show that dropping either small-factor hypothesis gives a false global equivalence. The compact quotient-product homeomorphism proves continuity and the kernel assertions at all primes. Only kernels of the differently presented actual discrepancy maps are identified. The finite compact-homology line is obtained from the row \((\omega-1,\omega-1)\) and matrix \(\left(\begin{smallmatrix}1&1-z\\0&z\end{smallmatrix}\right)\), with deck-invariant puncture homology removed.
''')
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(collections.Counter(r['status'] for r in inv)),'checks':len(events),'links':len(links),'tiers':len(tiers),'provenance':len(prov),'headings_reformatted':heading_count,'chapter_lines':len(src.splitlines())},indent=2))
