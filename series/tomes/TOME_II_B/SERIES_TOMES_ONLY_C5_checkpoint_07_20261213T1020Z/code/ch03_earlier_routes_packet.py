#!/usr/bin/env python3
"""Extract exact earlier-route statements while withholding inherited proof prose."""
from pathlib import Path
import csv, hashlib, io, json, re
from datetime import datetime, timezone

T=Path(__file__).resolve().parents[1]
B=T.parent
O=T/'records/research'
H=lambda b:hashlib.sha256(b).hexdigest()
rows={r['row_id']:r for r in csv.DictReader((O/'CH03_INDEX_SCOPE_CENSUS.tsv').open(),delimiter='\t')}
ids=['IDX-05527','IDX-05531','IDX-05534','IDX-05529','IDX-05526','IDX-05533','IDX-05563','IDX-05564','IDX-05577']
titles={
 'IDX-05527':'Earlier pure-even finite criterion, on the full motive',
 'IDX-05531':'Earlier mixed criterion with an external algebraic parity lift',
 'IDX-05534':'Earlier parity-assisted criterion for an arbitrary Weil coefficient field',
 'IDX-05529':'Known finite-field algebraicity of parity at the specified realizations',
 'IDX-05526':'Scope of the three earlier mechanisms',
 'IDX-05533':'Scope of the later unconditional criterion and the zero-dimensional case',
 'IDX-05563':'Minimal full-motive rectangle under C+ and Kimura finite-dimensionality',
 'IDX-05564':'Rational projective-injective mixed tensors, distinct from covariant lifting',
 'IDX-05577':'Presented-coefficient extension of the uniform arity bound',
}
result=[]
for rid in ids:
    r=rows[rid]
    raw=r['statement']
    text=raw
    filt='Full exact supplied statement; explicit proofs not included.'
    if raw.startswith('c:'):
        parsed=next(csv.reader(io.StringIO(raw)))
        assert len(parsed)>1
        text=parsed[1]
        filt='Exact statement column extracted from embedded source-result CSV; metadata columns withheld.'
    if rid=='IDX-05563':
        cut=text.index('To check the input,')
        caveat=text.index('In particular, arbitrary Schur-finiteness')
        text=text[:cut].rstrip()+'\n\n'+text[caveat:]
        filt+=' The intervening inherited argument beginning "To check the input" is deliberately withheld; the theorem assertion and final scope caveat are retained.'
    if rid=='IDX-05577':
        # This scope record contains computational scope, but no proof of the bound.
        filt+=' Its finite-computation limits are statement/scope assertions, not a proof of the geometric cutoff.'
    result.append(dict(packet_id='CH03-EARLIER-'+rid,row_id=rid,source_id=r['source_id'],title=titles[rid],
        statement_locator=r['statement_locator'],statement=text,
        full_source_field_sha256=H(raw.encode()),exposure_filter=filt,
        current_status='statement/setup packet only; no new proof certification or source-status promotion'))
fields=list(result[0])
with (O/'CH03_EARLIER_CRITERIA_STATEMENTS_ONLY.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(result)
md=['# Earlier finite-criterion routes — statements and setup only','',
 'These nine exact occurrences are retained separately from Theorems A and B. The reduced object in A has even dimension a−1 and uses the a-by-(b+1) rectangle. The earlier mixed criterion uses the full h(X), an external algebraic parity realization, and the (a+1)-by-(b+1) rectangle. The mixed-projective lemma is not the fixed covariant-degree lemma. No inherited proof body is included.','',
 'The first four and the mixed-projective statement are available as full LIBRARY_UNITS statement fields. The source scope remarks are preserved by their exact index witnesses; their original source CSV paths are historical locators, not a claim that those missing original files were recovered.','']
for r in result:
    md += ['## '+r['row_id']+' — '+r['title'],'',
           '**Exact witness:** '+r['statement_locator']+'. Source ID: `'+r['source_id']+'`.','',
           '```tex',r['statement'],'```','',r['exposure_filter'],'']
md+=['## Primary locators named by the source, not a new verification claim','',
 'The following citation tokens were extracted mechanically from inherited proof fields without displaying those proof bodies. They are research leads only unless a separate opened-primary receipt exists. In particular, this packet does not silently supply the asserted contents of an unopened primary theorem.','',
 '| Route | Source citation | Current packet scope |','|---|---|---|',
 '| Pure-even | Milne, Algebraic Groups (2022), Theorems4.14 pp88–89 and22.42 pp478–479, Remark12.53(a) p248 and Reynolds operator p249; Procesi (2021), Theorems1.2–1.5 pp4–5 | Exact inherited citation tokens; exact primary statements still to be opened for this route |',
 '| Mixed projective tensors | Masuoka–Shibata, Algebraic supergroups and Harish–Chandra pairs over a commutative ring, arXiv1304.0531, Corollary3.6 p9, Proposition5.4 pp23–24, Theorem5.8/Corollary5.10 p26; Heidersdorf, Mixed tensors of the general linear supergroup, arXiv1406.0444, §2 pp3–4 | These are not the BK/HKN covariant-degree statements already used by A |',
 '| Parity-assisted super | Tabuada (2018), §1 p1389; Lehrer–Zhang (2021), Theorems2.1/2.3 and Corollaries2.2/2.5 | Existing A receipt covers only its specified pure-GL scope; broader mixed/cancellation use requires its own check |',
 '| Finite-field parity | Katz–Messing (1974), Theorem1 pp74–75 and Theorem2(1) pp76–77 | Source theorem includes specified l-adic/crystalline or explicitly axiomatized Weil theories |',
 '| Minimal rectangle and Kimura | Del Padrone–Mazza (2005), Theorem3.2 p286 | Exact assertion retained; proof paragraph withheld from statement packet |','']
(O/'CH03_EARLIER_CRITERIA_STATEMENTS_ONLY.md').write_text('\n'.join(md))
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'rows':len(result),'row_ids':ids,
 'purpose':'Statement-first input packet for proof_structure; no mathematical admission.',
 'inherited_proof_exposure_of_preparer':'Preparer read all source statement fields for census; IDX05563 contains an inherited argument in its CSV statement field and was exposed to preparer. That argument is withheld from this packet. Other inherited proof bodies were processed only to extract citation tokens, not displayed/read.',
 'worker_exposure_not_claimed':'This record does not assert what any recipient previously read.',
 'source_sha256':{str(p.relative_to(B)):H(p.read_bytes()) for p in [O/'CH03_INDEX_SCOPE_CENSUS.tsv',B/'source/index/LIBRARY_UNITS.jsonl']},
 'output_sha256':{p.name:H(p.read_bytes()) for p in [O/'CH03_EARLIER_CRITERIA_STATEMENTS_ONLY.tsv',O/'CH03_EARLIER_CRITERIA_STATEMENTS_ONLY.md']}}
(O/'CH03_EARLIER_CRITERIA_PACKET_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
