from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, collections, shutil

B=Path('SERIES_BOOK_III_C6'); A=B/'TOME_III_A'; W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat()
rid='A-e2d85d954e716961948b'; label='lem-aq-five-cover-character'
rel='chapters/01ay_fifth_cover.tex'
def load(n):
    with (A/n).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def save(n,h,rows):
    with (A/n).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rows)
ih,inv=load('INVENTORY.tsv'); row=next(r for r in inv if r['row_id']==rid)
assert not row['status']
assert collections.Counter(r['status'] for r in inv)=={'proved':269,'known, cited':27,'':10264}
raw={r['row_id']:r['source_statement'] for r in inv}
proof=(W/'C6_fifth_cover_root.tex').read_text()
assert len(proof.splitlines())==177
assert not (A/rel).exists()
proof=proof.replace('The specific covering, integral module and boundary arguments follow.',
 r'''The algebraic Abel--Jacobi comparison is classical; we use
Milne's account of the period lattice and the induced abelian
fundamental-group isomorphism
\cite[Theorem 2.5, pp.~7--8; Proposition 9.1, pp.~30--31]{C6AMilneJV2021}.
The specific covering, integral module and boundary arguments follow.''')
needle='The peripheral exponents are one.'
assert proof.count(needle)==1
proof=proof.replace(needle,r'''The peripheral exponents are one. More explicitly, write
\(\Phi_h(g)=k_g g\), with \(k_g\in K_{10}\), for any coset
representative \(g\). The image of \(gx^5g^{-1}\) is its
\(K_{10}\)-conjugate by \(k_g\). For \(gy^2g^{-1}\), use in
addition \(g f_h^{-1}g^{-1}\in K_{10}\). At infinity, a power
of \(xy\) removes the deck image of any initial conjugator,
since its deck image generates the degree-ten group and it
centralizes \((xy)^{10}\). Thus the peripheral classes are fixed
as conjugacy classes inside \(K_{10}\), which is what the following
partial filling requires.''')
needle='These maps are induced by the algebraic Abel--Jacobi morphism\nunder the covering comparison. They are therefore functorial\nfor the arithmetic action and compatible with all transition maps.'
assert proof.count(needle)==1
proof=proof.replace(needle,r'''To see equivariance directly, let
\(j(P)=[P-\infty]\) be the algebraic Abel--Jacobi map and pull
back \([n]:J_5\to J_5\) along \(j\). In the period marking,
\(j\) induces the identity on \(L\), so this is the connected
cover with deck map \(L/nL\to J_5[n]\),
\(\gamma\mapsto\gamma/n\). The covering comparison identifies
it with that actual algebraic pullback. On its deck transformations,
\[
 \sigma\,\mathrm{trans}_T\,\sigma^{-1}
                 =\mathrm{trans}_{\sigma(T)}\qquad(T\in J_5[n]).
\]
This gives the covariant Tate action, with no scalar, inverse or
projective ambiguity. The algebraic maps \([m]\) between the
multiplication covers give the usual torsion transition maps.
Consequently all the displayed finite-level maps are equivariant
and compatible with the full inverse limit.''')
stmt=re.search(r'\\begin\{lemma\}.*?\\end\{lemma\}',proof,re.S).group()
eh,events=load('CHECK_EVENTS.tsv'); new=[]
for suffix,actor,typ,scope in [
 ('ROOT','root','targeted proof check',
  'Read the complete immutable native statement, full indexed1341 statement/proof, complete available source construction/proof8100–8190, all177 lines of the root derivation, and the entire291-line source comparison. Re-derived degree10 and eight punctures, exact closed F-normal filling subgroup, individual K-conjugacy classes, all-coefficient boundary symplectic equation, explicit local integral rank-one order including5, scalar adjoint, actual algebraic Abel–Jacobi/[n]-pullback Tate identification and F-second-derived vanishing. Read full cited SGA1XII5.1/5.2 proofs in corrected French. Additionally read MilneJV2021 Theorem2.5 and full printed proof/contextpp7–8, Proposition9.1 and its printed proof/lemmas9.2–9.5 plusCor9.6 pp30–32; actually viewed sourcepp3,5,8,30,31,32. Classical dependencies remain accepted. Integrated the fully checked coset and [n]-pullback explanations from the peer comparison. Same source-aware method, no independent-main or numerical-computation claim.'),
 ('SOURCE','inspect_attachments','used and rechecked in this run',
  'Read the whole immutable native cell, indexed record1341 including its complete proof, full standalone8090–8205 and all177 root-proof lines plus accompanying note. Re-derived every native clause on allM, including exact F-normal filling and individual K-conjugacy classes, rank-one integral scalar order at every coefficient, symplectic norm1, actual covariant Tate action via algebraic [n]-pullbacks, continuity and F-second-derived kernel. Full source-aware291-line comparison supplies the two expanded interfaces printed in the final text. Personally read corrected French SGA1 authorship19362–19424 and20252–20515, fullXII5.1/5.2 proofs, Cor4.6 and context. No MilneJV reading is transferred to this reader; no independent-reproof or computation credit.')
]:
    cid='C6-A-FIFTH-COVER-'+suffix
    assert not any(e['check_id']==cid for e in events)
    e=dict(statement_id=label,date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,
           type=typ,outcome='PASS: every clause of the whole native order-five cover character',scope=scope,
           record=rel+'; records/work_in_progress/C6_fifth_cover_source_check.md; records/work_in_progress/C6_fifth_cover_root.md',check_id=cid)
    events.append(e);new.append(e)
row.update(statement=stmt,printed_label=label,status='proved',place='Chapter1; '+rel+'; pending scheduled CP10 pagination.',
 credited_to='Grothendieck and Michèle Raynaud: Riemann existence; classical Abel–Jacobi comparison as in Milne. Received AI arithmetic-quotient authors: this cover construction. C6 root and inspect_attachments: complete source-aware reconstruction and check.',
 reason='The whole continuous integral norm-one character, its actual full adelic Tate restriction, and the full second-derived kernel are proved and printed.',
 origin='Compound deduction from classical covering and Abel–Jacobi interfaces; the particular received cover method is retained and expanded.',
 statement_faithfulness='Every native clause on allM; no replacement by N, rational homology, a projective character, or a finite-level surrogate. Immutable source_statement unchanged.',
 formal_or_ai_check='Two actual complete source-aware checks, with separately stated human-source scopes; no independent main procedure or numerical computation claimed.',
 human_expert_review='No human expert manuscript review claimed.',
 processing_state='Whole native lemma checked and printed immediately. Fifth-CM main remains a separate undecided target.',
 publication_boundary='No surjectivity of Ω5 or fifth-CM intersection conclusion is inferred from this lemma alone.')
checks=json.loads(row['checks']);checks.setdefault('this_run',[]).extend(new);row['checks']=json.dumps(checks,ensure_ascii=False,separators=(',',':'))
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
(A/rel).write_text(proof)
body=A/'TOME_BODY.tex';s=body.read_text();needle='\\input{chapters/01ax_odd_cm_relative_quotients.tex}'
assert s.count(needle)==1;s=s.replace(needle,needle+'\n\\input{'+rel+'}');body.write_text(s)
save('INVENTORY.tsv',ih,inv);save('CHECK_EVENTS.tsv',eh,events)
lh,links=load('LIBRARY_LINKS.tsv');assert not any(r['eid']==row['source_id'] for r in links)
links.append(dict(eid=row['source_id'],library_number='101.95',tome='TOME_III_A',label=label,theorem_number='',page=''));save('LIBRARY_LINKS.tsv',lh,links)
ph,prov=load('PROVENANCE.tsv')
base=dict(statement=label,checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root and inspect_attachments',checked_at=now)
prov.extend([
 dict(base,role='idea',names='Grothendieck, Alexander; Raynaud, Michèle',sources='C5ASGA1',locators='ExposéXII,Theorem5.1 andCorollary5.2,originalpp332–337',new_and_whose='Classical comparison of finite covers and profinite completion. The actual degree-ten cover, filling and scalar calculation are supplied here.',read='Root and inspect_attachments each read the complete cited French proofs and authorship passage; GAGA, resolution and descent dependencies accepted, not freshly reproved.'),
 dict(base,role='uses',names='Abel; Jacobi; Milne, James S.',sources='C6AMilneJV2021',locators='Theorem2.5,pp7–8;Proposition9.1,pp30–31;Corollary9.6,p32',new_and_whose='Classical algebraic/period Jacobian and abelian fundamental-group comparison. The marked actual Tate action is made explicit through the algebraic multiplication covers.',read='Root actual source-text reading and six images as in C6-A-FIFTH-COVER-ROOT. Theorem2.5 printed proof is read; its Abel/Jacobi inputs and Proposition9.1 cited dependencies are accepted. No source reading transferred to the peer.'),
 dict(base,role='new',names='Received arithmetic-quotient AI authors; GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_III_C6',sources='C5AArithmeticQuotient2026',locators='Native101.95;indexed1341;standalone8124–8189;current01ay',new_and_whose='Particular full-GT fifth-cover application, credited to the received AI work, with explicit local-integrality, peripheral and marked-Tate derivations. Same whole method; not a novelty claim over the classical components.',read='Root and peer complete whole-native/source-aware comparison. Source-aware received provenance is distinct from the human comparison inputs above.')
]);save('PROVENANCE.tsv',ph,prov)
th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
tiers.extend([
 dict(statement_id=label,tier='d',scope='Particular full-GT fifth-cover compound application. Complete proof supplied; no claim that the whole assertion appears in a human source. Input/index and corrected French corpus checked; bounded web searches for GT fifth/cyclic Jacobian character found no exact whole human statement. Classical components credited separately.',evidence=rel+'; C6-A-FIFTH-COVER-ROOT/SOURCE',recorded_at=now),
 dict(statement_id=label+':riemann-existence',tier='a',scope='Open corrected French SGA1XII5.1/5.2,complete printed proofs read by both named readers; dependencies accepted.',evidence='C5ASGA1;originalpp332–337;records/work_in_progress/C6_fifth_cover_source_check.md',recorded_at=now),
 dict(statement_id=label+':abel-jacobi',tier='a',scope='Open MilneJV2021 Theorem2.5/Proposition9.1 statements and printed arguments read by root, with actual local page images. This is an accepted human component; not an independent proof of all dependencies.',evidence='C6AMilneJV2021;source SHA25636c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486',recorded_at=now)
]);save('HUMAN_ACCESS_TIERS.tsv',th,tiers)
bh,lit=load('LITERATURE.tsv');sg=next(r for r in lit if r['identifier']=='C5ASGA1')
sg['where_used']+=' | '+label+' in01ay'
sg['how_used']+=' | Riemann existence and full profinite completion; exposé written by Michèle Raynaud from unpublished notes of Alexander Grothendieck.'
sg['verification']+=' | C6 root and inspect_attachments each read complete corrected-FrenchXII5.1/5.2 proofs and authorship. Root20289–20514 plus context20252–20315; peer20252–20515; authorship19362–19424. Deep dependencies remain accepted.'
sg['locator']+=' | ExposéXII,Theorem5.1/Corollary5.2,originalpp332–337'
assert not any(r['identifier']=='C6AMilneJV2021' for r in lit)
lit.append(dict(identifier='C6AMilneJV2021',authors='Milne, James S.',title='Jacobian Varieties',date='Author version12June2021; original chapter1986',where_used=label+'; bounded source findings under checking',how_used='Classical algebraic/period Jacobian comparison and isomorphism on abelianized fundamental groups. Actual marked Tate representation is identified by algebraic [n]-pullbacks in01ay.',verification='Root read complete Theorem2.5 and printed proof/contextpp7–8, Proposition9.1 and printed proof/lemmas9.2–9.5,Cor9.6 pp30–32; additionally sourcepp3/5 and actual images3,5,8,30,31,32. No whole50-page reading. The classical Abel/Jacobi and other cited dependencies remain accepted. PDF532382bytes,SHA25636c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486.',locator='Theorem2.5,pp7–8;Proposition9.1,pp30–31;Corollary9.6,p32',url='https://www.jmilne.org/math/xnotes/JVs.pdf'))
save('LITERATURE.tsv',bh,lit)
bib=A/'TOME_references.bib';s=bib.read_text()
old='specialization for the prime-to-residue-characteristic fundamental group of a smooth proper pair with normal-crossing boundary}'
assert old in s
s=s.replace(old,'specialization for the prime-to-residue-characteristic fundamental group of a smooth proper pair with normal-crossing boundary. Expos\\\'e XII, Theorem 5.1 and Corollary 5.2, original pp. 332--337, by Mich\\`ele Raynaud from unpublished notes of Alexander Grothendieck: Riemann existence and profinite completion}',1)
s+=r'''

@misc{C6AMilneJV2021,
  author = {Milne, James S.},
  title = {Jacobian Varieties},
  year = {2021},
  url = {https://www.jmilne.org/math/xnotes/JVs.pdf},
  note = {Author version of 12 June 2021 of the chapter in Arithmetic Geometry (1986), pp. 167--212. Version locators: Theorem 2.5, pp. 7--8; Proposition 9.1, pp. 30--31; Corollary 9.6, p. 32. Classical Abel--Jacobi and abelian fundamental-group comparison; bounded source-reading scope is recorded separately}
}
'''
bib.write_text(s)
msg='\n## Complete fifth-cover character — '+now+'\n\nNative101.95 is proved and printed in01ay. The full degree-ten genus-two cover gives a continuous character on allM into the complete integral norm-one order; its restriction is the actual full adelic Tate action, and every second-derived conjugating word acts trivially. Two full source-aware checks passed. The integral ramified coefficient5, the individual peripheral classes and the algebraic multiplication-cover comparison are explicit. Grothendieck/Michèle Raynaud SGA1XII and the classical Abel–Jacobi comparison as in Milne are credited at the exact inspected locators; each reader scope is separate. No independent whole-main or computation claim. The stronger fifth-CM main remains blank pending its complete frozen comparison. One native row, two checks, one link, three provenance/tier rows, and one literature entry added. Sources are afterCP09; pagination awaits scheduledCP10.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
    with p.open('a') as f:f.write(msg)
old='269proved,27known/cited,10264blank/unprocessed;526checks,250human-access,350provenance,156links,83literature'
newhead='270proved,27known/cited,10263blank/unprocessed;528checks,253human-access,353provenance,157links,84literature'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
    s=p.read_text();assert old in s;s=s.replace(old,newhead,1).replace('decided115whole native occurrences','decided116whole native occurrences',1)
    s=s.replace('Fifth-CM finite-level/intersection work is in progress;','The full fifth-cover character is proved in01ay; fifth-CM finite-level/intersection work is in progress;',1)
    p.write_text(s)
p=W/'C6_fifth_cover_root.md';s=p.read_text();s=s.replace('This is a source-aware complete proposed lemma, not yet printed or registered.','The complete source-aware lemma was printed and registered at '+now+'.')
s+='\nRoot subsequently read the whole indexed1341 proof and all291 lines of the peer comparison, and incorporated its complete coset and algebraic multiplication-cover explanations in01ay. The new bounded Milne source citation identifies the already used classical Abel–Jacobi interface; it does not change the proof method. The counterpart human source findings are being checked separately, with no whole-book audit claimed.\n'
s+='\nWhole-statement search scope: complete input/index credits and corrected French comparison source; routine web queries for Grothendieck–Teichmüller x^5 Jacobian and cyclic Jacobian characters, followed by stronger coverage for GT fifth Jacobian and Ihara/Jacobi-sums/metabelian. These did not identify an exact human statement of the whole native conjunction. The classical comparison components are expressly credited, and no novelty claim follows from that bounded search.\n'
p.write_text(s)
target=A/'code/c6_session'/Path(__file__).name
if Path(__file__).resolve()!=target.resolve():shutil.copy2(__file__,target)
print(json.dumps(dict(at=now,counts=dict(collections.Counter(r['status'] for r in inv)),checks=len(events),links=len(links),provenance=len(prov),tiers=len(tiers),literature=len(lit),printed_lines=len(proof.splitlines())),indent=2))
