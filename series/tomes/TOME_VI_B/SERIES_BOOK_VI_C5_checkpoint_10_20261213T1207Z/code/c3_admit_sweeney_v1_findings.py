#!/usr/bin/env python3
"""Register two lexical slips and the separately checked matrix-caption error."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, shutil
B=Path(__file__).resolve().parents[1]; S=B/'records/C3_SWEENEY_V1_EDITORIAL_FINDINGS'
R=B/'records/C3_SWEENEY_V1_FINDINGS_ADMISSION'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
at=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:z=csv.DictReader(f,delimiter='\t');return z.fieldnames,list(z)
def save(p,text):
    if p.exists():
        q=R/'before'/p.relative_to(B);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    p.write_text(text)
def tsv(p,fields,rows):
    out=io.StringIO();w=csv.DictWriter(out,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);save(p,out.getvalue())
assert not R.exists()
assert sha(S/'FORMAT_ADDENDUM/SOURCE_FINDINGS_CANDIDATE.tsv')=='7f383a593359bde426810bbf851bcf1f57363542383da8516e0ba2e797f31d03'
for base in [S,S/'FORMAT_ADDENDUM']:
    for line in (base/'SHA256SUMS').read_text().splitlines():
        h,rel=line.split(None,1);assert sha(base/rel.strip())==h
fields,old=read(B/'SOURCE_FINDINGS.tsv');cf,candidate=read(S/'FORMAT_ADDENDUM/SOURCE_FINDINGS_CANDIDATE.tsv')
assert fields==cf and len(old)==44 and len(candidate)==2
assert sha(B/'SOURCE_FINDINGS.tsv')=='f949e754b017e3b8d272219f9c23210dcc83e603efe1b3fb4e807badb4962e95'
new=[];diff=[]
for c in candidate:
    r=c.copy();r['kind_and_status']=r['kind_and_status'].replace('Candidate for central registration.','Centrally registered after the second exposed check.')
    r['check_events']=(r'Worker event \texttt{'+r['finding_id'].replace('C3-SF-SWEENEY-V1','C3-SWEENEY-V1-INK')+
        r'} and the later root event are recorded in \texttt{CHECK\_EVENTS.tsv}. Exact worker primary receipts are in '+
        r'\path{records/C3_SWEENEY_V1_EDITORIAL_FINDINGS/PRIMARY_SOURCE_RECEIPTS.json}; the root read and registration receipt is in '+
        r'\path{records/C3_SWEENEY_V1_FINDINGS_ADMISSION/ROOT_READ.json}.')
    r['scope']=r'Two source-exposed model workers, \texttt{s3\_four\_independent} and root, directly viewed the specified PDF images and checked the lexical repairs. Root supplied the suspected strings before the worker check. This is a bounded editorial inspection, not a statement-blind derivation, human check, or global audit of the paper.'
    new.append(r);diff.append(dict(before=c,after=r))
third=dict(finding_id='C3-SF-SWEENEY-V1-003',source=candidate[0]['source'],source_version=candidate[0]['source_version'],
    exact_locator='Proof of Proposition 3.6, printed page 14 = PDF page 14, explanatory paragraph below the large rectangular-band projective-resolution display; the stated row and column dimensions.',
    kind_and_status='Verified matrix-dimension misprint in the scalar prose caption. The displayed maps and the described summation operation are unchanged by the repair.',
    source_claim=r'The prose calls the displayed matrix of zeros and ones an \((a-1)\)-by-\(b\) matrix.',
    evidence=r'Put \(r=a-1\). The displayed source summands are indexed by \((k,j)\in\{2,\ldots,a\}\times\{1,\ldots,b\}\), and the target summands by \(i\in\{2,\ldots,a\}\). The tensor-product display therefore has \(D:\mathbb Z^{rb}\to\mathbb Z^r\), with \(D_{i,(k,j)}=\delta_{ik}\). For \(a=3,b=2\), its matrix is \(\begin{pmatrix}1&1&0&0\\0&0&1&1\end{pmatrix}\), a \(2\)-by-\(4\) matrix, whereas the printed caption says \(2\)-by-\(2\). The matrix can be grouped into diagonal row-vector blocks or permuted to horizontal identity blocks; neither convention gives the literal stated scalar dimensions.',
    repair=r'Replace \((a-1)\)-by-\(b\) by \((a-1)\)-by-\(\bigl((a-1)b\bigr)\) in that caption. Retain the displayed matrix, the indexing of summands, and the instruction to add the \(j\)-summands within each \(i\)-summand. The duplicated word in the same sentence is the separate finding C3-SF-SWEENEY-V1-002.',
    remaining_valid_results=r'The displayed summation map is surjective, and its kernel has rank \(rb-r=(a-1)(b-1)\), agreeing with the displayed homology calculation. This dimension correction does not change the resolution matrices or the asserted sphere-wedge rank. This bounded check does not re-audit exactness of the entire projective resolution or global results in the paper.',
    earlier_or_later_status='Only the literal version-one caption is asserted here. No other version or erratum has been compared at this locus; no first-discovery, novelty, priority, or absence-of-correction claim is made.',
    check_events=r'Root primary-image read at 11:37:51 UTC and the exposed second check from 11:39:11 to 11:39:31 UTC on 12 December 2026; central rows are keyed by this finding in \texttt{CHECK\_EVENTS.tsv}. Exact receipt and full bounded reasoning are in \path{records/C3_SWEENEY_V1_FINDINGS_ADMISSION/SECOND_CHECK.tex}.',
    scope=r'Two source-exposed model workers: root identified the caption discrepancy from the actual image, and \texttt{s3\_four\_independent} re-viewed the image, checked the summand counts, the explicit example and possible block conventions. No new blind derivation, human review or global source audit is claimed.',
    attribution=ATTR)
new.append(third);assert not {r['finding_id'] for r in old}.intersection(r['finding_id'] for r in new)
rows=old+new;appendix=(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()+'\n\\section*{Three bounded corrections in Sweeney\'s first version}\n'
for r in new:
    appendix+='\\subsection*{'+r['finding_id']+'}\\label{'+r['finding_id']+'}\n'+''.join('\\SourceFindingField{'+k+'}{'+r[k]+'}\n' for k in fields)
for r in rows:
    for k in fields:assert '\\SourceFindingField{'+k+'}{'+r[k]+'}' in appendix
ef,events=read(B/'CHECK_EVENTS.tsv');pf,prov=read(B/'PROVENANCE.tsv')
for r in new:
    fid=r['finding_id'];matrix=fid.endswith('003')
    events.append(dict(statement_id=fid,date='2026-12-12T11:39:31+00:00' if matrix else '2026-12-12T11:35:58.017620+00:00',who=ATTR+'; s3_four_independent',type='targeted primary-source and mathematical check' if matrix else 'targeted primary-source editorial check',outcome='Actual primary-image read confirmed the scalar dimension discrepancy, the explicit small matrix and the failure of unstated block conventions to rescue the literal wording.' if matrix else 'Actual primary-image read confirmed the lexical misprint and exact local replacement. Original source and format-addendum seals are preserved.',original_statement_id=fid))
    events.append(dict(statement_id=fid,date=at,who=ATTR+'; root',type='targeted primary-source and mathematical check' if matrix else 'targeted primary-source editorial check',outcome='Root actually viewed official version-one pages 4 and 14, read every candidate field and checked the complete local repair. For the matrix caption, the source/target summand counts and explicit example were checked by root and a second exposed worker. No global proof audit or human review inferred.',original_statement_id=fid))
    common=dict(statement=fid,read='Official version-one page images at the exact loci directly read by root and the second exposed model worker; complete local repair checked.',checked_by=ATTR+'; root and s3_four_independent',checked_at=at)
    prov.append(dict(common,role='uses',names='Dennis Sweeney',sources='Homotopy Types of Small Semigroups, arXiv:2502.05276v1, 7 February 2025',locators=r['exact_locator'],new_and_whose='Literal source wording is the object of the bounded correction.'))
    prov.append(dict(common,role='new',names='',sources='',locators='',new_and_whose='Identification, exact repair and registration by '+ATTR+'; root and s3_four_independent. No historical novelty or priority claim.'))
R.mkdir();(R/'before').mkdir()
for p,f,data in [(B/'SOURCE_FINDINGS.tsv',fields,rows),(B/'CHECK_EVENTS.tsv',ef,events),(B/'PROVENANCE.tsv',pf,prov)]:tsv(p,f,data)
save(B/'SOURCE_FINDINGS_APPENDIX.tex',appendix)
assert read(B/'SOURCE_FINDINGS.tsv')[1][:44]==old
(R/'CANDIDATE_TO_ADMITTED_DIFF.json').write_text(json.dumps(diff,indent=2,ensure_ascii=False)+'\n')
(R/'THIRD_FINDING.json').write_text(json.dumps(third,indent=2,ensure_ascii=False)+'\n')
second=r'''\section*{Bounded second check of the matrix caption}
At 11:39:11--11:39:31 UTC on 12 December 2026, the source-exposed worker
\texttt{s3\_four\_independent} re-viewed the actual retained official
version-one page-14 image.  Root had supplied the suspected caption error.
With \(r=a-1\), the displayed source has \(rb\) summands and the target
has \(r\); the scalar matrix satisfies \(D_{i,(k,j)}=\delta_{ik}\).
For \(a=3,b=2\), it is
\[D=\begin{pmatrix}1&1&0&0\\0&0&1&1\end{pmatrix}:
\mathbb Z^4\longrightarrow\mathbb Z^2.\]
The caption's two-by-two dimensions therefore fail.  One may group the
matrix into diagonal \(1\)-by-\(b\) blocks or, after a column permutation,
into \(b\) horizontal identity matrices; neither description turns it into
the asserted scalar \(r\)-by-\(b\) matrix.  Its rows are independent and
the map is onto, so the kernel rank is \(r(b-1)\), as the source calculation
requires.  The worker explicitly did not claim a fresh check of the entire
projective resolution.  This record is a faithful summary of the returned
check; the worker did not modify any sealed packet.
'''
(R/'SECOND_CHECK.tex').write_text(second)
primary=json.loads((S/'PRIMARY_SOURCE_RECEIPTS.json').read_text())
root_read=dict(at_utc=at,actual_root_image_view_at_utc='2026-12-12T11:37:51+00:00',source_pdf_sha256=primary['source_sha256'],images=[dict(file=e['page_image'],sha256=e['page_image_sha256']) for e in primary['events']],root_read='Both actual page images, all 13 fields of both preferred candidates, original and format-addendum receipts, complete scalar dimension argument and second-worker check.',mathematics_scope='Only the specified caption and its local summation map; no global source proof verification.',classification_core_unchanged_sha256=sha(B/'chapters/seven_morphism_spheres.tex'),attribution=ATTR,human_review=False)
(R/'ROOT_READ.json').write_text(json.dumps(root_read,indent=2)+'\n')
ad=dict(at_utc=at,attribution=ATTR,source_rows=[],printed_labels=[],numbered_added=0,source_findings_added=[r['finding_id'] for r in new],findings_before=44,findings_after=47,inventory_unchanged_sha256=sha(B/'INVENTORY.tsv'),source_findings_sha256=sha(B/'SOURCE_FINDINGS.tsv'),appendix_sha256=sha(B/'SOURCE_FINDINGS_APPENDIX.tex'),scope='Two lexical corrections and one scalar matrix-caption correction, each at its exact version-one locus. None is used to alter the independently proved classification.',production='Fresh main appendix production required.',human_review=False)
(R/'ADMISSION.json').write_text(json.dumps(ad,indent=2)+'\n')
for name in ['README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_AND_KNOWN.md']:
    p=B/name
    if not p.exists():continue
    text=p.read_text();i=text.find('\n## ',1);i=len(text) if i<0 else i
    top,tail=text[:i],text[i:];top=top.replace('44 source findings have matching appendix fields','47 source findings have matching appendix fields')
    save(p,top+tail)
entry='\n## C3 Sweeney version-one findings admitted — '+at+'\n\nTwo lexical slips and the independently checked scalar matrix-caption dimensions are registered separately. The source register now has 47 field-matched entries; all previous 44 rows, inventory statuses and the classification chapter are unchanged. The actual primary images, original seals, format addendum, root read and exact second-check scope are preserved. Fresh main production is required for the appendix.\n'
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
    with p.open('a') as f:f.write(entry)
(R/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(R).as_posix()+'\n' for p in sorted(R.rglob('*')) if p.is_file()))
print(json.dumps(ad,indent=2))
