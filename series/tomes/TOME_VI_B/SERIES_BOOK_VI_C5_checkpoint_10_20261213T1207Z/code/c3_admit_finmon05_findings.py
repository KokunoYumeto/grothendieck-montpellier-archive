#!/usr/bin/env python3
"""Register the three completely reviewed FINMON05 primary-source findings."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, shutil

B = Path(__file__).resolve().parents[1]
S = B/'records/C3_FINMON_RECONCILIATION_05'
R = B/'records/C3_FINMON05_FINDINGS_ADMISSION'
ATTR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f, delimiter='\t')
        return z.fieldnames, list(z)
def suffix(fields, rows):
    out=io.StringIO(newline='')
    csv.DictWriter(out, fieldnames=fields, delimiter='\t', lineterminator='\n').writerows(rows)
    return out.getvalue().encode()
def main():
    assert not R.exists(), 'Preserve an existing admission.'
    assert (B.parent/'C3_10_SAVE_VERIFICATION.json').exists()
    assert sha(S/'SEAL.json')=='cdfe765c031bae1d9c76508c152964faf83a633d9e903f1e748cac492db3c095'
    assert sha(S/'SOURCE_FINDINGS_CANDIDATE.tsv')=='fd878bf6a77742196f000506ffa6255e3ed22828b0efe98ccb5ab67f8364bbf6'
    assert sha(B/'SOURCE_FINDINGS.tsv')=='b30254b1ac5dd53c561ed324c7aff1ccea2a39d54430c5aa316abb9010eb1394'
    assert sha(B/'SOURCE_FINDINGS_APPENDIX.tex')=='4e9aeeeb90e1cc042915e97b7ef7ea8e6d5a0426086b63ff397269e52dbff5e3'
    root_read=B/'records/C3_FINMON05_ROOT_REVIEW/ROOT_READ.json'
    assert sha(root_read)=='a379b40da182a75917a920a7ea3c5c6ce2e1f5bd1cbeb5db83203ed11596cb41'
    fields, old=read(B/'SOURCE_FINDINGS.tsv')
    cf, candidates=read(S/'SOURCE_FINDINGS_CANDIDATE.tsv')
    assert fields==cf and len(old)==47 and len(candidates)==3
    at=datetime.now(timezone.utc).isoformat()
    worker_at=json.loads((S/'SEAL.json').read_text())['sealed_at_utc']
    root_at=json.loads(root_read.read_text())['at_utc']
    new=[]
    for candidate in candidates:
        row=candidate.copy()
        row['kind_and_status']=row['kind_and_status'].replace('; candidate only.', '; centrally registered after the bounded root check.').replace('candidate record, not a new discovery claim.', 'centrally registered; not a new discovery claim.')
        row['scope']=r'Two source-exposed model workers: \texttt{cover\_statement\_independent} and root. Both read the specified primary text and actual images and checked the bounded argument or repair. No statement-blind derivation, human review, priority claim, or exhaustive errata search is asserted.'
        row['check_events']=r'Actual worker and root checks are keyed by this finding in \texttt{CHECK\_EVENTS.tsv}. The complete source analysis, primary read/image receipts and sealed candidate are in \path{records/C3_FINMON_RECONCILIATION_05}; the exact root reading scope is in \path{records/C3_FINMON05_ROOT_REVIEW/ROOT_READ.json}.'
        row['evidence']=row['evidence'].replace('in SOURCE_FINDINGS.tex.', r'in \path{records/C3_FINMON_RECONCILIATION_05/SOURCE_FINDINGS.tex}.')
        new.append(row)
    new[0]['source']=r'Paul G. Goerss and John F. Jardine, \emph{Simplicial Homotopy Theory}; \url{https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Goerss-Jardine2.pdf}. The exact inherited PDF hash is recorded below.'
    new[0]['evidence']=r'Take \(G=S_3\), \(t=(12)\), \(f=N(\operatorname{id}_G)\), and \(g=N(c_t)\), where \(c_t(h)=tht^{-1}\). The based fundamental-group functor on reduced simplicial sets factors through weak-equivalence localization. The two induced homomorphisms differ, since they send \((123)\) to \((123)\) and \((132)\); therefore \(f\ne g\) in \(\operatorname{Ho}(\mathbf S_0)\). In the one-object group category, \(c_t(h)t=th\), so \(t\) defines a natural transformation and hence an unbased nerve homotopy. The two images agree in \(\operatorname{Ho}(\mathbf S)_c\), proving failure of faithfulness. The printed essential-surjectivity argument does not fix that failure. Both workers viewed the actual page; the complete bounded analysis and image receipt are retained.'
    new[1]['source']=r'John F. Jardine, \emph{Simplicial Approximation}, Theory and Applications of Categories 12 (2004), 34--72; \url{https://tac.mta.ca/tac/volumes/12/2/12-02.pdf}.'
    new[1]['evidence']=r'The complete proof moves the lifting diagram through homotopies and then concludes that a strict lift exists for the original diagram. Strict solvability is not invariant under an arbitrary homotopy of diagrams without the lifting property being established. The incorporated and separate author errata explicitly acknowledge failure of this final step. Both workers read the complete relevant proof and errata; the actual incorporated erratum page was also viewed. This identifies a defect in the offered proof, not a counterexample to the theorem.'
    new[2]['source']=r'John F. Jardine, erratum to \emph{Simplicial Approximation}, dated 12 November 2005, incorporated at p.~72 of \url{https://tac.mta.ca/tac/volumes/12/2/12-02.pdf}.'
    assert not {x['finding_id'] for x in old}&{x['finding_id'] for x in new}
    appendix=(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()+'\n\\section*{Three bounded findings in simplicial homotopy sources}\n'
    for row in new:
        appendix+='\\subsection*{'+row['finding_id']+'}\\label{'+row['finding_id']+'}\n'
        appendix+=''.join('\\SourceFindingField{'+k+'}{'+row[k]+'}\n' for k in fields)
    for row in old+new:
        for key in fields:
            assert '\\SourceFindingField{'+key+'}{'+row[key]+'}' in appendix
    ef,_=read(B/'CHECK_EVENTS.tsv'); pf,_=read(B/'PROVENANCE.tsv')
    events=[]; provenance=[]
    for i,row in enumerate(new):
        fid=row['finding_id']
        for who,date in [('cover_statement_independent',worker_at),('root',root_at)]:
            events.append(dict(statement_id=fid,date=date,who=ATTR+'; '+who,type='targeted proof check',outcome='Bounded primary-source check of the displayed claim and its complete counterexample or local repair; actual text/image scope retained in the sealed source analysis and root receipt. The acknowledged proof gap is not treated as falsity of the theorem. No independent-first or human verification claim.',original_statement_id=fid))
        common=dict(statement=fid,read='Exact primary text and the two relevant page images read at the bounded scopes recorded in the source packet and ROOT_READ.json; no whole-source or ancestor-proof audit claimed.',checked_by=ATTR+'; cover_statement_independent and root',checked_at=at)
        provenance.append(dict(common,role='uses',names='Paul G. Goerss; John F. Jardine' if i==0 else 'John F. Jardine',sources='Simplicial Homotopy Theory, 2009 uncorrected reprint of the 1999 edition' if i==0 else 'Simplicial Approximation (2004), with the 12 November 2005 erratum',locators=row['exact_locator'],new_and_whose='The exact source wording and, for the proof gap, the author-acknowledged defect are the subjects of the bounded checks.'))
        provenance.append(dict(common,role='new',names='',sources='',locators='',new_and_whose='Counterexample, local interpretation, repair and registration by '+ATTR+'; cover_statement_independent and root. The already acknowledged proof defect is explicitly attributed to the author; no discovery or priority claim.'))
    targets={
        'SOURCE_FINDINGS.tsv':(B/'SOURCE_FINDINGS.tsv').read_bytes()+suffix(fields,new),
        'SOURCE_FINDINGS_APPENDIX.tex':appendix.encode(),
        'CHECK_EVENTS.tsv':(B/'CHECK_EVENTS.tsv').read_bytes()+suffix(ef,events),
        'PROVENANCE.tsv':(B/'PROVENANCE.tsv').read_bytes()+suffix(pf,provenance),
    }
    R.mkdir(); (R/'before').mkdir()
    for name in targets:
        shutil.copy2(B/name,R/'before'/name)
    for name,data in targets.items():
        (B/name).write_bytes(data)
    assert read(B/'SOURCE_FINDINGS.tsv')[1][:47]==old
    for name in ['SOURCE_FINDINGS.tsv','CHECK_EVENTS.tsv','PROVENANCE.tsv']:
        assert (B/name).read_bytes().startswith((R/'before'/name).read_bytes())
    (R/'CANDIDATE_TO_ADMITTED.json').write_text(json.dumps([dict(before=x,after=y) for x,y in zip(candidates,new)],indent=2,ensure_ascii=False)+'\n')
    admission=dict(at_utc=at,attribution=ATTR,source_rows=[],printed_labels=[],numbered_added=0,source_findings_added=[x['finding_id'] for x in new],findings_before=47,findings_after=50,inventory_unchanged_sha256=sha(B/'INVENTORY.tsv'),source_findings_sha256=sha(B/'SOURCE_FINDINGS.tsv'),appendix_sha256=sha(B/'SOURCE_FINDINGS_APPENDIX.tex'),scope='One explicitly proved unpointed-category overstatement, one author-acknowledged proof gap and one local terminology repair; all fifty appendix records are field-identical to the register.',production='Fresh main-edition production required for the enlarged findings appendix; existing P09 pair remains historical for its own47-finding core.')
    (R/'ADMISSION.json').write_text(json.dumps(admission,indent=2)+'\n')
    note='\nThree additional bounded primary-source findings were admitted at '+at+'. The central register and field-identical appendix now contain50findings. The new records separate the unpointed-category counterexample, the author-acknowledged realization-proof gap and the local erratum terminology repair. Source proofs remain valid at the exact unaffected scopes recorded. The accepted Production09 pair predates these three appendix additions; fresh matching production is required. The inventory and all mathematical statement statuses are unchanged.\n'
    for name in ['README.md','REPORT.md']:
        p=B/name; text=p.read_text(); end=text.find('\n## ',1); assert end>0
        shutil.copy2(p,R/'before'/name)
        p.write_text(text[:end]+note+text[end:])
    for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
        with p.open('a') as f:f.write('\n## C3 FINMON05 findings admitted — '+at+'\n'+note)
    (R/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(R).as_posix()+'\n' for p in sorted(R.rglob('*')) if p.is_file()))
    print(json.dumps(admission,indent=2))

if __name__=='__main__':
    main()
