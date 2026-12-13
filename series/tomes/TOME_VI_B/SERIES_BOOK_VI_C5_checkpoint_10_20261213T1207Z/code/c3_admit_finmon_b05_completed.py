#!/usr/bin/env python3
"""Root-reviewed, one-time admission of the two completed FINMON05 scopes."""
from pathlib import Path
from datetime import datetime, timezone
import csv, io, json, hashlib, os, re, stat, ast

B = Path(__file__).resolve().parents[1]
P = B / 'records/C3_FINMON_B05_COMPLETED_POST'
R = B / 'records/C3_FINMON_B05_COMPLETED_ADMISSION'
F = B / 'records/C3_FINMON_B05_ALGEBRAIC_FIRST/FIRST_SCOPE_COMPLETED'
ATTR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)
def encoded(fields, rows, header=True):
    out = io.StringIO(newline='')
    w = csv.DictWriter(out, fieldnames=fields, delimiter='\t', lineterminator='\n')
    if header: w.writeheader()
    w.writerows(rows)
    return out.getvalue().encode()
def put_json(name, data):
    (R/name).write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')

def main():
    assert not R.exists(), 'This admission is single-use.'
    assert sha(P/'SEAL.json') == '77b621b66617cf9bd18c25b7998802ba1fce34d4663bd5ad1f0081fcbc2b2982'
    seal = json.loads((P/'SEAL.json').read_text())
    for e in seal['files']:
        q = P/e['path']
        assert sha(q) == e['sha256'] and q.stat().st_size == e['bytes']
        assert stat.S_IMODE(q.stat().st_mode) & 0o222 == 0
    assert sha(F/'SHA256_MANIFEST.txt') == '656fd939eac203faf3e359471bcbad995c586028d62f1d7c047b2bd54befa3f2'
    for line in (F/'SHA256_MANIFEST.txt').read_text().splitlines():
        h,n = line.split(None,1); q = F/n.strip()
        assert sha(q) == h and stat.S_IMODE(q.stat().st_mode) & 0o222 == 0
    baseline = json.loads((P/'BASELINE_SHA256.json').read_text())
    for rel,h in baseline.items(): assert sha(B/rel) == h, 'Stale baseline: '+rel
    now = datetime.now(timezone.utc).isoformat()
    fields, old = read(B/'INVENTORY.tsv')
    uf, updates = read(P/'tables/INVENTORY_UPDATES.tsv')
    pf, additions = read(P/'tables/PRINTED_STATEMENTS.tsv')
    assert fields == uf == pf and len(updates) == 2 and len(additions) == 3
    original_ids = ['B-01195','B-01198']
    assert [r['row_id'] for r in updates] == original_ids
    by_id = {r['row_id']:r for r in old}
    assert all(by_id[rid]['status'] == '' and by_id[rid]['processing_state'] == 'awaiting statement-level adjudication' for rid in original_ids)
    assert all(r['row_id'] not in by_id for r in additions)
    labels = [r['printed_label'] for r in additions]
    expected = ['thm:finmon-eleven-projective','lem:finmon-five-sphere-resolution','thm:finmon-product25']
    assert labels == expected
    source = (P/'finmon_b05_completed.tex').read_bytes()
    formal = re.findall(r'\\begin\{(theorem|lemma)\}\[[^]]+\]\s*\\label\{([^}]+)\}([\s\S]*?)\\end\{\1\}', source.decode())
    assert [(m[1], ' '.join(m[2].split())) for m in formal] == [(r['printed_label'],r['statement']) for r in additions]
    changes = []
    for r in updates + additions:
        r['processing_state'] = 'Admitted after complete root review at '+now+'. Fresh main production pending.'
        r['checks'] += ' Complete root proof and exact-source review: records/C3_FINMON_B05_COMPLETED_ADMISSION/ROOT_REVIEW.json.'
        r['credited_to'] = 'Exact human inputs and separate AI proof provenance in PROVENANCE.tsv, keyed by the printed label.'
        if r['row_id'] in original_ids:
            r['place'] = 'Chapter 4, section sec:finmon-b05-completed; compiled numbering pending.'
        changes.append(dict(row_id=r['row_id'], before=by_id.get(r['row_id']), after=r))
    updated = {r['row_id']:r for r in updates}
    new = [updated.get(r['row_id'],r) for r in old] + additions
    assert all(new[i] == r for i,r in enumerate(old) if r['row_id'] not in original_ids)
    writes = {'INVENTORY.tsv':encoded(fields,new), 'chapters/finmon_b05_completed.tex':source}
    metadata_changes = []
    for name in ['PROVENANCE','SOURCE_TIERS','METHOD_CREDITS','STATEMENT_STATUS','CHECK_EVENTS']:
        ff, rows = read(P/('tables/'+name+'_ADDITIONS.tsv'))
        old_fields,_ = read(B/(name+'.tsv')); assert ff == old_fields
        if name == 'PROVENANCE':
            for r in rows:
                if r['role'] == 'known':
                    metadata_changes.append(dict(statement=r['statement'], field='role', before='known', after='uses', reason='The user permits six provenance roles; known is an origin, not a role.'))
                    r['role'] = 'uses'
                if r['role'] == 'new':
                    before = r['new_and_whose']
                    scope = ('Unconditional corner argument and conditional homology table; the dual right-corner observation is a bounded post-seal addition.' if labels[0] in r['statement'] else
                             'Independently checked left-module presentation of Fiedorowicz\u2019s known five-element factor; no new theorem or priority is claimed.' if labels[1] in r['statement'] else
                             'Explicit product resolution, all tensor differentials, integral splitting proof and product identification; no minimum-order or priority claim.')
                    r['new_and_whose'] = ATTR+'; completed first derivation by /root/finmon_b05_algebraic_first from the statement-only packet, sealed 12:50:54.201736 UTC. Source-exposed comparison and publication assembly by /root/cover_statement_independent. '+scope
                    metadata_changes.append(dict(statement=r['statement'],field='new_and_whose',before=before,after=r['new_and_whose'],reason='State the actual contribution separately for each item; the dual corner belongs only to the eleven-element result.'))
                assert r['role'] in {'rests_on','question','completes','uses','idea','new'}
                assert not any(t in r['names']+' '+r['sources']+' '+r['locators'] for t in ['GPT','OpenAI','ChatGPT'])
        if name == 'CHECK_EVENTS':
            for r in rows: assert r['type'] in {'targeted proof check','independent re-proof'}
            for r in additions:
                rows.append(dict(statement_id=r['printed_label'], date=now, who=ATTR+'; /root', type='targeted proof check',
                    outcome='PASS after reading the complete independent FIRST, all verification code/receipts, full publication proof, complete post comparison and exact original source proof. '+r['reason']+' Source-exposed root review; no human or proof-assistant verification claim.',
                    original_statement_id='E:FINMON:prop:B-finite-resolution-obstruction' if r['printed_label']==labels[0] else 'E:FINMON:prop:B-product-model'))
        prior = (B/(name+'.tsv')).read_bytes(); assert prior.endswith(b'\n')
        writes[name+'.tsv'] = prior + encoded(ff,rows,False)
    tome = (B/'TOME.tex').read_text()
    anchor = '\\input{chapters/finmon_rational_products}'
    assert tome.count(anchor) == 1 and 'chapters/finmon_b05_completed' not in tome
    writes['TOME.tex'] = tome.replace(anchor,anchor+'\n\\input{chapters/finmon_b05_completed}').encode()
    builder = (B/'code/build_statement_status.py').read_text()
    marker = '\n"""\n\ndef read(path):'
    assert builder.count(marker) == 1
    statuses = read(P/'tables/STATEMENT_STATUS_ADDITIONS.tsv')[1]
    decisions = '\n'.join(r['printed_label']+'|'+('k' if r['origin']=='known' else 'o')+'|'+r['origin_scope'] for r in statuses)
    builder = builder.replace(marker,'\n'+decisions+marker)
    ast.parse(builder)
    writes['code/build_statement_status.py'] = builder.encode()
    index = [r for r in new if r['source']=='index']
    counts = dict(determinate=sum(bool(r['status']) and not r['status'].startswith('open') and not r['status'].startswith('partial') for r in index),
                  open_or_partial=sum(r['status'].startswith(('open','partial')) for r in index),pending=sum(not r['status'] for r in index))
    assert counts == {'determinate':2994,'open_or_partial':28,'pending':1601}, counts
    R.mkdir()
    put_json('ROOT_REVIEW.json',dict(at_utc=now,attribution=ATTR,root_approved=True,
        scope='Complete 250-line FIRST and all companion contents read previously at 12:55--12:56; every FIRST hash and read-only mode rechecked in this review. Complete 296-line publication, whole POST_COMPARISON, all candidate tables, preparation script, exposure/read receipts and all 25 sealed hashes/modes now checked.',
        original_source_read='B.tex exact original statements and complete proofs, lines 11--41, 510--514, 1024--1058 and 1741--1763; the census claim in the band proposition is not used.',
        human_sources_fresh='Fiedorowicz2002 publisher PDF leaves1--2, complete Lemma/proof pp33--34; Hatcher retained LF text24645--24785 through complete Theorem4.32/Corollary4.33 proofs; MacLane retained OCR10628--10725,21829--22059,22805--22943, acknowledging degraded displays; actual Goerss--Jardine PropositionI.2.4 image printedp9/leaf24.',
        limits='No full ancestor proof of the topology input; no fresh complete Ben-Bassat proof by root in this admission, whose cofiber statement remains conditional and prior supplied-source reading is explicitly attributed. No verification-script rerun, finite rational ranks are supplementary. No human/expert or proof-assistant claim.',
        proof_checks=['Both corner module actions and regular orbits; exact idempotent functor and preservation of arbitrary projectives; directly verified cyclic kernels and Ext tail.',
                      'All conditional homology degrees including the low-degree map and its kernel; conditional and unconditional scopes kept separate.',
                      'All factor projectivity and exact kernels; coinvariants, trivial fundamental group and precise Hurewicz/Whitehead hypotheses.',
                      'All five tensor modules, four displayed differential signs, projectivity and integral splitting exactness; finite-product topology and all rank arithmetic.'],
        mathematical_candidate_unchanged=True,post_seal_sha256=sha(P/'SEAL.json'),first_manifest_sha256=sha(F/'SHA256_MANIFEST.txt')))
    put_json('METADATA_CORRECTIONS.json',metadata_changes)
    put_json('INVENTORY_CHANGES.json',changes)
    put_json('BEFORE_SHA256.json',{rel:sha(B/rel) if (B/rel).exists() else None for rel in writes})
    originals = {rel:(B/rel).read_bytes() if (B/rel).exists() else None for rel in writes}
    done=[]
    try:
        for rel,data in sorted(writes.items(),key=lambda z:(z[0]=='TOME.tex',not z[0].startswith('chapters/'),z[0])):
            target=B/rel;tmp=target.with_name(target.name+'.finmon05.tmp');assert not tmp.exists()
            tmp.write_bytes(data);os.replace(tmp,target);done.append(rel)
    except BaseException:
        for rel in reversed(done):
            if originals[rel] is None: (B/rel).unlink()
            else:(B/rel).write_bytes(originals[rel])
        raise
    put_json('ADMISSION.json',dict(at_utc=now,attribution=ATTR,source_rows=original_ids,printed_labels=labels,numbered_added=3,
        chapter_number_range='4.260--4.262 (expected; fresh production must confirm)',counts=dict(counts,numbered=1803,open_discussions=3,findings=50),
        scope='Two full original assertions; unconditional projective-dimension obstruction with explicitly conditional entire homology table; complete twenty-five-element product model and integral length-four resolution.',
        first_proof_sha256=sha(F/'FIRST_SCOPE_COMPLETED.tex'),postseal_packet_sha256=sha(P/'SEAL.json'),
        core_source_path='chapters/finmon_b05_completed.tex',core_source_sha256=sha(B/'chapters/finmon_b05_completed.tex'),
        root_review_sha256=sha(R/'ROOT_REVIEW.json'),written={rel:sha(B/rel) for rel in writes},production='Fresh main pair and full required review pending.',human_review=False))
    for name in ['README.md','REPORT.md']:
        q=B/name;oldtext=q.read_text().replace('contain50findings','contain 50 findings')
        intro=('## C3 current state \u2014 '+now+'\n\n'
            'Two further original FINMON entries, B-01195 and B-01198, are proved at their full indexed scopes. The new Chapter 4 section contains three fully proved formal statements, expected numbers 4.260--4.262, pending compiled confirmation. The original inventory has 2994 determinate, 28 open or partial, and 1601 pending entries out of 4623. There are 1803 numbered statements plus three registered open discussions; 55 of 106 ideas are placed; 50 registered source findings have matching appendix fields.\n\n'
            'The eleven-element obstruction uses an unconditional corner-module argument; its entire homology table explicitly retains the cofiber hypothesis. The twenty-five-element product proof prints all five modules and four differentials and proves integral exactness by splitting. The known five-element factor is attributed to Fiedorowicz at his complete published Lemma and proof. Independent-first, post-source and root proof checks retain their actual dates and distinct exposures.\n\n'
            'Production10 is pending: the accepted Production09 PDFs predate this section and the three newest source findings. They remain historical evidence for their frozen sources. Complete source proofs, immutable FIRST, source comparison, metadata corrections and exact admission hashes are in records/C3_FINMON_B05_COMPLETED_ADMISSION. Mathematical completion remains INCOMPLETE; the unchanged original checker will be rerun after fresh production.\n\n'
            'Formal Review06 is due at 13:18:51 UTC; checkpoint11 at 13:33:51 UTC. Tome B remains active and Tome A remains unopened. Earlier blocks below describe their historical states.\n\n')
        q.write_text(intro+oldtext)
    for q in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
        with q.open('a') as f:f.write('\n### '+now+' \u2014 two completed FINMON05 scopes admitted\n\nTwo original decisions and a three-statement Chapter4 section are integrated with complete proofs. Counts: 2994 determinate / 28 open or partial / 1601 pending; 1803 numbered plus three open discussions; 50 source findings. Conditional cofiber table kept conditional; known factor explicitly attributed. No movement claimed for metadata or forthcoming production. Evidence: TOME_VI_B/records/C3_FINMON_B05_COMPLETED_ADMISSION.\n')
    (R/'SHA256SUMS').write_text(''.join(sha(q)+'  '+q.name+'\n' for q in sorted(R.iterdir()) if q.is_file()))
    print(json.dumps(dict(receipt=str(R),at_utc=now,counts=counts,numbered=1803,source_sha256=sha(B/'chapters/finmon_b05_completed.tex')),indent=2))

if __name__ == '__main__': main()
