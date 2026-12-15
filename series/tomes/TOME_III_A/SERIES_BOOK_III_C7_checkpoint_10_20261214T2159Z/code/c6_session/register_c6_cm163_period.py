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
assert collections.Counter(r['status'] for r in inv)=={'proved':275,'known, cited':27,'':10258}
row=next(r for r in inv if r['row_id']=='A-1d6c5fb9e7c339d52ff0');assert not row['status']
label='lem-aq-cm-163-period-squares';rel='chapters/01bh_cm163_period_squares.tex';assert not(A/rel).exists()
s=(W/'C6_cm163_period_squares_source.tex').read_text()
start=s.index('\\noindent\\textbf{Source-aware scope.}');end=s.index('Let \\(\\zeta\\)',start)
s=s[:start]+s[end:]
start=s.index('The exact assertion is');end=s.index('\\subsection{The three real periods}',start)
s=s[:start]+r'''\begin{lemma}[Catalogue 101.108; exact real-unit period squares]
\label{lem-aq-cm-163-period-squares}
For \(i\in\mathbb Z/3\), one has the identity of real units
\begin{equation}\label{eq-aq-cm-163-period-square}
 \prod_{j=0}^{26}(\zeta^{2^i8^j}+\zeta^{-2^i8^j})
                         =-(5+\vartheta_{i+1})^2.
\end{equation}
\end{lemma}

\begin{proof}
'''+s[end:]
s=s[:s.index('\\subsection{Actual exact-control scope}')]+r'''\end{proof}

\paragraph{Proof method and source.}
The integer coefficient certificate is the received
arithmetic-quotient method \cite{C5AArithmeticQuotient2026}.
The complete residue lists, multiplication tables and all coefficients
were regenerated from their definitions in exact integer arithmetic.
The displayed recurrence and its complete coefficient identity are
the certificate; no numerical embedding or CM-image theorem is used.
The square roots \(5+\vartheta_{i+1}\) are established here as
units of the full real field.  Membership in its circular-unit
subgroup is not an additional conclusion of the lemma.
The catalogue locator is
\url{https://kokunoyumeto.github.io/results-library/c/0101/2/index.html#e-vol-i-a-tower-papers-lem-aq-cm-163-period-squares}.
'''
stmt=re.search(r'\\begin\{lemma\}.*?\\end\{lemma\}',s,re.S).group()
eh,events=load('CHECK_EVENTS.tsv');new=[]
for suffix,who,typ,scope in [
 ('SOURCE','inspect_attachments','targeted proof check','Whole native/indexed1372, original11617–11713 and complete source method read;205-line expansion rederives residue orders, modulo-three indices, three period tables, exact product recurrence/certificate and full real-unit assertions. Complete source-aware scope, no new main independence or CM-image conclusion.'),
 ('ROOT','root','targeted proof check','Root read all205 proof lines, full scope note and entire original statement/proof; re-derived every group-ring/counting/unit step. The coset counts determine every coefficient and the exactPhi163 multiple kills the difference; unit inverse and field-of-definition claims checked. Same received method, not a distinct whole proof strategy.'),
 ('COMPUTATION','root; inspect_attachments','computation rerun','Root read all168 definition-based program lines and executed once at23:58:54.828836UTC. All mathematical JSON data match worker original exactly; only actual execution time differs. All three163-coefficient certificates equal823443Phi163. ProgramSHAd674ae79aa0c016c5e87b739f255851d87b6302b5376990a21076de7a0315762;rootfulloutputSHA71fdb241da3cce7dadda98763fad869ae0ab8f70d5637cf536df755b18862409. Integer coefficient arithmetic, no floating approximations or actual CM-image inference.')]:
 cid='C6-A-CM163-PERIOD-'+suffix;assert not any(e['check_id']==cid for e in events)
 e=dict(statement_id=label,date=now,who=actor+who,type=typ,outcome='PASS: whole real-unit square identity for all three indices',scope=scope,record=rel+'; records/work_in_progress/C6_cm163_period_squares_source.md; code/C6_cm163_period_control.py; records/work_in_progress/C6_cm163_period_control_root.json',check_id=cid);events.append(e);new.append(e)
row.update(statement=stmt,printed_label=label,status='proved',place='Chapter1; '+rel+'; awaiting scheduled CP11 pagination.',credited_to='Received arithmetic-quotient AI authors; inspect_attachments and root: full source-aware rederivation and fresh exact integer execution.',reason='Complete three-index real-unit identity proved with exact integral polynomial certificate.',origin='Same received residue-counting and coefficient-recursion method retained; explicit inverse expands the unit check. No new priority or independent main claim.',statement_faithfulness='Every native index and exact i+1 shift retained; full real-unit assertion proved. No circular-unit membership of the square roots is added.',formal_or_ai_check='Two whole source-aware checks and one definition-based exact-control root rerun.',human_expert_review='No human expert review claimed.',processing_state='Whole native lemma checked and printed immediately.',publication_boundary='Exact finite cyclotomic unit identity only; no CM arithmetic image or circular-unit saturation conclusion.')
c=json.loads(row['checks']);c.setdefault('this_run',[]).extend(new);row['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
lh,links=load('LIBRARY_LINKS.tsv');assert not any(r['eid']==row['source_id'] for r in links);links.append(dict(eid=row['source_id'],library_number='101.108',tome='TOME_III_A',label=label,theorem_number='',page=''))
ph,prov=load('PROVENANCE.tsv');prov.append(dict(statement=label,role='idea',names='Received arithmetic-quotient AI authors; C6 inspect_attachments and root',sources='C5AArithmeticQuotient2026',locators='Native101.108;indexed1372;original11617–11713',new_and_whose='Same complete integer-certificate method retained; actual coefficient regeneration and explicit integral inverse. No new human or external priority claim.',read='Entire source and205-line reconstruction read and checked; all168 control lines read by root.',checked_by=actor+'root and inspect_attachments',checked_at=now))
th,tiers=load('HUMAN_ACCESS_TIERS.tsv');tiers.append(dict(statement_id=label,tier='d',scope='Specific received finite cyclotomic identity proved from exact definitions and unit inverse; no new human-source theorem imported.',evidence=rel+'; C6-A-CM163-PERIOD-SOURCE/ROOT/COMPUTATION',recorded_at=now))
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
(A/rel).write_text(s);p=A/'TOME_BODY.tex';body=p.read_text();needle='\\input{chapters/01bd_five_periodic_frame.tex}';assert body.count(needle)==1;p.write_text(body.replace(needle,needle+'\n\\input{'+rel+'}'))
for n,h,rs in [('INVENTORY.tsv',ih,inv),('CHECK_EVENTS.tsv',eh,events),('LIBRARY_LINKS.tsv',lh,links),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers)]:save(n,h,rs)
old='275proved,27known/cited,10258blank/unprocessed;548checks,262human-access,367provenance,162links,89literature and67sourcefindings';newhead='276proved,27known/cited,10257blank/unprocessed;551checks,263human-access,368provenance,163links,89literature and67sourcefindings'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
 t=p.read_text();assert old in t;p.write_text(t.replace(old,newhead,1).replace('decided121whole native occurrences','decided122whole native occurrences',1))
msg='\n## Complete conductor163 period squares — '+now+'\n\nNative101.108 is proved and printed in01bh. Every i modulo3, the exact period shift and the full real-unit assertion are checked. Source integer method retained, fresh definition-based full coefficient execution/root rerun agree; allthree differences are823443Phi163. One native,threechecks,onelink,oneprovenance/tier; source_statement unchanged. No CM-image or circular-unit membership conclusion for the square roots is inferred. Scheduled pagination remains CP11at00:07UTC.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
 with p.open('a') as f:f.write(msg)
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(now,dict(collections.Counter(r['status'] for r in inv)),len(events),len(links),len(prov),len(tiers))
