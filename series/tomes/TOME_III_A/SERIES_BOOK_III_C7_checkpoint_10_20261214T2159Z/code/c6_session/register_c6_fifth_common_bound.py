from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,collections,shutil

B=Path('SERIES_BOOK_III_C6'); A=B/'TOME_III_A'; W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat()
rid='A-a72424a26cc41af77626'; label='lem-aq-fifth-cm-common-bound'
rel='chapters/01ai_radical_cm_intersection.tex'
def load(n):
    with (A/n).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
    with (A/n).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
ih,inv=load('INVENTORY.tsv'); row=next(r for r in inv if r['row_id']==rid)
assert not row['status']; raw={r['row_id']:r['source_statement'] for r in inv}
proof=(W/'C6_fifth_common_bound_root.tex').read_text()
for p in (A/'chapters').glob('*.tex'):
    assert r'\label{'+label+'}' not in p.read_text(),p
stmt=re.search(r'\\begin\{lemma\}.*?\\end\{lemma\}',proof,re.S).group()
eh,events=load('CHECK_EVENTS.tsv');new=[]
for suffix,actor,typ,scope in [
('ROOT','root','targeted proof check',
 'Read the entire immutable native statement, complete indexed record1344 statement/proof, available standalone definitions8304–8344 and complete lemma/proof8394–8443, and the complete related printed quadratic/quadratic proposition992–1040. Re-derived all steps for the full profinite groups: E/Q Galois, Qab contained in E, compact AB=G, central Z, C2×C4 quotient, normal forms and exact central commutator order≤2, closed derived subgroup and its fixed field, both actual abelian lower-field inclusions, and nontriviality of the real quartic radical over Qab. Wrote the full102-line proof. Same source method; no computation or independent-main claim.'),
('SOURCE','cubic_tame_fresh','used and rechecked in this run',
 'Read all102 lines of the complete root proof and complete indexed record1344 statement/proof/metadata; independently re-derived each displayed group and field step in a source-aware comparison. Confirmed compact AB, central intersection, the C2×C4 quotient and closed derived group of order≤2, exact fixed field Qab, and the specialized lower quadratic field with nonnormal-real-quartic obstruction. No mathematical correction. Does not certify the remaining fifth-CM main theorem, finite Jacobian levels, or new human-source reading.')
]:
    cid='C6-A-FIFTH-COMMON-BOUND-'+suffix
    assert not any(x['check_id']==cid for x in events)
    ev=dict(statement_id=label,date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,
            type=typ,outcome='PASS: whole native common-bound lemma and exact specialized equality',
            scope=scope,record=rel+'; records/work_in_progress/C6_fifth_common_bound_root.md',check_id=cid)
    events.append(ev);new.append(ev)
row.update(statement=stmt,printed_label=label,status='proved',
    place='Chapter1; '+rel+'; post-CP09 source capture; pending scheduled CP10 pagination.',
    credited_to='Received arithmetic-quotient AI authors; root complete source-aware derivation; cubic_tame_fresh complete recheck.',
    reason='Every native clause follows from the full profinite central-commutator argument and actual lower-field inclusions, printed in full.',
    origin='Received AI result and class-two Galois method; same-method complete reconstruction.',
    statement_faithfulness='Exact whole native scope; every independent quadratic/cyclic-quartic pair, complete abelian closures, and the specialized exact quadratic field. source_statement unchanged.',
    formal_or_ai_check='Two actual source-aware complete proof checks; no required computation or whole-main independent procedure is claimed.',
    human_expert_review='No human expert manuscript review claimed.',
    processing_state='Whole native lemma checked and printed immediately; larger fifth-CM main remains unprocessed.',
    publication_boundary='No claim here about J5[8], J5[3], the full fifth-division group, other pair intersections, or independence of all three quadratic fields.')
check=json.loads(row['checks']);check.setdefault('this_run',[]).extend(new)
row['checks']=json.dumps(check,ensure_ascii=False,separators=(',',':'))
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
with (A/rel).open('a') as f:f.write('\n'+proof)
save('INVENTORY.tsv',ih,inv);save('CHECK_EVENTS.tsv',eh,events)
lh,links=load('LIBRARY_LINKS.tsv');assert not any(x['eid']==row['source_id'] for x in links)
links.append(dict(eid=row['source_id'],library_number='101.48',tome='TOME_III_A',label=label,theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lh,links)
ph,prov=load('PROVENANCE.tsv')
prov.append(dict(statement=label,role='Complete native quadratic--quartic common-field bound',
    names='Received arithmetic-quotient AI authors; root and cubic_tame_fresh',
    sources='C5AArithmeticQuotient2026',locators='Native101.48; full indexed record1344; available standalone8394–8443.',
    new_and_whose='Same class-two Galois method as the received proof; compactness, closed derived subgroup and actual lower fields explicit. No new independent whole-main or human-source claim.',
    read='Root: whole native/index proof, exact standalone context/proof and related canonical proposition. cubic_tame_fresh: complete indexed proof and all102 proposed proof lines.',
    checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root and cubic_tame_fresh',
    checked_at=now))
save('PROVENANCE.tsv',ph,prov)
th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
tiers.append(dict(statement_id=label,tier='d',
    scope='Complete elementary Galois deduction and direct quartic-field calculation, checked source-aware by two same-model workers. No new human-source reading or expert review.',
    evidence=rel+'; C6-A-FIFTH-COMMON-BOUND-ROOT/SOURCE',recorded_at=now))
save('HUMAN_ACCESS_TIERS.tsv',th,tiers)
msg='\n## Complete quadratic--quartic common-field lemma — '+now+'\n\nNative101.48 is proved in full in01ai. For independent quadratic K and cyclicquartic F, the complete intersection of their abelian closures has degree≤2 over Qab: its Galois derived group is generated by one central commutator of order≤2. The specialized intersection for Q(i) and Q(zeta5) is exactly Qab(5^(1/4)), with the nontrivial lower field established directly. Both root and cubic_tame_fresh read and re-derived the entire proof; two source-aware events, one provenance/tier and one link are added. No auxiliary row or computation. The whole fifth-CM theorem and finite Jacobian gates remain blank. This source integration is after CP09 capture22:39:41UTC; the running CP09 PDFs cover the268proved/524check source state, while live sources now have269proved/526checks. No build restart is requested; the new link awaits CP10 pagination.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
    with p.open('a') as f:f.write(msg)
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
    s=p.read_text().replace('268proved,27known/cited,10265blank/unprocessed;524checks,249human-access,349provenance,155links',
                           '269proved,27known/cited,10264blank/unprocessed;526checks,250human-access,350provenance,156links',1)
    s=s.replace('decided114whole native occurrences','decided115whole native occurrences',1)
    s=s.replace('Fifth-CM finite-level/intersection work is in progress with a complete elementary common-bound draft retained.',
                'Fifth-CM finite-level/intersection work is in progress; the whole common-bound lemma is integrated after the CP09 PDF cutoff.',1)
    p.write_text(s)
p=W/'C6_fifth_common_bound_root.md';s=p.read_text()
s=s.replace('The proposal remains WIP until its complete proof is printed and its native decision/check is recorded.',
            'The complete proof was printed in01ai and the native decision/two source-aware checks were recorded at '+now+', after the CP09 source capture.')
s+='\nThe second source-aware reader, cubic_tame_fresh, read all102 proof lines and the complete indexed record1344, re-derived every group/field step, and found no correction. Its scope does not extend to the other fifth-CM assertions.\n'
p.write_text(s)
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(json.dumps(dict(at=now,counts=dict(collections.Counter(r['status'] for r in inv)),checks=len(events),links=len(links),provenance=len(prov),tiers=len(tiers)),indent=2))
