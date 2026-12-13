"""Record the independently reviewed, post-admission source/editorial delta.

The comparison checks exact formal/proof bytes.  The source assessment and
six-section proofread are the reviewer's conclusions, not automated proofs.
"""
from pathlib import Path
import datetime, hashlib, json, re

BASE = Path(__file__).resolve().parents[2]
BOOK = BASE / 'TOME_IV'
OLD = BOOK / 'records/regular/03_regular_admitted_20261211T004046.tex'
NEW = BOOK / 'chapters/03_regular.tex'
EXPECTED = '8328418868b29399024741427687ace5bc01ccfc8d28c24415b6e4ee511b4486'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(NEW) == EXPECTED
pattern = re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|definition|example|remark|proof)\}.*?\\end\{\1\}', re.S)
before = [m.group(0) for m in pattern.finditer(OLD.read_text())]
after = [m.group(0) for m in pattern.finditer(NEW.read_text())]
assert len(before) == len(after) == 115
assert before == after
at = datetime.datetime.now(datetime.timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/prompt_scope_audit'
record = {
    'checked_at': at, 'checked_by': who,
    'before_sha256': sha(OLD), 'after_sha256': sha(NEW),
    'formal_and_proof_blocks_identical': True, 'compared_blocks': 115,
    'comparison_hash_convention': 'SHA256 of JSON array of exact complete formal/proof environment bytes, UTF-8',
    'formal_and_proof_array_sha256': hashlib.sha256(json.dumps(after, ensure_ascii=False).encode()).hexdigest(),
    'editorial_delta_approved': True,
    'source': {
        'authors': 'Gabriel Cardona and Enric Nart',
        'title': 'Zeta function and cryptographic exponent of supersingular curves of genus 2',
        'version': 'arXiv:0704.1951v1, 16 April 2007',
        'url': 'https://arxiv.org/pdf/0704.1951',
        'actual_read_scope': 'Section 2, physical PDF page 7: the reduced automorphism group and complete central exact sequence; Theorem 3.1, physical page 9: full table and preceding attribution; section 3.2, physical page 11: branch-point set and characteristic-five assertion.',
        'web_refs': ['turn834354408view0', 'turn834354408view1', 'turn834354408view2'],
        'scope': r'The cited homomorphism sends an automorphism of \(C:y^2=x^5-x\) to its induced automorphism of the double-cover coordinate; its kernel is \(\{1,\iota\}\). Theorem 3.1 gives the characteristic-five reduced group \(\operatorname{PGL}_2(\mathbb F_5)\). Its paragraph attributes the classification it summarizes to Igusa and Cardona--Quer; this review does not claim those earlier proofs were inspected. The chapter supplies its own fixed-set quotient maps and five-group fibre proof.',
    },
    'changes_reviewed': [
        'The added Cardona--Nart citation and exact reduction morphism match the primary text.',
        'Production-history sentences were removed; mathematical source credits remain.',
        'The six-point field qualification and facsimile-reading boundary remain explicit.',
        'No formal statement, formal example, or proof environment changed.'
    ],
    'prior_admission': 'The earlier admission and gate receipts remain immutable. This addendum binds the subsequent text delta only.',
    'pdf_scope': 'The new shared build and full visual review remain root tasks; this is the text assessment.'
}
(BOOK / 'records/REGULAR_INDEPENDENT_EDITORIAL_ADDENDUM.json').write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n')
text = r'''Text: HASH
Read by: GPT-6 Astra (OpenAI), ChatGPT Pro mode; independent reviewer `/root/prompt_scope_audit`
Date: DATE
Verdict: matches

# Chapter 3: whole-text proofread with the post-admission delta

The complete chapter was read during the independent admission review recorded in `REGULAR_AUDIT_RECEIPT.json` and `GATES_REGULAR.md`. This read compared the exact later text with that admitted version. All 115 formal statement and proof blocks are byte-identical. Every changed source or editorial paragraph was read, and the additional Cardona--Nart primary passages were opened directly. The earlier admission is preserved; the current shared PDF has its separate build and visual gate.

## 1. Something the reader wants to know

The chapter gives the exact maps needed to decide when regular combinatorial data determine their affine realizations: the fixed-set map of Klein groups, the parabolic-coset maps to selected supports, the all-algebra integral models, and the polygon parameter and descent calculations. The characteristic-five and disconnected-residue examples carry necessary boundary information. These results remain consolidated in one chapter. The added citation places the characteristic-five reduced automorphism group in the human literature without claiming that the group calculation first appears here.

## 2. Said first in the field's terms

The opening identifies the coefficient-ring calculations and the maps whose fibres measure forgotten data. The seven-step outline precedes the formal treatment and gives the proof ideas rather than a list of internal records. Grothendieck's questions and the named human inputs appear with their exact sources. The source correction names Cardona and Nart at the actual characteristic-five comparison.

## 3. True and checkable

The earlier complete proof and source review remains applicable because the formal/proof bytes are unchanged. The newly cited primary text defines the quotient homomorphism induced by the degree-two coordinate and prints its central kernel \(\{1,\iota\}\). Its Theorem 3.1 gives \(\operatorname{PGL}_2(\mathbb F_5)\) as the reduced group of \(y^2=x^5-x\) in characteristic five. Section 3.2 supplies the branch set \(\{\infty,0,\pm1,\pm i\}\). The chapter's explicit fixed-set maps and independently checked finite constructions supply its refined conclusions. No new formal-verification or human-review claim is made.

## 4. As short as the results allow

The admitted text has one common development for the ring normal forms and finite incidence tests, followed by the examples that use them. The delta removes the production history about current reconstruction, earlier checking records and current implementations. It leaves the mathematical algorithms, coefficient ideals, incidence maps and the substantive prior-work citations. The added source sentence supplies the precise comparison morphism needed to make the credit useful.

## 5. A specialist's first reading

The methods and outline precede the longer arguments. The detailed steps concern the genuine scope issues: global signs, nonreduced algebras, actual support fibres, residue connectivity, the exceptional characteristic-five fibre, and the finite-etale descent hypotheses. The statements keep these parameters visible. The editorial changes preserve all of this mathematics.

## 6. Credit and honesty

The chapter keeps Grothendieck, Beauville, Vince, Monson--Ivic Weiss, Stanier, Dolgachev--Duncan and the other human sources at their used loci. Cardona--Nart now appears beside the result to which it contributes. Michel Hua's contribution is identified separately with his stated AI-production and review scope. Earlier AI-produced proof contributions retain their citations, while the current book authorship is stated in the front matter. The reviewer read only the specific Cardona--Nart passages listed above and does not claim a new reading of the earlier works summarized in its Theorem 3.1.
'''.replace('HASH', EXPECTED).replace('DATE', at)
(BOOK / 'records/regular/PROOFREAD.md').write_text(text)
print(json.dumps({'approved': True, 'chapter_sha256': EXPECTED, 'compared_blocks': len(after), 'proofread': 'TOME_IV/records/regular/PROOFREAD.md'}, indent=2))
