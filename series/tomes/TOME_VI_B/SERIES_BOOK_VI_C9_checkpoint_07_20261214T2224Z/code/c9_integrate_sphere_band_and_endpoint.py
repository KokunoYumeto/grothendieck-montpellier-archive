#!/usr/bin/env python3
"""Integrate the proved two-state results and the completed endpoint method."""
from c9_record_result import B,WHO,read,write,record_result,record_auxiliary
from datetime import datetime,timezone
import json,re

chapter='chapters/finmon_sphere_band_two_state_source.tex'
assert not (B/chapter).exists()
(B/chapter).write_text((B/'work_notes/c9_sphere_band_two_state_draft.tex').read_text())
eid='E:FINMON:C:sphere-band-two-state-strong-source'
records='; '.join([
 'work_notes/c9_b954_independent_reproof.md',
 'work_notes/c9_b954_stronger_scope_comparison.md',
 'work_notes/c9_sphere_band_two_state_draft.tex',
 'code/c9_sphere_band_two_state.py',
 'work_notes/c9_sphere_band_two_state_control.json'])
credit=('Original assertion and case method: supplied AI FINMON archive. '
 'Finite-source strengthening: inherited projective two-point-cover theorem and C7 '
 'literal idempotent-image application. Independent classification, cocycle and '
 'retraction derivation: C9 continuation_requirements, saved before target proof '
 'and inherited application were opened. Complete comparison and assembly: '
 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C9. '
 'The present root fully read and checked the 347-line printable draft. '
 'No human-priority or human expert review claim is made.')
checks=('Root read every line of the complete printable draft. Checked the '
 'representable evaluation isomorphism, natural idempotent projector and its '
 'literal basis image, both fiber sizes and opposite-nerve homeomorphism. '
 'Checked all five actions, fixed-arrow natural transformation, relative '
 'cocycle representatives and all crossing positions in a four-simplex, '
 'the strict retraction and every naturality type, the two projective '
 'summands, all module maps and exactness, and the signed bar comparison. '
 'Fresh finite control enumerates exactly five of 256 action assignments, '
 'all 25 action pairs, five literal collages, and the two free-action '
 'retractions. Integral boundary-square checks and ranks modulo 101 and '
 '103 give an exact rational H4=0 certificate by the rank sandwich. '
 'These finite checks do not claim a census of arbitrary sources.')
human=dict(human_names='Allen Hatcher; Saunders Mac Lane; Graeme Segal',
 human_sources='Hatcher2002; MacLaneAct27; SegalMC',
 human_loci='Hatcher, section 3.2 pp. 206–207 and Theorem 3.19 pp. 220–221; '
 'Mac Lane, III Theorem 6.1 and Corollary 6.3 pp. 87–88; '
 'Segal, Proposition 2.1 p. 106 and p. 110.',
 human_reading='Held primary-source passages and explicit actual readings '
 'recorded in work_notes/c9_b954_stronger_scope_comparison.md; '
 'publication metadata in work_notes/c9_bibliography_review.md.')
exposure=('The independent C9 classification proof was saved before opening '
 'either target proof or the inherited stronger application. It has the '
 'explicit H2 source premise. The projective-cover proof was then compared '
 'and removes all source cohomology and connectivity premises for finite '
 'sources. The exact original was opened and compared only afterward. '
 'The current root draft review and finite control are source-exposed.')
for label,title,scope in [
 ('lem:finmon-sphere-band-two-state-source','Two-element arrows into the sphere band',
  r'Any finite source category with exactly two incoming arrows at each '
  r'stalk and the specified commuting sphere-band action has zero '
  r'rational degree-two products. No source connectivity, contractibility '
  r'or cohomology premise is imposed.'),
 ('prop:finmon-sphere-band-direct-cups','A direct calculation from the actions',
  r'For any small source with \(H^2(BS;\mathbb Q)=0\), the same products '
  r'vanish by classification. Without fixed stalk elements, the explicit '
  r'retraction gives \(BC\simeq BN\) without that cohomological premise.')]:
 record_auxiliary(label=label,title=title,chapter=chapter,
  after='chapters/finmon_strong_pair_twenty_cups',parent_eid=eid,
  credit=credit,checks=checks,records=records,scope=scope,exposure=exposure,**human)
record_result(row_id='B-00954',chapter=chapter,
 label='cor:finmon-sphere-band-strong-source',
 title='Contractible strongly connected sources',environment='corollary',
 after='chapters/finmon_strong_pair_twenty_cups',checks=checks,credit=credit,
 reason=r'The stronger finite-source lemma kills every degree-two product. '
        r'A graded-ring isomorphism from \(\mathbb Q[t]/(t^3)\) would send '
        r'the nonzero square to zero, contradicting injectivity. '
        r'The source classification route is also fully printed.',
 faithfulness='All original source assumptions, two-element fibers, monoid '
              'multiplication, commuting actions and graded-ring conclusion '
              'are retained in the exact original corollary; the strengthened '
              'lemma and separate small-source proposition have explicit scopes.',
 records=records,source_exposure=exposure,
 scope='Exact original B-00954 conclusion and its full finite-source strengthening.',
 events=[('continuation_requirements','independent re-proof',
          'Complete classification, direct-cocycle, retraction and projective-resolution '
          'proof saved before target or inherited stronger proof exposure; precise '
          'source H2=0 scope retained.'),
         ('root','targeted proof check',checks),
         ('root','computation or formal certificate',
          'Actual five-action, equivariance, category, projector, retraction, '
          'integer boundary and two-prime rank controls passed; scope in JSON output.')],
 literature_keys=['FinArchiveTwenty','Hatcher2002','MacLaneAct27','SegalMC'],
 source_tier_basis='Full classification and cochain derivation, compared with '
                   'the proved projective-cover theorem through an exact '
                   'representable summand, with every external input identified.',**human)

# Restore the distinct original B968 proof without creating an inventory decision.
p=B/'chapters/finmon_strong_pair_projective_endpoint21.tex'
t=p.read_text();cut=t.index(r'\paragraph{Verification and provenance.}')
old=t[cut:]
note=B/'work_notes/c9_b968_original_method_review.md'
with note.open('a') as f:f.write('\n```latex\n'+old+'\n```\n')
t=t[:cut]+(B/'work_notes/c9_b968_finite_target_method.tex').read_text()
needle=r'\begin{proof}[The finite-target orbit method]'
t=t.replace(needle,r'''\sourcecredit{The finite-target proof also uses Miller's theorem
\cite[Theorem~A, p.~39]{SullivanMiller1984}, with
\cite[pp.~605--609]{SullivanMiller1985Correction}, through the
explicit maps of Theorem~\ref{thm:finmon-extreme-corner-removal}.}
'''+needle,1)
p.write_text(t)
label='cor:finmon-strong-pair-projective-endpoint21'
now=datetime.now(timezone.utc).isoformat()
addition=(' C9 completes the original finite-target method after the exact '
 'twenty-arrow and trivial-endpoint originals were proved. The actual orbit '
 'functor, nonempty fibers, arrow count, homotopy left inverse, integral '
 'generator and primitive square, finite-group nullity, good-prime ring '
 'comparison and effective dual are written in full and checked. '
 'This is a source-exposed additional proof check, not a new original decision.')
h,rows=read('INVENTORY.tsv');row=next(r for r in rows if r['row_id']=='B-00968')
row['statement']=re.search(r'\\label\{'+re.escape(label)+r'\}\s*(.*?)\\end\{corollary\}',t,re.S)[1].strip()
row['checks']+=addition;row['reason']+=addition
write('INVENTORY.tsv',h,rows)
h,rows=read('STATEMENT_STATUS.tsv');row=next(r for r in rows if r['printed_label']==label)
row['formal_or_ai_check']+=addition
row['statement_faithfulness']+=addition
row['review_records']+='; work_notes/c9_b968_original_method_review.md; work_notes/c9_b968_finite_target_method.tex'
write('STATEMENT_STATUS.tsv',h,rows)
h,rows=read('SOURCE_TIERS.tsv');row=next(r for r in rows if r['printed_label']==label)
row['search_record']+=addition;write('SOURCE_TIERS.tsv',h,rows)
h,rows=read('CHECK_EVENTS.tsv');rows.append(dict(statement_id=label,date=now,
 who=WHO+'; root',type='targeted proof check',outcome=addition.strip(),
 original_statement_id='E:FINMON:C:strong-pair-projective-endpoint21'));write('CHECK_EVENTS.tsv',h,rows)
h,rows=read('PROVENANCE.tsv');rows.append(dict(statement=label,role='new',
 names='',sources='',locators='',new_and_whose='Original FINMON finite-target proof expanded '
 'and fully checked by '+WHO,read='work_notes/c9_b968_original_method_review.md',
 checked_by=WHO,checked_at=now));write('PROVENANCE.tsv',h,rows)
p=B/'TOME.tex';t=p.read_text();anchor=r'\chapter*{New findings}'
assert t.count(anchor)==1
t=t.replace(anchor,anchor+r'''
\paragraph{Two-element stalks at the sphere band.}
Lemma~\ref{lem:finmon-sphere-band-two-state-source}
(p.~\pageref{lem:finmon-sphere-band-two-state-source}) removes all
connectivity and cohomology premises on the finite source: its
idempotent-image cover forces every rational degree-two product
to vanish. A separate complete action classification supplies the
direct relative-cochain argument and an explicit homotopy
equivalence in the case without fixed elements.
''',1);p.write_text(t)
for p in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
 with p.open('a') as f:f.write('\n### '+now+' — Projective-endpoint second proof\n\n'
   'The distinct original finite-target method is now fully printed and checked '
   'after B-00759 and B-00969 were proved. This strengthens the retained proof '
   'coverage of an already proved entry; it adds no original inventory decision.\n')
print('B968 second method restored',now)
