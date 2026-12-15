#!/usr/bin/env python3
"""Print three checked originals and the proved right-ideal extension."""
from c9_record_result import B, record_result, record_auxiliary

credit = ('Original FINMON assertions: GPT-6 Astra (OpenAI), ChatGPT Pro mode, '
          '25 November 2026. Current complete derivations and source comparisons: '
          'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C9.')

chapter = 'chapters/finmon_retract_vertex_and_right_zero.tex'
draft = B/'work_notes/c9_retract_vertex_and_right_zero_draft.tex'
assert draft.is_file() and not (B/chapter).exists()
t = draft.read_text()
t = t.replace('The supported-vertex source uses the retraction',
              'The original assertions are '
              r'\cite[\texttt{C:retract-supported-vertex}; '
              r'\texttt{C:right-zero-graph-fundamental-quotient}]{FinArchiveTwenty}.'
              '\nThe supported-vertex source uses the retraction', 1)
(B/chapter).write_text(t)
draft.unlink()
records = '; '.join('work_notes/'+n for n in [
    'c9_retract_supported_and_action_groupoid_root_first.md',
    'c9_retract_vertex_and_right_zero_first.tex',
    'c9_retract_vertex_and_right_zero_comparison.md'])
checks = ('Root read all 318 lines of the worker first proof, both entire original JSON records, '
          'all 475 lines of the final draft and all 83 lines of the complete comparison. '
          'Every retraction composition, both natural transformations, nerve prism, comma '
          'contraction, localized word, component bijection and strict right-action square '
          'is checked. The two complete vertex proofs and the full original localization '
          'argument are printed. No finite computation is required or rerun.')
exposure = ('Root first SHA256 f5bc856d99f2eb19754ef1bb98b289272aea2a6c35df86e9988490f23b559a85 '
            'and worker first SHA256 5f23ea27b56809ce33e32da6a48dbaae41236090399848207ac25f4a9f164b88 '
            'were saved before mutual proof and target-original exposure. Both complete originals '
            'were then read. The worker incidental exposure to B735 and B865 is recorded in the '
            'comparison; no later blind worker proof of B865 is claimed.')
human = dict(human_names='Daniel Quillen; Graeme Segal; Pierre Gabriel; Michel Zisman; Allen Hatcher',
             human_sources='Quillen1973; SegalMC; GabrielZisman1967; Hatcher2002',
             human_loci='Quillen1973 §1 Proposition 2 p.92 and Theorem A p.93; SegalMC Proposition 2.1 p.106; GabrielZisman1967 all-arrows localization via the displayed word construction; Hatcher2002 realization background named in the first note.',
             human_reading='Complete held bibliography and exact uses are in the comparison. Every needed map is reproduced and checked; no fresh external full-book reading is claimed.')
common = dict(chapter=chapter, environment='theorem', after='chapters/finmon_right_zero_band_graph',
              checks=checks, credit=credit, records=records, source_exposure=exposure,
              literature_keys=['FinArchiveTwenty','Quillen1973','SegalMC','GabrielZisman1967','Hatcher2002'], **human)
record_result(row_id='B-00853', label='thm:finmon-retract-supported-vertex',
              title='A supported idempotent vertex',
              reason='The exact full inclusion has an explicit retraction, both source and new prism homotopies, and a second complete comma-category proof.',
              faithfulness='The arbitrary-category scope is retained: exact two-element endomorphism set, both support equations, and the actual arrows u,v with vu=e. No finiteness premise is added.',
              scope='Complete original B853; two full methods for the literal full inclusion.',
              events=[('root','independent re-proof','The complete root first proof, including the separate comma method, preceded the worker route and original.'),
                      ('state_and_next_proofs','independent re-proof','The separate 318-line first proof preceded the root note and originals.'),
                      ('root','targeted proof check',checks)], **common)
record_auxiliary(label='thm:finmon-right-ideal-action-groupoids',
                 title='A nonempty right ideal controls action groupoids', chapter=chapter,
                 after='chapters/finmon_right_zero_band_graph',
                 parent_eid='E:FINMON:C:right-zero-graph-fundamental-quotient',
                 credit=credit, checks=checks, records=records,
                 scope='Any monoid N, nonempty right ideal J, arbitrary (N,M)-biset including the empty biset; component bijection and every groupoid hom-set surjection, with all right-action and localization maps explicit.',
                 exposure=exposure, **human)
record_result(row_id='B-00864', label='thm:finmon-right-zero-graph-fundamental-quotient',
              title='The two-element right-zero minimal ideal',
              reason='The exact original inclusion is the literal J=K specialization of the complete right-ideal proof, with the original word retained.',
              faithfulness='Finite N and the two-element right-zero minimal ideal are retained; M and S remain unrestricted. The conclusion is exactly a component bijection and surjective groupoid hom-sets, natural for the right action.',
              scope='Complete original B864, including every specified localization map.',
              events=[('root','independent re-proof','The complete arbitrary-right-ideal first argument preceded target exposure.'),
                      ('state_and_next_proofs','independent re-proof','The separate first derivation checked all arrow words and naturality before reading root or source.'),
                      ('root','targeted proof check',checks)], **common)
with (B/'work_notes/c9_retract_vertex_and_right_zero_comparison.md').open('a') as f:
    f.write('\n## Direct integration\n\nRoot read every line of the 475-line final draft and the complete 83-line comparison. The two originals and the separately proved right-ideal extension are printed in '+chapter+'. Both original aliases remain literal; both first derivations remain unchanged. The duplicate working draft was moved into its printed chapter.\n')

chapter = 'chapters/finmon_seven_act_cones.tex'
draft = B/'work_notes/c9_seven_act_cones_draft.tex'
assert draft.is_file() and not (B/chapter).exists()
t = draft.read_text()
needle = r'\label{prop:finmon-seven-act-cones}'
assert t.count(needle)==1
t = t.replace(needle, needle+'\n'+r'\label{C:seven-act-cones}', 1)
t += r'''
\Needspace{5\baselineskip}
\paragraph{Human inputs and retained source identity.}
The bar and dimension-shifting constructions use
\citet[Chapter~X, \S2, pp.~281--283]{MacLaneAct27};
the actual maps and degree ranges are displayed above.
The relative cup calculation and the projective-space square use
\citet[\S\S3.1--3.2]{Hatcher2002}.
The historical method names Sweeney's six-element monoid.
The two held text records
\cite{Sweeney2025vOne,Sweeney2026vTwo} remain separately identified;
neither citation is a new verification of the absent table or matrix
files. The complete source-evidence comparison records the precise
available reading and computation scope.
'''
(B/chapter).write_text(t)
draft.unlink()
records = '; '.join('work_notes/'+n for n in [
    'c9_seven_source_projective_sink_root_first.md', 'c9_seven_act_cones_first.md',
    'c9_seven_act_cones_comparison.md', 'c9_b890_source_evidence_review.md'])
checks = ('Root read both complete first derivations, the entire original JSON record, the complete '
          '435-line transmitted and saved draft, the complete 116-line comparison, and the source-evidence '
          'note including all four appended Sweeney bibliography entries. The actual one-leaf isomorphism, '
          'sink-orbit functor, rational ring comparison, module variance, cone coordinates, bar signs, '
          'relative product argument and exact Tor recurrence ranges are checked. The original resolution '
          'method is retained with its entire target partition and explicitly attributed numerical data; '
          'no missing producer or matrix verifier is claimed to have run.')
exposure = ('Root first SHA256 4297bb7cc302cdb0e4f1e241deb23f3b2bf1f20d172e90ba5350dbfd4a1d2ae7 '
            'and worker first SHA256 54d8f19ca4fd11f533efb040c604b1d226ee98dcfbe5cc0bfb0bf503b2a03253 '
            'were both saved before the complete target original was read. The independent worker received '
            'only the exact target and completed dependency statements before its first proof. Historical '
            'counts, determinants and verifier descriptions remain attributed at the evidence scope of the comparison.')
record_result(row_id='B-00890', chapter=chapter, label='prop:finmon-seven-act-cones',
              title='No projective-plane act cone over at most seven elements', environment='proposition',
              after='chapters/finmon_nine_element_act_cones', checks=checks, credit=credit,
              reason='The complete structural proof applies the already proved one-leaf theorem through actual functors; the distinct original resolution method is retained at its exact evidence scope.',
              faithfulness='Finite source of order at most seven, arbitrary nonempty finite right act, and arbitrary finite projective-right-module sink with finite commuting biset; no state or sink-order bound is added. The existing order-twelve bounded-homology consequence is used without recounting an auxiliary.',
              records=records, source_exposure=exposure,
              scope='Complete exact B890 original. Current proof does not depend on the original 43-table numerical assertions.',
              human_names='Allen Hatcher; Saunders Mac Lane; Dennis Sweeney',
              human_sources='Hatcher2002; MacLaneAct27; Sweeney2025vOne; Sweeney2026vTwo',
              human_loci='Hatcher2002 §§3.1–3.2; MacLaneAct27 X §2 pp.281–283 for the displayed bar construction; Sweeney versions are separately retained text identities, with no new table-verification locator asserted.',
              human_reading='Complete human entries and exact retained reading scopes are in the comparison and evidence note. The present structural proof and formal algebraic implications are rederived; no fresh external full-text or missing computation verification is claimed.',
              events=[('root','independent re-proof','Complete root first derivation saved before worker route and target original.'),
                      ('four17_strong_components','independent re-proof','Complete separate statement-first derivation delivered and saved before original exposure.'),
                      ('root','targeted proof check',checks)],
              literature_keys=['FinArchiveTwenty','Hatcher2002','MacLaneAct27','Sweeney2025vOne','Sweeney2026vTwo'])
with (B/'work_notes/c9_seven_act_cones_comparison.md').open('a') as f:
    f.write('\n## Direct integration\n\nRoot checked the entire transmitted and saved 435-line draft and the complete 116-line comparison, then printed the exact original proposition in '+chapter+'. The historical method remains in full with its precise evidence limits. The original C:seven-act-cones alias is retained; no duplicate order-twelve auxiliary is counted. Both first files remain unchanged.\n')

print('B853, B864 and B890 printed, with one new right-ideal auxiliary.')
