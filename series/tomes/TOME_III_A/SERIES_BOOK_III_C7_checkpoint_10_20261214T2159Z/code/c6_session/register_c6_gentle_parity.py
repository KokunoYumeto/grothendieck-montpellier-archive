from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, hashlib, shutil, collections

B=Path('SERIES_BOOK_III_C6'); A=B/'TOME_III_A'; W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat()
rel='chapters/01i_general_kummer_parity.tex'
label='thm:aq-all-kummer-parity'; rid='A-d0904a6ac29346e5e3e7'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load(name):
    with (A/name).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def save(name,h,rows):
    with (A/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rows)
expected={
    A/rel:'b54bee36e8762fddeb79444662a88f4f68fb04cedad69fca78a73259c0c95057',
    W/'01i_general_kummer_parity_gentle_proposal.tex':'777ef86055b9b9da1d1f425c7ce1f73f8790b36d5eb0f36469f45086020b417b',
    W/'C6_gentle_parity_single_print_proposal.patch':'cf004010f4b560ae373b16a7ce9ee3dbd634c58a202bb7c25478a7119ca0e105',
    W/'C6_gentle_parity_postfreeze_comparison.tex':'a99fb2e0e47f984d581012719dacf5e4a1fb9c161b26675012f6af5437516481',
    W/'C6_gentle_parity_independent.tex':'4ca284007fd824e75a68dbc74403584f3ce770e9320421bb6341a28656de44dd',
    A/'code/c6_gentle_parity_independent_controls.py':'5f0433cb724fe872c836d436b4bb31696dd5345a7ec6c44da245da4f0f14f981',
    W/'C6_gentle_parity_fresh.tex':'22bf45f19c2787260069af6f618c02861ad0c325b168476592f9d08a9955a71c',
    A/'code/c6_gentle_parity_fresh_control.py':'03a39d7de9bb51d843b44d49e6e2e4e8f4fa586690009b75c7eb688778fa1aca',
}
for p,h in expected.items():assert sha(p)==h,p
ih,inv=load('INVENTORY.tsv'); by={r['row_id']:r for r in inv}
assert not by[rid]['status']
raw={r['row_id']:r['source_statement'] for r in inv}
old=(A/rel).read_text();src=(W/'01i_general_kummer_parity_gentle_proposal.tex').read_text()
# Preserve the distinct earlier proof components literally.
for start,end in [
    (r'\begin{lemma}[Symmetry in a cyclic cover;',r'\noindent\textbf{The positive peripheral condition.}'),
    (r'\noindent\textbf{The positive peripheral condition.}',r'\noindent\textbf{Arithmetic normalization for every positive integer.}'),
    (r'\noindent\textbf{Arithmetic normalization for every positive integer.}',r'\begin{theorem}[Integral Kummer parity'),
    (r'Let $\mathcal P$ be the set of rational primes,',None),
]:
    if start not in old:continue
    before=old[old.index(start):] if end is None else old[old.index(start):old.index(end,old.index(start))]
    assert before in src,start
oldlabs=set(re.findall(r'\\label\{([^{}]+)\}',old))
newlabs=re.findall(r'\\label\{([^{}]+)\}',src)
assert oldlabs<=set(newlabs) and len(newlabs)==len(set(newlabs))
assert src.count(r'\begin{theorem}')==1
src=src.replace('the full-group parity assertion, and the','the gentle-group parity assertion, and the',1)
marker='The classical human inputs and their conventions are specified below.'
addition=r'''The classical human inputs and their conventions are specified below.
The gentle extension is checked by a separate same-model reconstruction
of the whole assertion from the stated universal symmetry, peripheral
and arithmetic inputs, before access to its target proof. Its earlier
exposure to the proposed component strategy is declared; the shared
component proofs receive no new independence credit. The received and
reconstructed parity arguments use the same method, printed once here.'''
assert src.count(marker)==1;src=src.replace(marker,addition,1)
stmt=next(m.group() for m in re.finditer(r'\\begin\{theorem\}.*?\\end\{theorem\}',src,re.S) if r'\label{'+label+'}' in m.group())
eh,events=load('CHECK_EVENTS.tsv');new=[]
def event(suffix,actor,kind,scope,record):
    cid='C6-A-GENTLE-PARITY-'+suffix
    assert not any(e['check_id']==cid for e in events)
    e=dict(statement_id=label,date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,
           type=kind,outcome='PASS for the whole native gentle theorem, with the declared shared interfaces',scope=scope,record=record,check_id=cid)
    events.append(e);new.append(e)
event('SOURCE','harmonic_formal_fresh','targeted proof check',
      'Complete339-line source-exposed reconstruction: full gentle abelian action, crossed/inverse/conjugation laws, cyclic-cover transition, every positive d, and arithmetic multiplier calibration. A search had exposed the decisive parity fragment before this procedure; its filename fresh does not make it independent. Root and the comparator also read both entire indexed target proofs, LIBRARY_UNITS record380 and STACKS_INTEGRATION record1546. The original November character_sections.tex was unavailable and is not claimed read.',
      'records/work_in_progress/C6_gentle_parity_fresh.tex; records/work_in_progress/C6_gentle_parity_postfreeze_comparison.tex')
event('INDEPENDENT','cubic_tame_fresh','independent re-proof',
      'The278-line whole-theorem derivation froze21:17:39UTC before target-proof access. Accepted inputs were the universal cyclic reflection lemma, gentle peripheral preservation, actual arithmetic normalization and multiplier surjectivity. A prior strategy hint naming the first two components, and bounded previous component-proof exposure, are disclosed. The procedure derived the exact integral cover transition, full gentle coefficient action/crossed laws, evenness for every positive integer and the full-group parity calibration. No new independence is attributed to the accepted deep components.',
      'records/work_in_progress/C6_gentle_parity_independent.tex; records/work_in_progress/C6_gentle_parity_independent_exposure.md')
event('COMPARISON','cubic_tame_fresh','targeted proof check',
      'After freeze the worker read all339 source-exposed lines, all202 control lines, the complete outputs, all380 earlier canonical lines and the two exact indexed target proofs. The same reflection/cover-transition/calibration method is printed once. The entire universal symmetry proof, positive NS full-GT peripheral calculation, arithmetic normalization and joint-image suffix are literally preserved. The whole gentle theorem strengthens the existing full-GT theorem under one label and native alias; the subsequent joint-image domain expressly returns to full GT.',
      'records/work_in_progress/C6_gentle_parity_postfreeze_comparison.tex; records/work_in_progress/C6_gentle_parity_single_print_proposal.patch')
event('ROOT','root','targeted proof check',
      'Root read every line of both complete proofs and both programs before the21:18–21:19 reruns, and the entire native statements/proofs in the two indexed records. Root then read the complete223-line exact canonical diff and256-line post-freeze comparison, re-derived the conjugator membership and quotient in the full abelian action, the positive Schreier folding formula, the two fixed residues at2d, d=1 and actual multiplier-lift descent. Exact previous component retention was checked without claiming a second reading of every unchanged suffix. The original native source cells remain unchanged.',
      rel+'; records/work_in_progress/C6_gentle_parity_postfreeze_comparison.tex')
event('CONTROLS','root, cubic_tame_fresh and harmonic_formal_fresh','computation or formal certificate',
      'Root read both entire definitions-based programs and reran them once21:18–21:19UTC. Independent controls:324transitions,278basis images,352crossed products,60symmetric commutator words including24odd-fixed cases,6adverse cases. Source-exposed controls:132transitions,3816abelian actions,5022crossed products,37440reflection vectors with4680zero-sum cases,3adverse cases. These detect same-level parity failure, sign/transition mistakes and missing unit/index hypotheses; finite samples do not certify GT membership or the accepted universal and arithmetic theorems.',
      'code/c6_gentle_parity_independent_controls.py; records/work_in_progress/C6_gentle_parity_root_controls.txt; code/c6_gentle_parity_fresh_control.py; records/work_in_progress/C6_gentle_parity_source_root_control_output.json')
affected=[r for r in inv if r['printed_label']==label]+[by[rid]]
for r in affected:
    r.update(statement=stmt,printed_label=label,status='proved',
             place='Chapter1; '+rel+'; pending scheduled CP08 pagination.',
             reason='The strongest printed theorem covers every positive d and the whole gentle group in both signed conventions; the earlier full-GT occurrence is its restriction.',
             statement_faithfulness='Native whole gentle/full-GT domains compared explicitly. The exact pre-cleanup indexed statement and proof are retained as source, and every source_statement cell is unchanged.',
             formal_or_ai_check='Same-model separate whole-statement proof with declared strategy/component exposure; source-aware reconstruction, exact comparison, root derivation and two bounded program controls have separate recorded scopes.',
             human_expert_review='No human expert manuscript review claimed.',
             processing_state='Whole native scope integrated in the existing strongest theorem immediately after the completed checks.',
             publication_boundary='No equality between the integral gentle frame coordinate and the Ihara/NS coordinate is asserted; subsequent joint-image theorems remain on full GT.')
    if r['row_id']==rid:
        r.update(credited_to='Received GT_AFTER_H17 and arithmetic-quotient AI parity method; existing credited human Schreier, NS arithmetic and free-product inputs; current same-model whole-statement reconstruction.',
                 origin='Received AI theorem strengthened into the existing canonical representative.')
    c=json.loads(r['checks']);c.setdefault('this_run',[]).extend(new);r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
(A/rel).write_text(src);save('INVENTORY.tsv',ih,inv);save('CHECK_EVENTS.tsv',eh,events)
lh,links=load('LIBRARY_LINKS.tsv')
assert not any(r['eid']==by[rid]['source_id'] for r in links)
links.append(dict(eid=by[rid]['source_id'],library_number='152.254',tome='TOME_III_A',label=label,theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lh,links)
ph,prov=load('PROVENANCE.tsv')
prov.append(dict(statement=label,role='Full gentle domain and complete-method provenance',
                 names='Received GT_AFTER_H17 and arithmetic-quotient AI authors; existing credited human inputs; cubic_tame_fresh, harmonic_formal_fresh and root',
                 sources='C5AArithmeticQuotient2026; existing Ribes/Steinberg, Nakamura–Schneps and Furusho references at their stated scopes',
                 locators='Native152.254; complete indexed LIBRARY_UNITS record380 and STACKS_INTEGRATION record1546; existing chapter component locators.',
                 new_and_whose='One common parity method printed once, strengthened from full GT to gentle GT. Explicit continuous abelian action, cover folding for every multiple, both signed identities and arithmetic multiplier calibration retained.',
                 read='Complete frozen/source proofs and programs, two exact indexed target proofs, entire canonical diff and comparison, with actual exposure limits in five CHECK events.',
                 checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',checked_at=now))
save('PROVENANCE.tsv',ph,prov)
th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
for r in tiers:
    if r['statement_id']==label:
        r['scope']+=' | Current extension to all gentle GT is a complete deduction from the previously checked human/universal interfaces; no new primary-human-source reading claimed.'
        r['evidence']+=' | C6-A-GENTLE-PARITY-SOURCE/INDEPENDENT/COMPARISON/ROOT/CONTROLS.'
save('HUMAN_ACCESS_TIERS.tsv',th,tiers)
bh,lit=load('LITERATURE.tsv')
for r in lit:
    if r['identifier']=='C5AArithmeticQuotient2026':
        r['how_used']+=' | The earlier gentle parity method is retained in the strongest single printed theorem, including positive NS and opposite historical signs.'
        r['verification']+=' | Current complete indexed November gentle theorem/proof read in LIBRARY_UNITS record380 and STACKS_INTEGRATION record1546; unavailable original character_sections.tex not claimed read.'
save('LITERATURE.tsv',bh,lit)
note='\n## Whole gentle Kummer parity integrated — '+now+'\n\nNative152.254 is proved and strengthens the existing101.115 theorem in place. All positive integers and the whole gentle group are covered in both signed conventions; the one shared parity method is printed once. The complete universal symmetry proof, NS peripheral calculation, arithmetic normalization and joint-image suffix are preserved. A separate target-unseen whole-statement procedure has its exact shared-input/strategy exposure recorded; the second reconstruction is source-exposed. No integral frame/Ihara identification on gentle GT is asserted. Sources await scheduled CP08 pagination.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md']:
    with p.open('a') as f:f.write(note)
with (A/'DECISIVE_STEPS.md').open('a') as f:
    f.write(r'''

## C6: parity on the full gentle group

The unit index permutation sends only the zeroth positive Schreier generator back to index zero; all conjugating words lie in \(W_n\), so their abelian contributions vanish. This proves the integral crossed laws directly on \(G_0\). At cover degree \(2d\), reflection leaves exactly the fixed indices \(0,d\). The actual inclusion \(W_{2d}\to W_d\) adds their coefficients and gives \(\rho_d=-2\sum_{j=1}^{d-1}c_j\), including the empty sum at \(d=1\). Reflection at degree \(d\) alone does not suffice for even \(d\). An actual arithmetic lift with matching multiplier identifies the parity on every gentle element with the quadratic character; no density or pentagon hypothesis is needed. The unchanged joint-image suffix remains explicitly on full GT.
''')
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(json.dumps({'at':now,'counts':dict(collections.Counter(r['status'] for r in inv)),'checks':len(events),'links':len(links),'tiers':len(tiers),'provenance':len(prov),'chapter_lines':len(src.splitlines())},indent=2))
