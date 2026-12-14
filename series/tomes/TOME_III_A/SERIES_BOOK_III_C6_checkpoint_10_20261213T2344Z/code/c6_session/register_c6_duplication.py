from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, hashlib, collections

B = Path('SERIES_BOOK_III_C6'); A = B / 'TOME_III_A'
now = datetime.now(timezone.utc).isoformat()
rel = 'chapters/01ap_full_duplication.tex'
proposal = A / 'records/work_in_progress/01ap_full_duplication_proposal.tex'
assert hashlib.sha256(proposal.read_bytes()).hexdigest() == '7435abc9567a6ed2138a0d89ccd8d838d18d82e6b2fe6fa5e5d63f22fa0532fc'
s = proposal.read_text()
start = s.index(r'\begin{lemma}[The full semilinear beta law]')
end = s.index(r'\end{lemma}', start) + len(r'\end{lemma}')
s = s[:start] + r'''\paragraph{Two further derivations of the semilinear law.}
Lemma~\ref{lem:c6and-beta-crossed} already proves this law on the
whole gentle group. On its subgroup \(G\), we retain the following
two complete derivations for the present duplication argument:
\begin{equation}\label{eq:c6dup-semilinear-beta}
 B_{gh}(X,Y)=B_g(X,Y)B_h(X^{\lambda_g},Y^{\lambda_g}).
\end{equation}
''' + s[end:]
count = 0
def anchor(match):
    global count
    count += 1
    return match.group() + '\n' + r'\proofanchor{sec:c6dup-full:proof-' + str(count) + '}'
s = re.sub(r'\\begin\{proof\}(?:\[[^\n]*\])?', anchor, s)
assert not (A / rel).exists()
(A / rel).write_text(s)

def load(name):
    with (A / name).open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t'); return r.fieldnames, list(r)
def save(name, fields, rows):
    with (A / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t'); w.writeheader(); w.writerows(rows)

native = {
 'A-6ddceae0f63e04616ac0': ('lem:c6dup-normalized', '101.12'),
 'A-614c7ccfebc776aa9915': ('thm:c6dup-full', '101.69'),
 'A-6c15a975f57f37ce4826': ('lem:c6dup-composition', '101.71'),
 'A-42c591af54bcf8086443': ('thm:c6dup-dyadic', '101.90'),
 'A-6b463da9ef24f07b80a7': ('thm:c6dup-dyadic', '152.115'),
 'A-7519b1736c898f5917c7': ('cor:c6dup-main', '101.10'),
 'A-13403734673c7606ee30': ('thm:c6dup-Kn-distribution', '101.24'),
 'A-a6d7250a373e07253739': ('cor:c6dup-full-M-main', '101.38'),
}
aux = 'prop:c6dup-arithmetic'
labels = list(dict.fromkeys([x[0] for x in native.values()] + [aux]))
existing_labels = ['lem:c6and-beta-crossed', 'thm:aq-all-odd-companion-equality']
stm = {}
for label in labels:
    matches = [m for m in re.finditer(r'\\begin\{(lemma|theorem|proposition|corollary)\}.*?\\end\{\1\}', s, re.S) if r'\label{' + label + '}' in m.group()]
    assert len(matches) == 1, label
    stm[label] = (matches[0].group(1), matches[0].group())
ih, inv = load('INVENTORY.tsv'); by = {r['row_id']: r for r in inv}
for rid in native: assert not by[rid]['status'], rid
eh, es = load('CHECK_EVENTS.tsv'); added = []
def event(cid, actor, typ, outcome, which, scope, record, date=now):
    assert not any(e['check_id'] == cid for e in es)
    e = dict(statement_id='; '.join(which), date=date,
        who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / ' + actor,
        type=typ, outcome=outcome, scope=scope, record=record, check_id=cid)
    es.append(e); added.append(e)
all_labels = labels + existing_labels
event('C6-A-DUPLICATION-SOURCE', 'proof_programs', 'targeted proof check',
 'PASS: full source-aware reconstruction with actual human theorem interfaces', all_labels,
 'Complete913-line source-aware note reconstructs the normalized Fox proof without nonunit cancellation, the full-multiplier semilinear law, arithmetic-only monomiality with its canonical exponent, normalized-plus-arithmetic gluing, the separate conditional-theorem deduction, finite gamma composition, dyadic iteration and the direct full-M companion argument. Received proofs were read before this procedure. The full Kn theorem and the complete 101.38 conjunction are printed in the combined conversion. The normalized lemma is not a fresh independent result.',
 'records/work_in_progress/C6_full_duplication_source_aware.tex; ' + rel)
fresh = [x for x in labels if x not in {'lem:c6dup-normalized', 'thm:c6dup-Kn-distribution', aux}] + existing_labels
event('C6-A-DUPLICATION-INDEPENDENT', 'full_duplication_fresh', 'independent re-proof',
 'PASS: complete separate same-model statement-led procedure at its shared interfaces', fresh,
 'The942-line proof froze before reading the913-line source-aware note or received/current target proofs. Full normalized N duplication, full Kn distribution, arithmetic multiplication on H, the cyclic-cover scalar and first-layer companion formulas were explicitly supplied inputs. The worker rederived full-GT duplication, both composition laws, every dyadic identity, all completed/finite/formal clauses and the all-M companion with definability. It saw the opening of the primary Furusho Theorem3.1 proof on p102 while checking the arithmetic group-ring sign; this exposure is declared, and no reconstruction of normalized N duplication from that proof is credited. The additional101.38 statement-only deduction froze20:06:12 before comparison and uses the already proved global cubic comparison. The semilinear-law scope of this procedure is G, not a new independent proof on the larger gentle group. Full human Kn and Anderson proofs are not claimed independently reproved. The shared NH gluing is one method, while abelian-extension composition is distinct from the source gamma method.',
 'records/work_in_progress/C6_full_duplication_fresh.tex; records/work_in_progress/C6_full_duplication_fresh_freeze.json; records/work_in_progress/C6_full_m_main_statement_derivation.tex',
 '2026-12-13T20:03:54+00:00')
event('C6-A-DUPLICATION-COMPARISON', 'full_duplication_fresh', 'targeted proof check',
 'PASS: complete post-freeze comparison and lossless combined mathematics', all_labels,
 'All913 source-aware lines were read after authorization. The combined936-line proposal preserves both full semilinear proofs, both full composition proofs, the corrected normalized Fox proof, the distinct conditional-theorem route, integral separation, exact Kn descendant and multiplicativity, actual compact scalar and reciprocal-pair trace accounting. Existing101.85 is an additional method, not a newly decided occurrence. Root canonical editing recognizes that the semilinear lemma is already proved in01ao, retains its two full derivations as an additional-proof paragraph, adds proof anchors and registers the actually present arithmetic proposition. The proposal summary overlooked that arithmetic proposition; the actual text determines the register.',
 'records/work_in_progress/C6_full_duplication_postfreeze_comparison.tex; records/work_in_progress/01ap_full_duplication_proposal.tex; ' + rel)
event('C6-A-DUPLICATION-ROOT', 'root', 'targeted proof check',
 'PASS: complete native statements, both derivations and entire canonical conversion checked', all_labels,
 r'Root read all913 source-aware lines, all942 fresh lines, the complete101.38 addendum, all936 combined proposal lines and the entire comparison note. The check verifies the positive Schreier convention, the distinct inverse-word Fox derivatives, four-triple elimination using no division by t-1/t+1/2, full completed coefficient scope, geometric-sum units, the actual H-only monomial input, NS/Ihara generator inversion, integral delta_a delta_b=delta_ab, and both composition proofs. In the abelian extension, s(x)^r=Q_r(x)s(x^r) gives Q_mn=Q_m^n Q_n(x^m); the coset calculation retains every E_m(alpha) denominator and covers arbitrary representatives. Dyadic exponents are then j2^j rho2. The companion uses actual compact homology, kills only the odd-order root factor, and counts reciprocal pairs once. FullM cubic equality is a previously accepted interface. All eight whole native cells remain unchanged. No arbitrary-order Anderson identity on full GT, new GT membership or human expert review is inferred.',
 rel + '; records/work_in_progress/C6_full_duplication_postfreeze_comparison.tex')
event('C6-A-DUPLICATION-CONTROLS', 'root', 'computation or formal certificate',
 'PASS: both complete programs read and root-rerun at their finite scopes', all_labels,
 'Source program:19 check groups with4 rejected wrong alternatives, covering left Fox differentiation, inversion signs, two different inverse words, 1+x rather than2x, Laurent elimination, the full multiplier matrix, exact opening-map basis cases, gamma exponents, denominator omission, logarithmic-derivative telescoping and dyadic exponents. Fresh program:80 geometric-sum normalization cases,1088 Schreier sign cases on64 free commutator words,3 beta-inversion polynomials,384 root-coset cases including192 noncanonical representative cases and m=1/n=1. These are finite algebra controls, not GT-membership tests or proofs by enumeration. Root reran source controls (completed session69380) and fresh controls at20:05UTC; no extra duplicate run is claimed.',
 'code/c6_full_duplication_controls.py; code/c6_full_duplication_controls.json; code/c6_full_duplication_fresh_controls.py; code/c6_full_duplication_fresh_controls.json')
event('C6-A-DUPLICATION-PRIMARY', 'root', 'targeted proof check',
 'PASS: exact bounded previously inspected human inputs and convention matching', all_labels,
 'Root previously personally read the full Enriquez Section8 theorem/proof, Lemmas8.2–8.5 and Remarks8.6–8.7 in the supplied primary TeX and checked the same-version PDF at authorp32; Furusho primary text pp97–108 and actual pp103,104,106,107 images were read in this session. The source worker read the relevant complete primary sections, and the fresh worker records its pp100–102 pre-freeze and pp103–107 post-freeze exposure. Enriquez Theorem8.1eq50 and Remark8.6 are credited as known results. Anderson multiplication is used via Furusho Section2.3/Remark2.4p101; original Anderson Corollary8.6.3 and original Ihara factorization proofs were not read. No full-source rereading is claimed during this integration.',
 'LITERATURE.tsv; SOURCE_FINDINGS.tsv; ' + rel)

sid = 'C6:TOME_III_A:' + aux
rid = 'A-' + hashlib.sha256(sid.encode()).hexdigest()[:20]
assert rid not in by
r = {k: '' for k in ih}
r.update(row_id=rid, source='ours', source_locator=rel, source_id=sid, id_namespace='C6',
 kind=stm[aux][0], origin='known human theorem in the stated canonical marking',
 source_statement=stm[aux][1], source_classification_as_received=json.dumps({'supporting_result': True, 'human_statement_source': 'Furusho2003 Section2.3/Remark2.4p101, reporting Anderson'}), inherited_check_count='0', checks=json.dumps({'this_run': []}))
inv.append(r); by[rid] = r; native[rid] = (aux, '')
known = {'thm:c6dup-Kn-distribution', aux}
for rid, (label, number) in native.items():
    r = by[rid]
    r.update(statement=stm[label][1], printed_label=label,
      status='known, cited' if label in known else 'proved',
      place='Chapter1; ' + rel + '; ' + r'\pageref{' + label + '}; scheduled checkpoint06 compilation.',
      credited_to='Enriquez, Theorem8.1eq50 and Remark8.6; Anderson arithmetic multiplication via Furusho Section2.3/Remark2.4; Ihara beta factorization via Furusho; Furusho conditional Theorem3.1 and multiplication Lemma3.2/Theorem3.4; the earlier full-IV and Kummer-image proofs. Source-aware, separate same-model and root checking actors are individually recorded in CHECK_EVENTS.',
      reason='Complete stated domain and every native clause established. Full Kummer distribution and arithmetic-only multiplication retain their human attribution; the other assertions are the precisely stated deductions and corrected normalization.',
      statement_faithfulness='Native source_statement unchanged. Whole finite-character/completed/formal domains and integral exponents preserved. The two dyadic occurrences share one printed theorem. No full arbitrary-order Anderson identity is asserted on GT.',
      formal_or_ai_check='Complete source-aware reconstruction and root step/program review; separate statement-led main-theorem procedure with shared normalized, arithmetic, full-Kn and cover interfaces and actual human proof exposure declared. Normalized N lemma is source-aware; known human input proofs are not newly claimed independently reconstructed.',
      human_expert_review='No human expert review of the manuscript claimed.',
      processing_state='Integrated before scheduled checkpoint06 compiled-source capture.',
      publication_boundary='Full GT and actual arithmetic domains kept distinct. Complete proved deductions, not a new human-source priority claim or resolution of the remaining tame gates.')
    c = json.loads(r['checks']) if r['checks'] else {}
    c.setdefault('this_run', []).extend(e for e in added if label in e['statement_id'].split('; '))
    r['checks'] = json.dumps(c, ensure_ascii=False, separators=(',', ':'))
for r in inv:
    if r['printed_label'] in existing_labels:
        c = json.loads(r['checks']) if r['checks'] else {}
        c.setdefault('this_run', []).extend(e for e in added if r['printed_label'] in e['statement_id'].split('; '))
        r['checks'] = json.dumps(c, ensure_ascii=False, separators=(',', ':'))
save('INVENTORY.tsv', ih, inv); save('CHECK_EVENTS.tsv', eh, es)
th, tiers = load('HUMAN_ACCESS_TIERS.tsv'); ph, prov = load('PROVENANCE.tsv')
for label in labels:
    assert not any(r['statement_id'] == label for r in tiers)
    tiers.append(dict(statement_id=label, tier='a' if label in known else 'd',
      scope='Known human statement at the precisely cited inspected source, transported to the canonical marking; original Anderson proof not inspected.' if label in known else 'Complete compound deduction from cited human and already accepted internal inputs; no priority or newly found human whole-proof claim.',
      evidence=rel + '; LITERATURE.tsv; CHECK_EVENTS.tsv', recorded_at=now))
for label in all_labels:
    prov.append(dict(statement=label, role='Human results and methods; exact full-domain deductions and additional proof methods',
      names='Enriquez; Anderson; Ihara; Furusho; earlier precisely credited full-IV and normalization authors',
      sources='C5AEnriquez2007; C5AFurusho2003; C5AArithmeticQuotient2026; accepted canonical full-IV/Kummer/cover inputs',
      locators='Enriquez Section8 Thm8.1eq50 and Remark8.6, authorpp30–32; Furusho Sections2.2–2.3pp100–101, Thm3.1pp102–104, Lemma3.2/Thm3.4p104, Lemmas4.1–4.4pp105–107 with recorded bounded corrections.',
      new_and_whose='Both full semilinear derivations and both composition methods retained. Normalized Fox calculation is corrected at its exact zero-coordinate scope. FullM companion is an additional method for an already decided result. No new occurrence or independence credit is inferred from repeated presentation of the semilinear law. Kn and arithmetic multiplication remain credited human results.',
      read='Root read complete913-line source,942-line fresh,936-line combined, whole addendum and comparison, both complete programs and every native statement. Primary reading scopes and the pre-freeze Furusho proof exposure are explicit in CHECK_EVENTS.',
      checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / individual actors in CHECK_EVENTS.tsv', checked_at=now))
save('HUMAN_ACCESS_TIERS.tsv', th, tiers); save('PROVENANCE.tsv', ph, prov)
lh, links = load('LIBRARY_LINKS.tsv')
for rid, (label, number) in native.items():
    if not number: continue
    assert not any(x['eid'] == by[rid]['source_id'] for x in links)
    links.append(dict(eid=by[rid]['source_id'], library_number=number, tome='TOME_III_A', label=label, theorem_number='', page=''))
save('LIBRARY_LINKS.tsv', lh, links)
lh, lit = load('LITERATURE.tsv')
for r in lit:
    if r['identifier'] in {'C5AEnriquez2007', 'C5AFurusho2003'}:
        r['where_used'] += ' | ' + rel
        r['verification'] += ' C6 full-duplication integration reuses the actual bounded readings and adds complete convention matching. Full Kn/Remark8.6 and H-only Anderson multiplication are kept distinct. Source/fresh/root exposures are recorded separately; no new whole-paper or original Anderson/Ihara proof reading is inferred.'
save('LITERATURE.tsv', lh, lit)
p = A / 'TOME_BODY.tex'; body = p.read_text()
body = body.replace(r'\input{chapters/02_relation_IV_outer_reduction.tex}', r'\input{' + rel + '}\n' + r'\input{chapters/02_relation_IV_outer_reduction.tex}')
p.write_text(body)
with (A / 'chapters/00_new_findings.tex').open('a') as f:
    f.write(r'''

\paragraph{Full duplication after Furusho and Enriquez.}
Theorem~\ref{thm:c6dup-full} proves duplication in every full completed
coefficient algebra with the canonical exponent. The corrected normalized
Fox proof and the direct deduction from Furusho are both retained.
Theorem~\ref{thm:c6dup-dyadic} gives every dyadic multiplication identity;
its two composition proofs use gamma cancellation and an abelian extension.
Enriquez's full distribution theorem and integral coordinate
multiplicativity are credited in Theorem~\ref{thm:c6dup-Kn-distribution}.
The additional companion proof and Corollary~\ref{cor:c6dup-full-M-main}
retain the complete multiplier-kernel domain. Arbitrary-order arithmetic
monomiality is invoked only on the arithmetic image.
''')
with (A / 'DECISIVE_STEPS.md').open('a') as f:
    f.write(r'''

## C6: full duplication and every dyadic identity

The normalized Fox elimination takes place in the full completed ring and divides by none of \(t-1,t+1,2\). The two inverse words have different derivatives; the correct square derivative is \(1+x\). The full semilinear law makes \(X^{2\rho_2(g)}B_g(X,X)/B_g(-1,X)\) a crossed defect. Its value is one on \(N\) and on the actual arithmetic image, so \(G=NH\) gives full duplication. Arithmetic monomiality is not promoted to full GT. Simultaneous generator inversion fixes the NS/Ihara sign.

For multiplication composition, the constant denominators \(E_m(\alpha)\) are indispensable: the source program rejects their omission. The complete gamma proof and the abelian-extension proof both count each coset once. The latter follows from \(s(x)^r=Q_r(x)s(x^r)\) and the symmetric cocycle identity, using only units. Enriquez's opening maps give \(\delta_a\delta_b=\delta_{ab}\) on the profinite free basis, and hence actual integral exponent multiplicativity. Dyadic induction therefore has no torsion cancellation. The companion kills the odd-order Kummer root factor and applies the exact first-layer trace once per reciprocal pair. Both complete programs were read and rerun; their finite cases are not GT-membership tests. The full proof and all distinct methods are in01ap.
''')
with (A / 'NOTATION.md').open('a') as f:
    f.write(r'''

## C6 full duplication

Section01ap uses \(\rho_n=\ell_n(f)\) in the canonical NS embedding and \(E_{n,h}(X)=X^{-n\rho_n(h)}\) on the actual arithmetic image. Changing Schreier representatives alone does not negate \(\ell_n\); simultaneous generator inversion does. The normalized descendant \(D_n(g)\) is a GT pair; the local symbol \(D_r(x)\) in the abelian-extension proof is a denominator product, distinguished by its argument. The full semilinear law is the restriction of the already proved gentle-domain lemma, with two additional derivations, not a new supporting result.
''')
msg = '\n## Full duplication integrated — ' + now + '\n\nEight native occurrences are decided: seven proved deductions and the known, cited full Enriquez distribution theorem. One supporting arithmetic-multiplication proposition is recorded as known and cited. The previously proved gentle semilinear lemma and full-M companion retain additional complete methods but receive no duplicate supporting/native rows. Root checked both whole derivations, all936 combined lines, the101.38 statement-only addendum and both programs. The same-model independent scope and shared inputs are explicit. Section01ap is now canonical and will enter the scheduled checkpoint06 build. The remaining universal tame tests and ordinary relative quotient remain undecided.\n'
for p in [B / 'PROGRESS_LEDGER.md', A / 'REPORT.md', A / 'NEW_FINDINGS.md']:
    with p.open('a') as f: f.write(msg)
print(json.dumps({'at': now, 'inventory': len(inv), 'counts': dict(collections.Counter(r['status'] for r in inv)), 'checks': len(es), 'tiers': len(tiers), 'provenance': len(prov), 'links': len(links), 'literature': len(lit), 'proof_anchors': count}, indent=2))
