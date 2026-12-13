#!/usr/bin/env python3
"""Register three checked v2 typographical findings, preserving all prior rows."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, shutil
B=Path(__file__).resolve().parents[1]
S=B/'records/C3_SWEENEY_FINDINGS'
R=B/'records/C3_SWEENEY_FINDINGS_ADMISSION'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
at=datetime.now(timezone.utc).isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f, delimiter='\t'); return z.fieldnames, list(z)
def text_tsv(fields, rows):
    out=io.StringIO(); w=csv.DictWriter(out, fieldnames=fields, delimiter='\t', lineterminator='\n')
    w.writeheader(); w.writerows(rows); return out.getvalue()
def save(p, data):
    if p.exists():
        old=R/'before'/p.relative_to(B); old.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,old)
    p.write_text(data)
assert not R.exists()
assert sha(S/'SEAL.json')=='56c3226620cc63202ce3476ec7de0181c732f5d5083dd841f9d47cbd4778012a'
seal=json.loads((S/'SEAL.json').read_text())
for x in seal['files']:
    assert sha(S/x['file'])==x['sha256'] and (S/x['file']).stat().st_size==x['bytes']
fields, old=read(B/'SOURCE_FINDINGS.tsv'); cf,candidates=read(S/'SOURCE_FINDINGS_CANDIDATE.tsv')
assert fields==cf and len(old)==41 and len(candidates)==3
assert sha(B/'SOURCE_FINDINGS.tsv')=='bb4e5a0d7232e20a69302f3a4ee5dc8883b7fada74b894b8e6db1c9942fe8eaa'
ids={x['finding_id'] for x in old}; assert not ids.intersection(x['finding_id'] for x in candidates)
new=[]; diffs=[]
for c in candidates:
    r=c.copy()
    r['kind_and_status']='Verified local typographical error in the inspected version-2 PDF and supplied TeX; exact local repair checked and centrally registered.'
    r['source_version']=r['source_version'].replace('\\texttt{','\\nolinkurl{')
    r['exact_locator']=r['exact_locator'].replace('``Semigroups and Monoids,','``Semigroups and Monoids,\'\'').replace('``Homology as Tor,','``Homology as Tor,\'\'').replace('``For a monoid \\(M\\), the group of units,','``For a monoid \\(M\\), the group of units,\'\'')
    r['check_events']=(r'Worker event '+r['finding_id'].replace('C3-SF-SWEENEY','C3-SWEENEY-INK')+
        r'; central rows keyed by this finding in \texttt{CHECK\_EVENTS.tsv}. Exact worker source/image receipts are in '+
        r'\path{records/C3_SWEENEY_FINDINGS/PRIMARY_SOURCE_RECEIPTS.json}; root inspection and repair checks are in '+
        r'\path{records/C3_SWEENEY_FINDINGS_ADMISSION/ROOT_READ.json}.')
    r['earlier_or_later_status']='This finding asserts the literal text of version 2 at the specified locus. No comparison of other versions or errata at this locus is claimed. No assertion about an earlier or later correction, absence of an erratum, first discovery, novelty, or priority is made.'
    r['scope']=(r'Two source-exposed model workers: \texttt{cover\_statement\_independent} and root. '+
        r'Both directly inspected the specified PDF images and matching TeX. Root supplied the suspected misprints before the worker check and then checked the complete local repairs. '+
        r'No statement-blind derivation, human-review claim, or global audit of the paper is asserted.')
    new.append(r); diffs.append(dict(before=c,after=r))
rows=old+new
appendix=(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()
appendix+='\n\\section*{Three typographical corrections in Sweeney\'s second version}\n'
for r in new:
    appendix+='\\subsection*{'+r['finding_id']+'}\\label{'+r['finding_id']+'}\n'
    appendix+=''.join('\\SourceFindingField{'+k+'}{'+r[k]+'}\n' for k in fields)
for r in rows:
    for k in fields:
        assert '\\SourceFindingField{'+k+'}{'+r[k]+'}' in appendix,(r['finding_id'],k)
ef,events=read(B/'CHECK_EVENTS.tsv'); pf,prov=read(B/'PROVENANCE.tsv')
primary=json.loads((S/'PRIMARY_SOURCE_RECEIPTS.json').read_text())
for r in new:
    fid=r['finding_id']
    e=next(x for x in primary['check_events'] if x['finding_id']==fid)
    events.append(dict(statement_id=fid,date=e['acknowledged_utc'],who=ATTR+'; cover_statement_independent',
        type='targeted primary-source and mathematical check',
        outcome=e['event_id']+': Direct primary PDF image and exact retained TeX confirm the literal misprint; local repair checked. Source-exposed after root supplied the suspected error. Bounded receipts: records/C3_SWEENEY_FINDINGS.',original_statement_id=fid))
    events.append(dict(statement_id=fid,date=at,who=ATTR+'; root',
        type='targeted primary-source and mathematical check',
        outcome='Root directly viewed PDF pages 1, 4, 5 and 6, read the matching TeX loci and all candidate fields, verified all source/image hashes, and checked the complete local repair. Literal version-2 finding only; no global invalidation, new human review, priority or erratum-status claim. Evidence: records/C3_SWEENEY_FINDINGS_ADMISSION.',original_statement_id=fid))
    common=dict(statement=fid,read='Exact official version-2 images and supplied TeX loci directly read by the two exposed workers at their recorded scopes.',checked_by=ATTR+'; cover_statement_independent and root',checked_at=at)
    prov.append(dict(common,role='uses',names='Dennis Sweeney',sources='Homotopy Types of Small Semigroups, arXiv:2502.05276v2, 13 June 2026',locators=r['exact_locator'],new_and_whose='The literal source wording is the object of the bounded correction; no new result is attributed to the source by this entry.'))
    prov.append(dict(common,role='new',names='',sources='',locators='',new_and_whose='Identification, explicit local repair and exact registration by '+ATTR+'; root and cover_statement_independent. No historical novelty or priority claim.'))
assert all(not any(s in r['names']+' '+r['sources']+' '+r['locators'] for s in ['GPT-6','OpenAI','ChatGPT','Claude']) for r in prov[-6:])
context=r'''\paragraph{Conventions in the cited account.}
We use the usual unitization \(S^1=S\sqcup\{1\}\), with
\(1x=x1=x\).  The final \(1\) in the corresponding line of
\cite[\S2.1, p.~4]{Sweeney2026vTwo} is a typographical error.
In its group-of-units definition on p.~5, the inverse witnesses must lie
in \(M\): \(y,z\in M\), with \(yx=xz=1\).
The final subscript in the degree-two display of Remark~2.5 on p.~6
must likewise be \(2\), giving
\(\pi_2(BM)\cong\operatorname{Tor}^{\mathbb ZM}_2(\mathbb Z,\mathbb ZGM)\).
Its preceding all-degree formula keeps the subscript \(i\).
These local corrections leave the cited bar--Tor identification unchanged;
the exact readings and repairs are recorded in the source-findings appendix.
'''
R.mkdir(); (R/'before').mkdir()
for p,fs,rs in [(B/'SOURCE_FINDINGS.tsv',fields,rows),(B/'CHECK_EVENTS.tsv',ef,events),(B/'PROVENANCE.tsv',pf,prov)]: save(p,text_tsv(fs,rs))
save(B/'SOURCE_FINDINGS_APPENDIX.tex',appendix)
assert read(B/'SOURCE_FINDINGS.tsv')[1][:41]==old
(R/'CANDIDATE_TO_ADMITTED_DIFF.json').write_text(json.dumps(diffs,indent=2,ensure_ascii=False)+'\n')
(R/'SOURCE_CONVENTIONS.tex').write_text(context)
root_read=dict(at_utc=at,checked_by=ATTR+'; root',actual_pdf_image_view_interval_utc=['2026-12-12T11:18:12+00:00','2026-12-12T11:18:39+00:00'],
    images=[dict(file=x['file'],sha256=x['sha256']) for x in primary['images']],
    source_pdf_sha256=primary['sources'][0]['sha256'],provided_tex_sha256=primary['sources'][1]['sha256'],
    fresh_tex_ranges=[[325,345],[425,438],[544,555]],
    text_read_scope='Complete source-exposed candidate rows, source receipt, primary paragraph/display context and every local repair. The whole paper was not read.',
    local_checks=['An adjoined identity must fix each old element; the printed absorbing law fails for any nonempty semigroup.',
        'The universal-cover homology formula specialized to degree two has Tor subscript two; reading the printed index arbitrarily fails already for the trivial monoid in degree zero.',
        'The inverse witnesses belong to the monoid under definition; associativity identifies the left and right inverse.'],
    original_candidate_seal_sha256=sha(S/'SEAL.json'),human_review=False)
(R/'ROOT_READ.json').write_text(json.dumps(root_read,indent=2)+'\n')
review=r'''\section*{Root verification of three bounded source misprints}
The four listed primary images were actually viewed.  The first-page version
stamp and the printed page numbers agree with the receipt.  All three source
equations are visible in the PDF ink and present in the supplied TeX; none is
an OCR inference.  The adjoining-identity rule fails for any old element
\(s\ne1\).  The degree-two Tor correction is the immediate specialization
of the preceding valid all-degree formula and Hurewicz; for the trivial
monoid the alleged unrestricted specialization at degree zero would assert
\(0\cong\mathbb Z\).  The units correction puts both witnesses in \(M\),
and \(y=y(xz)=(yx)z=z\) checks their agreement.

The original sealed candidates are preserved.  The admission diff corrects
only quote typography, breakable hash formatting, registration status and
the exact check/exposure scope.  The central table and appendix contain
identical field values, and all previous 41 finding rows are unchanged.
The accompanying context paragraph is to be inserted with the complete
sphere-classification proof; its placement and fresh main-edition production
are checked separately.  No priority claim or invalidation of global source
results is made.  The two workers are model instances, not human reviewers.
'''
(R/'ROOT_REVIEW.tex').write_text(review)
ad=dict(at_utc=at,attribution=ATTR,source_rows=[],printed_labels=[],numbered_added=0,
    source_findings_added=[r['finding_id'] for r in new],findings_before=41,findings_after=44,
    inventory_unchanged_sha256=sha(B/'INVENTORY.tsv'),source_findings_sha256=sha(B/'SOURCE_FINDINGS.tsv'),appendix_sha256=sha(B/'SOURCE_FINDINGS_APPENDIX.tex'),
    scope='Three exact local version-2 source corrections; all prior fields unchanged. Context paragraph prepared for the immediately following classification admission.',
    context_paragraph_sha256=sha(R/'SOURCE_CONVENTIONS.tex'),production='Fresh matching main-edition build required.',human_review=False)
(R/'ADMISSION.json').write_text(json.dumps(ad,indent=2)+'\n')
entry='\n## C3 Sweeney version-2 findings admitted — '+at+'\n\nThree exact local source findings registered with matching appendix fields and two exposed model checks. There are now 44 central findings. The original 41 rows are unchanged. Inventory statuses are unchanged. The checked context paragraph accompanies the immediately following classification admission; fresh main production is required. Evidence: records/C3_SWEENEY_FINDINGS_ADMISSION.\n'
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
    with p.open('a') as f: f.write(entry)
(R/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(R).as_posix()+'\n' for p in sorted(R.rglob('*')) if p.is_file()))
print(json.dumps(ad,indent=2))
