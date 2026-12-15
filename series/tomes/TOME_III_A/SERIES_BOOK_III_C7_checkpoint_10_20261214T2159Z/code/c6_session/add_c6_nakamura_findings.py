from pathlib import Path
from datetime import datetime,timezone
import csv,shutil
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat();actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '
def load(n):
 with(A/n).open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rows):
 with(A/n).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rows)
fh,findings=load('SOURCE_FINDINGS.tsv');eh,events=load('CHECK_EVENTS.tsv');ph,prov=load('PROVENANCE.tsv');th,tiers=load('HUMAN_ACCESS_TIERS.tsv');lh,lit=load('LITERATURE.tsv')
assert len(findings)==65 and len(events)==546 and len(lit)==88
label='sec:c6nakamura-index-repairs';rel='chapters/99b_nakamura_findings.tex';assert not(A/rel).exists()
source='Hiroaki Nakamura; C6ANakamura2013';version='Published PRIMS49(3),2013,413–496;84-pagePDF932434bytes;SHA2562ae24c88f26b7b5d25da1c754e8060458dc6673a6a6363b4d01101cc99dbe658'
for suffix,who in [('SOURCE','inspect_attachments'),('ROOT','root')]:
 cid='C6-A-NAKAMURA-INDICES-'+suffix;assert not any(x['check_id']==cid for x in events)
 events.append(dict(statement_id=label,date=now,who=actor+who,type='targeted proof check',outcome='PASS: two bounded presentation-index repairs',scope='Read complete published section5.4,451–453, and actually viewed all three page images; root also read the complete98-line repair note. Re-derived adjacent endpoint permutation and the n=3 out-of-range-generator counterexample. No alteration of5.4.2 and no whole-paper proof-review claim.',record=rel+'; records/work_in_progress/C6_Nakamura2013_p452_index_repairs.md',check_id=cid))
for suffix,claim,kind,evidence,correction in [
 ('ENDPOINT','The standard adjacent half-twist tau_i interchanges v_i and v_j positively.','Unbound endpoint subscript','The tangential marking gives consecutive interval generators, whose permutation is(i i+1). The j in the preceding distant relation is bound only there. At n5,tau1 exchangesv1/v2, notv1/v3, although j3 satisfiesi+1<j.','Replace v_j by v_{i+1}, for1≤i≤n−1.'),
 ('RANGES','Both displayed braid relations are followed by one range i=1,…,n−1,i+1<j.','Conflated relation index ranges','Takingi=n−1 in the adjacent word introduces the unlisted generator tau_n. At n3 it would use tau3 although the list is tau1,tau2. Applying the distant bound to both instead omits the unique B3 adjacent relation.','Commuting:1≤i<j≤n−1 withj−i≥2. Adjacent:1≤i≤n−2. State these ranges separately.')]:
 fid='C6-A-NAKAMURA-2013-'+suffix;assert not any(x['finding_id']==fid for x in findings)
 findings.append(dict(finding_id=fid,source=source,version=version,locator='Printed452/PDF40, braid presentation paragraph immediately before(5.4.2)',source_claim=claim,kind=kind,evidence=evidence,corrected_statement=correction,unaffected_results='Tangential basepoint and formula(5.4.2) unchanged. No failure of arithmetic action or other theorem asserted.',check_events='C6-A-NAKAMURA-INDICES-SOURCE; C6-A-NAKAMURA-INDICES-ROOT',check_scope='Two source-aware same-model bounded checks; both actual full-page images451–453. No whole-paper review or independent-discovery/human-expert claim.'))
proof=r'''\section{Two braid-presentation indices in Nakamura}
\label{sec:c6nakamura-index-repairs}

The published article \cite[\S5.4, p.~452]{C6ANakamura2013}
recalls the tangential configuration
\(\bar b_n=(0,t^{n-1},\ldots,t^2,t)\) and the standard
generators \(\tau_1,\ldots,\tau_{n-1}\).
Two literal index repairs are needed in the paragraph preceding
equation~(5.4.2).  Both were checked by two source-aware readers
against the complete passage and its page images; this bounded
check is not a review of the entire article.

\paragraph{The second endpoint.}
The description says that \(\tau_i\) interchanges
\(v_i\) and \(v_j\) positively.  Here \(j\) must be replaced
by \(i+1\).  Indeed, for a sufficiently small positive real
\(t\), the displayed tangential configuration has its points
in the listed real order.  The standard half-twist is supported
near the interval from \(v_i\) to \(v_{i+1}\), and its
permutation is \((i\ i+1)\).  There is no free choice of a second
endpoint.  The letter \(j\) in the preceding commuting relation
is bound only in that relation.  For example, \(\tau_1\) on five
points exchanges \(v_1,v_2\), whereas the preceding distant
range permits \(j=3\).  Thus the printed subscript would not
describe the fixed adjacent generator.

\paragraph{The two relation ranges.}
The source gives the commuting and adjacent relations followed by
the single range \(i=1,\ldots,n-1\), \(i+1<j\).
The correct separate ranges are
\[
 \tau_i\tau_j=\tau_j\tau_i
 \quad(1\leq i<j\leq n-1,\ j-i\geq2)
\]
and
\[
 \tau_i\tau_{i+1}\tau_i=\tau_{i+1}\tau_i\tau_{i+1}
 \quad(1\leq i\leq n-2).
\]
The printed upper bound \(i=n-1\) in the adjacent relation would
introduce \(\tau_n\), which is absent from the stated generator
list.  For \(n=3\), it would require
\(\tau_2\tau_3\tau_2=\tau_3\tau_2\tau_3\) in a presentation
whose generators are only \(\tau_1,\tau_2\).
Conversely, imposing the distant condition on both relations would
omit the sole adjacent relation of \(B_3\).  Splitting the ranges
repairs both defects.

\paragraph{What remains unchanged.}
The tangential base point, multiplier and inverse-conjugator
convention in equation~(5.4.2) are unchanged.  The corrected
standard braid presentation is exactly the one used in the
five-strand construction.  These findings concern the explanatory
indices and assert no failure of that arithmetic-action formula.
'''
(A/rel).write_text(proof)
p=A/'chapters/99_source_findings.tex';s=p.read_text();s+='\n\\input{'+rel+'}\n';p.write_text(s)
key='C6ANakamura2013';assert not any(x['identifier']==key for x in lit)
lit.append(dict(identifier=key,authors='Hiroaki Nakamura',title='On arithmetic monodromy representations of Eisenstein type in fundamental groups of once punctured elliptic curves',date='2013',where_used='Five-strand tangential braid action and its exact comparison; source-findings appendix99b',how_used='Exact b_n=(0,t^(n−1),…,t) marking and arithmetic action(5.4.2). Two local explanatory index corrections only.',verification=version+'. Both inspect_attachments and root read all451–453 and viewed allthreeimages. No full-paper proof audit; exact reader scopes recorded in WIP note.',locator='Section5.4,451–453; formula5.4.2 and immediately preceding presentation paragraph452',url='https://ems.press/content/serial-article-files/41205'))
prov.append(dict(statement=label,role='correction',names='Hiroaki Nakamura; bounded index repairs by C6 inspect_attachments and root',sources=key,locators='Section5.4, printed452, presentation paragraph before5.4.2',new_and_whose='Two literal index repairs, adjacent endpoint and separate relation ranges, with explicit n3/n5 checks. No new theorem or failure of5.4.2 claimed.',read='Complete451–453 text and actual three page images by both readers; complete98-line repair note read by root.',checked_by=actor+'inspect_attachments and root',checked_at=now))
tiers.append(dict(statement_id=label,tier='b',scope='Published exact statement/formula and surrounding section read directly; two literal index defects re-derived with examples. No full-paper proof claim.',evidence=rel+'; C6-A-NAKAMURA-INDICES-SOURCE/ROOT',recorded_at=now))
with(A/'TOME_references.bib').open('a') as f:f.write(r'''
@article{C6ANakamura2013,
  author = {Nakamura, Hiroaki},
  title = {On arithmetic monodromy representations of {Eisenstein} type in fundamental groups of once punctured elliptic curves},
  journal = {Publications of the Research Institute for Mathematical Sciences},
  year = {2013}, volume = {49}, number = {3}, pages = {413--496},
  doi = {10.4171/PRIMS/110},
  url = {https://ems.press/content/serial-article-files/41205},
  note = {Section 5.4, pp. 451--453; equation (5.4.2), p. 452}
}
''')
for n,h,rows in [('SOURCE_FINDINGS.tsv',fh,findings),('CHECK_EVENTS.tsv',eh,events),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers),('LITERATURE.tsv',lh,lit)]:save(n,h,rows)
old='275proved,27known/cited,10258blank/unprocessed;546checks,261human-access,366provenance,162links,88literature and65sourcefindings'
new='275proved,27known/cited,10258blank/unprocessed;548checks,262human-access,367provenance,162links,89literature and67sourcefindings'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
 s=p.read_text();assert old in s;p.write_text(s.replace(old,new,1))
msg='\n'+now+': Two bounded Nakamura2013p452 presentation-index findings checked by inspect_attachments and root and printed in99b: endpointj→i+1; separate commuting/adjacent ranges. Both readers full451–453 text andactualimages;5.4.2 unchanged. Twofindings,twochecks,oneprovenance/ti er/literature; no native status change. The local repair is to accompany the signed comparison at its point of use.\n'
msg=msg.replace('provenance/ti er','provenance/tier')
for p in [B/'PROGRESS_LEDGER.md',A/'REPORT.md']:
 with p.open('a') as f:f.write(msg)
with(W/'C6_Nakamura2013_p452_index_repairs.md').open('a') as f:f.write('\nRoot check '+now+': read complete98-line note, all published451–453text and actualthreeimages. Both bounded index repairs and examples re-derived; registered and printed in99b. No independent discovery, whole-paper review or other theorem failure claimed.\n')
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(now, len(findings),len(events),len(prov),len(tiers),len(lit))
