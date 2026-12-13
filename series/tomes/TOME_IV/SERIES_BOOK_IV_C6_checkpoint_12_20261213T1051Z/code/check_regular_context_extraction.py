"""Bind the separately reviewed inventory setups to exact printed data.

These checks supplement the recorded semantic scope review. They are not a
general algorithm deciding that a theorem is self-contained.
"""
from pathlib import Path
import re,json,hashlib
from datetime import datetime,timezone

base=Path(__file__).resolve().parents[2]
work=base/'work_analysis/regular_figures'
book=base/'TOME_IV'
context_file=work/'CHAPTER_STATEMENT_CONTEXTS.json'
contexts=json.loads(context_file.read_text())
statements={x['label']:x['statement_tex'] for x in json.loads((work/'CHAPTER_PRINTED_STATEMENTS.json').read_text())}
chapter=(book/'chapters/03_regular.tex').read_text()
assert len(contexts)==61 and set(contexts)==set(statements)
def stripped(s):return ''.join(x for x in s.splitlines(keepends=True) if not x.lstrip().startswith('\\resultid{')).strip()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
pattern=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|definition|example|remark)\}.*?\\end\{\1\}',re.S)
blocks=0
for target,context in contexts.items():
    assert r'\begin{proof}' not in context
    for match in pattern.finditer(context):
        labels=re.findall(r'\\label\{([^}]+)\}',match.group())
        label=next((x for x in labels if x in statements),None)
        if label is not None:
            assert stripped(match.group())==stripped(statements[label]),(target,label)
            blocks+=1

chart=contexts['rf:lem-poly-adjoint-chart']
assert r'\Z[1/2]' in chart and 'A_N' not in chart and r'\operatorname{Ad}' in chart
for label in ['rf:lem-poly-rigidity','rf:prop-poly-residue']:
    assert 'affine' not in contexts[label]
assert 'arbitrary' in contexts['rf:lem-poly-field-basechange'] and r'\F_5' not in contexts['rf:lem-poly-field-basechange']
assert r'\F_{13}' not in contexts['rf:lem-poly-simplex']
assert 'domains quantified in the statement' in contexts['rf:lem-poly-unit-obstruction']
assert r'\Gamma(n)=\ker' in contexts['rf:prop-ring-farey-degree'] and 'odd' not in contexts['rf:prop-ring-farey-degree']
assert 'B(p,q)=N(p+q)-N(p)-N(q)' in contexts['rf:lem-poly-five-incidence']
face=contexts['rf:prop:octahedral-face-stabilizers']
assert 'complement' in face and 'face' in face and 'pair' in face

tables=[]
for label in ['rf:ex-ring-golden-quadrics','rf:ex-ring-tetrahedral-loci','rf:prop-poly-finite-calculation']:
    ctx=contexts[label]
    assert r'\mathcal O=\Z[t]/(t^2+t-1)' in ctx
    assert r'\label{rf:eq-poly-universal}' in ctx
    for name in ['rf:tab-poly-models']+(['rf:tab-poly-unit-tests'] if label=='rf:prop-poly-finite-calculation' else []):
        pos=ctx.index(r'\label{'+name+'}')
        start=ctx.rfind(r'\begin{table}',0,pos)
        end=ctx.index(r'\end{table}',pos)+len(r'\end{table}')
        assert start>=0 and ctx[start:end] in chapter
        tables.append({'target':label,'table_label':name,'exact_chapter_substring':True})

receipt={
 'approved_for_inventory_context':True,
 'checked_by':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/prompt_scope_audit',
 'checked_at':datetime.now(timezone.utc).isoformat(),
 'scope':'The61 context-plus-target entries were reviewed by mathematical family and at the universal-scope boundaries listed below. Repeated formal blocks and required tables were additionally compared bytewise, deleting only resultid lines and boundary whitespace. The program does not decide semantic adequacy by itself.',
 'context_file':'work_analysis/regular_figures/CHAPTER_STATEMENT_CONTEXTS.json',
 'context_sha256':sha(context_file),
 'extraction_receipt_sha256':sha(work/'CHAPTER_CONTEXT_EXTRACTION_RECEIPT.json'),
 'chapter_sha256':sha(book/'chapters/03_regular.tex'),
 'statement_catalogue_sha256':sha(work/'CHAPTER_PRINTED_STATEMENTS.json'),
 'context_count':61,
 'exact_formal_block_occurrences':blocks,
 'exact_tables':tables,
 'semantic_scope_repairs_reviewed':[
  r'The adjoint chart retains every commutative \(\mathbb Z[1/2]\)-algebra.',
  'Abstract rigidity and the residue criterion acquire no affine-realization hypotheses.',
  r'The field-basechange lemma retains arbitrary \(k\); the simplex lemma retains arbitrary finite \(T\) and nonzero commutative \(R\).',
  r'The unit-ideal lemma retains arbitrary \(A\), with \(\mathcal O\) defined for its specific second clause.',
  r'The Farey index statement retains all \(m\mid n\), \(m,n>2\), with the exact principal-kernel definition.',
  r'The polar form \(B(p,q)=N(p+q)-N(p)-N(q)\), the golden ring/model data and both required numerical tables are included.',
  'Octahedral faces are explicitly defined from the three opposite vertex pairs.'
 ],
 'external_reference_scope':'Remaining section and proof references are explanatory or proof locators; the target mathematical parameters and required formula/table data are present. The chapter proofs remain the proofs of record.',
 'historical_records_modified':False,
 'chapter_modified':False,
 'relation_to_mathematical_gate':'This closes the new inventory-context packaging check. It changes no mathematical verdict or eligible inventory row.'
}
(book/'records/REGULAR_CONTEXT_REVIEW_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ['approved_for_inventory_context','context_sha256','context_count','exact_formal_block_occurrences']},indent=2))
