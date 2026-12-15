from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,collections,hashlib,shutil
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat();actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '
def load(n):
 with(A/n).open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
 with(A/n).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
for name,digest in [('C6_five_relative_comparison_independent.tex','c36f052ccf5f158f737f3b918fbce06fc4c75494c761110612e67f02411579a3'),('C6_five_relative_comparison_independent_exposure.md','0b19de925a79820d5bd4c512938c6b47ddbee8406a1efbdfcfaa11d3fa80c914')]:assert hashlib.sha256((W/name).read_bytes()).hexdigest()==digest
ih,inv=load('INVENTORY.tsv');raw={r['row_id']:r['source_statement'] for r in inv}
assert collections.Counter(r['status'] for r in inv)=={'proved':276,'known, cited':27,'':10257}
row=next(r for r in inv if r['row_id']=='A-cce0c2963dbfb2e0b28d');assert not row['status']
label='thm-aq-five-relative-comparison';rel='chapters/01be_five_relative_comparison.tex';assert not(A/rel).exists()
s=(W/'C6_five_relative_comparison_full_proposal.tex').read_text();assert len(s.splitlines())==602
s+=r'''
\paragraph{Sources and proof methods.}
The full integral cover, rigid intertwiner and periodic-frame lemmas
retain their separately stated human inputs.  The arithmetic tangential
action and path conventions are those of Nakamura and
Nakamura--Schneps at the precise locators cited above.
The received arithmetic-quotient argument
\cite{C5AArithmeticQuotient2026} uses normalized monic coordinates
and the quadratic twist by \(\zeta_5-1\).  The ordered-path
calculation above also computes the sign directly as linking parity
and the full-twist correction.  Both complete sign calculations are
retained, with their common integral marking made explicit.
'''
eh,events=load('CHECK_EVENTS.tsv');new=[]
for suffix,who,typ,scope in [
 ('INDEPENDENT','harmonic_formal_fresh','independent re-proof','Separate same-model whole-target procedure from95-line statement/definitions packet; entire488-line proof frozen23:51:16.625318UTC before indexed1342/source8191–8302 or any target audit/proof read. Accepted complete01ay/01bb and exact rigidity/periodic statements confirmed23:50:01UTC. Earlier centralizer source exposure and incidental7940–7979/7893–7901 retained in128-line exposure note. κ arithmetic evaluation, signed local cycle, exact deck marking, full Tate/path comparison and all-M character laws derived, not supplied as target-specific assumptions. Primary Nakamura451–453text/image452. One whole procedure, not multiple credits for two sign descriptions.'),
 ('SOURCE','inspect_attachments','targeted proof check','Read entire immutable native/indexed1342 and original7820–8335 including full target8191–8302 and preceding definitions. Complete537-line source-aware reconstruction and60-line clause comparison cover all native conclusions. Normalized monic coordinates, fixed signed cycle, labelled Artin/discriminant marking, inverse transport and d^5 quadratic twist re-derived. Nakamura entire451–453text/allthreeimages and NS2000 exactp7text/image read. No independent target-unseen claim.'),
 ('ROOT','root','targeted proof check','Root read all488 frozen proof lines,128 exposure lines,537 source-aware proof lines,60-line source note, entire original8191–8302 and all602 synthesis lines. Re-derived both complete sign routes, explicit UV=t8/4 and conic normalization, κ Y1 quadratic cover, deck−C, normalized/unormalized cocycles, full integral naturality and common marking P phi=phi_b P0. All native clauses retained. Root personally read Nakamura451–453/all3images and NS2000p7text/image. No vanishing on abstractM inferred.'),
 ('COMPUTATION','root; harmonic_formal_fresh','computation rerun','Root read all119 control lines and reran exactly once, byte-identical full output SHA2568efa9f832833a863a3b61f7bc28ceae9b96fdbbd2ca697e3d24c0709a57aa956. Exact polynomial cluster/node and cyclotomic identities. The adverse unsigned periodic endpoint fails since the positive tenth root has fifth power−1. Finite identities certify these normalization calculations only; path/GT/actual Tate existence proved in prose with accepted components.')]:
 cid='C6-A-FIVE-RELATIVE-'+suffix;assert not any(e['check_id']==cid for e in events)
 e=dict(statement_id=label,date=now,who=actor+who,type=typ,outcome='PASS: entire native signed arithmetic comparison and continuous relative character',scope=scope,record=rel+'; records/work_in_progress/C6_five_relative_comparison_independent.tex; records/work_in_progress/C6_five_relative_comparison_independent_exposure.md; records/work_in_progress/C6_fifth_relative_comparison_source.md; code/C6_five_relative_comparison_independent_control.py',check_id=cid);events.append(e);new.append(e)
stmt=re.search(r'\\begin\{theorem\}.*?\\end\{theorem\}',s,re.S).group()
row.update(statement=stmt,printed_label=label,status='proved',place='Chapter1; '+rel+'; awaiting scheduled CP11 pagination.',credited_to='Nakamura and Nakamura–Schneps exact arithmetic braid/path interfaces; received arithmetic-quotient AI method; C6 harmonic_formal_fresh whole statement-led reconstruction and inspect_attachments/root source checks.',reason='Exact signed equality of full integral Tate/frame operators on actualH∩M and continuous relative character on allM are proved.',origin='Received normalized-curve twist method retained alongside the separate whole reconstruction’s ordered-path/full-twist sign calculation. Accepted component proofs and actual exposures disclosed. No external priority claim or two-whole-method count.',statement_faithfulness='Entire original theorem, specified ζ5→−C marking, all-M domain and actualH∩M vanishing unchanged. κ5 remains the actualY1 coefficient; no rational-prime coordinate substitution.',formal_or_ai_check='One separate same-model whole statement-led reproof frozen before target exposure; full source-aware and root checks; one exact-definition control rerun.',human_expert_review='No human expert manuscript review claimed.',processing_state='Whole native main theorem checked and printed immediately.',publication_boundary='E5 is proved trivial on actual arithmeticH∩M only. No E5=1 on allM, G-extension or vanishing of ordinary relative quotient is claimed.')
c=json.loads(row['checks']);c.setdefault('this_run',[]).extend(new);row['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
lh,links=load('LIBRARY_LINKS.tsv');assert not any(r['eid']==row['source_id'] for r in links);links.append(dict(eid=row['source_id'],library_number='101.100',tome='TOME_III_A',label=label,theorem_number='',page=''))
ph,prov=load('PROVENANCE.tsv')
for role,names,sources,locator,credit,scope in [
 ('idea','Received arithmetic-quotient AI authors; C6 harmonic_formal_fresh; inspect_attachments and root','C5AArithmeticQuotient2026','Native101.100; original8191–8302; current01be','Received normalized monic curve/d5 twist retained; ordered-path linking parity gives the second complete sign calculation. One whole same-model reconstruction, accepted components disclosed.','Complete frozen/source/original/synthesis scopes as recorded by actual readers.'),
 ('proof input','Hiroaki Nakamura','C6ANakamura2013','Section5.4, equation5.4.2, published452','Exact ordered tangential configuration and arithmetic inverse-conjugator braid action. Two local index repairs cited99b; formula unchanged.','All three readers complete451–453text; root/inspect allthreeimages, harmonic image452. No full paper proof claim.'),
 ('proof input','Hiroaki Nakamura; Leila Schneps','NS2000','Authorversion3.14,p7,Figure2.1/equation2.1 and path convention paragraph','Positive arithmetic Ihara path cocycle and left-to-right/backward-fibre convention. The fifth-cover evaluation and complete genus-two comparison are supplied here.','Root and inspect exactp7text/image; harmonic uses the established convention and records its bounded post-freeze comparison. No new reading of whole NS paper claimed.')]:
 prov.append(dict(statement=label,role=role,names=names,sources=sources,locators=locator,new_and_whose=credit,read=scope,checked_by=actor+'root; harmonic_formal_fresh; inspect_attachments',checked_at=now))
th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
for tier,scope in [('b','Precise Nakamura arithmetic-action and NS path theorem/definition interfaces read directly at bounded scope; deeper classical comparison inputs retained from accepted components, no full human theorem reproof.'),('d','Specific received whole genus-two comparison has one separately frozen same-model reconstruction and complete source checks; both integral sign calculations printed. No human expert review or external priority claim.')]:tiers.append(dict(statement_id=label,tier=tier,scope=scope,evidence=rel+'; C6-A-FIVE-RELATIVE-INDEPENDENT/SOURCE/ROOT/COMPUTATION',recorded_at=now))
bh,lit=load('LITERATURE.tsv')
for key,addition in [('C6ANakamura2013',' | Whole signed fifth-frame comparison01be; root/source entire451–453text/allthreeimages; independent worker text451–453/image452 before whole freeze.'),('NS2000',' | C6 signed fifth-frame comparison01be: root and inspect exact authorp7text/image, Figure2.1/equation2.1 and backward-fibre composition convention; no new whole-paper reading.')]:
 r=next(r for r in lit if r['identifier']==key);r['where_used']+=' | '+rel;r['verification']+=addition
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
(A/rel).write_text(s);p=A/'TOME_BODY.tex';body=p.read_text();needle='\\input{chapters/01bd_five_periodic_frame.tex}';assert body.count(needle)==1;p.write_text(body.replace(needle,needle+'\n\\input{'+rel+'}'))
for n,h,rs in [('INVENTORY.tsv',ih,inv),('CHECK_EVENTS.tsv',eh,events),('LIBRARY_LINKS.tsv',lh,links),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers),('LITERATURE.tsv',bh,lit)]:save(n,h,rs)
old='276proved,27known/cited,10257blank/unprocessed;551checks,263human-access,368provenance,163links,89literature and67sourcefindings';newhead='277proved,27known/cited,10256blank/unprocessed;555checks,265human-access,371provenance,164links,89literature and67sourcefindings'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
 t=p.read_text();assert old in t;t=t.replace(old,newhead,1).replace('decided122whole native occurrences','decided123whole native occurrences',1);t=t.replace('the exact signed arithmetic comparison is active;','the exact signed arithmetic comparison is proved in01be; integral CM norm and lattice entries are active;',1);p.write_text(t)
msg='\n## Entire signed fifth-frame comparison — '+now+'\n\nNative101.100 is proved and printed in01be. Whole488-line statement-led reconstruction frozen23:51:16UTC before target exposure, all actual component/source exposures disclosed; full source537-line and root602-line synthesis checks completed. Both complete sign routes retained: ordered-path linking/full-twist normalization and normalized monic d5 quadratic twist. Actual full integral equality C5=(−1)^κ5Ω5 onH∩M; E5 continuous onM and trivial onH∩M. No stronger relative-vanishing claim. One native,fourchecks,onelink,threeprovenance/twotiers; source_statement unchanged. No additional admission step. CP11pagination00:07UTC.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
 with p.open('a') as f:f.write(msg)
with(A/'DECISIVE_STEPS.md').open('a') as f:f.write('\n## Exact signed fifth-frame comparison — '+now+'\n\nThe decisive step is equality of the actual integral arithmetic operators with all markings fixed: the split first cluster pins M_sigma e1=e1, hence M_sigma=V_sigma; the positive periodic lift ends at(zeta5X,−Y), so deck=zeta5 acts by−C. The normalized path differs by z5^(−ell12(beta)); the same quadratic cover evaluates ell12(beta)mod2 and the definedY1 coefficient at zeta5−1. Exact full Tate naturality then proves the whole comparison. The normalized monic d5 twist is retained as the second sign calculation. Root’s one rerun of the119-line definition program agrees exactly; omitting the Y-sign at the positive periodic endpoint is rejected because(−zeta5^3)^5=−1. This test checks the decisive local sign, not existence of a GT element or the human comparison components.\n')
with(A/'NOTATION.md').open('a') as f:f.write('\nThe fifth-frame comparison uses κ5 for theY1 coefficient in ker(F→C5)^ab modulo2, distinct from rational-prime integralρ5. Its periodic deck embedding is ζ5↦−C. In01be paths compose in the NS left-to-right convention and transport fibre objects backward; ell12 is winding ofv2−v1 and ell12(z5)=1.\n')
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(now,dict(collections.Counter(r['status'] for r in inv)),len(events),len(links),len(prov),len(tiers),len(lit))
