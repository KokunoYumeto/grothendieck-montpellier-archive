#!/usr/bin/env python3
"""Print the complete checked B676 proof and every numbered auxiliary result."""
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from c7_record_result import B, record_result, record_auxiliary

main = 'chapters/finmon_act_cone_minimum22.tex'
after = 'chapters/finmon_categorical_grid_acts'
label = 'thm:finmon-act-cone-minimum-twenty-two'
eid = 'E:FINMON:C:act-cone-minimum-twenty-two'
manifest = json.loads((B/'work_notes/c7_b676_minimum22_printable_first_complete_scope.json').read_text())
expected = {Path(x['path']).name: x['sha256'] for x in manifest['files']}
# After the complete mathematical draft save, its isolated compile found one
# missing closing display delimiter. Root inspected the repaired exact block;
# this adds only the three bytes "\\]\\n" after its aligned environment.
assert expected['c7_b676_minimum22_affine_tools_draft.tex'] == '11af9c46b8bf6fe51f1b8468e6a016b80b8427e28fff51bd65daa11a6f599f3f'
expected['c7_b676_minimum22_affine_tools_draft.tex'] = 'd9e92976fb8fcc7e5ef193bb4aae9048e567ba2fb678dd04067743d647a5e38d'
parts = ['affine_tools', 'small_sources', 'core_quotients', 'four_rows', 'main']
texts = {}
copies = []
for part in parts:
    src = B/f'work_notes/c7_b676_minimum22_{part}_draft.tex'
    assert hashlib.sha256(src.read_bytes()).hexdigest() == expected[src.name], src
    text = src.read_text()
    text = text.replace('% GPT-6 Astra Pro (OpenAI), 14 December 2026.',
                        '% GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; 14 December 2026.')
    dst = main if part == 'main' else f'chapters/finmon_act_cone_minimum22_{part}.tex'
    if part == 'main':
        for component in parts[:-1]:
            text = text.replace(f'work_notes/c7_b676_minimum22_{component}_draft',
                                f'chapters/finmon_act_cone_minimum22_{component}')
        marker = r'\end{theorem}'
        assert text.count(marker) == 1
        text = text.replace(marker, marker+'\n'+
            r'\resultslibrary{592.498}{c/0592/9/index.html\#e-finmon-c-act-cone-minimum-twenty-two}', 1)
        text += r'''

\paragraph{A second complete comparison for the attaining category.}
The preceding comparison retains the integral Tor proof in
Theorem~\ref{thm:finmon-cp2-upper22}. The constant-minimal-action
compression gives another complete proof, with an explicit isomorphism.
Keep the notation \(T,U,M=U^{\mathrm{op}},I,J\) above.
The minimal band of \(M\) is \(J\times\{0,2\}\), identified by
\((j,i)\mapsto x_{ij}\). Indeed, for the opposite product \(\star\),
\[
 x_{ij}\star x_{h\ell}=x_{h\ell}x_{ij}=x_{hj},
\]
which gives \((j,i)(\ell,h)=(j,h)\). Its left row action on \(J\)
is \(\tau_u^T\), and its right state action on \(I\) is
\(\sigma_u^T\). Each original minimal actor \(x_{ij}\) acts
constantly at state \(i\). The actual compression is consequently
\[
 P=(M\setminus K_M)\sqcup(J\times I),\qquad |P|=8+5\cdot3=23.
\]
Define the bijection
\[
 \Theta:P\longrightarrow T^{\mathrm{op}},\qquad
 \Theta(u)=u\quad(u\text{ outside}),\qquad
 \Theta(j,i)=x_{ij}.
\]
Outside products which stay outside are unchanged opposite products.
An outside product entering the old band is sent by compression to
its original row and constant state, and \(\Theta\) sends that pair
back to the same original band element. For the other three product
types the equations are
\[
\begin{aligned}
 \Theta(u(j,i))&=x_{i,\tau_u^T(j)}
      =x_{ij}u=u\star\Theta(j,i),\\
 \Theta((j,i)u)&=x_{\sigma_u^T(i),j}
      =u x_{ij}=\Theta(j,i)\star u,\\
 \Theta((j,i)(\ell,h))&=x_{hj}
      =x_{h\ell}x_{ij}=\Theta(j,i)\star\Theta(\ell,h).
\end{aligned}
\]
It also preserves the identity, so \(\Theta\) is a monoid isomorphism.
The compression theorem's specified Karoubi functors now prove
\(B\mathcal C(M,S)\simeq BP\cong B(T^{\mathrm{op}})\).

These maps also give an exact relation with the preceding functor
\(F\). Put \(e=x_{00}\), and let \(\mathcal K\) be the Karoubi
category on \(1,e\) in \(T^{\mathrm{op}}\), with inclusion
\(j:T^{\mathrm{op}}\to\mathcal K\) at \(1\).
Transporting the compression functor through \(\Theta\) gives
\(\Phi:\mathcal C(M,S)\to\mathcal K\), sending the two objects to
\(1,e\), source actors to themselves, and \(c_i\) to \(x_{i0}\).
There is a natural transformation \(jF\Rightarrow\Phi\) with source
component the identity and sink component \(e:1\to e\).
Its crossing equation is
\[
 e\star x_{i0}=x_{i0}e=x_{i0}.
\]
The other equations are the identity and idempotent equations.
Thus \(Bj\,BF\simeq B\Phi\). Both \(Bj\) and \(B\Phi\) are
the compression theorem's homotopy equivalences, proving that
\(BF\) is one as well. This relates the two complete comparison
methods by their actual maps.

\paragraph{Source and check scope.}
The original minimum corollary is
\cite[\texttt{C:act-cone-minimum-twenty-two}]{FinArchiveTwenty}.
The new branch proofs, full root assembly, and a separate complete
numerical reproof were saved before its original proof was read.
The separate reproof credits the jointly developed branches; it is
not a claim that those branches were independently invented twice.
The complete supplied statement, five-line lower/upper proof, metadata,
and prior check history were then compared at their exact scopes.
The original corollary required no correction. The corrected quotient
in the new residual draft is recorded with its retained first version.
The shorter compression comparison above was derived after that source
comparison; the earlier integral Tor comparison remains printed in full.
The integer-budget program
\path{code/c7_b676_numerical_budget_partition.py} covers all 210
source/state budget pairs and all 5728 necessary positive-state Rees
tuples. Removing the final \((r,c,g,o,|S|)=(4,2,1,7,5)\) instance
exposes exactly that missing 21-arrow profile. It also reads the literal
upper model and counts \(18+3+1=22\). This checks the integer coverage
and count; the finite-certificate computations and the homotopy proofs
have the separate scopes stated above.
'''
    (B/dst).write_text(text)
    texts[part] = text
    copies.append({'source':str(src.relative_to(B)), 'source_sha256':expected[src.name],
                   'destination':dst,'destination_sha256':hashlib.sha256(text.encode()).hexdigest()})

records = ('work_notes/c7_b676_root_complete_assembly.md; '
           'work_notes/c7_b676_full_numerical_reproof_statement_only.md; '
           'work_notes/c7_b676_original_comparison_and_budget_control.md; '
           'work_notes/c7_b676_residual_root_review.md; '
           'work_notes/c7_b676_minimum22_printable_draft_scope.json; '
           'work_notes/c7_b676_numerical_budget_partition.json; '
           'work_notes/c7_b676_residual_consumer_report.json; '
           'work_notes/c7_b676_residual_coverage_consumer_report.json')
credit = ('AI-produced FINMON archive credited for the original exact-minimum target and prior constructions. '
          'Current complete branch derivations and printable proof by GPT-6 Astra Pro: root/minimum25_reproof and root/brief_review, '
          'with root full review and assembly; separate root/four_state_reproof numerical reproof saved before original exposure. '
          'Joint branch inputs are disclosed; no human expert review or independent reinvention of every branch is claimed.')
checks = ('Complete 893-line pre-target numerical reproof and 377-line original comparison read by root; '
          'entire original B676 record read after both complete assemblies; all five printable components fully read, '
          'with subsequent citation changes inspected. Exact integral bars, affine forms, parity restrictions, '
          'state-quotient kernels, finite CW comparisons, every residual map and cochain identity checked. '
          'Both fresh producers and both independent consumers read in full with their complete outputs; '
          'root did not rerun them. All 343 universal and 12 residual primitives consumed, all 52 ranks independently checked, '
          '4736 unpruned images give 345 representatives. New numerical code and full report read; exact altered-certificate '
          'and omitted-budget controls recorded. Both complete upper comparison methods retained in the tome.')
exposure = ('Root full assembly saved09:10:56.584334UTC and separate complete numerical reproof saved09:12:37.611114UTC '
            'before original B676 proof exposure. Root read that entire separate proof before reading the complete original '
            'record at09:14:45.805960UTC. Printable worker remained target-proof-unexposed through its09:21:45 save. '
            'Source-sensitive shorter upper comparison is explicitly post-comparison. No old census replay claimed.')
human_names = 'Saunders Mac Lane; Allen Hatcher; Haynes Miller'
human_sources = 'MacLaneAct27; Hatcher2002; SullivanMiller1984; SullivanMiller1985Correction'
human_loci = ('Mac Lane, Homology, VIII section8 Theorem8.1 pp239-241 and X section2 pp281-283; '
              'Hatcher Theorem3.19 p220, Theorem4.32 pp366-367 and Corollary4.33 pp367-368; '
              'Miller TheoremA p39 and correction pp605-609. Exact intermediate dependencies are cited in the printed proof.')
human_reading = ('Uses the already read primary passages and proved prerequisites at their declared scopes; '
                 'Miller author PDFs and correction read; Hatcher and Mac Lane supplied text passages read with '
                 'previous OCR limits retained in LITERATURE. No new complete-book reading claimed.')
now = record_result(row_id='B-00676',chapter=main,label=label,title='The exact ordinary-act minimum',
    environment='theorem',after=after,checks=checks,credit=credit,
    reason='The full exact original minimum is proved: every total below22 is excluded and the actual18+3+1 category attains22.',
    faithfulness='Identical finite monoid/right-act category, all state sizes including empty, identities counted, actual CP2 homotopy type, and exact minimum22; no extra hypothesis.',
    records=records,human_names=human_names,human_sources=human_sources,human_loci=human_loci,human_reading=human_reading,
    source_exposure=exposure,scope='Complete original ordinary-act minimum22, all groups and finite state counts, with every new branch printed and actual upper comparison maps.',
    events=[('root/four_state_reproof','independent re-proof','Complete893line statement-first numerical assembly sealed before target/root-assembly exposure; jointly developed branches explicitly credited.'),
            ('root/minimum25_reproof and root/brief_review','targeted proof check','New complete branch proofs, full separate residual review and corrected quotient, source-unexposed through recorded saves.'),
            ('root','targeted proof check',checks),
            ('root/brief_review','computation or formal certificate','Independent certificate consumer and unpruned coverage consumer; exact outputs and two copied-certificate adverse controls preserved.'),
            ('root/four_state_reproof','computation or formal certificate','Fresh integer-budget coverage and literal upper-model count; one omitted-profile adverse control. No homotopy or census replay in this check.')])

auxiliaries = []
pattern = re.compile(r'\\begin\{(lemma|proposition|theorem|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
for part in parts:
    for m in pattern.finditer(texts[part]):
        env,title,aux_label,statement = m.groups()
        if aux_label == label:
            continue
        scope = 'Complete printed auxiliary assertion: '+re.sub(r'\s+',' ',statement.strip())
        record_auxiliary(label=aux_label,title=title,chapter=main,after=after,parent_eid=eid,
            credit=credit,checks=checks,records=records,scope=scope,exposure=exposure,
            human_names=human_names,human_sources=human_sources,human_loci=human_loci,human_reading=human_reading)
        auxiliaries.append({'label':aux_label,'title':title,'component':part})

p=B/'TOME.tex'; text=p.read_text(); needle=r'\chapter*{New findings}'
assert text.count(needle)==1
paragraph=r'''
\paragraph{The exact ordinary-act minimum.}
Among all finite ordinary act cones, with arbitrary finite source monoid
and finite crossing set, the least projective-plane arrow count is
twenty-two (Theorem~\ref{thm:finmon-act-cone-minimum-twenty-two}).
The complete lower proof covers every state count. Its new integral
row-form and core-quotient arguments lead to a finite residual calculation
with explicit square primitives and independent certificate checks.
The attaining category has eighteen source endomorphisms and three
crossing states. Both the integral homology comparison and the literal
compression isomorphism are retained with their actual functors.
'''
text=text.replace(needle,needle+'\n'+paragraph,1);p.write_text(text)

with (B/'DECISIVE_STEPS.md').open('a') as f:
    f.write('\n## B676 — exact ordinary-act minimum22\n\n'
      'The decisive step is the complete lower-budget partition together with actual class transfer: '
      'integral parity uses the original local group, full-core quotients have a projective integral kernel and an explicit finite CW comparison, '
      'and the four-row residue has literal normalized cup primitives on the original category or its actual compression. '
      'The corrected Source B quotient merges both pairs after the product laws force both additional state maps constant. '
      'All new arguments are printed.\n\n'
      'Definition-based programs: code/c7_b676_four_rows_pair_image/derive.py and check_five_state_residuals.py; '
      'independent consumers code/c7_b676_residual_consumer.py and c7_b676_residual_coverage_consumer.py. '
      'The unpruned construction produces4736 images and exactly345 conjugacy representatives; '
      '343 universal certificates and12 residual square certificates pass. All52 literal state actions are excluded,24 byH2,16 byH3,12 bycup primitives. '
      'Copied certificates with one changed bit are rejected; original outputs are unchanged.\n\n'
      'Numerical control: code/c7_b676_numerical_budget_partition.py enumerates210 source/state pairs and5728 necessary positive-state Rees tuples, '
      'with no uncovered case. It reads the established literal upper model and counts18+3+1=22. '
      'The adverse control omits (r,c,g,t,s)=(4,2,1,7,5) and detects exactly (m,s)=(15,5). '
      'This test checks counting and partition coverage; it does not replace the mathematical branch proofs or recompute homotopy.\n\n'
      'Known positive case: the printed22-arrow model, with the explicit compression isomorphism (j,i)->x_ij and the full earlier integral-Tor comparison. '
      'Every code/report reading and execution scope is preserved in the named review records.\n')
with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:
    f.write('\n## Completing the ordinary-act minimum22\n\n'
      'The total-arrow budget made sources through15 the remaining task after the completed four-state argument. '
      'The work retained the original act until each quotient or compression had its actual functor and exact cohomological scope. '
      'A joint derivation supplied the small-source, integral-parity, full-core, and four-row arguments. '
      'The first four-row draft contained a Source B quotient that was not stable under2323; independent pre-target review identified it, '
      'the state product laws forced the additional constancy, and merging both pairs repaired the map before target exposure. '
      'The first draft remains preserved and is not described as the final valid proof.\n\n'
      'Root and a separate worker then sealed complete numerical assemblies before the original B676 proof was read. '
      'Those assemblies explicitly credit the shared branches. The complete original corollary required no correction. '
      'All five printable components were read in full by root, including every finite-certificate interpretation. '
      'The second upper comparison was derived after source comparison and is printed beside the existing complete integral-Tor method. '
      'The model is GPT-6 Astra Pro in ChatGPT Pro mode; reasoning effort is not exposed. No human expert review is claimed.\n')

receipt={'integrated_at_utc':now,'original_id':eid,'row_id':'B-00676','main_label':label,
         'auxiliary_statements':auxiliaries,'copies':copies,'root_full_read':True,
         'root_full_comparison_read':True,'independent_complete_assembly':records,
         'proof_scope':'Full original exact minimum; all finite state sizes and actual upper maps.'}
(B/'records/c7_minimum22_integration.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'integrated_at_utc':now,'original':'B-00676','numbered_auxiliaries':len(auxiliaries),'total_new_numbered':len(auxiliaries)+1},indent=2))
