from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, collections, os

B = Path('/workspace/scratch/6b8fb456713c/SERIES_BOOK_III_C6')
A = B / 'TOME_III_A'
I = B.parent / 'inputs/TOME_III_A/index'
now = datetime.now(timezone.utc).isoformat()
note = 'records/work_in_progress/C6_four_native_arithmetic_occurrences.md'

def load(name, root=A):
    with (root/name).open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)

def save(name, fields, rows):
    p = A/name
    temp = p.with_suffix('.c6_four_native.tmp')
    with temp.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        w.writeheader(); w.writerows(rows)
    os.replace(temp, p)

targets = {
    'A-e1403a868765c6cbec0d': ('prop:c6gentle-frame-homomorphisms', '152.225', 'chapters/01av_gentle_frames.tex', '152.168', 'lem:cubic-two-pure-frame'),
    'A-7f7f98ccc1357a3d3b75': ('prop:aq-cubic-frame-character', '152.66', 'chapters/01aa_cubic_comparison.tex', '101.6', 'lem:fr-cubic-two-character'),
    'A-626230450343a7ae3e46': ('lem:c6occ-character-gluing', '152.145', 'chapters/01as_arithmetic_structural_consequences.tex', '101.53', 'lem:character-gluing'),
    'A-4a29620e94cfda0d81f8': ('lem:aq-joint-rational-kummer', '152.37', 'chapters/01i_general_kummer_parity.tex', '101.5', 'lem:simultaneous-kummer-image'),
}
ih, inv = load('INVENTORY.tsv'); by = {r['row_id']: r for r in inv}
raw = {r['row_id']: r['source_statement'] for r in inv}
assert len(inv) == 10560
assert collections.Counter(r['status'] for r in inv) == {'proved': 258, 'known, cited': 27, '': 10275}
assert all(by[r]['status'] == '' for r in targets)
eh, events = load('CHECK_EVENTS.tsv'); assert len(events) == 515
lh, links = load('LIBRARY_LINKS.tsv'); assert len(links) == 147
ph, prov = load('PROVENANCE.tsv'); assert len(prov) == 342
_, tiers = load('HUMAN_ACCESS_TIERS.tsv'); assert len(tiers) == 246
for t in targets.values():
    existing_ids = {r['row_id'] for r in inv if r['printed_label'] == t[0] and r['status']}
    assert any(r['statement_id'] == t[0] or r['statement_id'] in existing_ids for r in tiers)
_, catalogue = load('LIBRARY.tsv', I); cats = {r['eid']: r for r in catalogue}
texts = {}

def replace_once(text, old, new):
    assert text.count(old) == 1, old[:120]
    return text.replace(old, new, 1)

for rid, (label, num, rel, existing, alias) in targets.items():
    text = (A/rel).read_text()
    cat = cats[by[rid]['source_id']]
    assert cat['library_number'] == num
    needle = '{results library '+existing+'}]'
    addition = '; '+r'\href{'+cat['url'].replace('#', r'\#')+'}{results library '+num+'}]'
    text = replace_once(text, needle, '{results library '+existing+'}'+addition)
    text = replace_once(text, r'\label{'+label+'}', r'\label{'+label+'}'+'\n'+r'\label{'+alias+'}')
    texts[rel] = text

rel = targets['A-e1403a868765c6cbec0d'][2]
texts[rel] = replace_once(texts[rel],
    r'homomorphism with image in \(2\widehat{\mathbb Z}\).',
    r'''homomorphism with image in \(2\widehat{\mathbb Z}\).
For every \(h\in M_0\), the normalized pure cubic conjugator
satisfies \(A_h\in F'\).''')
texts[rel] = replace_once(texts[rel],
    'Together with the signed norm-one centralizers this proves',
    r'''\par\medskip\noindent\textbf{Equivalent calculation from both frames.}\enspace
The received proof also expands the actual identity
\(\Psi_h(s)\Psi_h(r)=sr\) in \(\Gamma/F'\).
Writing the abelian normal subgroup \(F/F'\) additively gives
\[
 (1-s)[\beta_h]+s(1-r)[A_h]=0.
\]
Both sides are compared with the same actual product \(sr\);
no splitting of this extension is assumed.
The original frame definition is
\([\beta_h]=-\rho_2^{\mathrm{fr}}(h)([x]+[y])\).
Since \(s\) exchanges \([x]\) and \([y]\), the first term is zero.
Its action is invertible, so \((1-r)[A_h]=0\).
The matrix \(J\), determinant three, and torsion-free integral
abelianization above again give \(A_h\in F'\).
This preserves the native coupled-frame calculation; it is the same
integral injectivity mechanism and requires no Schreier-coordinate
identification on the gentle group.

Together with the signed norm-one centralizers this proves''')

rel = targets['A-7f7f98ccc1357a3d3b75'][2]
texts[rel] = replace_once(texts[rel],
    'This is a continuous \\(G\\)-invariant homomorphism on \\(M\\).',
    r'''Writing \(\tau_{\mathcal U}(t)=\log(t)/(4\delta)\bmod2\)
for the character on the target torus, one has
\[
 \begin{aligned}
 \ker\tau_{\mathcal U}&=\mathcal U^2,\\
 \tau&=\tau_{\mathcal U}\circ T_{\bullet,2},\qquad
 \ker(\tau|_M)=T_{\bullet,2}^{-1}(\mathcal U^2).
 \end{aligned}
\]
This is a continuous \(G\)-invariant homomorphism on \(M\).''')
texts[rel] = replace_once(texts[rel],
    'generates the additive group \\(\\mathbb Z_2\\), proving the last clause.',
    r'''generates the additive group \(\mathbb Z_2\), proving the last clause.
For the exact kernel on the target, logarithm gives
\[
 \log(\mathcal U^2)=2\log\mathcal U=8\delta\mathbb Z_2
                         =\log(\ker\tau_{\mathcal U}).
\]
The square image is closed because \(\mathcal U\) is compact.
Injectivity of logarithm proves the asserted square kernel; its
inverse image under \(T_{\bullet,2}\) is the stated kernel on \(M\).

The native invariance proof also follows directly from integral
similarity. With the cubic conjugator \(B_h\) of
\eqref{eq:c6-cm-conjugator-law}, put \(K_h=q(B_h)^{-1}D_h\).
That exact signed calculation gives
\[
 T_{hgh^{-1},2}=K_{h,2}T_{g,2}K_{h,2}^{-1},
 \qquad K_{h,2}\in\operatorname{GL}_2(\mathbb Z_2).
\]
Reduction modulo eight fixes the scalar
\((1+4\tau(g))I\), and hence proves the same invariance.
This is an integral similarity, with its inner conjugator retained.
It also shows that \(\ker(T_{\bullet,2}|_M)\) is closed and
\(G\)-normal.''')

rel = targets['A-4a29620e94cfda0d81f8'][2]
texts[rel] = replace_once(texts[rel],
    r'In particular $G=D_{\mathrm{rad}}H_{\mathbb Q}$.',
    r'''In particular $G=D_{\mathrm{rad}}H_{\mathbb Q}$.
For \(K_2=\mathbb Q(\mu_\infty,2^{1/n}:n\ge1)\) and distinct
odd rational primes \(q_1,\ldots,q_m\), the restricted map
\[
 G_{K_2}\longrightarrow\widehat{\mathbb Z}^{\,m},\qquad
 \sigma\longmapsto
       (\kappa_{q_1}(\sigma),\ldots,\kappa_{q_m}(\sigma))
\]
has image exactly \(2\widehat{\mathbb Z}^{\,m}\), where
\(\kappa_q\) denotes the same positive-root Kummer coordinate.''')
texts[rel] = replace_once(texts[rel],
    r'''The joint image on all primes is compact and has these full finite''',
    r'''For the restricted assertion, apply this finite-coordinate result
to the distinct list \(2,q_1,\ldots,q_m\). Any prescribed tuple
\((0,t_1,\ldots,t_m)\), with \(t_i\in2\widehat{\mathbb Z}\),
has a preimage \(\sigma\in G_{\mathbb Q^{\mathrm{ab}}}\).
The first coordinate is zero in the entire
\(\widehat{\mathbb Z}\), so \(\sigma\) fixes every \(2^{1/n}\),
as well as all roots of unity. Hence \(\sigma\in G_{K_2}\).
Conversely \(G_{K_2}\subseteq G_{\mathbb Q^{\mathrm{ab}}}\)
by Kronecker--Weber, so its image is contained in the same product.
This proves the exact restricted image, with no remaining
finite-level compatibility condition.

The joint image on all primes is compact and has these full finite''')

statements = {}
for label, num, rel, _, alias in targets.values():
    matches = [m.group() for m in re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary)\}.*?\\end\{\1\}', texts[rel], re.S)
               if r'\label{'+label+'}' in m.group()]
    assert len(matches) == 1
    statements[label] = matches[0]
    assert texts[rel].count(r'\label{'+alias+'}') == 1
    assert texts[rel].count(r'\begin{proof}') == (A/rel).read_text().count(r'\begin{proof}')

labels = '; '.join(x[0] for x in targets.values())
new_events = [
    dict(statement_id=labels, date=now,
         who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / inspect_attachments',
         type='targeted proof check', outcome='PASS: four complete native statements and full source-aware deductions',
         scope='Read the four literal source_statement cells and complete indexed proofs351/192/271/162, plus the full relevant canonical proofs. Re-derived cubic purity on all gentle M0 both from the cubic word and the coupled-frame identity in Gamma/F-prime; the complete logarithm/square-kernel/scalar/generator assertions and full-G invariance by both normalizer sign and integral similarity; the entire compact continuous-character gluing proof; and both finite Kummer images, including the full kappa2=0 fibre. Original November files were not directly available and are not claimed read. The 464-line note freezes these comparisons. No new independent procedure, program execution, human-source reading or expert review.',
         record=note, check_id='C6-A-FOUR-NATIVE-OCCURRENCES-SOURCE'),
    dict(statement_id=labels, date=now,
         who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',
         type='used and rechecked in this run', outcome='PASS: complete native coverage and precise canonical insertions authorized',
         scope='Root reported reading all464 lines of the comparison note, the four complete indexed statements/proofs, the full01aa proposition/proof, the full01i Kummer proof, and the exact01aj signed conjugator/integral-similarity calculation1256-1318. Root accepted all four complete deductions and the minimal single-print integration, including K_h=q(B_h)^(-1)D_h, the target-square versus pullback kernel distinction, and the exact full two-coordinate fibre. This event records that actual source-aware review; no independent main reproof, additional computation, new primary-paper audit or human expert review is credited.',
         record=note+'; chapters/01aa_cubic_comparison.tex; chapters/01i_general_kummer_parity.tex; chapters/01aj_cm_frame_quotient.tex; chapters/01av_gentle_frames.tex; chapters/01as_arithmetic_structural_consequences.tex',
         check_id='C6-A-FOUR-NATIVE-OCCURRENCES-ROOT'),
]
assert all(not any(e['check_id'] == n['check_id'] for e in events) for n in new_events)
events.extend(new_events)

details = {
    '152.225': 'Every gentle multiplier-one normalized cubic conjugator lies in the closed commutator subgroup. The integral determinant-three argument and native coupled-frame expansion are both retained. No frame/Schreier equality on M0 is asserted.',
    '152.66': 'Full-M logarithmic character, full-G invariance, scalar modulo eight, exact square kernel on the target torus and topological-generator clause all retained. The kernel on M is explicitly the inverse image of the square subgroup. No arbitrary-gentle conjugation claim.',
    '152.145': 'Exact whole finite-trivial-coefficient gluing statement, necessary and sufficient matching on the full intersection, continuous unique extension and exact formula. Same compact quotient method, no duplicated proof.',
    '152.37': 'Both actual arithmetic image clauses hold for coherent positive radicals. The entire two-coordinate, not merely a finite residue, is zero for the K2 restriction. No independent GT directions or field conclusions from finite signs.',
}
for rid, (label, num, rel, _, _) in targets.items():
    r = by[rid]
    base = next(x for x in inv if x['row_id'] != rid and x['printed_label'] == label and x['status'])
    r.update(statement=statements[label], printed_label=label, status='proved',
        place='Chapter 1; '+rel+'; pending scheduled CP09 pagination.',
        credited_to=base['credited_to'],
        reason='Every clause of the literal native occurrence is covered by the complete printed proof and the explicit retained deductions.',
        origin='Received arithmetic-quotient AI occurrence; exact source-aware reuse of accepted proofs, with all original human and AI credits preserved.',
        statement_faithfulness='Literal source_statement unchanged; complete indexed statement/proof and exact canonical domains compared.',
        formal_or_ai_check='Complete source-aware derivation by inspect_attachments and actual root review at the individually recorded scopes; no new independent-procedure or computation credit.',
        human_expert_review='No human expert manuscript review claimed.',
        processing_state='Whole native occurrence decided; integrated at the existing single-print statement and proof.',
        publication_boundary=details[num])
    assert not any(x['eid'] == r['source_id'] for x in links)
    links.append(dict(eid=r['source_id'], library_number=num, tome='TOME_III_A', label=label, theorem_number='', page=''))
    prov.append(dict(statement=label, role='Complete native occurrence and retained source calculation',
        names='Received H17/GT_AFTER_H17 AI authors; human inputs at the existing canonical citations; inspect_attachments source-aware derivation and root source-aware review',
        sources='C5AArithmeticQuotientNov2026; existing signed-frame, logarithm, gluing and arithmetic Kummer sources unchanged',
        locators='Native '+num+'; '+rel+'; '+note,
        new_and_whose='Exact complete occurrence coverage with minimal explicit clauses and retained native calculations. No new theorem, human-source audit, independent procedure or computational result.',
        read=details[num]+' Complete source and canonical reading scopes are in the two new CHECK_EVENTS.',
        checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / inspect_attachments and root',
        checked_at=now))
for r in inv:
    if r['printed_label'] in statements:
        r['statement'] = statements[r['printed_label']]
        c = json.loads(r['checks'])
        arr = c.setdefault('this_run', [])
        seen = {e.get('check_id') for e in arr}
        arr.extend(e for e in new_events if e['check_id'] not in seen)
        r['checks'] = json.dumps(c, ensure_ascii=False, separators=(',', ':'))
assert all(r['source_statement'] == raw[r['row_id']] for r in inv)
assert collections.Counter(r['status'] for r in inv) == {'proved': 262, 'known, cited': 27, '': 10271}
assert len(events) == 517 and len(links) == 151 and len(prov) == 346
for rel, text in texts.items(): (A/rel).write_text(text)
save('INVENTORY.tsv', ih, inv); save('CHECK_EVENTS.tsv', eh, events)
save('LIBRARY_LINKS.tsv', lh, links); save('PROVENANCE.tsv', ph, prov)

oldcounts = '258proved,27known/cited,10275blank/unprocessed;515checks,246human-access,342provenance,147links'
newcounts = '262proved,27known/cited,10271blank/unprocessed;517checks,246human-access,346provenance,151links'
for p in [B/'README.md', B/'REPORT.md', A/'REPORT.md']:
    s = p.read_text()
    assert oldcounts in s
    s = s.replace(oldcounts, newcounts, 1)
    s = s.replace('decided104whole native occurrences', 'decided108whole native occurrences', 1)
    p.write_text(s)
message = '\n## Four complete native arithmetic occurrences integrated — '+now+'\n\nNative152.225,152.66,152.145 and152.37 are proved at their existing canonical statements. The gentle cubic frame is integrally pure; its received coupled-frame derivation is retained. The cubic logarithmic character now states its exact target-square and pullback kernels, with the integral-similarity proof retained. Continuous character gluing is an exact whole alias. The finite odd-prime Kummer image on G_K2 is proved by the full zero kappa2 fibre. All four literal source cells remain unchanged. Two actual source-aware check/reuse events are recorded, one for inspect_attachments and one for root; no independent-procedure, computation or new human reading is credited. The current source awaits CP09; the validated494-page CP08 PDFs remain unchanged. Counts:10560 rows,262proved,27known/cited,10271blank;517checks,151links,346provenance,246human-access tiers.\n'
for p in [B/'PROGRESS_LEDGER.md', A/'PROGRESS_LEDGER.md', A/'NEW_FINDINGS.md', A/'REPORT.md']:
    with p.open('a') as f: f.write(message)
print(json.dumps(dict(at=now, inventory=len(inv), counts=dict(collections.Counter(r['status'] for r in inv)),
    checks=len(events), links=len(links), provenance=len(prov), tiers=len(tiers),
    native_cells_unchanged=True, canonical_files=list(texts), new_check_ids=[e['check_id'] for e in new_events]), indent=2))
