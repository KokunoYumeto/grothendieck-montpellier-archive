#!/usr/bin/env python3
"""Admit two bounded source misprints after actual root text/image review."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json
B=Path(__file__).resolve().parents[1]
S=B/'records/C3_FINMON_B05_CATEGORICAL_POST'
R=B/'records/C3_GJ_LOCAL_FINDINGS_ADMISSION'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f,delimiter='\t');return z.fieldnames,list(z)
def suffix(fields,rows):
    s=io.StringIO(newline='');csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n').writerows(rows);return s.getvalue().encode()
def main():
    assert not R.exists()
    receipt=json.loads((S/'GJ_SOURCE_FINDINGS_RECEIPT.json').read_text())
    for name,h in receipt['sha256'].items():assert sha(S/name)==h
    assert sha(S/'tables/GJ_SOURCE_FINDINGS_CANDIDATE.tsv')=='b9990a506cabedb34cc145e0547122dfd3e29479a3f3c633aea1d8c9cd4de26a'
    source=B.parents[1]/'external_sources/C3/vii_review/GoerssJardine.pdf'
    assert sha(source)=='37560e8357fb254081b36d4d0afadc8464d382c0e3ea3c4884d906dd84740936'
    assert sha(B/'SOURCE_FINDINGS.tsv')=='caeb6d4adf5fc8d05938c7686a0f94119accc9b002d0072960dc889d47163993'
    assert sha(B/'SOURCE_FINDINGS_APPENDIX.tex')=='012ba687c9f045c5bead2772d9d588ed2a84b60ce787984fb2eed96ffdb76856'
    fields,old=read(B/'SOURCE_FINDINGS.tsv');cf,candidate=read(S/'tables/GJ_SOURCE_FINDINGS_CANDIDATE.tsv')
    assert fields==cf and len(old)==50 and len(candidate)==2
    at=datetime.now(timezone.utc).isoformat();new=[]
    for row in candidate:
        x=row.copy();x['finding_id']=x['finding_id'].removesuffix('-CANDIDATE')
        x['source']=r'Paul G. Goerss and John F. Jardine, \emph{Simplicial Homotopy Theory}; \url{https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Goerss-Jardine2.pdf}.'
        x['kind_and_status']='Verified bounded typographical misprint; centrally registered after two source-exposed checks.'
        x['check_events']=r'Actual worker and root checks are keyed by this finding in \texttt{CHECK\_EVENTS.tsv}. The candidate, complete local analysis and exact page-image hashes remain in \path{records/C3_FINMON_B05_CATEGORICAL_POST}; the root admission records its actual image and paragraph reading.'
        x['scope']=r'Two source-exposed model workers: \texttt{cover\_statement\_independent} and root. Both read the exact primary paragraphs and actual retained page images. Only these local wording and typing repairs are established; no independent first derivation, human review, global invalidation or priority claim.'
        new.append(x)
    new[0]['exact_locator']='Chapter II, Section 1, printed p.~73, paragraph immediately before Theorem 1.10; PDF leaf 88.'
    new[1]['exact_locator']=r'Chapter II, Section 1, printed p.~75, second paragraph, beginning ``The argument for the existence'', final map type before the sentence defining homotopy classes; PDF leaf 90.'
    assert not {x['finding_id'] for x in old}&{x['finding_id'] for x in new}
    appendix=(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()+'\n\\section*{Two local model-category misprints}\n'
    for row in new:
        appendix+='\\subsection*{'+row['finding_id']+'}\\label{'+row['finding_id']+'}\n'
        appendix+=''.join('\\SourceFindingField{'+k+'}{'+row[k]+'}\n' for k in fields)
    for row in old+new:
        for key in fields:assert '\\SourceFindingField{'+key+'}{'+row[key]+'}' in appendix
    ef,_=read(B/'CHECK_EVENTS.tsv');pf,_=read(B/'PROVENANCE.tsv');events=[];prov=[]
    for x in new:
        fid=x['finding_id']
        for who,date in [('cover_statement_independent',receipt['recorded_utc']),('root',at)]:
            events.append(dict(statement_id=fid,date=date,who=ATTR+'; /root/'+who if who!='root' else ATTR+'; /root',type='targeted proof check',outcome='PASS for the bounded source misprint and exact local repair after reading the primary paragraph and actual page image. The surrounding theorem is not refuted; no global or historical claim. Root corrected the p.75 paragraph locator to the second paragraph.',original_statement_id=fid))
        common=dict(statement=fid,read='Exact primary paragraph and actual retained page image read by both workers. Source PDF and image hashes checked. No whole-book proof review claimed.',checked_by=ATTR+'; cover_statement_independent and root',checked_at=at)
        prov.append(dict(common,role='uses',names='Paul G. Goerss; John F. Jardine',sources='Simplicial Homotopy Theory, 2009 uncorrected reprint of the 1999 edition',locators=x['exact_locator'],new_and_whose='The exact printed wording and surrounding type requirements are the objects of the bounded source check.'))
        prov.append(dict(common,role='new',names='',sources='',locators='',new_and_whose='Local diagnosis, correction and registration by '+ATTR+'; cover_statement_independent and root. No discovery, priority or new theorem claimed.'))
    targets={'SOURCE_FINDINGS.tsv':(B/'SOURCE_FINDINGS.tsv').read_bytes()+suffix(fields,new),'SOURCE_FINDINGS_APPENDIX.tex':appendix.encode(),'CHECK_EVENTS.tsv':(B/'CHECK_EVENTS.tsv').read_bytes()+suffix(ef,events),'PROVENANCE.tsv':(B/'PROVENANCE.tsv').read_bytes()+suffix(pf,prov)}
    before={n:sha(B/n) for n in targets};inv=sha(B/'INVENTORY.tsv');status=sha(B/'STATEMENT_STATUS.tsv')
    R.mkdir()
    root=dict(attribution=ATTR,at_utc=at,root_full_candidate_rows_read=True,root_actual_images_viewed=['primary_images/GJ_leaf88.png','primary_images/GJ_leaf90.png'],root_primary_scope='Printed p.73 complete paragraph immediately preceding Theorem II.1.10 and its statement; printed p.75 complete paragraph about extending maps from QX to RQX, and adjacent definition of homotopy-category morphisms.',source_sha256=sha(source),candidate_receipt_sha256=sha(S/'GJ_SOURCE_FINDINGS_RECEIPT.json'),locator_repair='The p.75 relevant paragraph is the second paragraph on the page, not the first. Its opening words and PDF leaf now disambiguate it.',bounded_verdict='Both local repairs verified; neither is a counterexample to the surrounding theorem.')
    (R/'ROOT_READ.json').write_text(json.dumps(root,indent=2)+'\n')
    (R/'CANDIDATE_TO_ADMITTED.json').write_text(json.dumps([dict(before=x,after=y) for x,y in zip(candidate,new)],indent=2,ensure_ascii=False)+'\n')
    for n,data in targets.items():(B/n).write_bytes(data)
    assert read(B/'SOURCE_FINDINGS.tsv')[1][:50]==old
    assert sha(B/'INVENTORY.tsv')==inv and sha(B/'STATEMENT_STATUS.tsv')==status
    admission=dict(at_utc=at,attribution=ATTR,source_rows=[],printed_labels=[],numbered_added=0,source_findings_added=[x['finding_id'] for x in new],findings_before=50,findings_after=52,all_appendix_fields_verified=52*len(fields),before_hashes=before,after_hashes={n:sha(B/n) for n in targets},inventory_unchanged_sha256=inv,statement_status_unchanged_sha256=status,scope='Two bounded wording/type repairs with exact primary images; no mathematical inventory decision or movement claimed.',production='Fresh main-edition production required for the enlarged findings appendix; accepted P10 remains historical for its own50-finding core.')
    (R/'ADMISSION.json').write_text(json.dumps(admission,indent=2)+'\n')
    note='\n## C3 local Goerss--Jardine findings — '+at+'\n\nTwo bounded misprints, on printed pages 73 and 75, were registered after exact primary paragraph and actual image checks. The findings table and literal appendix now contain 52 entries, with all 676 fields matched. Inventory decisions and mathematical statement statuses are unchanged. The accepted Production10 pair precedes these two appendix additions; fresh matching production is required.\n'
    for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
        with p.open('a') as f:f.write(note)
    (R/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(R).as_posix()+'\n' for p in sorted(R.rglob('*')) if p.is_file()))
    print(json.dumps(admission,indent=2))
if __name__=='__main__':main()
