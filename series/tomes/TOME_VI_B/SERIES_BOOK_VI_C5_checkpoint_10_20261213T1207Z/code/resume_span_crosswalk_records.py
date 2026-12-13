"""Resume after a provenance draft used bare labels and non-schema role names.

The source and complete atomic inventory write had succeeded. They are not
replayed. Normalize provenance inputs, then run the remaining record stage.
"""
from pathlib import Path
source=Path(__file__).with_name('integrate_span_crosswalk_and_basechange.py').read_text()
exec(source[:source.index('assert not')])
pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
def statements(x):return {m[2]:{'kind':m[0],'title':m[1],'body':m[3].strip()} for m in pat.findall(x)}
new=statements((b/'chapters/span_axiom_crosswalk.tex').read_text())
assert len(new)==2
for n,q in enumerate(new.values(),24):q['number']=f'5.{n}';q['ordinal']=n
label2='prop:derivator-mate-orientation-control'
mapping={
 'E:DER_LOCALIZERS:A1':['prop:specified-span-totalizations'],
 'E:DER_LOCALIZERS:A3':['prop:four-reverse-axioms'],
 'E:DER_LOCALIZERS:A5':['thm:sphere-null-two-localizer','lem:seven-object-projective-plane','prop:four-reverse-axioms'],
 'E:DER_LOCALIZERS:A6':['prop:projective-generator-stable-class','prop:sphere-null-two-stable-defect'],
 'E:BISITE:F.3':[label2]}
reasons={
 'prop:specified-span-totalizations':'The natural fibred/opposite comparison and explicit tag adjunction preserve the specified maps.',
 'prop:four-reverse-axioms':'All four exact span and cube formulations are equivalent without accessibility, in the stated total-map convention.',
 label2:'Both unrestricted Kan comparisons fail on the opposite empty pullback squares, including finite sets and nonzero complexes.'}
inv=tab(b/'INVENTORY.tsv');prov=tab(b/'PROVENANCE.tsv');tiers=tab(b/'SOURCE_TIERS.tsv');events=tab(b/'CHECK_EVENTS.tsv')
assert len(inv)==4784
assert sum(r['source']=='index' and bool(r['status']) for r in inv)==51
assert not any(r['statement'].endswith('[prop:specified-span-totalizations]') for r in prov)
exec(source[source.index("for r in tab(w/'CROSSWALK_PROVENANCE.tsv'):"):])
(b/'records/SPAN_RECORD_RESUME.json').write_text(json.dumps({'at_utc':now,'reason':'Author provenance draft used bare labels and descriptive roles. Normalized to numbered labels and allowed uses role; source and successful inventory stage not replayed.','inventory_rows':len(inv),'original_source_mutations_replayed':False},indent=2)+'\n')
