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
assert collections.Counter(r['status'] for r in inv)=={'proved':279,'known, cited':27,'':10254}
row=next(r for r in inv if r['row_id']=='A-7b1685f51360c41d786d');assert not row['status']
label='prop-aq-cm-coinvariants-signs';rel='chapters/01bi_cm_coinvariants_signs.tex';assert not(A/rel).exists()
s=(W/'C6_cm_coinvariants_signs_source.tex').read_text();s=s[s.index('The following already established'):]
s='\\section{Coinvariants and signs of the integral CM torus}\n\\label{sec:c6-cm-coinvariants}\n\n'+s
s=s.replace('\\begin{proposition}[Full native coinvariant-and-sign assertion]','\\begin{proposition}[Catalogue 101.92; integral coinvariants and signs]\n\\label{'+label+'}',1)
for k,name in [('1','self-paired'),('2','paired'),('3','identification')]:
 marker='\\tag{'+k+'}';pos=s.index(marker);start=s.rfind('\\[',0,pos);end=s.index('\\]',pos)
 middle=s[start+2:end].replace(marker,'\\label{eq:c6cm-signs-'+name+'}')
 assert '\\]' not in middle and '\\[' not in middle
 s=s[:start]+'\\begin{equation}'+middle+'\\end{equation}'+s[end+2:]
s=s.replace('shows that (1) takes','shows that \\eqref{eq:c6cm-signs-self-paired} takes').replace('(2) again takes','\\eqref{eq:c6cm-signs-paired} again takes').replace('characters in (3)','characters in \\eqref{eq:c6cm-signs-identification}')
s+=r'''

\paragraph{Method and classical interface.}
The complete argument retains the received arithmetic-quotient method
\cite{C5AArithmeticQuotient2026}, with the integral normalizations and
the indexed \(p=3\) case made explicit. The cyclic Hilbert--90 step is
the classical theorem accessed in
\cite[II, Proposition 1.22 and Corollary 1.23, p.~67]{MilneCFT};
its Galois-algebra and principal-unit forms are proved here.
The established compact-cover, normalizer and companion components
retain the source credits at their earlier proofs.
The catalogue locator is
\url{https://kokunoyumeto.github.io/results-library/c/0101/2/index.html#e-vol-i-a-tower-papers-prop-aq-cm-coinvariants-signs}.
'''
stmt=re.search(r'\\begin\{proposition\}.*?\\end\{proposition\}',s,re.S).group()
eh,events=load('CHECK_EVENTS.tsv');new=[]
data=[('SOURCE','cubic_tame_fresh','targeted proof check','Whole indexed1363 and original10473–10586 read; complete482-line derivation establishes Delta isomorphism, fixed subgroup, exact torsion image and ranks, specified a/b order, both actual N pullbacks and inclusion for R_quad at every odd prime. Uses only accepted01h/01w/01aa interfaces; neither native1300 nor1360 is promoted.'),('ROOT','root','targeted proof check','Root read every482 derivation line,102-line scope note,268-line program, entire original10473–10586, and exact canonical component statements/formulas. Re-derived cyclic Galois-algebra Hilbert90, principal norm lifting, all logarithmic torsion/rank arguments, final Frobenius and reciprocal transitions, odd Teichmueller projection, companion pullback and necessary cubic p3 step.'),('COMPUTATION','root; cubic_tame_fresh','computation rerun','Root executed the full268-line definition-based program once at00:11:33.717044UTC. All12 output lines byte-identical to worker SHA6134463de276e1c0bcf386a971c590d9b1d5132d9e68a2369dd223cd2eb10d9d; program SHA858face3c0e58cfc76df7a330cb511f3e566a6c4a28374ad7c41d30435fa4e9c. Actual mod8 rings p3/p7 give four Delta classes; p7 exact cubic-factor norm agrees with both characters; sign orbits p3,7,17,31; either single-character condition fails adversely. Infinite ranks and GT pullbacks rely on the complete proof, not finite models.')]
for suffix,who,typ,scope in data:
 cid='C6-A-CM-COINVARIANTS-'+suffix;assert not any(e['check_id']==cid for e in events)
 e=dict(statement_id=label,date=now,who=actor+who,type=typ,outcome='PASS: whole integral coinvariants, signs and actual pullbacks',scope=scope,record=rel+'; records/work_in_progress/C6_cm_coinvariants_signs_source_note.md; code/c6_cm_coinvariants_signs_source_controls.py; records/work_in_progress/C6_cm_coinvariants_signs_source_controls_root.txt',check_id=cid);events.append(e);new.append(e)
row.update(statement=stmt,printed_label=label,status='proved',place='Chapter1; '+rel+'; post-CP11 capture, awaiting next scheduled pagination.',credited_to='Received arithmetic-quotient AI authors; classical Hilbert90 through Milne; existing compact-cover/normalizer/companion authors; cubic_tame_fresh and root for full derivation and controls.',reason='Every native integral, torsion, rank, specified-character and actual subgroup clause is proved.',origin='Same received Galois-algebra/Hilbert90/logarithm method, expanded with exact character transitions and p3 cubic step.',statement_faithfulness='Full whole native preserved, including exact Tor(P) equality, ordered a/b correspondence and actual h_p(R_quad) inclusion for all odd primes.',formal_or_ai_check='Two whole source-aware checks and one root exact-control rerun.',human_expert_review='No human expert review claimed.',processing_state='Whole native proposition checked and printed.',publication_boundary='Actual upper inclusion only; no arithmetic scalar-image equality, simultaneous-normalization theorem or pending native1300 assumed.')
c=json.loads(row['checks']);c.setdefault('this_run',[]).extend(new);row['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
lh,links=load('LIBRARY_LINKS.tsv');assert not any(r['eid']==row['source_id'] for r in links);links.append(dict(eid=row['source_id'],library_number='101.92',tome='TOME_III_A',label=label,theorem_number='',page=''))
ph,prov=load('PROVENANCE.tsv')
for names,sources,locators,credit,read in [('Received arithmetic-quotient and accepted component AI authors; cubic_tame_fresh and root','C5AArithmeticQuotient2026; C5AQuadraticCrossCups2026','Native101.92,indexed1363,original10473–10586; accepted01h,01w,01aa','Whole source method expanded; exact all-prime character assembly, no new main independence or actual image equality.','Complete source and482-line derivation,102-line scope note,268-line control and exact accepted interfaces read by root.'),('Hilbert; Emmy Noether; James S. Milne','MilneCFT','II Proposition1.22 and Corollary1.23,p67','Classical cyclic Hilbert90 interface; product-algebra and principal-unit refinements proved here.','Reuse actual root complete printed66–67 text and proof reading recorded with native101.46; no additional source-image or whole-book review claim.')]:
 prov.append(dict(statement=label,role='idea',names=names,sources=sources,locators=locators,new_and_whose=credit,read=read,checked_by=actor+'root',checked_at=now))
th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
for tier,scope in [('d','Whole integral coinvariant and actual pullback assembly explicitly proved; exact existing component inputs preserved.'),('b','Classical Hilbert90 interface at already read Milne II1.22–1.23,p67; no whole native human-source attribution.')]:tiers.append(dict(statement_id=label,tier=tier,scope=scope,evidence=rel+'; C6-A-CM-COINVARIANTS-SOURCE/ROOT/COMPUTATION',recorded_at=now))
bih,lit=load('LITERATURE.tsv');m=next(r for r in lit if r['identifier']=='MilneCFT');m['where_used']+=' | '+rel;m['how_used']+=' | Cyclic Hilbert90 orientation; full product-algebra and principal-unit proof supplied in native101.92.'
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
(A/rel).write_text(s);p=A/'TOME_BODY.tex';body=p.read_text();needle='\\input{chapters/01bg_cm_stickelberger.tex}';assert body.count(needle)==1;p.write_text(body.replace(needle,needle+'\n\\input{'+rel+'}'))
for n,h,rs in [('INVENTORY.tsv',ih,inv),('CHECK_EVENTS.tsv',eh,events),('LIBRARY_LINKS.tsv',lh,links),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers),('LITERATURE.tsv',bih,lit)]:save(n,h,rs)
old='279proved,27known/cited,10254blank/unprocessed;560checks,269human-access,375provenance,166links,90literature and67sourcefindings';head='280proved,27known/cited,10253blank/unprocessed;563checks,271human-access,377provenance,167links,90literature and67sourcefindings'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
 t=p.read_text();assert old in t;p.write_text(t.replace(old,head,1).replace('decided125whole native occurrences','decided126whole native occurrences',1))
msg='\n## Whole integral coinvariant and sign proposition — '+now+'\n\nNative101.92 proved and printed01bi, including all torsion/ranks, exact ordered characters, actual pullbacks and R_quad inclusion at p3 via the accepted cubic equality. Whole source/root derivations checked; one root exact rerun identical. Three checks,one link,two provenance/tier rows; source_statement unchanged. Neither pending native1300 nor1360 assumed/promoted. Post-CP11 capture; next scheduled pagination includes it.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
 with p.open('a') as f:f.write(msg)
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(now,dict(collections.Counter(r['status'] for r in inv)),len(events),len(links),len(prov),len(tiers))
