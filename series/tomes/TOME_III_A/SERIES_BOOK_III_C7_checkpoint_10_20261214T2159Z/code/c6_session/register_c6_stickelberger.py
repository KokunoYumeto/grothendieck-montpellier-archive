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
assert collections.Counter(r['status'] for r in inv)=={'proved':278,'known, cited':27,'':10255}
row=next(r for r in inv if r['row_id']=='A-d71c0be4e400bc8c8146');assert not row['status']
label='prop-aq-cm-stickelberger-comparison';rel='chapters/01bg_cm_stickelberger.tex';assert not(A/rel).exists()
s=(W/'C6_cm_stickelberger_root_derivation.tex').read_text();s=s[s.index('\\section{'):]
s=s.replace('\\begin{proposition}[The entire signed multiplier and lattice comparison]','\\begin{proposition}[Catalogue 101.66; the cyclotomic signature lattice]\n\\label{'+label+'}',1)
s=s.replace('characterized by \\((s-1)\\Phi^*=(c-1)Q\\).','characterized by \\((s-1)\\Phi^*=(c-1)Q\\), as established in\nProposition~\\ref{prop-aq-cm-integral-reflex}. Set\n\\(N_\\Gamma=\\sum_{\\gamma\\in\\Gamma}\\gamma\\) and\n\\(\\mathcal O^-=\\{x\\in\\mathcal O:c(x)=-x\\}\\).',1)
s+=r'''

\paragraph{Classical provenance and method.}
The common-parity signature lattice and its cotangent image are those of
Ewing \cite[pp.~57--59, Lemma 3.1]{C6AEwing1979}.
There the integral cotangent span is intersected with the signature lattice;
the discrepancy has odd \(p\)-power index, so this intersection becomes the
full cotangent span after tensoring with \(\mathbb Z_2\).
The direct inclusion proved above also establishes this fact at two.
Ewing's remark on p.~60 identifies a twisted group-ring module comparison;
the displayed map here specifies the inverse-action convention explicitly.
No class-number formula is required by the present proof.
The received arithmetic-quotient proof \cite{C5AArithmeticQuotient2026}
uses the same cotangent and group-ring identities. Its integrality argument
also follows directly from \(Q=([2]-2)J\), because \(Q\) is integral
and \([2]-2\) is a unit; the coefficient-parity argument above establishes
integrality of \(J\) before that comparison. Both calculations are retained.
All lattice maps are continuous, and their bijective forms are topological
isomorphisms by compactness. The catalogue locator is
\url{https://kokunoyumeto.github.io/results-library/c/0101/2/index.html#e-vol-i-a-tower-papers-prop-aq-cm-stickelberger-comparison}.
'''
stmt=re.search(r'\\begin\{proposition\}.*?\\end\{proposition\}',s,re.S).group()
eh,events=load('CHECK_EVENTS.tsv');new=[]
for suffix,who,scope in [('ROOT','root','Whole statement-led147-line derivation written before opening original10372–10472, then complete target proof and provenance compared. Exact full group-ring coefficient identity, direct J integrality, signed ideal, anti-invariant integral basis, common-parity lattice, cotangent generator, quotient kernel and inverse twist all re-derived. This is a component, not a separate-worker main independence claim. Root later read the entire167-line peer note and actually viewed complete Ewing printed57–60 images.'),('SOURCE','inspect_attachments','Complete immutable indexed1362, original statement/proof10372–10461 and provenance10463–10472, surrounding definitions, and all147 root derivation lines checked. Every native clause passes including p3 and the exact inverse action. Worker actually viewed Ewing57–60 and proved the odd-index tensor comparison. No numerical control or arithmetic CM-image premise is needed.')]:
 cid='C6-A-CM-STICKELBERGER-'+suffix;assert not any(e['check_id']==cid for e in events)
 e=dict(statement_id=label,date=now,who=actor+who,type='targeted proof check',outcome='PASS: whole integral signed multiplier and lattice comparison',scope=scope,record=rel+'; records/work_in_progress/C6_cm_stickelberger_root_derivation.tex; records/work_in_progress/C6_cm_stickelberger_source_check.md',check_id=cid);events.append(e);new.append(e)
row.update(statement=stmt,printed_label=label,status='proved',place='Chapter1; '+rel+'; post-CP11 capture, awaiting next scheduled pagination.',credited_to='Ewing for signature/cotangent lattices and twisted comparison antecedent; received arithmetic-quotient AI authors for this explicit signed multiplier map; root and inspect_attachments for full rederivation/check.',reason='Every native integral identity and exact inverse-equivariant lattice quotient is proved.',origin='Same received cotangent/group-ring method; additional direct parity proof of J integrality retained. No new priority claim for Ewing lattices.',statement_faithfulness='Full rational group-ring identity, signed integral identities, exact lattices and s-to-s-inverse equivariance retained for all odd primes.',formal_or_ai_check='Whole root statement-led derivation plus complete source-aware peer check; no computation needed for formal exact identities.',human_expert_review='No human expert review claimed.',processing_state='Whole native proposition checked and printed.',publication_boundary='Integral lattice quotient only; no actual CM image, unit saturation or class-number consequence is asserted.')
c=json.loads(row['checks']);c.setdefault('this_run',[]).extend(new);row['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
lh,links=load('LIBRARY_LINKS.tsv');assert not any(r['eid']==row['source_id'] for r in links);links.append(dict(eid=row['source_id'],library_number='101.66',tome='TOME_III_A',label=label,theorem_number='',page=''))
ph,prov=load('PROVENANCE.tsv')
for names,sources,locators,credit,read in [('Received arithmetic-quotient AI authors; root and inspect_attachments','C5AArithmeticQuotient2026','Native101.66,indexed1362,original10372–10472','Explicit signed multiplier, inverse-action map and integral proof; direct parity calculation retained beside the source unit argument.','Root whole derivation and original proof; peer whole167-line note and original target.'),('John Ewing','C6AEwing1979','Printed57–60; Lemma3.1; Theorem3.2 first calculation; twisted-module remark p60','Common-parity signature lattice, cotangent image and twisted comparison antecedent. Explicit current map proved here; no entire class-number argument credited as checked.','Root and inspect_attachments actually viewed all four complete GDZ images57–60. Exact URLs/hashes in peer note; underlying cited class-number proof not read.')]:
 prov.append(dict(statement=label,role='idea',names=names,sources=sources,locators=locators,new_and_whose=credit,read=read,checked_by=actor+'root and inspect_attachments',checked_at=now))
th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
for tier,scope in [('d','Exact current multiplier and inverse-action quotient formula proved in full; no independent human review.'),('b','Ewing original printed57–60 images read by root and worker, including full Lemma3.1 proof; bounded classical lattice antecedent. Cited class-number source not reviewed.')]:tiers.append(dict(statement_id=label,tier=tier,scope=scope,evidence=rel+'; C6AEwing1979; C6_cm_stickelberger_source_check.md',recorded_at=now))
bih,lit=load('LITERATURE.tsv');assert not any(r['identifier']=='C6AEwing1979' for r in lit)
lit.append(dict(identifier='C6AEwing1979',authors='Ewing, John',title='The image of the Atiyah-Bott map',date='1979',where_used=rel,how_used='Common-parity signature and cotangent lattices, odd-index integral intersection and twisted-module antecedent. No class-number theorem used.',verification='Root and inspect_attachments read actual complete GDZ images printed57–60, full Lemma3.1 proof and local calculation/remark. No claim to have checked its cited class-number proof.',locator='Mathematische Zeitschrift165,53–71; actual scope57–60; DOI10.1007/BF01175129',url='https://doi.org/10.1007/BF01175129'))
bib=A/'TOME_references.bib';bs=bib.read_text();assert '@article{C6AEwing1979' not in bs
bibtext='\n@article{C6AEwing1979,\n author={Ewing, John},\n title={The image of the {Atiyah--Bott} map},\n journal={Mathematische Zeitschrift},\n volume={165},\n pages={53--71},\n year={1979},\n doi={10.1007/BF01175129}\n}\n'
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
(A/rel).write_text(s);bib.write_text(bs+bibtext);p=A/'TOME_BODY.tex';body=p.read_text();needle='\\input{chapters/01bf_cm_integral_reflex.tex}';assert body.count(needle)==1;p.write_text(body.replace(needle,needle+'\n\\input{'+rel+'}'))
for n,h,rs in [('INVENTORY.tsv',ih,inv),('CHECK_EVENTS.tsv',eh,events),('LIBRARY_LINKS.tsv',lh,links),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers),('LITERATURE.tsv',bih,lit)]:save(n,h,rs)
old='278proved,27known/cited,10255blank/unprocessed;558checks,267human-access,373provenance,165links,89literature and67sourcefindings';head='279proved,27known/cited,10254blank/unprocessed;560checks,269human-access,375provenance,166links,90literature and67sourcefindings'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
 t=p.read_text();assert old in t;p.write_text(t.replace(old,head,1).replace('decided124whole native occurrences','decided125whole native occurrences',1))
msg='\n## Whole signed Stickelberger lattice comparison — '+now+'\n\nNative101.66 proved and printed01bg. Complete integral quotient and inverse-action equivariance checked; direct parity and source unit integrality arguments both retained. Two whole checks,one link,two provenance/tier rows,one primary Ewing bibliography/literature row. All source_statement unchanged. Actual root/worker scans57–60 read; source observations being printed separately. This integration postdates CP11 capture; next scheduled pagination includes it. No class-number or actual CM-image conclusion.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
 with p.open('a') as f:f.write(msg)
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(now,dict(collections.Counter(r['status'] for r in inv)),len(events),len(links),len(prov),len(tiers),len(lit))
