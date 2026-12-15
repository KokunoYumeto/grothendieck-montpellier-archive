#!/usr/bin/env python3
"""Integrate the completed semisimple-pair/six-element endpoint proof."""
from c9_record_result import B, record_result
from datetime import datetime, timezone
import re

draft=B/'work_notes/c9_semisimple_pair_six_endpoint_draft.tex'
chapter='chapters/finmon_semisimple_pair_six_endpoint_cups.tex'
label='thm:finmon-semisimple-pair-six-endpoint-cups'
assert not (B/chapter).exists()
t=draft.read_text()
literal=r'\\(?:ref|pageref|label|cite|citet|path|integratedlabel|resultslibrary)(?:\[[^]]*\])?\{[^}]*\}'
old_literals=re.findall(literal,t)
def category(m):
 return re.sub(r'C(?![A-Za-z]|_(?:[23]|\\ell))',lambda _:r'\mathcal C',m.group())
t=re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]',category,t,flags=re.S)
assert old_literals==re.findall(literal,t)
t=t.replace('\\label{'+label+'}', '\\label{'+label+'}\n\\label{C:semisimple-pair-six-endpoint-cups}',1)
(B/chapter).write_text(t)
draft.unlink()
records='; '.join(['work_notes/c9_semisimple_pair_six_endpoint_first_draft.tex',
 'work_notes/c9_semisimple_pair_six_endpoint_first.md',
 'work_notes/c9_semisimple_pair_six_endpoint_comparison.md'])
checks=('Two workers completed and saved statement-first proofs before '
 'target-original exposure. Root read the complete final proof and full '
 'comparison, then the complete original record. Root checked the exact '
 'element-graph and graph-localization dependency statements, the '
 'opposite action, mixed-nerve cylinder coordinates, the degree-two '
 'surjection and degree-at-least-three homology comparison, the free-bar '
 'cofiber map, and every contracted-algebra case at orders five and six. '
 'The complete original uses the same method and is consolidated here.')
credit=('Exact original assertion and matching graph-cofiber method: '
 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, FINMON:C:semisimple-pair-six-endpoint-cups, '
 '25 November 2026. Complete statement-first derivations and explicit '
 'maps: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C9, '
 'state_and_next_proofs and four17_strong_components; root full proof check.')
exposure=('Both complete first proofs were saved before target exposure: '
 '2026-12-14T18:42:09.166495Z, SHA256 '
 '0b76c5e84844f6b6b2009f60329df1cdf4fb312b3fbf932d7b6494ea1eecc04d; '
 '2026-12-14T18:42:41.318798Z, SHA256 '
 'fb6514541855170aa89d5f295a9cab6773080811f2682795a6027cf0228d5752. '
 'Complete original read afterward; exact scopes and full bibliography '
 'in work_notes/c9_semisimple_pair_six_endpoint_comparison.md.')
record_result(row_id='B-00889',chapter=chapter,label=label,
 title='A semisimple pair and a six-element endpoint',environment='theorem',
 after='chapters/finmon_semisimple_pair_element_graph',checks=checks,
 credit=credit,reason='The actual equivariant coefficient graph, cofiber '
 'comparisons and exhaustive order-at-most-six contracted-algebra '
 'alternatives prove every mixed rational degree-two product is zero.',
 faithfulness='All three forward hom-sets nonempty and unrestricted in '
 'size; the first two rational corner algebras semisimple, endpoint '
 'monoid at most six, bounded rational homology, and full opposite assertion.',
 records=records,human_names='Saunders Mac Lane; Allen Hatcher; D. Rees',
 human_sources='MacLaneAct27; Hatcher2002; Rees1940',
 human_loci='MacLaneAct27 VIII §8 Theorem8.1 pp.239–241 and X §2 '
 'pp.281–283; Hatcher2002 §3.2 pp.206–210 and §4.G. Rees1940 '
 'pp.387–400 is the complete attribution record; the proved internal '
 'minimal-ideal coordinate lemma supplies the operative result.',
 human_reading='Full bibliography and exact source-access scope in the '
 'retained comparison. The actual maps and already printed dependency '
 'statements were checked; no fresh whole human-paper verification is claimed.',
 source_exposure=exposure,
 scope='Complete rational product-vanishing theorem at the exact original '
 'scope. No finite-CW assertion or integral equivalence is assigned to '
 'the semisimple-block collapse. No finite computation is used.',
 events=[('state_and_next_proofs','independent re-proof','Complete first '
 'proof saved before target-original access, with exact comparisons.'),
 ('four17_strong_components','independent re-proof','Separate complete '
 'first derivation saved before target-original access.'),
 ('root','targeted proof check',checks)],
 literature_keys=['FinArchiveTwenty','MacLaneAct27','Hatcher2002','Rees1940'],
 source_tier_basis='Two complete statement-first derivations; root full '
 'proof check and full original comparison. Matching methods consolidated.')
p=B/'TOME.tex';t=p.read_text();anchor=r'\chapter*{New findings}'
assert t.count(anchor)==1
t=t.replace(anchor,anchor+r'''
\paragraph{A semisimple pair and a six-element endpoint.}
Theorem~\ref{thm:finmon-semisimple-pair-six-endpoint-cups}
(p.~\pageref{thm:finmon-semisimple-pair-six-endpoint-cups})
annuls every rational product of degree-two classes for a linear
three-object category with semisimple first two corners, endpoint
order at most six, and bounded rational homology. The proof gives
the actual equivariant graph and cofiber maps and retains unrestricted
crossing multiplicities.
''',1);p.write_text(t)
now=datetime.now(timezone.utc).isoformat()
for path in ('NEW_FINDINGS.md','TOME_PLAN.md','records/HOW_THE_RUN_WORKED.md'):
 with (B/path).open('a') as f:f.write('\n### '+now+' — Semisimple pair and six-element endpoint\n\n'
  'B-00889 is proved and printed at its exact scope. The two complete '
  'statement-first derivations and full original comparison are retained. '
  'The source has an exact part-5 hyperlink and no assigned numeric '
  'Results Library slot; no slot was invented.\n')
p=B/'work_notes/c9_semisimple_pair_six_endpoint_comparison.md';t=p.read_text()
t=t.replace('The current printable file is work_notes/c9_semisimple_pair_six_endpoint_draft.tex.',
 'The complete printable draft was moved directly to chapters/finmon_semisimple_pair_six_endpoint_cups.tex at integration.')
t=t.replace('The chapter is ready for root\'s reading and integration as chapters/finmon_semisimple_pair_six_endpoint_cups.tex, with main label thm:finmon-semisimple-pair-six-endpoint-cups. Core TeX, bibliography, and numbered registers remain root-owned and have not been edited by this preparation.',
 'Root read the entire final proof, this complete comparison and the full original record, checked the exact two printed graph dependencies, and integrated the proof directly as chapters/finmon_semisimple_pair_six_endpoint_cups.tex with main label thm:finmon-semisimple-pair-six-endpoint-cups.')
p.write_text(t)
print('B889 integrated with exact cofiber ranges and literal source hyperlink.')
