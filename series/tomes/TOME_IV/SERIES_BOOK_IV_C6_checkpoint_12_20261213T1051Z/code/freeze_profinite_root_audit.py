"""Freeze the root's completed Chapter 7 proof, context and exact-row review.

This records actual reviews performed before execution; it does not infer a
mathematical verdict from successful builds or from the candidate status.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

R = Path(__file__).resolve().parents[1]
B = R.parent
W = B / 'work_analysis/profinite_chapter'
A = B / 'work_analysis/profinite_root_final'
A.mkdir(exist_ok=True)
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'
NOW = datetime.now(timezone.utc).isoformat()
csv.field_size_limit(10**9)

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def digest(s): return hashlib.sha256(s.encode()).hexdigest()
def load(p): return json.loads(p.read_text())
def save(p, v):
    assert not p.exists(), str(p)
    p.write_text(json.dumps(v, ensure_ascii=False, indent=2)+'\n')
def read(p):
    with p.open(newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def table(p, rows):
    assert not p.exists(), str(p)
    with p.open('w', newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t')
        w.writeheader(); w.writerows(rows)
def clean(s):
    return ''.join(x for x in s.splitlines(keepends=True)
                   if not x.lstrip().startswith(r'\resultid{'))

# Individual conclusions from the root's complete chapter and proof reading.
reasons = {
'thm:prof-index': 'The explicit Nielsen words and mod-two splitting give the first inclusions. The determinant cosets and the pro-p quotient maps yield the exact continuum indices. The eight-coordinate matrix witness separates elementary orbits while Gaschütz supplies one full orbit. All quantifiers and the finite invariant agree with the printed setup.',
'thm:prof-A4': 'The four affine quotient maps and Fourier characters identify Q with I semidirect W. The level-three inner kernel, explicit coboundary and independently reconstructed commutator stabilizer give the same group of order 110592. The maps to eight vectors and four lines give the orders 48 and 24 and their kernels.',
'prop:prof-discrete': 'The displayed substitutions generate the Nielsen transformations; the six signed substitutions map bijectively to GL2(F2). Every unit power reduces trivially modulo two. The inner words and closure establish both stated split extensions with exactly their stated domains.',
'lem:prof-lifting': 'The subgroup-count recurrence proves the finite lifting assertion. Compactness supplies simultaneous finite-quotient lifts; finite-rank Hopficity makes the resulting generator change invertible. The zero-rank source and empty tuple are explicitly covered. The whole classical scope is supported by the recorded Lubotzky proof read.',
'lem:prof-cantor': 'The closed subgroup quotient is compact metrizable and zero dimensional. An isolated coset would make the index finite. The nested disjoint clopen construction and a countable base prove the exact cardinality. The complete printed statement supplies all its own context.',
'cor:prof-metabelian': 'Roman’kov is used at its recorded every-prime scope. Each local elementary image is finitely generated because the relevant local unit groups are; finite index would force finite generation of the whole group. The quotient and inner-containment maps carry the indices to the displayed outer groups.',
'prop:prof-relation': 'The alternating word acts trivially on the free group but its explicit map into S4 has value (13)(24), so it remains nontrivial in the relevant universal source. The abstract targets, compact closed images, and signed extension each have an explicit map. The bare-power image has exact index six.',
'prop:prof-six': 'All six substitutions were checked with the stated composition convention. The three same-basis pairs commute. The other comparisons are excluded by the displayed reduced words or their mod-three matrices, whose nonzero entries are plus or minus four before reduction.',
'prop:prof-exponent': 'The prime-power and Chinese-remainder calculation gives exactly 1, 2, 3, 4, 6. A determinant action on C_n squared witnesses failure for every remaining exponent. Density gives the characteristic exponent quotient without adding a finiteness assertion.',
'rem:prof-profinite-universal': 'The sign section and reduction are inverse on the finite sign factor, and extend to the stated profinite product. Compactness forces a finite image in a discrete target. Reduced alternating words establish the required infinitude of the displayed discrete target.',
'lem:prof-H': 'The coordinate multiplication proves closure and order 256. The carry coordinates identify the abelian quotient with C4 squared. Fourth powers are central, and the explicit conjugation calculation gives precisely the two values of e+dg on the required commutators.',
'lem:prof-seeds': 'The two seed pairs generate the quotient and their conjugate commutator differences span the derived subgroup. The two commutator conventions are explicitly conjugate by XY_t and both have invariant t. The correction of the earlier reviewer seed display is preserved at its actual date.',
'lem:prof-invariant': 'An odd exponent modulo eight is a sign plus a multiple of four. Central fourth powers reduce the power operations to the checked sign operations. The invariant survives all peripheral bases, conjugation and closure, establishing the full elementary orbit separation.',
'lem:prof-A4counts': 'For each nonzero multiplier vector the affine commutation equation excludes four of sixteen lifts. The twelve remaining pairs generate and form one free inner orbit. The field automorphism acts by sign on the multiplier vector, giving exactly the four projective lines.',
'lem:prof-universal': 'The four quotient kernels give an embedding into four affine factors. Their distinct characters and the nonzero commutator coordinates generate the complete augmentation module. The Fourier inverse is explicit and proves the order, derived subgroup and trivial center.',
'cor:prof-fulltetra': 'Summing a complement cocycle over the odd-order group W explicitly produces its conjugating element. The four scalar factors and GL2 action give Aut(Q), of order 995328. Gaschütz lifts every automorphism and the four coordinates prove faithfulness.',
'lem:prof-level3': 'The four-coset triangle-group argument bounds the special-linear quotient by 24 and adjoining determinant minus one bounds the full quotient by 48. Reduction realizes both bounds. The normal-generator transport agrees with the exact Mason statement in the source receipt.',
'lem:prof-innerkernel': 'The cube of the transvection is the displayed inner automorphism with conjugating element yx^3y inverse. The rank-two IA kernel and level-three generators give one inclusion, and every inner word in Q gives the other. This is the same kernel as in the independent stabilizer proof.',
'lem:prof-splitting': 'The central minus identity acts by minus one on M/W. The formula c(g)=(1-g)c(-I)/2 is verified from the cocycle relation and explicitly conjugates the complement to the standard one. It gives I semidirect AGL2(F3) on the specified module.',
'prop:prof-actions': 'Evaluation, restriction and product recovery are inverse maps on the stated epimorphism and product-one data. Surjectivity identifies inner orbits. Unit inverses, signed covariance, and the faithful mod-two quotient verify every closed and outer action clause.',
'prop:prof-presentation': 'The arbitrary conjugate-factor kernel is identified by two inverse universal maps. The six-factor coordinates are paired by an explicit bijection, giving the three-factor semidirect product. The finite witness persists under completion, and the continuous targets are exactly N and E.',
'prop:prof-finite-exponents': 'Cycle orders and the Chinese-remainder coordinates give every finite-exponent entry. Product-one recovery gives the forced third coordinate. The universal determinant example proves the complete all-modulus qualification, and the six inversions match their earlier explicit calculation.',
'prop:prof-classical-reduction': 'Reduction modulo two acts on the three nonzero vectors, with the signed substitutions providing an explicit splitting. The powers of the even transvection are distinct in the kernel. The exact Jones source scopes are retained beside this full printed transport.',
'rem:prof-action-conventions': 'The abelianized column convention induces right multiplication on quotient row vectors. Inverting the acting automorphism gives the displayed left action and preserves the permutation subgroup on both vectors and projective lines.',
'lem:prof-center': 'The finite covering graph has relation module of dimension |G|+1. Every nonidentity deck element has trace 1, whereas the identity has trace |G|+1, distinct in characteristic p not dividing |G|. Thus the module action is faithful, and the finite detecting extension proves the center of the free profinite group is trivial.',
'rem:prof-orbit-refinement': 'The retained actual exhaustive replay partitions all 24576 generating pairs into two orbits of 12288. The affine-to-permutation isomorphism transports the tetrahedral calculations. The printed structural proof supplies order 995328; the actual replay supplies 110592, 48 and 24. No additional execution is claimed by this audit.'
}

candidate=load(W/'CHAPTER_CANDIDATE_RECEIPT.json')
chapter=R/'chapters/07_profinite.tex'
math=clean(chapter.read_text())
layout=load(R/'records/PROFINITE_LAYOUT_REPAIR.json')
assert layout['before_mathematical_text_sha256']=='0dd021a5678a8ef71d7036ddfe0d80949d0a31b61816f0eb59f43a7a86567e87'
assert layout['exact_symbol_identity']
assert digest(math)==layout['after_mathematical_text_sha256']
assert candidate['chapter_sha256']==sha(chapter)
assert candidate['numbers_final'] and candidate['aux_sha256']==sha(R/'TOME.aux')
for name,h in candidate['files'].items(): assert sha(W/name)==h, name
formal=load(W/'CHAPTER_PRINTED_STATEMENTS.json')
contexts=load(W/'CHAPTER_STATEMENT_CONTEXTS.json')
status={r['label']:r for r in read(W/'CHAPTER_STATUS_CANDIDATES.tsv')}
assert set(reasons)==set(contexts)==set(status)=={r['label'] for r in formal}
verdicts=[]
for item in formal:
    label=item['label']; s=status[label]
    assert item['statement_tex'] in math
    for paragraph in contexts[label].split('\n\n'):
        assert not paragraph.strip() or paragraph in math, label
    verdicts.append({'label':label,'status':s['mathematical_status'],
        'origin':s['origin'],'statement_faithfulness':reasons[label],
        'formal_or_ai_check':'Complete root targeted assembled-proof review after disclosed exposure; separate statement-only preassembly reconstruction and comparison retained with their original dates.',
        'human_expert_review':'none recorded','access_tier':s['access_tier'],
        'reason':reasons[label],'statement_sha256':digest(item['statement_tex']),
        'context_sha256':digest(contexts[label]),'checked_by':WHO,'checked_at':NOW})
rows=read(W/'CHAPTER_ROW_CANDIDATES.tsv')
row_verdicts=[]
for row in rows:
    full=row['coverage']=='full'
    row_verdicts.append({'row_id':row['row_id'],
      'review_decision':'approved for exact new admission' if full else 'held at the exact original scope',
      'individual_source_scope_reason':row['reason'],
      'root_review_scope':'Complete current source assertion and assembled proof read; all six held underlying draft assertions also read. The separate reviewer preserves the complete 291-occurrence comparison.',
      'printed_labels':row['printed_labels'],'proposed_status':row['proposed_status'],
      'checked_by':WHO,'checked_at':NOW})
table(A/'FORMAL_VERDICTS.tsv',verdicts)
table(A/'ROW_VERDICTS.tsv',row_verdicts)
source_receipts=[
 'work_analysis/profinite_independent_regular/REVIEW_RECEIPT.json',
 'work_analysis/profinite_independent_regular/HUMAN_SOURCE_READS.json',
 'work_analysis/profinite_chapter/WRITER_SOURCE_READS.json',
 'work_analysis/profinite_chapter/CHAPTER_HUMAN_SOURCE_BINDING.json',
 'work_analysis/profinite_chapter/CHAPTER_PRINTED_CONTEXT_AMENDMENT.json',
 'work_analysis/profinite_chapter/CHAPTER_TAMAGAWA_OPEN_URL_AMENDMENT.json',
 'work_analysis/profinite_chapter/CONTEXT_AMENDMENT_FINAL_BINDING.json',
 'TOME_IV/records/PROFINITE_LAYOUT_REPAIR.json']
audit={'recorded_at':NOW,'reviewer':WHO,'approved_for_admission':True,
 'chapter_sha256':sha(chapter),'mathematical_text_sha256':digest(math),
 'candidate_receipt_sha256':sha(W/'CHAPTER_CANDIDATE_RECEIPT.json'),
 'candidate_files':candidate['files'],
 'independent_preassembly_review_sha256':sha(B/source_receipts[0]),
 'formal_count':26,'all_formal_statements_and_complete_proofs_read':True,
 'root_reading_scope':'Complete prior 1650-line assembled chapter in bounded reads; all 26 contexts; all 90 current source assertions and row reasons, including all six held underlying draft assertions; all 11 bibliography entries and complete cited source-reading receipts. All eight later printed definitions and the complete narrow diff read after the first complete pass. No personal reading of all 291 duplicated original occurrence bodies or all primary human papers is claimed.',
 'root_exposure_boundary':'Targeted assembled-proof review, not a first unexposed reconstruction. The separate preassembly reviewer froze its own derivation before comparison; its disclosed display correction remains separately dated.',
 'contexts_approved':True,'context_sha256':sha(W/'CHAPTER_STATEMENT_CONTEXTS.json'),
 'inventory_context_review':{'all_26_contexts_read':True,
  'all_nonempty_context_paragraphs_literal_printed_text':True,
  'empty_contexts_approved_as_self_contained':['lem:prof-cantor'],
  'zero_rank_scope':'Nonnegative rank, Fhat_0=1 and the empty tuple are explicitly included.'},
 'eligible_inventory_row_ids':candidate['eligible_inventory_row_ids'],
 'eligible_row_statuses':candidate['eligible_row_statuses'],
 'held_inventory_row_ids':candidate['held_inventory_row_ids'],
 'formal_verdicts_sha256':sha(A/'FORMAL_VERDICTS.tsv'),
 'row_verdicts_sha256':sha(A/'ROW_VERDICTS.tsv'),
 'reviewed_source_and_amendment_receipts':{p:sha(B/p) for p in source_receipts},
 'historical_events_preserved':55,'human_expert_review':'none recorded',
 'formal_verification':'No Lean or other proof-assistant compilation claimed.',
 'pdf_admission_gate':'Separate final page binding still required.',
 'authoritative_inventory_mutated':False}
save(A/'PROFINITE_AUDIT_RECEIPT.json',audit)
print(json.dumps({'audit_sha256':sha(A/'PROFINITE_AUDIT_RECEIPT.json'),
 'formal_count':len(verdicts),'row_count':len(row_verdicts),
 'eligible':len(audit['eligible_inventory_row_ids']),
 'held':len(audit['held_inventory_row_ids'])},indent=2))
