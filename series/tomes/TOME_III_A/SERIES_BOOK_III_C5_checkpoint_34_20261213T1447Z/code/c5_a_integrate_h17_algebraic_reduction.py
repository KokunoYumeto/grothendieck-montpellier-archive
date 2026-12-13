"""Guarded integration of the checked algebraic reduction, never the full IV claim."""
from pathlib import Path
from datetime import datetime, timezone
import csv, io, json, hashlib, shutil, sys

A = Path(__file__).resolve().parents[1]
P = A / 'records/C5_workers/h17_human_interface_audit_20261212/monograph_proposal'
D = A / 'records/C5_root/h17_algebraic_integration_20261212'
IDENTITY = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
SEAL = '5cbbc6ef5e0aacbdf8a9e4482c13528cfbce8a1bd7e93a2b83b82f17df03a7f9'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def read_table(p):
    reader = csv.DictReader(io.StringIO(p.read_text()), delimiter='\t')
    rows = list(reader)
    assert all(None not in row for row in rows)
    return reader.fieldnames, rows

def table_bytes(fields, rows):
    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, fieldnames=fields, delimiter='\t', lineterminator='\n')
    writer.writeheader(); writer.writerows(rows)
    return out.getvalue().encode()

def verified_proposal():
    assert sha((P/'PROPOSAL_SEAL.json').read_bytes()) == SEAL
    seal = json.loads((P/'PROPOSAL_SEAL.json').read_text())
    for row in seal['files']:
        b = (P/row['path']).read_bytes()
        assert len(b) == row['bytes'] and sha(b) == row['sha256'], row['path']
    for row in json.loads((P/'EVIDENCE_BINDINGS.json').read_text())['files']:
        b = Path(row['path']).read_bytes()
        assert len(b) == row['bytes'] and sha(b) == row['sha256'], row['path']

QUESTION = r"""
Lochak asks whether relation IV is redundant in the definition of the
full profinite group \cite[author p.~62]{C5ALochak2025}; its explicit
braid form appears after his Definition~5.8, on author p.~58.
The equivalence below gives another exact formulation of that question.
It proves both implications without asserting the universal condition.

"""
LOCHAK_BIB = r"""
@article{C5ALochak2025,
 author = {Lochak, Pierre},
 title = {Automorphisms of Profinite and Procongruence Curve Complexes and the Grothendieck--Teichm{\"u}ller Group},
 journal = {Algebra i Analiz}, volume = {37}, number = {2},
 pages = {89--155}, year = {2025},
 url = {https://webusers.imj-prg.fr/~pierre.lochak/textes/automorphisms.pdf},
 note = {Author version: relation IV on p. 58 and the redundancy question on p. 62},
 annote = {Root read the exact primary text and actual images of author pp. 58 and 62 on 12 December 2026; no whole-paper proof audit}
}
"""
ABSTRACT = r"""

For each element of the profinite Grothendieck--Teichm\"uller group,
Nakamura's relation IV is equivalent to an outer-action compatibility
on the completion of $\langle u,y\mid(uy)^2=1\rangle$.
Herfort--Ribes torsion and centralizer theorems identify the
Nakamura--Schneps frame; an involution calculation fixes the two
peripheral powers, and exponent sum fixes the central braid correction.
The relation also implies equality of the frame coefficient and the
Schreier coefficient. The universal compatibility remains unadmitted.
"""
FINDINGS = r"""

\paragraph{Nakamura's relation IV and its exact outer formulation.}
Theorem~\ref{thm:h17-IV-outer-equivalence} proves the two-way
equivalence with \eqref{eq:h17-outer-gate}, with complete proof on
p.~\pageref{thm:h17-IV-outer-equivalence:proof}. A distinct proof of
the frame step is on
p.~\pageref{thm:h17-IV-outer-equivalence:proof:frame-alternative}.
Corollary~\ref{cor:h17-schreier-frame-under-IV} proves that relation IV
implies $\ell_2(f)=\rho_2^{\mathrm{fr}}(F)$, on
p.~\pageref{cor:h17-schreier-frame-under-IV:proof}.
The exact known normalization is
Proposition~\ref{prop:h17-frame-normalization}.
The universal relation IV itself is not admitted.
"""

def prepare():
    verified_proposal()
    assert not D.exists()
    D.mkdir(parents=True); (D/'candidate').mkdir(); (D/'before').mkdir()
    now = datetime.now(timezone.utc).isoformat()
    fields, old = read_table(A/'INVENTORY.tsv')
    assert len(old) == 10446
    assert sha((A/'INVENTORY.tsv').read_bytes()) == 'd36d84061b5f1ae771242a56bbd0fe221abd03ab2711738e9988b631393bc85b'
    af, added = read_table(P/'INVENTORY_APPEND.proposed.tsv'); assert af == fields and len(added) == 3
    patch = json.loads((P/'NATIVE_IV_REPLACEMENT.proposed.json').read_text())
    native = next(row for row in old if row['row_id'] == patch['row_id'])
    assert native == patch['before_exact_row']
    assert {k for k in native if native[k] != patch['after_exact_row'][k]} == set(patch['changed_fields'])
    for k in patch['protected_fields']: assert native[k] == patch['after_exact_row'][k]
    before_checks = json.loads(native['checks']); after_checks = json.loads(patch['after_exact_row']['checks'])
    for k in before_checks:
        if k != 'this_run': assert before_checks[k] == after_checks[k]
    result = [patch['after_exact_row'] if row['row_id'] == native['row_id'] else row.copy() for row in old]
    ef, events = read_table(A/'CHECK_EVENTS.tsv')
    epf, extra_events = read_table(P/'CHECK_EVENTS_APPEND.proposed.tsv'); assert ef == epf
    root_events = []
    for i, row in enumerate(added, 1):
        event = dict(statement_id=row['printed_label'], date=now, who=IDENTITY,
            type='targeted proof check', outcome='PASS at the exact integrated scope; no full relation IV admission.',
            scope='Complete source-aware root review of the original 462-line chapter, all four final source deltas, exact statements, complete independent algebraic derivations and primary normalization. Corrected the discrete/profinite convention, normal-subgroup wording and human given name before acceptance. No new independent-main procedure.',
            record='records/C5_root/h17_algebraic_integration_20261212/ROOT_REVIEW.json',
            check_id=f'C5-A-H17-ALGEBRA-ROOT-ACCEPT-{i:02d}')
        root_events.append(event)
        checks = json.loads(row['checks']); checks['this_run'].append(event); row['checks'] = json.dumps(checks, ensure_ascii=False, separators=(',', ':'))
        row['processing_state'] = 'integrated at the exact bounded scope; compiled pagination pending'
        row['formal_or_ai_check'] = 'Separately frozen algebraic derivations and complete source-aware root review; no proof-assistant or human-expert certification.'
        row['statement_faithfulness'] = 'Exact complete integrated LaTeX environment.'
        row['publication_boundary'] = 'The equivalence and coefficient implication are proved; the universal relation IV is not admitted.'
        row['source_classification_as_received'] = 'New bounded integrated statement; no promotion of the inherited full-IV assertion.'
    result += added
    assert len({r['row_id'] for r in result}) == len(result) == 10449
    assert [r['status'] for r in added] == ['known, cited', 'proved', 'proved']
    all_events = events + extra_events + root_events
    assert len({r['check_id'] for r in all_events}) == len(all_events) == 141
    changes = {'INVENTORY.tsv': table_bytes(fields, result), 'CHECK_EVENTS.tsv': table_bytes(ef, all_events)}
    for filename, proposal in [('PROVENANCE.tsv','PROVENANCE_APPEND.proposed.tsv'),('LITERATURE.tsv','LITERATURE_APPEND.proposed.tsv'),('HUMAN_ACCESS_TIERS.tsv','HUMAN_ACCESS_TIERS_APPEND.proposed.tsv')]:
        fs, rows = read_table(A/filename); pfs, append = read_table(P/proposal); assert fs == pfs
        if filename == 'PROVENANCE.tsv':
            common = dict(read='Root exact primary text and images are recorded in PRIMARY_NORMALIZATION_AND_QUESTION_READING_20261212.json.', checked_by=IDENTITY, checked_at=now)
            append += [dict(statement='ch:h17-modular-reduction',role='uses',names='Hiroaki Nakamura; Leila Schneps; Wolfgang Herfort; Luis Ribes; Pierre Lochak',sources='NS2000; C5AHerfortRibes1985; C5ALochakSchneps1994',locators='NS Definition 5.1 and Corollary 5.2, author p. 17; Herfort--Ribes Theorems A and B; Lochak--Schneps braid action, Section 3.',new_and_whose='Bounded chapter assembled from the separately recorded AI derivations; no universal relation IV assertion.',**common),dict(statement='thm:h17-IV-outer-equivalence',role='question',names='Pierre Lochak',sources='C5ALochak2025',locators='Author pp. 58 and 62: relation IV and its redundancy question.',new_and_whose='The exact equivalence reformulates the question; it does not answer its universal assertion.',**common)]
        if filename == 'LITERATURE.tsv':
            append.append(dict(identifier='C5ALochak2025',authors='Pierre Lochak',title='Automorphisms of profinite and procongruence curve complexes and the Grothendieck--Teichmuller group',date='2025',where_used='Chapter 2 introduction and outer-equivalence theorem',how_used='Exact human question and braid formulation; no theorem imported from a mere abstract.',verification='Root read complete author pp. 58, 60 and 62 text and actually viewed images of pp. 58 and 62; exact PDF SHA recorded.',locator='After Definition 5.8, author p. 58; concluding question, author p. 62.',url='https://webusers.imj-prg.fr/~pierre.lochak/textes/automorphisms.pdf'))
        changes[filename] = table_bytes(fs, rows + append)
    source = (P/'02_relation_IV_outer_reduction.PROPOSED.tex').read_text()
    marker = '\\section{Groups and the frame normalization}'
    assert source.count(marker) == 1
    source = source.replace(marker, QUESTION + marker)
    changes['chapters/02_relation_IV_outer_reduction.tex'] = source.encode()
    body = (A/'TOME_BODY.tex').read_text(); assert '02_relation_IV_outer_reduction' not in body
    changes['TOME_BODY.tex'] = (body + '\\input{chapters/02_relation_IV_outer_reduction.tex}\n').encode()
    bib = (A/'TOME_references.bib').read_text(); bp = json.loads((P/'BIBLIOGRAPHY_REPLACE.proposed.json').read_text())
    assert bib.count(bp['before_exact']) == 1 and 'C5ALochak2025' not in bib
    bib = bib.replace(bp['before_exact'], bp['after_exact']) + '\n' + (P/'BIBLIOGRAPHY_APPEND.proposed.bib').read_text() + LOCHAK_BIB
    changes['TOME_references.bib'] = bib.encode()
    changes['abstract.tex'] = ((A/'abstract.tex').read_text() + ABSTRACT).encode()
    changes['chapters/00_new_findings.tex'] = ((A/'chapters/00_new_findings.tex').read_text() + FINDINGS).encode()
    note = '\n\n## H17 algebraic reduction integrated — ' + now + '\n\nThe exact outer equivalence and its Schreier/frame implication are proved, and the known human frame is cited. The native full-IV occurrence retains blank mathematical status with scoped partial checks. The new Chapter 2 contains three numbered statements and three proof environments, including the distinct alternate frame-step argument. Compiled pagination and both updated PDFs remain pending; attempt15 is the last fully viewed edition. No full-main independent reproof, chapter admission, or relative vanishing claim is added.\n'
    for n in ['REPORT.md','NEW_FINDINGS.md']: changes[n] = ((A/n).read_text() + note).encode()
    plan = dict(prepared_at_utc=now, proposal_seal_sha256=SEAL, driver_sha256=sha(Path(__file__).read_bytes()), changes={})
    for name, b in changes.items():
        q = D/'candidate'/name; q.parent.mkdir(parents=True,exist_ok=True); q.write_bytes(b)
        p = A/name
        plan['changes'][name] = dict(before_sha256=sha(p.read_bytes()) if p.exists() else None,after_sha256=sha(b),bytes=len(b))
    review = dict(reviewed_at_utc=now, identity=IDENTITY, mathematical_scope='Exact known frame, complete algebraic equivalence, alternate frame proof and coefficient implication; no universal IV claim.', actual_root_reads='Original 462-line source, complete four-delta diff, all proposed rows, bibliography edits, primary statements/images, separate source freezes, and exact native-field guard.', human_question_addition=QUESTION, counts=dict(inventory=10449,proved=27,known_cited=7,blank=10415,events=141), new_independent_main_procedures=0, full_IV_admission=False, source_aware=True)
    (D/'ROOT_REVIEW.json').write_text(json.dumps(review,indent=2)+'\n')
    (D/'PLAN.json').write_text(json.dumps(plan,indent=2)+'\n')
    print(json.dumps({'prepared_at_utc':now,'changes':list(changes),'plan_sha256':sha((D/'PLAN.json').read_bytes()),'counts':review['counts']},indent=2))

def apply():
    verified_proposal(); plan = json.loads((D/'PLAN.json').read_text())
    assert plan['driver_sha256'] == sha(Path(__file__).read_bytes())
    assert (D/'ROOT_APPLY_AUTHORIZATION.json').exists() and not (D/'INTEGRATION.json').exists()
    for name, row in plan['changes'].items():
        p=A/name; assert (sha(p.read_bytes()) if p.exists() else None) == row['before_sha256'], name
        assert sha((D/'candidate'/name).read_bytes()) == row['after_sha256'], name
    for name, row in plan['changes'].items():
        p=A/name
        if p.exists():
            b=D/'before'/name; b.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(p,b)
    for name, row in plan['changes'].items():
        p=A/name; p.parent.mkdir(parents=True,exist_ok=True)
        temp=p.with_name(p.name+'.h17_integration_tmp'); temp.write_bytes((D/'candidate'/name).read_bytes()); temp.replace(p)
    verified={name:sha((A/name).read_bytes()) == row['after_sha256'] for name,row in plan['changes'].items()}
    assert all(verified.values())
    receipt=dict(applied_at_utc=datetime.now(timezone.utc).isoformat(),identity=IDENTITY,plan_sha256=sha((D/'PLAN.json').read_bytes()),after_hashes_verified=verified,full_IV_admission=False,chapter_admission=False,new_independent_main_procedures=0)
    (D/'INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2))

if __name__ == '__main__':
    assert len(sys.argv)==2 and sys.argv[1] in ('prepare','apply')
    prepare() if sys.argv[1]=='prepare' else apply()
