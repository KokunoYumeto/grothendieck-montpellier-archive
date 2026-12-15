"""Integrate the checked exact abelian-lift theorem and explicit obstruction."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil

B = Path('/workspace/scratch/296bc080f52a')
R = B / 'work/TOME_V'
W = R / 'records/work_in_progress'
now = datetime.now(timezone.utc).isoformat()
credit = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8'
chapter = 'chapters/04_period_comparison.tex'
theorem = 'thm:abelian-lift-exact-image'
example = 'ex:abelian-lift-f5-obstruction'

def read(name):
    with (R / name).open(newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        return reader.fieldnames, list(reader)

def write(name, fields, rows):
    with (R / name).open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        writer.writeheader(); writer.writerows(rows)

def add(name, data, key):
    fields, rows = read(name)
    assert not any(row[key] == data[key] for row in rows), (name, data[key])
    rows.append({k: data.get(k, '') for k in fields})
    write(name, fields, rows)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert sha(W / 'c8_abelian_lift_equivalence_reproof.md') == '07c768a82ecbdd92a6edb04f9235823fd0da524aa906647ff1dd3db65d2af0ad'
comparison = B / 'agent_work/abelian_lift_equivalence_postfreeze_comparison.md'
assert comparison.exists()
fragment = (B / 'agent_work/abelian_lift_equivalence_publication.tex').read_text()
finding = (B / 'agent_work/abelian_lift_equivalence_source_finding.tex').read_text()
fragment = fragment.replace('III$_1$', 'III\\(_1\\)')
finding = finding.replace('III$_1$', 'III\\(_1\\)')
assert '$' not in fragment and '$' not in finding and '\\tag{' not in fragment
assert 'c8-abelian-lift-' not in fragment + finding
assert fragment.count('\\begin{proof}') == 2
fragment = fragment.replace('\\begin{proof}', '\\begin{proof}\n\\label{proof:abelian-lift-exact-image}', 1)
pos = fragment.index('\\begin{proof}', fragment.index('\\end{proof}'))
fragment = fragment[:pos] + fragment[pos:].replace('\\begin{proof}', '\\begin{proof}\n\\label{proof:abelian-lift-f5-obstruction}', 1)
finding = finding.replace('\\subsection{', '\\section{', 1)
finding = finding.replace('\\label{sec:abelian-lift-source-finding}', '\\label{sec:abelian-lift-source-finding}\n\\label{source-finding:109}', 1)
digest_sentence = 'Its recorded SHA256 is\n\\texttt{07c768a82ecbdd92a6edb04f9235823fd0da524aa906647ff1dd3db65d2af0ad}.\n'
assert digest_sentence in finding
finding = finding.replace(digest_sentence, 'The exact frozen bytes and their digest are retained with the assessment record.\n', 1)
path = R / chapter
text = path.read_text()
assert '\\label{' + theorem + '}' not in text
anchor = '\\subsection{Absolute Frobenius at one good place}'
assert text.count(anchor) == 1
text = text.replace(anchor, fragment + '\n\n' + anchor, 1)
source_anchor = '\\cite[Theorem~3.4, pp.~12--13; Appendix~B, pp.~35--37]{PeriodPannyRobertSferlazza2026}.'
assert text.count(source_anchor) == 1
text = text.replace(source_anchor, source_anchor + '\nFor the two given lifts, the exact Hom bijection and its inverse are\n\\eqref{eq:abelian-lift-hom-bijection} and\n\\eqref{eq:abelian-lift-algebraic-arrow-inverse}.\nThe complete object image is proved in\nTheorem~\\ref{thm:abelian-lift-exact-image}; the corresponding\nsource finding is recorded in Section~\\ref{source-finding:109}.', 1)
path.write_text(text)
appendix = R / 'chapters/appendix_source_findings.tex'
assert '\\label{source-finding:109}' not in appendix.read_text()
with appendix.open('a') as f:
    f.write('\n\n' + finding + '\n')
shutil.copyfile(comparison, W / 'c8_abelian_lift_equivalence_postfreeze_comparison.md')

fields, events = read('CHECK_EVENTS.tsv')
checks = {}
for label, actor, kind, outcome in [
    (theorem, '/root/abelian_lift_equivalence', 'independent re-proof', 'Complete primary-assisted statement-first proof frozen at 2026-12-14T21:19:31Z before target proof, AppendixB, project proof or another worker derivation. Exact finite/formal equivalences, algebraic Hom inverse, polarizable essential image, dimensions0/1 and every-fixed-fiber dimension>=2 obstruction proved. Frozen37530bytes SHA25607c768a82ecbdd92a6edb04f9235823fd0da524aa906647ff1dd3db65d2af0ad. All primary and incidental exposures separately retained.'),
    (theorem, '/root', 'targeted proof check', 'Entire785-line frozen proof, full658-line publication fragment, complete appendix and final comparison read. Every object/arrow inverse, duality sign, saturation step, compatible Poincare line bundle and nested-ball obstruction checked. Native source scopes and exact post-freeze edits retained in c8_abelian_lift_root_comparison.md. Complete theorem printed; no additional admission step.'),
    (example, '/root; /root/abelian_lift_equivalence', 'targeted proof check', 'Root source-exposed explicit construction checked in full by the worker after its independent general theorem freeze; complete proof read by root. All geometric Hom, polarization block and inverse crystalline form maps checked; nonzero5/d2 excludes every positive polarization degree. Finite counts/discriminants/root ratios independently rerun by quadratic characters, c4/c6 and exact quadratic fields; CHECK_EVENTS.tsv:2006 records execution. No independent discovery of this explicit witness is claimed.'),
    ('source-finding:109', '/root; /root/abelian_lift_equivalence', 'refuted, with the refined statement\'s id', 'Unrestricted algebraic essential surjectivity in PRS2026 Theorem3.4 refuted. Exact repair thm:abelian-lift-exact-image and explicit witness ex:abelian-lift-f5-obstruction printed. Both workers read target pp12–13 and fullAppendixB pp35–37; worker did so only after complete independent freeze. Finite/formal equivalences, given-lift Hom criterion and complete elliptic scope survive. No other source result is assigned a verdict.'),
]:
    event = dict(statement_id=label, date=now, who=credit + '; ' + actor, type=kind, outcome=outcome)
    events.append(event)
    checks.setdefault(label, []).append(dict(event, record_at=f'CHECK_EVENTS.tsv:{len(events)+1}'))
write('CHECK_EVENTS.tsv', fields, events)
human = 'William Messing; Pierre Berthelot; Alexander Grothendieck with Jean Dieudonné; Kai-Wen Lan; James S. Milne; Lorenz Panny, Damien Robert and Alessandro Sferlazza'
locators = 'Messing V.1.6,V.1.10,V.2.1,V.2.3,V.3.2–3.3, relevant passages150–173; Berthelot–Messing1979 27,31–34; EGAIII.1 5.4.1–5.4.5,156–158; Lan revised2021 26–27,58,71; Milne2008 29–31,36,75–76; PRS2026 Theorem3.4 12–13 and fullAppendixB35–37. Exact actor-specific native/extracted reading scopes are in the retained comparisons.'
reasons = {
    theorem: 'Every finite and compatible formal filtration object has the displayed inverse; algebraic Hom has the formal-graph inverse. The exact algebraic object image consists of the objects admitting a filtration-compatible special-fiber polarization. Poincare pullbacks give the ample system and EGA gives the object inverse. The rational alternating criterion is proved equivalent integrally for every polarization degree. All dimension0/1 objects occur; the nonzero-polynomial nested-ball construction excludes objects in every graph residue ball for every fixed fiber of dimension>=2.',
    example: 'The explicit F5 product has Frobenius fields Q(i) and Q(sqrt(-11)) with non-root-of-unity ratios, so both geometric off-diagonal Hom groups vanish. Every polarization is diag(d1lambda1,d2lambda2). The specified direct summand has inverse crystalline pairing5/d2, nonzero for all positive d2, so the exact image criterion excludes every algebraic realization and every target isomorphism. Independently rerun finite arithmetic supports the displayed data; the geometric conclusions are proved symbolically.'
}
for number, label, env in [(459,theorem,'theorem'),(460,example,'example')]:
    start = fragment.index('\\begin{' + env + '}')
    end = fragment.index('\\end{' + env + '}', start) + len('\\end{' + env + '}')
    statement = fragment[start:end]
    refs = '; '.join(x['record_at'] for x in checks[label])
    add('INVENTORY.tsv', dict(row_id=f'BV-CURRENT-{number:04d}', source='paper', source_id=label, kind=env, statement=statement, place=chapter, printed_label=label, status='proved', checks=json.dumps(checks[label],ensure_ascii=False), credited_to=human + '; current construction and checks: ' + credit, reason=reasons[label], assessment_state='assessed', current_statement_ids=f'BV-CURRENT-{number:04d}', source_record_refs='records/work_in_progress/c8_abelian_lift_root_comparison.md; records/work_in_progress/c8_abelian_lift_equivalence_postfreeze_comparison.md', assessment_note='Complete new source correction printed. No new original E/A disposition or inherited worklist unit is claimed; no priority claim.'), 'row_id')
    add('PROVENANCE_ACCESS.tsv', dict(statement_id=label, tier='d', origin='Exact current assertion assembled from the cited human deformation, crystalline duality, algebraization and elliptic inputs.', statement_faithfulness=reasons[label], formal_or_ai_check=refs, human_expert_review='None newly recorded.', source_locators=locators, page='Awaiting next matching build.'), 'statement_id')
    add('PROVENANCE.tsv', dict(statement=label, role='uses', names=human, sources='PeriodMessingCrystals1972; PeriodBerthelotMessingCrystalline1979; PeriodEGAIII1; PeriodLanArithmeticCompactifications2021; PeriodMilneAV2008; PeriodPannyRobertSferlazza2026', locators=locators, new_and_whose='Exact construction and proof by ' + credit + '; no priority claim.', read='records/work_in_progress/c8_abelian_lift_root_comparison.md; records/work_in_progress/c8_abelian_lift_equivalence_reproof.md; records/work_in_progress/c8_abelian_lift_equivalence_postfreeze_comparison.md', checked_by=credit + '; /root; /root/abelian_lift_equivalence', checked_at=now), 'statement')

source_refs = '; '.join(x['record_at'] for x in checks['source-finding:109'])
add('SOURCE_FINDINGS.tsv', dict(finding_id='BV-SF-0109', finding_key='ABELIAN-LIFT-ALGEBRAIC-ESSENTIAL-IMAGE', source='Lorenz Panny, Damien Robert, Alessandro Sferlazza, Hensel-lifting black-box algorithms and fast trace computation for elliptic-curve endomorphisms', source_version='28September2026 author PDF780993bytes SHA2562b7df997e5a2122be65f5f64b30b4c6ff5157763402e50a39478ebd62377fbdd', bibliography_key_or_inline_id='PeriodPannyRobertSferlazza2026', exact_source_locator='Theorem3.4 pp12–13; first algebraization passage in proofp13; completeAppendixB pp35–37, initial passagep35.', source_claim_in_its_notation='The functor from all abelian schemes over W(Fq) to all pairs (A,N), with N a direct-summand crystalline Hodge lift and actual filtration-preserving special-fiber homomorphisms, is an equivalence without a dimension or polarization restriction.', finding_kind='False unrestricted algebraic essential-surjectivity assertion; explicit abelian-surface counterexample and exact essential-image repair.', exact_evidence=reasons[example], corrected_statement_or_repair=reasons[theorem], surviving_source_results='All finite and compatible formal equivalences, the full given-algebraic-lifts Hom criterion and the complete dimension0/1 object scope are proved. No verdict on the source\'s other results.', printed_source_path='chapters/appendix_source_findings.tex', printed_anchor='source-finding:109', review_group='C8 complete abelian-lift equivalence audit', finding_specific_check_limits='Complete literal theorem, proof and AppendixB comparison; primary-assisted independent full-scope freeze before target proof exposure; root whole proof and publication check; post-freeze explicit witness check with independently executed finite arithmetic. Exact primary and incidental scopes retained.', root_resolution_needed='No outstanding step in this complete scoped correction.', printed_source_sha256=sha(appendix), printed_location_basis='Integrated source; next matching AUX binding pending.', registration_status='registered; printed; matching build pending', check_event_refs=source_refs, review_receipt_refs='records/work_in_progress/c8_abelian_lift_root_comparison.md; records/work_in_progress/c8_abelian_lift_equivalence_postfreeze_comparison.md', worker_and_check_limits=credit + '; /root; /root/abelian_lift_equivalence. Human primary results are explicit inputs; no human expert or proof-assistant review claimed.', bibliography_binding_refs='PeriodPannyRobertSferlazza2026; PeriodMessingCrystals1972; PeriodBerthelotMessingCrystalline1979; PeriodEGAIII1; PeriodLanArithmeticCompactifications2021; PeriodMilneAV2008'), 'finding_id')

bib = R / 'TOME_references.bib'
entry = (B / 'agent_work/abelian_lift_equivalence_bibliography_additions.bib').read_text().replace("Author's revised thesis, revision dated 14 March 2021; cited page numbers refer to this revision", 'Revised 14 March 2021')
assert '{PeriodLanArithmeticCompactifications2021,' not in bib.read_text()
with bib.open('a') as f: f.write('\n' + entry)
add('LITERATURE.tsv', dict(identifier='PeriodLanArithmeticCompactifications2021', authors='Kai-Wen Lan', title='Arithmetic Compactifications of PEL-Type Shimura Varieties', date='May2008; revised14March2021', used_for='Exact polarizable essential image; compatible Poincare ample system; normal-base projectivity input.', reading_scope=credit + '; root actual native26,27,58,71; worker exact scopes in frozen assessment and post-freeze comparison. RaynaudXI.1.13 is credited through Lan\'s inspected attribution; its original proof was not directly read.', address='https://www.kwlan.org/articles/cpt-PEL-type-thesis-revision-dense.pdf', local_source_sha256='b1a83e5d1ce1b37bebf2b43736996cece099f1d686353635c860f41b850fade5'), 'identifier')
fields, literature = read('LITERATURE.tsv')
updates = {
    'PeriodPannyRobertSferlazza2026':'Complete target Theorem3.4, proof12–13 and AppendixB35–37 now assessed in source-finding:109; exact replacement thm:abelian-lift-exact-image. Full algebraic essential surjectivity refuted; finite/formal and given-lift morphism scopes retained.',
    'PeriodBerthelotMessingCrystalline1979':'Additional root actual native31,33,34 read, completing the previously viewed32 and27 for the used convention and duality maps.',
    'PeriodMessingCrystals1972':'Additional root actual native171–173 read for formal equivalence and the explicit polarization/algebraization step of the canonical lift.',
    'PeriodEGAIII1':'Additional root actual native158 read, completing the5.4.5proof begun on157; the compatible ample hypothesis is retained.',
    'PeriodMilneAV2008':'Additional used scopes29–31,36,75–76 are separated by actor in the retained source comparison; root complete extracted75–76 read for point counts and Frobenius.'
}
for row in literature:
    if row['identifier'] in updates: row['reading_scope'] += '\n\nC8 abelian-lift correction: ' + updates[row['identifier']]
write('LITERATURE.tsv', fields, literature)
add('GLOSSARY.tsv', dict(french='relèvement de Hodge compatible avec une polarisation', english='polarization-compatible Hodge lift', notation=r'\(\lambda^*\delta_A^{-1}\operatorname{Ann}(N)\subseteq N\)', meaning='A crystalline direct-summand Hodge lift satisfying the displayed equation for some actual special-fiber polarization. This criterion gives the exact algebraic essential image; no choice of polarization is added to the object.', defined_tome=theorem, notes='The integral criterion is equivalent to isotropy for the rational inverse polarization form, including p-divisible polarization degree.'), 'english')

with (W / 'c8_abelian_lift_root_comparison.md').open('a') as f:
    f.write('\n\n## Completed publication and source comparison\n\nAt ' + now + ', we integrated the fully read 658-line publication, the complete source-finding appendix and the final post-freeze comparison. We added stable proof labels, promoted the appendix heading to a section and bound source-finding:109. The long printed digest was moved to the retained assessment record, where its bytes are unchanged. The Lan bibliography note now contains publication metadata only. The full mathematical text is unchanged. We additionally actually viewed Berthelot–Messing printed31,33,34. The exact object theorem and explicit example receive CURRENT0459 and CURRENT0460; the eighteen prior original E/A decisions are unchanged.\n')
with (R / 'NEW_FINDINGS.md').open('a') as f:
    f.write('\n\n## Exact abelian-lift image and an explicit obstruction — ' + now + '\n\nCURRENT0459 proves the finite/formal equivalences and the exact polarizable algebraic essential image; CURRENT0460 gives the explicit F5 product obstruction. Both full proofs are in the period chapter. Source finding109 refutes the unrestricted object claim in PRS2026 Theorem3.4 and preserves its finite/formal, given-lift Hom and elliptic scopes. No original E/A row is decided by this separate primary-source correction.\n')
with (R / 'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n\n## Exact abelian-lift correction printed — ' + now + '\n\nCURRENT0459–0460 and source-finding109 are integrated with their complete checked proofs, actual object/arrow inverses and independently rerun finite arithmetic. The source has been read through its complete proof and AppendixB. All18original C8 decisions remain; this adds two current proved statements and one complete primary-source correction.\n')
p = R / 'TOME.tex'; text = p.read_text()
anchor = 'p.~\\pageref{prop:period-one-place-frobenius}.\n\\end{enumerate}'
assert text.count(anchor) == 1
text = text.replace(anchor, r'''p.~\pageref{prop:period-one-place-frobenius}.
\item We give the exact finite, formal, and algebraic abelian-lifting
functors and their inverses. The algebraic image is precisely the
polarization-compatible part, and an explicit product over
\(\mathbf F_5\) refutes unrestricted algebraic essential surjectivity;
Theorem~\ref{thm:abelian-lift-exact-image} and
Example~\ref{ex:abelian-lift-f5-obstruction},
pp.~\pageref{thm:abelian-lift-exact-image}--\pageref{ex:abelian-lift-f5-obstruction};
source finding~\ref{source-finding:109}.
\end{enumerate}''',1); p.write_text(text)
p = R / 'PLAN_OF_TOME.tex'; text = p.read_text(); text = text.replace('the non-CM absolute Frobenius obstruction at every unramified good place, and harmonic Maass primitives', 'the exact algebraic image of crystalline abelian lifts, the non-CM absolute Frobenius obstruction at every unramified good place, and harmonic Maass primitives',1); p.write_text(text)
p = R / 'TOME_PLAN.md'; text = p.read_text(); text += '\n\nThe exact abelian-lift theorem and explicit F5 obstruction are now printed as CURRENT0459–0460; source-finding109 records the complete primary-source correction. The independently reconstructed full general theorem was frozen before target-proof exposure; the explicit witness was checked afterwards with independent arithmetic.\n'; p.write_text(text)
state_path = W / 'c8_current_state.json'; state = json.loads(state_path.read_text())
state['utc'] = now
for name in ['INVENTORY','CHECK_EVENTS','PROVENANCE_ACCESS','PROVENANCE','LIBRARY_LINKS','VERDICTS','SOURCE_FINDINGS','LITERATURE']:
    state['counts'][name] = len(read(name+'.tsv')[1])
rows = read('INVENTORY.tsv')[1]
state['counts']['blank_status'] = sum(not row['status'].strip() for row in rows)
state['counts']['current_statements'] = sum(row['row_id'].startswith('BV-CURRENT-') for row in rows)
state['counts']['bib_entries'] = len(re.findall(r'@\w+\s*\{',bib.read_text()))
state['current_results_added_this_session'] = 11
state['source_findings_added_this_session'] = 8
state['provenance_tiers']['d'] += 2
state['active_work'] = [x for x in state['active_work'] if not x.startswith('Complete frozen abelian-lift audit')]
state_path.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(utc=now,current=['BV-CURRENT-0459','BV-CURRENT-0460'],source_finding='BV-SF-0109',counts=state['counts'],checks=checks),ensure_ascii=False,indent=2))
