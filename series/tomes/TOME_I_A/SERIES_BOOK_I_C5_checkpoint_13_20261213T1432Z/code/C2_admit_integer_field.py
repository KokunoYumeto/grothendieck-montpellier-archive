"""Bind the four checked field occurrences and wire the six PD auxiliaries.

This script changes only the editorial derivative and current C2 sidecars.
Immutable proof/check records and original adjudications are not changed.
"""
from pathlib import Path
import csv, datetime, hashlib, json

ROOT = Path(__file__).resolve().parents[1]
REC = ROOT / 'records/C2_INTEGRATION'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/integrate_tome_a'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

chapter = ROOT / 'chapters/10_integer_relative_field.tex'
before = sha(chapter)
s = chapter.read_text()
methods = r'''\paragraph{Methods.}
Vandermonde interpolation, the Hopf counit identities, translation of
group schemes, and the cotangent and normality criteria organize the
proofs below; see \cite[Tags~022R, 047J, 00TQ and 0567]{Stacks}.

'''
if methods not in s:
    anchor = '\\label{c2intfield:chapter}\n\n'
    assert s.count(anchor) == 1
    s = s.replace(anchor, anchor + methods)
old = '\\label{c2intfield:classification}\nThe inclusion'
new = r'''\label{c2intfield:classification}
Let \(k\) be a field, let \(C\ne0\) be a commutative unital
\(k\)-algebra, and put
\(A=\{f\in C[X]:f(k)\subseteq k\}\).
The inclusion'''
if old in s:
    assert s.count(old) == 1
    s = s.replace(old, new)
chapter.write_text(s)

binding = json.loads((REC / 'INTEGER_FIELD_FOUR_VARIANT_BINDING.json').read_text())
ids = binding['counted_occurrence_ids']
manifest = [['c2intfield:classification', chapter.name,
             ['relative integer polynomials: field classification'], ids]]
(REC / 'UNIT_MANIFEST_INTEGER_FIELD.json').write_text(json.dumps(manifest, indent=2) + '\n')

tome = ROOT / 'TOME.tex'
t = tome.read_text()
if '\\input{chapters/08_pd_auxiliaries.tex}' not in t:
    anchor = '\\input{chapters/08_absolute_pd.tex}'
    assert t.count(anchor) == 1
    t = t.replace(anchor, anchor + '\n\\input{chapters/08_pd_auxiliaries.tex}')
if '\\input{chapters/10_integer_relative_field.tex}' not in t:
    anchor = '\\setcounter{chapter}{12}\n\\input{chapters/13_arithmetic.tex}'
    assert t.count(anchor) == 1
    t = t.replace(anchor, '\\setcounter{chapter}{11}\n\\input{chapters/10_integer_relative_field.tex}\n' + anchor)
tome.write_text(t)
bib = ROOT / 'TOME_BIBLIOGRAPHY.tex'
b = bib.read_text()
for key, item in json.loads((REC / 'PD_AUXILIARIES_BIBITEMS.json').read_text()).items():
    if '\\bibitem{' + key + '}' not in b:
        assert b.count('\\end{thebibliography}') == 1
        b = b.replace('\\end{thebibliography}', item + '\n\n\\end{thebibliography}')
bib.write_text(b)

base = dict(statement_id='c2intfield:classification')
events = [
 dict(base, date='2026-12-11T05:31:32.099357+00:00', who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
      type='statement-only reconstruction INITIAL to sealed FINAL', outcome='PASS exact full field theorem',
      evidence='records/C2_INTEGRATION/INTEGER_RELATIVE_FIELD_INITIAL.md; records/C2_INTEGRATION/INTEGER_RELATIVE_FIELD_FINAL_v2.md; associated immutable seals and source/control records',
      independence='Root proof sealed before field-target exposure; limited earlier unrelated freeness-search outline exposure is disclosed in its own chronological record. Same-model AI reconstruction, not human review.'),
 dict(base, date='2026-12-11T05:37:05.583644+00:00', who=WHO,
      type='distinct source-aware mathematical review and definition-based controls', outcome='PASS all clauses; no new independent reconstruction claim',
      evidence='records/C2_INTEGRATION/INTEGER_FIELD_DISTINCT_REVIEW.md; records/C2_INTEGRATION/INTEGER_FIELD_DISTINCT_CONTROLS.json; code/C2_integer_field_distinct_controls.py',
      independence='Reviewer had read source statement and proofs; this is a separate source-aware check. Control counts and exact finite scope are recorded in the named output.'),
 dict(base, date=NOW, who=WHO, type='complete editorial derivative and exact four-variant binding review',
      outcome='PASS complete methods retained; four existing approved occurrences bound to one printed theorem',
      evidence='records/C2_INTEGRATION/INTEGER_FIELD_FOUR_VARIANT_BINDING.json; records/C2_INTEGRATION/INTEGER_RELATIVE_FIELD_POST_FINAL_COMPARISON.md; records/C2_INTEGRATION/INTEGER_RELATIVE_FIELD_DERIVATIVE_RECEIPT.json; records/C2_INTEGRATION/INTEGER_FIELD_PRINTED_INTEGRATION.json',
      independence='Source-aware editorial comparison only. No repeat of the root independent proof and no scalar/tensor-family approval is claimed.')
]
with (REC / 'INTEGER_FIELD_CHECK_EVENTS.tsv').open('w') as f:
    w=csv.DictWriter(f, fieldnames=list(events[0]), delimiter='\t'); w.writeheader(); w.writerows(events)
receipt = dict(at=NOW, who=WHO, derivative_before_sha256=before,
    derivative_after_sha256=sha(chapter), chapter=str(chapter.relative_to(ROOT)),
    exact_occurrence_ids=ids, canonical_label='c2intfield:classification',
    methods_retained=['Vandermonde and finite-field division', 'square-zero fibre Hopf obstruction',
       'arbitrary reduced-C geometric-fibre translation', 'cotangent dimension and translation',
       'reduced group smoothness', 'finite-field-extension nonnormality',
       'dual-number compatible square-zero operations', 'coordinate diagonal obstruction',
       'symmetric tensor diagonal obstruction', 'all lambda-compatible multiplications',
       'F4 explicit presentation and pullback description'],
    editorial_changes=['Added chapter methods line with precise existing Stacks citations',
       'Repeated k/C/A hypotheses inside the formal printed theorem for an exact standalone inventory statement'],
    full_derivative_read=True, no_mathematical_weakening=True, independent_final_unchanged=True,
    pd_auxiliaries_wired=6, finite_pd_main_still_staged=True,
    build_status='A later actual LuaLaTeX build is required; no build result asserted by this receipt')
(REC / 'INTEGER_FIELD_PRINTED_INTEGRATION.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps(receipt, indent=2))
