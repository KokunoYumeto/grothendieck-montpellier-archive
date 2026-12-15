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
assert collections.Counter(r['status'] for r in inv)=={'proved':277,'known, cited':27,'':10256}
row=next(r for r in inv if r['row_id']=='A-a1c48d43dcf0d1ee1475');assert not row['status']
label='prop-aq-cm-integral-reflex';rel='chapters/01bf_cm_integral_reflex.tex';assert not(A/rel).exists()
s=(W/'C6_cm_integral_reflex_source.tex').read_text();s=s[s.index('Let \\(p\\) be an odd prime'):]
s='\\section{The integral reflex-norm criterion}\n\\label{sec:c6-integral-reflex}\n\n'+s
s=s.replace('\\begin{proposition}[Full native integral reflex-norm assertion]','\\begin{proposition}[Catalogue 101.46; the integral reflex-norm criterion]\n\\label{'+label+'}',1)
s=s.replace('\\noindent\\textbf{Bounded comparison and controls.}','\\noindent\\textbf{Method and bounded verification.}',1)
s+=r'''

The Hilbert--90 field step is classical: see
\cite[II, Proposition 1.22 and Corollary 1.23, p.~67]{MilneCFT}.
The factorwise principal-unit normalization, including exchanged
factors and the first layer at two, is proved explicitly above.
The received integral-operator argument is credited to
\cite{C5AArithmeticQuotient2026}; the finite-quotient expansion
retains its method and asserts no actual arithmetic-image theorem.
The catalogue locator is
\url{https://kokunoyumeto.github.io/results-library/c/0101/index.html#e-vol-i-a-tower-papers-prop-aq-cm-integral-reflex}.
'''
stmt=re.search(r'\\begin\{proposition\}.*?\\end\{proposition\}',s,re.S).group()
eh,events=load('CHECK_EVENTS.tsv');new=[]
data=[('SOURCE','cubic_tame_fresh','targeted proof check','Whole indexed1361 and original10227–10370 read. Complete324-line derivation proves every odd-prime clause: canonical augmentation, signed uniqueness, principal-unit Hilbert90 in exchanged/unramified fixed factors, logarithmic rank-one lattice, equivalence and mod-two criterion.'),('ROOT','root','targeted proof check','Root read all324 derivation lines,75-line scope note, complete original proof and all207 program lines; every step re-derived. Surjectivity on T gives bijection on finite T/T4 and surjectivity on T4, then Q is a unit on the signed lattice. Fixed-uniformizer/Teichmueller adjustment retains all signs. No additional gate.'),('COMPUTATION','root; cubic_tame_fresh','computation rerun','One root execution before00:02UTC: all11 lines byte-identical to worker. Actual p3,5,17,163 operators; p163,g2 rank79/81,gcd X^2+X+1; unramified/exchanged mod8 models and ramified Z2[i] adverse case. Program SHA1ab2d1eeb6e563660e0693cc02b541c161134a01aa13cea615105e2003b2c64e; output SHA8ecc3cb1e1a2ee1601554d27e3168b9c7b27c162f4b15bf6a78b4e57a5c399f0. Finite diagnostics supplement the general proof.')]
for suffix,who,typ,scope in data:
 cid='C6-A-CM-REFLEX-'+suffix;assert not any(e['check_id']==cid for e in events)
 e=dict(statement_id=label,date=now,who=actor+who,type=typ,outcome='PASS: whole native integral reflex criterion',scope=scope,record=rel+'; records/work_in_progress/C6_cm_integral_reflex_source_note.md; code/c6_cm_integral_reflex_source_controls.py; records/work_in_progress/C6_cm_integral_reflex_source_controls_root.txt',check_id=cid);events.append(e);new.append(e)
row.update(statement=stmt,printed_label=label,status='proved',place='Chapter1; '+rel+'; post-CP11 capture, awaiting next scheduled pagination.',credited_to='Received arithmetic-quotient AI authors; Hilbert and Noether for Hilbert90, through Milne; cubic_tame_fresh and root for complete expansion and controls.',reason='Whole native integral operator criterion proved including the first principal-unit layer and every odd prime.',origin='Received group-ring/Hilbert90/logarithm method retained and expanded; no new whole-method independence.',statement_faithfulness='All native clauses retained; the canonical degree<h representative fixes augmentation plus/minus1, arbitrary signed representatives only odd augmentation. Includes p3.',formal_or_ai_check='Two whole source-aware checks and one exact root control rerun.',human_expert_review='No human expert review claimed.',processing_state='Whole native checked and printed after coherent CP11 capture.',publication_boundary='Integral reflex multiplier only; no actual CM arithmetic-image or unit-signature saturation theorem.')
c=json.loads(row['checks']);c.setdefault('this_run',[]).extend(new);row['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
lh,links=load('LIBRARY_LINKS.tsv');assert not any(r['eid']==row['source_id'] for r in links);links.append(dict(eid=row['source_id'],library_number='101.46',tome='TOME_III_A',label=label,theorem_number='',page=''))
ph,prov=load('PROVENANCE.tsv')
for names,sources,locators,credit,read in [('Received arithmetic-quotient AI authors; cubic_tame_fresh and root','C5AArithmeticQuotient2026','Native101.46,indexed1361,original10227–10370','Same integral method; factorwise normalization and finite-quotient justification expanded. No main independence claim.','Entire target source,324-line reconstruction,75-line note and207-line code read by root.'),('Hilbert; Emmy Noether; James S. Milne','MilneCFT','II Example1.20 p66; Proposition1.22 and Corollary1.23 p67','Classical field Hilbert90 only; integral first-layer adjustment supplied here.','Root read complete printed66–67 text and full II1.22/1.23 proofs; PDF SHA50d79af78250a9f1117ad9d337e0b231704a533fc707966ed1bfa52e13d498f5. No new image claim.')]:
 prov.append(dict(statement=label,role='idea',names=names,sources=sources,locators=locators,new_and_whose=credit,read=read,checked_by=actor+'root',checked_at=now))
th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
for tier,scope in [('d','Whole integral reflex statement proved explicitly; no exact whole human theorem attribution.'),('b','Hilbert90 interface only; full Milne II1.22–1.23 proofs read at p67, integral refinement separately proved.')]:tiers.append(dict(statement_id=label,tier=tier,scope=scope,evidence=rel+'; MilneCFT; C6-A-CM-REFLEX-SOURCE/ROOT/COMPUTATION',recorded_at=now))
bih,lit=load('LITERATURE.tsv');m=next(r for r in lit if r['identifier']=='MilneCFT')
for k,v in {'where_used':rel,'how_used':'Hilbert90 field step; integral principal-unit refinement proved locally.','verification':'Root read all printed66–67 text and complete II1.22–1.23 proofs; no new image claim.','locator':'II Example1.20 p66; Proposition1.22 and Corollary1.23 p67.'}.items():m[k]+=' | '+v
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
(A/rel).write_text(s);p=A/'TOME_BODY.tex';body=p.read_text();needle='\\input{chapters/01be_five_relative_comparison.tex}';assert body.count(needle)==1;p.write_text(body.replace(needle,needle+'\n\\input{'+rel+'}'))
for n,h,rs in [('INVENTORY.tsv',ih,inv),('CHECK_EVENTS.tsv',eh,events),('LIBRARY_LINKS.tsv',lh,links),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers),('LITERATURE.tsv',bih,lit)]:save(n,h,rs)
old='277proved,27known/cited,10256blank/unprocessed;555checks,265human-access,371provenance,164links,89literature and67sourcefindings';head='278proved,27known/cited,10255blank/unprocessed;558checks,267human-access,373provenance,165links,89literature and67sourcefindings'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
 t=p.read_text();assert old in t;p.write_text(t.replace(old,head,1).replace('decided123whole native occurrences','decided124whole native occurrences',1))
msg='\n## Whole integral reflex criterion — '+now+'\n\nNative101.46 proved/printed01bf: every odd prime, signed uniqueness, canonical augmentation, full principal-unit Hilbert90, automorphism and mod-two criterion. Three checks,one link,two provenance/tier rows. Immutable source_statement unchanged. Hilbert90 exact human scope credited. Postdates CP11 capture00:07:05; next scheduled pagination includes it. No actual CM-image claim.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
 with p.open('a') as f:f.write(msg)
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(now,dict(collections.Counter(r['status'] for r in inv)),len(events),len(links),len(prov),len(tiers))
