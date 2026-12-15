from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, collections, shutil

B=Path('SERIES_BOOK_III_C6'); A=B/'TOME_III_A'; W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat()
actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '
def load(name):
    with (A/name).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def save(name,h,rows):
    with (A/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rows)
ih,inv=load('INVENTORY.tsv'); originals={r['row_id']:r['source_statement'] for r in inv}
assert collections.Counter(r['status'] for r in inv)=={'proved':273,'known, cited':27,'':10260}
eh,events=load('CHECK_EVENTS.tsv');lh,links=load('LIBRARY_LINKS.tsv')
ph,prov=load('PROVENANCE.tsv');th,tiers=load('HUMAN_ACCESS_TIERS.tsv');bh,lit=load('LITERATURE.tsv')
specs=[('A-1d82e81894599ad45c46','101.30','lem-aq-five-rigidity','01bc_five_rigidity','C6_fifth_rigidity_source.tex','FIVE-RIGIDITY'),
       ('A-37546d93ea17280ffd40','101.70','lem-aq-five-periodic-frame','01bd_five_periodic_frame','C6_fifth_periodic_frame_source.tex','FIVE-PERIODIC')]
for rid,num,label,stem,wip,prefix in specs:
    row=next(r for r in inv if r['row_id']==rid);assert not row['status']
    rel='chapters/'+stem+'.tex';assert not (A/rel).exists()
    s=(W/wip).read_text()
    s=s.replace('\\subsection{','\\section{',1)
    s=s.replace('\\begin{lemma}[','\\begin{lemma}[Catalogue '+num+'; ',1)
    if prefix=='FIVE-RIGIDITY':
        s=s[:s.index('\\paragraph{Bounded source scope.}')]+r'''\paragraph{Sources and proof method.}
The transvection and sign-normalization argument is the received
arithmetic-quotient proof, expanded here over every coefficient ring
actually used in its construction \cite{C5AArithmeticQuotient2026}.
The full-GT braid action is an established input; its generator formula
is recalled in \cite[p.~607]{Collas2012Torsion}.  The calculation above
does not reprove that human construction.  The local centralizer
calculation and first-vector normalization apply at every prime.
The catalogue locator is
\url{https://kokunoyumeto.github.io/results-library/c/0101/index.html#e-vol-i-a-tower-papers-lem-aq-five-rigidity}.
'''
        scope_source='Complete immutable native/indexed1338 and original7911–7979, with preceding form/action definitions, read by cubic_tame_fresh. Every algebraic step re-derived over Q_l/Z_l, including the equal-adjacent exclusion, normalization, full adelic sign product, continuity and homomorphism law. Source-aware component check; no main-theorem independence claim.'
        scope_root='Root read all159 expansion lines, complete original7911–7979 and exact native statement, re-derived the universal transvection identities, primitive chain, noncommuting image exclusion, local signs, integral inverse, local/adelic uniqueness and composition. Arbitrary primes2 and5 included. Standard full-GT action remains the established human input; root also read Collas607–608 and viewed608.'
        reason='Entire native continuous representation, unique normalized integral intertwiner and continuous homomorphism proved at all coefficient primes.'
        faith='Every original clause, uniqueness, normalization and continuity retained. Local signs are independent adelically until the first vector is fixed.'
    else:
        s=s.replace('Proposition 3.3 in the author version, p.~8, says that the','Proposition 3.3 in the author version, p.~8\n\\cite{C6AGonzalezMenesesWiest2004}, says that the')
        s=s.replace('author p.~17, identifies the centralizer','author p.~17 \\cite{IVBZFinite2024}, identifies the centralizer')
        s=s.replace('Collas, Theorem B, journal p.~608, states that full','Collas, Theorem B, journal p.~608 \\cite{Collas2012Torsion}, states that full')
        s=s[:s.index('\\paragraph{Complete source check and its limits.}')]+r'''\paragraph{Sources and proof method.}
The received proof uses the quotient orbifold, the pure conjugator and
the ordered-configuration central splitting
\cite{C5AArithmeticQuotient2026}; all three steps are retained above.
Gonz\'alez-Meneses--Wiest supply the explicit discrete centralizer
certificate, deduced in their paper from the theorem of
Bessis--Digne--Michel.  Boggi--Zalesskii supply the passage to the full
profinite centralizer, and Collas supplies prime-order torsion
conjugacy.  These precise human theorem inputs are used at their
stated scopes; their deeper proofs are not reproduced here.
The catalogue locator is
\url{https://kokunoyumeto.github.io/results-library/c/0101/2/index.html#e-vol-i-a-tower-papers-lem-aq-five-periodic-frame}.
'''
        scope_source='Complete immutable native/indexed1340 and original8025–8105, with immediately needed definitions, read by cubic_tame_fresh. Complete full-profinite proof, pure uniqueness, compact orbit-map continuity, exact ordered-configuration splitting, central factor and composition checked. Primary Collas TheoremB, BZ A(iii)/6.1/6.2(iii), GMW Prop3.3 read at bounded scope with actual theorem images; exact versions in companion note.'
        scope_root='Root read all232 expansion lines, entire primary-scope note, complete original8025–8105 and exact native statement; re-derived every group/topology/linking step. Root read Collas607–608, BZ3 and15–17, GMW6–8; actual images Collas608, BZ3/17, GMW8. Full profinite genus-zero scope and p=5 subgroup order verified, no coefficient-prime restriction. Exact20e=0 uses injectivity in Zhat, not division. Human theorem proofs remain accepted bounded inputs.'
        reason='Entire native unique zero-linking pure periodic conjugator, continuity and exact crossed composition law proved in the full profinite braid group.'
        faith='All native quantifiers and exact equations retained; no pro-prime or actual-Galois-only restriction. Original orbifold route preserved and explicit discrete centralizer certificate credited.'
    new=[]
    for suffix,who,scope in [('SOURCE','cubic_tame_fresh',scope_source),('ROOT','root',scope_root)]:
        cid='C6-A-'+prefix+'-'+suffix;assert not any(e['check_id']==cid for e in events)
        e=dict(statement_id=label,date=now,who=actor+who,type='targeted proof check',outcome='PASS: whole native statement and proof',scope=scope,record=rel+'; records/work_in_progress/'+wip+'; records/work_in_progress/C6_fifth_periodic_primary_scope.md',check_id=cid)
        events.append(e);new.append(e)
    if prefix=='FIVE-RIGIDITY':
        e=dict(statement_id=label,date=now,who=actor+'root; cubic_tame_fresh',type='computation rerun',outcome='PASS: exact universal integer polynomial identities',scope='Root read all177 program lines and executed once. Generic alternating4x4J with independent v,w, full coefficient comparison of commutation/braid identities, symplecticity/inverse, chain det1/relations/noncommuting entry−1 and sign-quotient normalization. Adverse critical sign changes fail. Output byte-identical to worker, SHA256bbcf5c21d5f89e87cf75ff40b72e5e2e08668486dc54af6d80f0ec34d608d456. No modular sampling or GT-existence claim.',record='code/c6_fifth_transvection_symbolic.py; records/work_in_progress/C6_fifth_transvection_symbolic_controls.txt; records/work_in_progress/C6_fifth_transvection_symbolic_root.txt',check_id='C6-A-FIVE-RIGIDITY-COMPUTATION')
        assert not any(x['check_id']==e['check_id'] for x in events);events.append(e);new.append(e)
    stmt=re.search(r'\\begin\{lemma\}.*?\\end\{lemma\}',s,re.S).group()
    row.update(statement=stmt,printed_label=label,status='proved',place='Chapter1; '+rel+'; post-CP10-capture, awaiting next scheduled pagination.',credited_to='Received arithmetic-quotient AI authors; exact named human inputs credited in text; C6 cubic_tame_fresh and root complete source-aware checks.',reason=reason,origin='Received complete method expanded and checked; no new whole-method or external-priority claim.',statement_faithfulness=faith,formal_or_ai_check='Two source-aware whole-lemma checks'+('; exact definition-based symbolic control rerun.' if prefix=='FIVE-RIGIDITY' else '.'),human_expert_review='No human expert manuscript review claimed.',processing_state='Whole native lemma checked and printed immediately.',publication_boundary='The precise human input scopes are recorded in LITERATURE/PROVENANCE and the primary-source note. No new proof of full GT action or human torsion/centralizer theorems claimed.')
    checks=json.loads(row['checks']);checks.setdefault('this_run',[]).extend(new);row['checks']=json.dumps(checks,ensure_ascii=False,separators=(',',':'))
    assert not any(x['eid']==row['source_id'] for x in links)
    links.append(dict(eid=row['source_id'],library_number=num,tome='TOME_III_A',label=label,theorem_number='',page=''))
    prov.append(dict(statement=label,role='idea',names='Received arithmetic-quotient AI authors; C6 cubic_tame_fresh and root',sources='C5AArithmeticQuotient2026',locators='Native'+num+'; '+rel,new_and_whose='Same received proof method retained, with every integral, topological and continuity step expanded; no new independent main or priority claim.',read=scope_source+' '+scope_root,checked_by=actor+'root and cubic_tame_fresh',checked_at=now))
    tiers.append(dict(statement_id=label,tier='b',scope='Whole received proof re-derived. Human full-GT construction remains an established component; named torsion/centralizer primary theorem statements read at bounded scope, no deeper human theorem reproof inferred.',evidence=rel+'; C6-A-'+prefix+'-SOURCE/ROOT; records/work_in_progress/C6_fifth_periodic_primary_scope.md',recorded_at=now))
    (A/rel).write_text(s)

for label,source,names,locator,contribution in [
 ('lem-aq-five-rigidity','Collas2012Torsion','V. G. Drinfeld; Benjamin Collas','Collas2012 p607 standard full-GT braid formula','Established full-GT action, automorphism, pure conjugators and fixed first generator at multiplier one; credited to Drinfeld through Collas recalled formula, no new reading of original construction.'),
 ('lem-aq-five-periodic-frame','Collas2012Torsion','Benjamin Collas','Theorem B, journal608','Full-GT multiplier-conjugacy of prime-order torsion in full profinite genus-zero mapping class groups.'),
 ('lem-aq-five-periodic-frame','IVBZFinite2024','Marco Boggi; Pavel Zalesskii','arXiv2406.08639v2, Theorem A(iii), section6.1, Theorem6.2(iii), author3/15–17','Closure of centralizer of finite order-five subgroup in full profinite genus-zero mapping class group; prime five is subgroup order, not a coefficient restriction.'),
 ('lem-aq-five-periodic-frame','C6AGonzalezMenesesWiest2004','Juan González-Meneses; Bert Wiest; Bessis–Digne–Michel antecedent','arXivmath/0305156v2, Proposition3.3, author8; definitions6–7','Discrete centralizer of coprime rotation is cyclic. Authors derive it from Bessis–Digne–Michel; that deeper theorem is not independently read or reproved here.')]:
    prov.append(dict(statement=label,role='proof input',names=names,sources=source,locators=locator,new_and_whose=contribution,read='Precise primary theorem statements and required definitions read by cubic_tame_fresh and root; actual theorem images viewed. Bounded scope/hash in primary note.',checked_by=actor+'root and cubic_tame_fresh',checked_at=now))

for key,authors,title,date,locator,url,verification in [
 ('Collas2012Torsion','Benjamin Collas','Action of the Grothendieck-Teichmüller group on torsion elements of full Teichmüller modular groups in genus zero','2012','Theorem B journal608; recalled full-GT braid action607','https://doi.org/10.5802/jtnb.813','Original Numdam19-pagePDF SHA256a32b8a54422490ddb14e2405fa316e46f192c2496e6b1091fa00b30408f52ff4. Both readers whole607–608 and actual608image. Human theorem proof not read in full.'),
 ('C6AGonzalezMenesesWiest2004','Juan González-Meneses; Bert Wiest','On the structure of the centralizer of a braid','2004; checked author arXivmath/0305156v2,12September2003','Proposition3.3 author8; rotation and covering definitions6–7','https://doi.org/10.1016/j.ansens.2004.04.002','42-pageauthorPDF SHA2568d9fe8da65aeb5dfdfdba6183df72115dc8e48e96b8936a078c2bc180f23894c. Both readers whole6–8 and actual8image; worker also4. Bessis–Digne–Michel antecedent credited as authors do; not independently read.')]:
    assert not any(x['identifier']==key for x in lit)
    lit.append(dict(identifier=key,authors=authors,title=title,date=date,where_used='Five-strand rigidity and periodic frame; chapters01bc–01bd',how_used='Exact human action/torsion/discrete centralizer theorem interface as credited in text and PROVENANCE.',verification=verification,locator=locator,url=url))
bz=next(x for x in lit if x['identifier']=='IVBZFinite2024')
bz['where_used']+=' | C6 normalized order-five periodic frame01bd.'
bz['how_used']+=' | Additional C6 use: Theorem6.2(iii) for full genus-zero six-punctured-sphere group and subgroup C5. No genus-one use; no coefficient-prime restriction.'
bz['verification']+=' | C6 root read author3/15–17 and actual images3/17; cubic_tame_fresh read2/3/15–17 and images3/17. Same version/hash as recorded. Whole cohomological proof not read.'
bz['locator']+=' | C6 additional use: Theorem6.2(iii), author17, with genus-zero scope author15–16.'

bib=A/'TOME_references.bib';bs=bib.read_text();assert '@article{Collas2012Torsion,' not in bs
bs+=r'''
@article{Collas2012Torsion,
  author = {Collas, Benjamin},
  title = {Action of the {Grothendieck--Teichm\"uller} group on torsion elements of full {Teichm\"uller} modular groups in genus zero},
  journal = {Journal de Th\'eorie des Nombres de Bordeaux},
  year = {2012}, volume = {24}, number = {3}, pages = {605--622},
  doi = {10.5802/jtnb.813},
  url = {https://www.numdam.org/articles/10.5802/jtnb.813/},
  note = {Theorem B, p. 608; recalled braid action, p. 607}
}
@article{C6AGonzalezMenesesWiest2004,
  author = {Gonz\'alez-Meneses, Juan and Wiest, Bert},
  title = {On the structure of the centralizer of a braid},
  journal = {Annales scientifiques de l'\'Ecole Normale Sup\'erieure},
  year = {2004}, volume = {37}, number = {5}, pages = {729--757},
  doi = {10.1016/j.ansens.2004.04.002},
  url = {https://arxiv.org/abs/math/0305156v2},
  note = {Checked author version 2, 12 September 2003, Proposition 3.3, p. 8}
}
'''
bib.write_text(bs)
p=A/'TOME_BODY.tex';s=p.read_text();needle='\\input{chapters/01bb_five_centralizer.tex}';assert s.count(needle)==1
p.write_text(s.replace(needle,needle+'\n\\input{chapters/01bc_five_rigidity.tex}\n\\input{chapters/01bd_five_periodic_frame.tex}'))
assert all(originals[r['row_id']]==r['source_statement'] for r in inv)
for name,h,rows in [('INVENTORY.tsv',ih,inv),('CHECK_EVENTS.tsv',eh,events),('LIBRARY_LINKS.tsv',lh,links),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers),('LITERATURE.tsv',bh,lit)]:save(name,h,rows)
msg='\n## Whole five-strand rigidity and periodic frame — '+now+'\n\nNative101.30 and101.70 are proved and printed immediately in01bc–01bd. Complete source-aware checks by cubic_tame_fresh and root; one exact universal transvection-control rerun by root. Full profinite centralizer/torsion human interfaces personally read at stated bounded scopes. Original orbifold and chain methods retained; explicit GMW cyclic-centralizer certificate and Bessis–Digne–Michel antecedent credited. No coefficient prime excluded; exact20e=0 uses injectivity, not division. Two native decisions,fivechecks,twolinks,sixprovenance,twotiers,twoliterature additions; source_statement unchanged. No main1342 proof information supplied to its protected worker. These current sources await CP11 scheduled pagination00:07UTC.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
    with p.open('a') as f:f.write(msg)
old='273proved,27known/cited,10260blank/unprocessed;541checks,259human-access,360provenance,160links,86literature and65sourcefindings'
new=f'275proved,27known/cited,10258blank/unprocessed;{len(events)}checks,{len(tiers)}human-access,{len(prov)}provenance,{len(links)}links,{len(lit)}literature and65sourcefindings'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
    t=p.read_text();assert old in t;t=t.replace(old,new,1).replace('decided119whole native occurrences','decided121whole native occurrences',1)
    t=t.replace('The order-five rigidity, periodic frame and exact signed arithmetic comparison are active;','The order-five rigidity and periodic frame are also proved and printed in01bc–01bd; the exact signed arithmetic comparison is active;',1);p.write_text(t)
with (W/'C6_fifth_periodic_primary_scope.md').open('a') as f:
    f.write('\n## Root second check — '+now+'\n\nRoot fully read both WIP derivations (159/232lines), the original complete proofs7911–7979/8025–8105, and this primary note. Root primary text reading: Collas607–608; BZ3,15–17; GMW6–8. Actual images: Collas608, BZ3/17, GMW8. Root read177-line exact symbolic program and executed once, output byte-identical (SHA256bbcf5c21d5f89e87cf75ff40b72e5e2e08668486dc54af6d80f0ec34d608d456). Complete statements printed and native statuses changed with check events. No independent main-proof credit or deeper human-proof reconstruction claimed.\n')
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(json.dumps(dict(at=now,counts=dict(collections.Counter(r['status'] for r in inv)),checks=len(events),links=len(links),provenance=len(prov),tiers=len(tiers),literature=len(lit)),indent=2))
