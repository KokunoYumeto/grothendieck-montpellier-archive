"""Integrate reviewed Chapter3 conventions and the exact source-label joins."""
from pathlib import Path
from datetime import datetime,timezone
import csv,io,json,re,hashlib
r=Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def table(p):return list(csv.DictReader(p.open(),delimiter='\t'))
old=(r/'NOTATION.md').read_bytes()
assert '## Chapter3 conventions and source-label concordance' not in old.decode()
aux=set(re.findall(r'\\newlabel\{([^}]+)\}',(r/'TOME.aux').read_text()))
inputs=['CH03_CONSOLIDATED_CANONICAL_CLAUSES.tsv','CH03_CONSOLIDATED_RESULT_PROPOSAL.tsv','CH03_CONSOLIDATED_INDEX_PROPOSAL.tsv','CH03_CONSOLIDATED_IDEA_PROPOSAL.tsv','CH03_CONSOLIDATED_TRANSFER_PROPOSAL.tsv']
joins=[]
secondary={x['row_id']:x['additional_scope_labels'].split(';') for x in table(r/'records/CH03_SCOPED_APPLICATION_SECONDARY_JOINS.tsv')}
restored={x['row_id']:x['primary_label'] for x in table(r/'records/CH03_SCOPED_APPLICATION_RESTORED_EXISTING_LABELS.tsv')}
global_labels=['thm:ch03-surface-integral-degree','cor:ch03-surface-pg-zero-albanese','thm:ch03-surface-chow-relation','cor:ch03-surface-tate-consequences']
for name in inputs:
 for x in table(r/'records'/name):
  occ=x['occurrence_id'];source=x.get('source_file',x.get('source_id',''));oldlabel=x.get('label',x.get('source_id',''))
  labels=[z.strip() for z in x.get('current_labels',x.get('all_actual_labels','')).split(';') if z.strip() and z.strip()!='not printed']
  rid=occ.removeprefix('DEC-')
  labels+=secondary.get(rid,[])
  if rid in restored:labels+=[restored[rid]]
  if oldlabel=='B-SK:pg-zero-Quot':labels+=global_labels
  labels=list(dict.fromkeys(labels))
  assert set(labels)<=aux,(name,occ,set(labels)-aux)
  joins.append({'source_table':name,'occurrence_id':occ,'source':source,'source_label_or_id':oldlabel,'tome_labels':';'.join(labels),'scope':'Label concordance only; exact hypotheses/status are those in the master row and named proof-scope annexes. Documentary items may have no independent theorem label.'})
for x in table(r/'records/CH03_SCOPED_APPLICATION_POST14_FORMAL_DESTINATIONS.tsv'):
 assert x['label'] in aux
 joins.append({'source_table':'CH03_SCOPED_APPLICATION_POST14_FORMAL_DESTINATIONS.tsv','occurrence_id':x['delta_item_id'],'source':'current checked proof addition','source_label_or_id':x['new_row_id'],'tome_labels':x['label'],'scope':'Scope remark' if x['scope_remark'] else 'Formal declaration; exact hypothesis and status retained in inventory.'})
fields=['source_table','occurrence_id','source','source_label_or_id','tome_labels','scope'];s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(joins);data=s.getvalue().encode()
notation=table(r/'records/CH03_NOTATION_MAPPINGS_PROPOSED.tsv')
section='\n\n## Chapter3 conventions and source-label concordance\n\n'
section+='Chow coefficients in this chapter are rational unless an integral statement is explicitly displayed. A rational degree-one Chow class is not automatically an actual rational point. The equality-locus scheme construction uses actual field-rational marked points; cycle identities with general degree-one marks retain their separate hypotheses.\n\n'
section+='| Source notation | Tome meaning and normalization | Printed anchors |\n|---|---|---|\n'
for x in notation:
 assert set(x['actual_labels'].split(';'))<=aux
 section+='| '+x['notation']+' | '+x['meaning']+' | '+x['actual_labels'].replace(';','; ')+' |\n'
section+='''
### Later geometric, Clifford and surface conventions

| Symbols or construction | Exact convention and scope | Printed anchor |
|---|---|---|
| Modified diagonal Γ_m(X,o) | The bent augmentation tensor and its cycle are distinguished from a numerical or cohomological image. Actual-point and arbitrary degree-one-cycle propagation results have separate hypotheses. | lem:ch03-modified-diagonal; known:ch03-modified-products-marks |
| C⁺(X) and C⁺(V) | C⁺(X) denotes the sign conjecture when X is a variety; C⁺(V) denotes the even Clifford algebra of the named quadratic space. They are different constructions. | thm:parity-assisted-finite-criterion; prop:ch03-ks-quadratic-data |
| K3 primitive and transcendental spaces | The polarized primitive space has rank21; the transcendental space has rank22−ρ. Neither is silently substituted for the full rank22 middle cohomology. | lem:ch03-ks-transcendental-restriction; cor:ch03-k3-transcendental |
| Full Clifford target | The target includes its full even-Clifford/module structure. Saturation into the actual prescribed target is distinguished from the existence of an initial algebraic correspondence. | thm:ch03-ks-full-saturation; cor:ch03-ks-saturated-cycle-targets |
| Quadratic-form change | The asserted transport is an isomorphism of rational Hodge modules with the stated actions; it is not automatically an isomorphism of the two rational Clifford algebras. | thm:ch03-ks-full-form-isomorphism |
| R, γ, S and primitive compression | The actual target cycle is transported by the named maps and the primitive projector. The cohomological identification alone is not a Chow retraction. | prop:ch03-ks-explicit-primitive-compression |
| Level covers and relative determinant line | The cover is finite étale at the stated stack/level scope; the coarse-space assertion is only finite surjective where indicated. The normalized line is L^(kr) tensor p*det(p*L^k)^(-1), with the rank r explicitly fixed. | prop:ch03-ks-geometric-cover |
| Hilbert correspondence classes | The complete global class, including the primitive projector and ordered H¹ tensor H¹ component, is fixed before the Hilbert-component argument. Fiber multiplicities and flat cycle classes are retained. | thm:ch03-ks-geometric-global-primitive; lem:ch03-ks-geometric-constancy |
| Hilbert-cube incidence Z and F | Multiplicity-one incidence closures give ZᵗZ=−2Δ and FᵗF=3Δ. The raw exceptional divisor's support map is not substituted for its required normalization. | prop:ch03-incidence-normalization |
| Incidence coefficient control | The divisor-square test has g1=−8 deg(D²) and g2=−2 deg(D²). It does not identify an unrelated geometric pushed-forward cycle with that divisor square. | ex:ch03-incidence-divisor-square |
| Finite incidence and its extensions | The six-operation argument has a generic Hodge premise; fixed exterior specialization, pointwise Chow retraction and rational quadratic embedding are three separate checked scopes. | thm:ch03-incidence-nonvanishing; lem:ch03-k3-fixed-exterior-specialization; lem:ch03-pointwise-fourfold-retraction; thm:ch03-super-kummer-rational-extension |
| Equivariant parameter t | The nonlocalized pushforward lies in CH[t]. Negative powers in the localized expression force coefficients to vanish only after the actual nonlocalized construction and compatibility are established. | eq:ch03-surface-equivariant-push; eq:ch03-surface-weight-exponent |
| Formal output markings | Marked recursion retains the named classes and the structural projection. Its formal two-output coefficient is not silently made intrinsic or extended to arbitrary output maps or bundles. | lem:ch03-surface-marked-recursion; prop:ch03-surface-chow-universality |
| Exceptional divisor convention | On the ordered length-two cover, ζ=−E; the diagonal pushforward has the negative sign used in the coefficient calculation. | prop:ch03-quot-middle-six-twelve; lem:ch03-surface-nested |
| Middle and outside coefficients | Each ordered middle weight contributes6 and c_mid=12. The proposed global argument separately compares c_out with a positive multiple of c_mid and counts torsion components; the local computation does not certify the global conclusion. | prop:ch03-quot-middle-six-twelve; subsec:ch03-surface-rank-one |
| Point obstruction line | The actual obstruction line has degree−s, with s>0; it is not normalized to degree1. | lem:ch03-surface-point-obstruction |
| Surface theorem statuses | Integral degree, pg=0 Albanese, the global Chow relation and the stated motivic consequences are four OPEN proposed conclusions. Their local constructions and known inputs retain their separate checked scopes. | thm:ch03-surface-integral-degree; cor:ch03-surface-pg-zero-albanese; thm:ch03-surface-chow-relation; cor:ch03-surface-tate-consequences |

### Source labels

The following concordance retains every occurrence in the reviewed canonical, result, index, IDEA and Chapter1-transfer tables, followed by the later formal additions. Repeated source IDs are retained where they are distinct occurrences. These are label mappings, not claims that overlapping occurrences count as distinct theorems. Exact source statement hashes, scope decisions and historical readings remain in the named tables. The current master inventory governs mathematical status.

'''
section+='| Source table | Occurrence | Source label or identifier | Tome label(s) |\n|---|---|---|---|\n'
def esc(t):return t.replace('|','\\|').replace('\n',' ')
for x in joins:section+='| '+' | '.join(esc(x[k]) for k in ['source_table','occurrence_id','source_label_or_id','tome_labels'])+' |\n'
out=r/'records/CH03_SOURCE_LABEL_CONCORDANCE.tsv'
with out.open('xb') as f:f.write(data)
history=r/'records/history/NOTATION_before_ch03_integration.md'
with history.open('xb') as f:f.write(old)
new=old+section.encode();(r/'NOTATION.md').write_bytes(new)
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root; TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed','old_notation_sha256':sha(old),'new_notation_sha256':sha(new),'concordance_rows':len(joins),'concordance_sha256':sha(data),'input_hashes':{n:sha((r/'records'/n).read_bytes()) for n in inputs+['CH03_NOTATION_MAPPINGS_PROPOSED.tsv','CH03_SCOPED_APPLICATION_SECONDARY_JOINS.tsv','CH03_SCOPED_APPLICATION_RESTORED_EXISTING_LABELS.tsv','CH03_SCOPED_APPLICATION_POST14_FORMAL_DESTINATIONS.tsv']},'all_target_labels_resolve_in_current_aux':True,'printed_proof_changes':0,'new_mathematical_check':False,'scope':'Notation/sign reconciliation and reviewed source-label mappings only. Whole-book notation census remains open with later chapters.'}
with (r/'records/CH03_NOTATION_INTEGRATION.json').open('x') as f:json.dump(receipt,f,indent=2);f.write('\n')
print(json.dumps(receipt,indent=2))
