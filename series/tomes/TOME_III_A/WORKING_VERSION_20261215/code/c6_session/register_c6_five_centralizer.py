from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,collections,shutil
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat();actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '
def load(n):
    with(A/n).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
    with(A/n).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
ih,inv=load('INVENTORY.tsv');raw={r['row_id']:r['source_statement'] for r in inv}
assert collections.Counter(r['status'] for r in inv)=={'proved':272,'known, cited':27,'':10261}
row=next(r for r in inv if r['row_id']=='A-b236807c1705581c5a79');assert not row['status']
label='lem-aq-five-centralizer';rel='chapters/01bb_five_centralizer.tex';assert not(A/rel).exists()
proof=(W/'C6_five_centralizer_source_proposal.tex').read_text();assert len(proof.splitlines())==162
proof=proof.replace('\\subsection{The order-five symplectic centralizer over every coefficient ring}',
 '\\section{The order-five symplectic centralizer over every coefficient ring}\n\\label{sec:c6five-centralizer}')
stmt=re.search(r'\\begin\{lemma\}.*?\\end\{lemma\}',proof,re.S).group()
eh,events=load('CHECK_EVENTS.tsv');new=[]
for suffix,who,typ,scope in [
 ('SOURCE','harmonic_formal_fresh','targeted proof check','Read whole immutable native statement/indexed1339 statement and proof, source7905–7910 definitions and7981–8013 matrix/full proof. Two incidental earlier windows are disclosed in the77-line exposure note; no later1342 main-proof read. Re-derived every arbitrary-commutative-ring clause using the unimodular cyclic basis, monic polynomial division, integral transvection identities and adjoint. Same received method, expanded integrally; no independent main or new-method claim.'),
 ('ROOT','root','targeted proof check','Read whole native/indexed1339 statement and proof, actual source J/transvection/C definitions and entire source centralizer proof, all162 proposed proof lines and77-line exposure note. Re-derived the product matrix, unimodular cyclic basis, Phi5(-C), monic-quotient injectivity, complete End centralizer and exact norm-one Sp centralizer for every commutative ring. No field, reducedness, torsion-free or 2/5-invertibility hypothesis is introduced.'),
 ('COMPUTATION','root; harmonic_formal_fresh','computation rerun','Root read all91 control lines and executed once; output byte-identical to worker original PASS (SHA256c37f253a3994928cf909bdbb1321d1300b5dfd373c12388b147da694c477c81c). Exact integer identities for all four defined transvections, ordered C, cyclic basis, cyclotomic relation, fifth power, adjoint and sign-sensitive adverse Phi5(C). No finite-ring sampling. All-ring conclusion follows from the mathematical cyclic-basis proof, not the test.')
]:
    cid='C6-A-FIVE-CENTRALIZER-'+suffix;assert not any(e['check_id']==cid for e in events)
    e=dict(statement_id=label,date=now,who=actor+who,type=typ,outcome='PASS: whole native centralizer over every commutative ring',scope=scope,record=rel+'; records/work_in_progress/C6_five_centralizer_source_exposure.md; code/C6_five_centralizer_source_control.py',check_id=cid)
    events.append(e);new.append(e)
row.update(statement=stmt,printed_label=label,status='proved',place='Chapter1; '+rel+'; post-CP10-capture, awaiting next scheduled pagination.',
 credited_to='Received arithmetic-quotient AI authors: cyclic-basis and adjoint method. C6 harmonic_formal_fresh and root: full integral source-aware reconstruction, proof check and exact matrix controls.',
 reason='The entire endomorphism algebra and exact symplectic norm-one centralizer are proved over every commutative coefficient ring.',
 origin='Same received cyclic-module method, with all monic/integral and invertibility details made explicit; no new whole-method or priority claim.',
 statement_faithfulness='Every commutative ring R, including2,5,zero divisors and nilpotents; exact zeta5→−C and conjugation involution. Immutable source_statement unchanged.',
 formal_or_ai_check='Two complete source-aware checks plus one root rerun of the exact integer-matrix control; no main-theorem independence claimed.',
 human_expert_review='No human expert manuscript review claimed.',processing_state='Whole native lemma checked and printed immediately.',
 publication_boundary='R[zeta5] means the base-changed monic cyclotomic algebra, not a selected root in R. No field or semisimplicity assumption.')
checks=json.loads(row['checks']);checks.setdefault('this_run',[]).extend(new);row['checks']=json.dumps(checks,ensure_ascii=False,separators=(',',':'))
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
lh,links=load('LIBRARY_LINKS.tsv');assert not any(r['eid']==row['source_id'] for r in links)
links.append(dict(eid=row['source_id'],library_number='101.57',tome='TOME_III_A',label=label,theorem_number='',page=''))
ph,prov=load('PROVENANCE.tsv');prov.append(dict(statement=label,role='idea',names='Received arithmetic-quotient AI authors; C6 harmonic_formal_fresh and root',sources='C5AArithmeticQuotient2026',locators='Native101.57;indexed1339;standalone7981–8013;current01bb',new_and_whose='Same unimodular cyclic-basis/adjoint argument, fully expanded for arbitrary coefficient rings. No external priority or distinct strategy claim.',read='Complete native source and162-line expansion checked by two source-aware readers; exact exposure retained.',checked_by=actor+'root and harmonic_formal_fresh',checked_at=now))
th,tiers=load('HUMAN_ACCESS_TIERS.tsv');tiers.append(dict(statement_id=label,tier='d',scope='Specific received-AI matrix lemma proved directly by elementary integral algebra. No new human-paper or human-proof reading claimed; same source cyclic-basis method retained.',evidence=rel+'; C6-A-FIVE-CENTRALIZER-SOURCE/ROOT/COMPUTATION',recorded_at=now))
(A/rel).write_text(proof);p=A/'TOME_BODY.tex';s=p.read_text();needle='\\input{chapters/01ba_fifth_cm_intersections.tex}';assert s.count(needle)==1;p.write_text(s.replace(needle,needle+'\n\\input{'+rel+'}'))
for n,h,rs in [('INVENTORY.tsv',ih,inv),('CHECK_EVENTS.tsv',eh,events),('LIBRARY_LINKS.tsv',lh,links),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers)]:save(n,h,rs)
msg='\n## Complete order-five centralizer — '+now+'\n\nNative101.57 is proved in01bb over every commutative coefficient ring. The integral unimodular cyclic basis gives the whole algebra R[C]=R[Z]/Phi5(Z), Z→−C, and the symplectic adjoint gives exactly the norm-one subgroup. No division by2/5, semisimplicity or reducedness is used. Two source-aware whole-lemma checks and one exact integer-control rerun pass. Same received method retained, not a new independent main. One native row,threechecks,onelink,oneprovenance andonetier added; no auxiliary row. This is after the CP10 compiled capture and awaits the next scheduled pagination.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
    with p.open('a') as f:f.write(msg)
old='272proved,27known/cited,10261blank/unprocessed;536checks,257human-access,358provenance,159links,85literature';newhead='273proved,27known/cited,10260blank/unprocessed;539checks,258human-access,359provenance,160links,85literature'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
    s=p.read_text();assert old in s;s=s.replace(old,newhead,1).replace('decided118whole native occurrences','decided119whole native occurrences',1)
    s=s.replace('85literature and48sourcefindings','85literature and57sourcefindings',1)
    p.write_text(s)
target=A/'code/c6_session'/Path(__file__).name
if Path(__file__).resolve()!=target.resolve():shutil.copy2(__file__,target)
print(json.dumps(dict(at=now,counts=dict(collections.Counter(r['status'] for r in inv)),checks=len(events),links=len(links),provenance=len(prov),tiers=len(tiers)),indent=2))
