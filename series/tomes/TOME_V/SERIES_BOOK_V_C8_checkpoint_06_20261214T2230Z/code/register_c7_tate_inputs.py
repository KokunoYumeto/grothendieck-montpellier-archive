"""Print the checked Milne Tate lemmas and record both as known, cited inputs."""
from pathlib import Path
import datetime, hashlib, json, re
from register_c7_cycle_normalization import P, read_tsv, encode_tsv, row, add_bib_field

W = 'records/work_in_progress/'
PREFIX = W + 'milne_av_tate_isogeny_'
CHAPTER = 'chapters/04_period_comparison.tex'
ACTOR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C7'
LABELS = ['lem:tate-isogeny-cokernel', 'lem:tate-submodule-realization']
PROOFS = ['proof:tate-isogeny-cokernel', 'proof:tate-submodule-realization']
COMPARISON = PREFIX + 'printing_comparison.md'
WRITER = PREFIX + 'targeted_check.tex'
ROOT = PREFIX + 'root_derivation.tex'
FULL_SCOPE = [
    'Entire Milne IV.2.2 over every field: prime-to-characteristic torsion projections, the fixed isogeny Tate cokernel canonically identified with its ell-primary kernel, all continuous Galois-equivariant maps and both inverse quotient constructions. The actual opposite isogeny and its degree are computed, and the two native naming presentations are related by inverse object/morphism maps. The closing complex period comparison proves the exact finite and inverse-limit relationship with CURRENT0446.',
    'Entire Milne IV.2.3: every Galois-stable finite-index Z_ell-submodule W is the exact Tate image of an ell-power-degree isogeny over the same field. The quotient A/N_W, factor gamma_W, both multiplication composites, degree, kernel quotient and finite torsion quotient are explicit, with both inverse identities and the equality of the Tate image to W.'
]
CREDIT = ('J. S. Milne, Abelian Varieties, version2.0, title16March2008 and revision-list17March2008 retained separately; ChapterIV Lemmas2.2--2.3, printed135--136, with I.7.1--7.3 and IV.2.1 quotient inputs. These are known human-source results. Complete source-exposed derivations and explicit inverse-map comparisons: ' + ACTOR + '; /root/restore_state and /root. No independent discovery or new human expert review is claimed.')

def main():
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    receipt = json.loads((P / (PREFIX + 'printing.freeze.json')).read_text())
    for group in ['outputs', 'immutable_inputs_verified']:
        for name, item in receipt[group].items():
            assert hashlib.sha256((P / W / name).read_bytes()).hexdigest() == item['sha256']
    fragment = (P / (PREFIX + 'chapter_fragment.tex')).read_text()
    assert len(fragment.splitlines()) == 610
    assert fragment.count('part (a)') == 2
    printed = fragment.replace('part (a)', 'the coordinate-projection construction above')
    names = ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'PROVENANCE.tsv',
             'PROVENANCE_ACCESS.tsv', 'QUESTIONS.tsv', 'GLOSSARY.tsv']
    tables = {name: read_tsv(name) for name in names}
    old = {name: (P / name).read_bytes() for name in names + [
        CHAPTER, 'TOME_references.bib', 'REPORT.md', 'PROGRESS_LEDGER.md',
        'OPEN_DECISIONS.md', 'DECISIVE_STEPS.md', 'NOTATION.md']}
    ih, inv = tables['INVENTORY.tsv']
    eh, events = tables['CHECK_EVENTS.tsv']
    ph, prov = tables['PROVENANCE.tsv']
    ah, access = tables['PROVENANCE_ACCESS.tsv']
    qh, questions = tables['QUESTIONS.tsv']
    gh, glossary = tables['GLOSSARY.tsv']
    assert (len(inv), len(events), len(prov), len(access)) == (5598,1951,802,448)
    assert sum(not x['status'].strip() for x in inv) == 4633
    assert all(x['row_id'] not in ['BV-CURRENT-0448','BV-CURRENT-0449'] for x in inv)
    chapter = old[CHAPTER].decode()
    labels = re.findall(r'\\label\{([^}]+)\}', printed)
    assert len(labels) == len(set(labels))
    assert not set(labels) & set(re.findall(r'\\label\{([^}]+)\}', chapter))
    marker = r'\subsection{Cyclic quotients and the projective Tate action}'
    assert chapter.count(marker) == 1
    insertion = printed.rstrip() + '\n\n'
    new_chapter = chapter.replace(marker, insertion + marker, 1)
    assert new_chapter.replace(insertion + marker, marker, 1) == chapter
    statements = list(re.finditer(r'\\begin\{lemma\}.*?\\end\{lemma\}', new_chapter, re.S))
    statements = [next(m for m in statements if '\\label{' + label + '}' in m.group()) for label in LABELS]
    additions = {name: [] for name in names if name != 'QUESTIONS.tsv'}

    def event(index, who, kind, outcome, date):
        ev = dict(statement_id=LABELS[index], date=date, who=ACTOR+'; '+who,
                  type=kind, outcome=outcome)
        additions['CHECK_EVENTS.tsv'].append(ev)
        return dict(ev, record_at='CHECK_EVENTS.tsv:' + str(len(events)+len(additions['CHECK_EVENTS.tsv'])+1))

    a = [event(0, '/root/restore_state', 'targeted proof check',
        'Complete source-exposed476-line writer proof '+WRITER+' SHA256a1b18398a9fc68464b2be09f764c727971fe9668a7f20c6ff90b6648114bd65c. Full IV.2.2 target and native135,32--34,36,38--39 read at recorded scopes. The actual finite delta/xi, primary projection, coherent inverse on the image and Tate quotient inverse are proved. The observation and possible naming issue were disclosed before this proof; no independent-discovery claim.',
        '2026-12-14T12:44:09.029443+00:00'),
        event(0, '/root', 'targeted proof check',
        'Complete216-line root derivation '+ROOT+' SHA256776418d13272db2e9a3e0d940aee78a2f8635219db0fd56f0dc1dde3d24a96b6. Root had prior native135 and the full127-line packet plus disclosed map/conclusion messages, and froze before opening the full writer proof. The division-chain quotient inverse and coherent kernel lift are proved. This covers IV.2.2; it is not credited with independently deriving the additional entire IV.2.3 construction.',
        '2026-12-14T12:45:25.461469+00:00'),
        event(0, '/root; /root/restore_state', 'used and rechecked in this run',
        'The full frozen476/216 proofs and87-line comparison were read. Root then read every line of the final610-line printable,233-line printing comparison,48-line bibliography scope and91-line freeze receipt. The two quotient inverses agree via the explicit common Tate vector; annihilating exponents are compared, including zero. Quotient variety, opposite isogeny, all degree/cokernel distinctions, inverse data-name maps and the complex period bridge are checked. The two unnumbered part(a) cross-references are replaced only by the coordinate-projection construction above. '+COMPARISON+'; no executable control or new independent-proof event.',
        now)]
    b = [event(1, '/root/restore_state', 'targeted proof check',
        'The additional full IV.2.3 argument is included in the frozen476-line source-exposed writer proof '+WRITER+'. Native136 statement and displayed proof were read. The finite-index stable W gives N_W=pi_n(W), quotient B_W=A/N_W, and gamma_W[q]=ell^n q; both multiplication composites and the exact image W are derived. This event has the writer scope; it does not extend the shorter root216 proof.',
        '2026-12-14T12:44:09.029443+00:00'),
        event(1, '/root; /root/restore_state', 'targeted proof check',
        'Complete final610-line derivative,233-line comparison and exact bounded bibliography read. Root had actually viewed native136 after its earlier IV.2.2 freeze; compositor freshly viewed135--136. The maps A[ell^n]/N_W to ker(gamma_W) and {a:ell^n a in N_W}/N_W to B_W[ell^n] have their actual lift inverses. Naturality gives pi_n(im Tgamma_W)=N_W, and both submodules contain ell^nT, proving equality to W. Quotient evaluation/lifting and W=T, W=ell^nT, dimension-zero cases are checked. Known cited Milne input, without a novelty or independent-discovery claim.',
        now)]
    for index, evs in enumerate([a,b]):
        label = LABELS[index]
        statement = statements[index].group()
        refs = '; '.join(x['record_at'] for x in evs)
        additions['INVENTORY.tsv'].append(row(ih,
            row_id=f'BV-CURRENT-{448+index:04d}', source='paper', source_id=label,
            kind='lemma', statement=statement, place=CHAPTER, printed_label=label,
            status='known, cited', checks=json.dumps(evs,ensure_ascii=False),
            credited_to=CREDIT, reason=label+': '+FULL_SCOPE[index],
            assessment_state='complete known-source lemma checked and printed',
            source_statement=statement,
            source_statement_at=CHAPTER+':'+str(new_chapter[:statements[index].start()].count('\n')+1),
            source_proof_at=CHAPTER+'#'+PROOFS[index], source_label=label,
            source_credit=CREDIT, current_statement_ids=json.dumps([label]),
            assessment_note=FULL_SCOPE[index]+' '+COMPARISON))
        additions['PROVENANCE.tsv'].append(row(ph, statement=label, role='uses',
            names='J. S. Milne', sources='Abelian Varieties, version2.0 (2008); PeriodMilneAV2008',
            locators='ChapterIV Lemma2.'+str(2+index)+', printed'+str(135+index)+'; I.7.1--7.3,32--34; IV.2.1,135',
            new_and_whose='Known cited source result; present explicit inverse maps and complete comparison by '+ACTOR+'. '+FULL_SCOPE[index],
            read=COMPARISON+'; '+refs, checked_by=ACTOR+'; /root', checked_at=now))
        additions['PROVENANCE_ACCESS.tsv'].append(row(ah, statement_id=label, tier='a',
            origin='Known cited human-source lemma, with complete source-exposed map derivation and comparison.',
            statement_faithfulness=FULL_SCOPE[index], formal_or_ai_check=refs,
            human_expert_review='None newly recorded.',
            source_locators='Milne AV2008 printed135--136 and named bounded I.7/I.8 inputs; exact native/text scopes in '+COMPARISON,
            page='Printed lemma and complete proof; next matching AUX/page binding pending.'))
    for english, notation, meaning, label in [
        ('Tate cokernel connecting map', 'Theta_alpha:T_ell B -> N_ell',
         'The finite connecting map delta_e followed by the primary projection, evaluated on the e-th Tate coordinate; the induced quotient has both explicit inverse constructions.', LABELS[0]),
        ('Tate submodule quotient realization', 'B_W=A/N_W; gamma_W(q_W(a))=ell^n a',
         'The finite etale quotient and multiplication factor whose Tate image is exactly the given finite-index Galois-stable submodule W.', LABELS[1])]:
        if not any(x['english'] == english for x in glossary):
            additions['GLOSSARY.tsv'].append(row(gh, english=english, notation=notation,
                meaning=meaning, defined_tome=label, notes='Known Milne input with exact maps and inverse identities in the printed proof.'))
    for q in questions:
        if q['item'] == '10':
            q['evidence'] += '; CURRENT0448--0449 print the complete known Milne IV.2.2--2.3 Tate cokernel/submodule inputs and their exact complex-period bridge to CURRENT0446. All original dispositions and period-original census are unchanged by these two known inputs.'
    scope_text = (P / (PREFIX+'bibliography_scopes.bib')).read_text()
    field = 'c7_tate_isogeny_positive_scope_20261214'
    value = scope_text.split(field+'={',1)[1].rsplit('}',1)[0].strip()
    value = ' '.join(value.split())
    value += ' Root subsequently read the entire final610-line printable,233-line comparison,48-line scope and91-line receipt. The two separately numbered lemmas are inventoried as known, cited CURRENT0448--0449 with Milne credited; no new source finding or mathematical-discovery claim. All historical annotations remain unchanged.'
    new_bib = add_bib_field(old['TOME_references.bib'].decode(), 'PeriodMilneAV2008', field, value)
    summary = ('Printed the complete known Milne IV.2.2--2.3 inputs as CURRENT0448--0449, status known, cited. '
        + ' '.join(FULL_SCOPE) + ' Both frozen IV.2.2 proof routes and their comparison remain unchanged. The additional IV.2.3 scope is attributed to the actual writer/compositor and current root check. '
        'The earlier printing proposal suggested no CURRENT rows; the two separately numbered lemmas are recorded here as known human-source inputs, with no novelty or source-error finding. '
        'Five honest check/application events, no computation or independent-discovery event. Inventory5600, blank4633, current449, events1956, provenance804, access450; links312, verdicts276, findings101 and all inherited dispositions unchanged.')
    changes = {CHAPTER:new_chapter.encode(), 'TOME_references.bib':new_bib.encode(),
               'QUESTIONS.tsv':encode_tsv(qh, questions)}
    for name, newrows in additions.items():
        assert old[name].endswith(b'\n')
        changes[name] = old[name]+encode_tsv(tables[name][0],newrows,False)
    for name in ['REPORT.md','PROGRESS_LEDGER.md','OPEN_DECISIONS.md']:
        changes[name] = old[name]+('\n\n## '+now+' — The complete cited Tate-module maps\n\n'+summary+'\n').encode()
    decisive = ('The finite delta_n([b])=[ell^n a] and xi_n([h])=[alpha(a)] are inverse after their exact lift quotients; the compatible transitions yield N_ell. The coherent kernel inverse is J_alpha(b)_n=ell^e c_(n+e). The Tate-lift/division and ordinary division-chain cokernel inverses agree on the explicit common lift u_i. For W, both the constructed image and W are the exact preimage of N_W under pi_n. '
        'Positive controls: [m] has cokernel order ell^(2g v_ell(m)); W=T gives an isomorphism; W=ell^nT gives [ell^n]. Failing control for silently replacing the fixed isogeny: the quotient of E^2 by a cyclic subgroup of order ell has degree ell, whereas its actual opposite multiplication factor has degree ell^3; their Tate matrices diag(ell,1,1,1) and diag(1,ell,ell,ell) multiply to ell I in both orders. All maps and both data-renaming inverses are printed. No program was needed or run.')
    changes['DECISIVE_STEPS.md'] = old['DECISIVE_STEPS.md']+('\n\n## Complete Tate cokernel and submodule maps — '+now+'\n\n'+decisive+'\n').encode()
    changes['NOTATION.md'] = old['NOTATION.md']+('\n\n## Tate inputs — '+now+'\n\nIn '+LABELS[0]+', Omega=k^sep, N=ker(alpha)(Omega), N_ell is its ell-primary subgroup, pi_n is coordinate evaluation, delta_n and xi_n are the finite quotient inverse pair, Theta_alpha is the canonical Tate cokernel map, and J_alpha is the inverse on its kernel. In '+LABELS[1]+', N_W=pi_n(W), B_W=A/N_W, and gamma_W q_W=[ell^n]. The complex-period inverse-limit map is kappa_(ell,X); its finite projections and isogeny naturality are explicitly proved.\n').encode()
    for name, data in old.items():
        assert (P/name).read_bytes() == data
    for name, data in changes.items():
        (P/name).write_bytes(data)
    print(json.dumps(dict(at=now,inventory=5600,blank=4633,current=449,events=1956,
        provenance=804,access=450,links=312,verdicts=276,findings=101,
        status='two known, cited human-source inputs printed',
        chapter_sha256=hashlib.sha256((P/CHAPTER).read_bytes()).hexdigest(),
        fragment_sha256=receipt['outputs']['milne_av_tate_isogeny_chapter_fragment.tex']['sha256'],
        print_only_change='two part(a) prose references expanded; all mathematics and frozen files unchanged')))

if __name__ == '__main__':
    main()
