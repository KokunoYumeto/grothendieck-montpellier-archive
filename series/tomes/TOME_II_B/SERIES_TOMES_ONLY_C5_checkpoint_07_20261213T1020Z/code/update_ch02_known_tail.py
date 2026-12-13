#!/usr/bin/env python3
"""Append statement-specific opened-primary atoms for the Chapter2 tail.

This changes proposal crosswalks only, never inventory, events or bibliography.
Exact primary-reading limits are inherited from named receipts, not enlarged.
"""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import csv,json,hashlib,re
R=Path(__file__).resolve().parents[1];D=R/'records'
read=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
P=D/'CH02_CURRENT_KNOWN_RESULT_CROSSWALK.tsv'
base=read(P);before=sha(P)
hist=D/'CH02_KNOWN_CROSSWALK_BEFORE_TAIL.tsv'
if not hist.exists():hist.write_bytes(P.read_bytes())
catalog={}
for x in read(D/'CH02_CLASSICAL_SOURCES.tsv'):
 catalog[x['source_record_id']]={'locator':x['statement_locator'],'url':x['primary_url'],
  'sha':x['source_sha256'],'scope':x['actual_read_scope'],'credit':x['authors']+' ('+x['year_or_version']+')'}
for x in json.loads((D/'CH02_INVERSE_GATE_PRIMARY_RECEIPT.json').read_text())['primary_inputs']:
 catalog[x['key']]={'locator':'; '.join(x['opened_scope']),'url':x['url'],
  'sha':x.get('sha256') or 'not available: web primary opened; local download HTTP403',
  'scope':'/root/bivariant_reproof opened '+ '; '.join(x['opened_scope'])+'. '+x['used_scope'],
  'credit':'; '.join(x['authors'])+' ('+str(x.get('year',x.get('version','')))+')'}
for x in json.loads((D/'CH02_RECTANGLE_PRIMARY_RECEIPTS.json').read_text())['sources']:
 catalog[x['id']]={'locator':x['exact_locators'],'url':x['url'],'sha':x['sha256'],
  'scope':x['opened'],'credit':x['citation']}
for x in json.loads((D/'CH02_RECTANGLE_FOLLOWUP_PRIMARY_RECEIPTS.json').read_text())['sources']:
 catalog[x['id']]={'locator':x['exact_locator'],'url':x['url'],'sha':x['sha256'],
  'scope':x['opened'],'credit':x['citation']}
x=json.loads((D/'CH02_LATTICES_CURVE_PROJECTORS_PRIMARY_RECEIPT.json').read_text())['primary']
catalog['CH02-KIMURA-PROJECTORS']={'locator':x['exact_opened_locator'],'url':x['url'],
 'sha':x['sha256'],'scope':x['used_scope'],'credit':x['author']+' ('+x['opened_version']+')'}
catalog['CH02-MILNE1982-PPRIMARY']={
 'locator':'Theorem0.1 p271; finite-field-closure consequence p272; worker also read reductions p274 and proof completion §6 pp280–281.',
 'url':'https://www.numdam.org/item/CM_1982__47_3_271_0/',
 'sha':'b62892baed07430740fc91de310826804a00a0e4bf78dcc36d133ae6887f811c',
 'scope':'Root opened/rendered pp271–272; bivariant worker additionally opened reductions p274 and proof completion §6 pp280–281, not all intermediate lemmas. See CH02_TAIL_PRIMARY_ROOT_RECEIPT.json and CH02_RECTANGLE_LITERATURE_ADDITIONS.tsv.',
 'credit':'Milne, J. S. (1982), Zero cycles on algebraic varieties in nonzero characteristic: Rojtman’s theorem.'}
files=sorted((R/'chapters').glob('02*.tex'));fh={str(p.relative_to(R)):sha(p) for p in files}
snap=hashlib.sha256(json.dumps(fh,sort_keys=True).encode()).hexdigest()
labels={}
for p in files:
 for i,l in enumerate(p.read_text().splitlines(),1):
  for z in re.findall(r'\\label\{([^}]+)\}',l):labels[z]=f'{p.relative_to(R)}:{i}'
new=[]
def a(id,statement,anchors,bib,refs,limit,locator=None,kind='known theorem'):
 rr=[catalog[k] for k in refs.split(';')]
 assert all(l in labels for l in anchors.split(';'))
 new.append(dict(known_atom_id='CH02-KNOWN:'+id,kind=kind,statement_and_hypotheses=statement,
  current_anchor_labels=anchors,current_label_lines=';'.join(labels[l] for l in anchors.split(';')),
  citation_keys=bib,exact_primary_locator=locator or ' | '.join(x['locator'] for x in rr),
  primary_receipt_ids=refs,primary_urls=';'.join(dict.fromkeys(x['url'] for x in rr)),
  source_sha256=';'.join(dict.fromkeys(x['sha'] for x in rr)),actual_opening_scope=' | '.join(x['scope'] for x in rr),
  credit=' | '.join(dict.fromkeys(x['credit'] for x in rr)),qualification=limit,existing_inventory_row='',
  proposed_action='root reviews exact known-result row or reuse; no automatic master admission',
  primary_match_status='matched opened primary at recorded scope',mathematical_admission='not applied; no check event generated',chapter_snapshot_sha256=snap))

a('numerical-divisor-equivalences','For an invertible sheaf on a proper scheme over an algebraically closed field, some positive power algebraically trivial, Euler invariance for every coherent sheaf, and degree zero on every integral curve are equivalent.','known:numerical-divisor-criterion','BCE-Kleiman1971','CH02-CS-KLEIMAN-46','No smoothness/projectivity added; a single structure-sheaf Euler test is insufficient.')
a('line-bundle-boundedness','The exact SGA6 XIII3.13 boundedness criterion for invertible sheaves supplies the powers-of-L step of the numerical divisor theorem.','known:numerical-divisor-criterion','BCE-Kleiman1971','CH02-CS-KLEIMAN-313','No corresponding boundedness theorem for all cycle codimensions is inferred; original relative hypotheses remain in the cited theorem.')
a('fermat-quartic-ceresa','For the Fermat quartic over Q and its three-dimensional Jacobian, the Ceresa difference has infinite order modulo geometric algebraic equivalence.','prop:numerical-tau-obstruction','BCE-Bloch1984','CH02-CS-BLOCH1984-41','The all-(n,i) product propagation and algebraically closed base-change argument are separate current deductions; Bloch’s imported arithmetic inputs were not recursively re-audited.')
a('clemens-quintic-aj-rank','For a very general smooth complex quintic threefold, the Abel–Jacobi image of homologically trivial one-cycles has infinite rational dimension.','known:clemens-quintic','BCE-Clemens1983','CH02-CS-CLEMENS-02','The exact theorem and conclusion were read, not the entire intermediate degeneration proof. Very general is outside a countable union of proper closed sets.')
a('griffiths-quintic-vanishing','For the quintic setting used by Clemens, Abel–Jacobi vanishes on algebraically trivial cycles; together with the infinite-rank image this gives infinite rational Griffiths rank.','known:clemens-quintic','BCE-Clemens1983','CH02-CS-CLEMENS-01','Griffiths credit is retained through the exact opened Clemens(0.1) statement. The intended original Griffiths1969 paper was not obtained; no original theorem/proof audit is claimed.')
a('mumford-trace-forms','Mumford trace forms on symmetric powers are additive and agree at the ends of the rational-equivalence families used in the complex rectangle argument.','prop:ordinary-chow-rectangles','BCE-Mumford1969','CH02-CS-MUMFORD-BOUNDED','The current dominating-witness proof may have positive relative dimension; the classical trace-form input is credited separately.','Unnumbered theorem and Lemma2, pp200–203.')
a('mumford-zero-cycle-unboundedness','For a smooth projective complex surface with a nonzero regular two-form, no fixed symmetric-power difference map covers all degree-zero Chow classes.','prop:ordinary-chow-rectangles;prop:finite-family-numerical-consequences','BCE-Mumford1969','CH02-CS-MUMFORD-BOUNDED','The K3 finite-family contradiction is a separate application. The correct isotropic bound is <=n, not the OCR <n.','Introduction condition(2),p196; Corollary,p203.')
a('abelian-pontryagin-square-kernel','For an abelian variety B, the kernel of CH0(B)^0→B(k) is the square of the augmentation ideal for Pontryagin product.','prop:ordinary-chow-rectangles;eq:abelian-parameter-square-subgroup','BCE-Samuel1960;BCE-Akhtar2005','CH02-RECT-SAMUEL1960;CH02-RECT-AKHTAR2005','Abelian-variety scope only. The higher-power Beauville-conditional statements and an arbitrary-variety converse are not imported.','Samuel Proposition15 p485; Akhtar Lemma2.1, author p6.')
a('samuel-product-square-relation','The classical product/square relation has the abelian and product compatibility used to organize ordinary rectangle identities.','prop:ordinary-chow-rectangles','BCE-Samuel1960','CH02-RECT-SAMUEL1960','Source universal-domain framework is not a present proof of every fixed-field arbitrary-X converse. The source rectangle sign slip is recorded separately.','Proposition16 pp485–486, with Section4.2 context.')
a('roitman-characteristic-primary','For smooth projective X over an algebraically closed field of nonzero characteristic p, Milne’s characteristic-primary theorem supplies the p-primary Albanese torsion isomorphism; together with the prime-to-p theorem it gives the full torsion comparison.','prop:ordinary-chow-rectangles','BCE-Milne1982Roitman','CH02-MILNE1982-PPRIMARY','Full CH0 injectivity over Fbar_p also uses the separately proved torsion property of all degree-zero classes. Bloch1979 Theorem4.2 is not reclassified as all-primary.')
a('regular-family-torsor','A Galois-equivariant regular homomorphism on algebraically trivial cycles of smooth proper X over K^s sends a family on a nonempty smooth geometrically connected K-parameter to a B-torsor with a K-morphism from that parameter.','known:regular-family-torsor','BCE-ACMVTwist2026','CH02-CS-TWIST-A','An arbitrary field is allowed; the temporary origin lies in K^s. The chapter’s left-action cocycle convention is explicitly converted from the source right-action convention.')
a('regular-torsor-baer-addition','Adding the two regular-homomorphism cycle families on their product parameter gives the Baer sum of the associated B-torsor classes.','known:regular-family-torsor;eq:regular-family-torsor-cocycle','BCE-ACMVTwist2026','CH02-CS-TWIST-A','Scheme descent, not merely point-set identities; follows in the cited construction/proof.')
a('torsor-algebraic-fibre-invariance','If fibres of two families are algebraically equivalent, their associated regular-homomorphism torsor classes agree.','known:regular-family-torsor','BCE-ACMVTwist2026','CH02-CS-TWIST-21-25','Keep the common regular homomorphism and the paper’s family hypotheses.','Proposition2.1,p5.')
a('torsor-component-descent','For a connected smooth parameter that is not geometrically connected, descent gives a disjoint union of torsors over its finite étale component scheme.','known:regular-family-torsor','BCE-ACMVTwist2026','CH02-CS-TWIST-21-25','It is not automatically one torsor under B.','Proposition2.3 and Remark2.4,pp6–7; ensuing component context through p8.')
a('torsor-curve-symmetric-powers','For the canonical Albanese regular map of a smooth projective curve, the symmetric-power construction recovers Pic^d and the degree-one diagonal recovers its Albanese torsor.','known:regular-family-torsor','BCE-ACMVTwist2026','CH02-CS-TWIST-21-25','A different regular map gives its pushout; higher-dimensional symmetric quotients need not be smooth regularity test parameters.','Proposition2.5,p8, with the symmetric-power discussion.')
a('two-quadrics-line-rationality','A smooth complete intersection of two quadrics in P5 over an arbitrary field is rational exactly when it contains a rational line.','known:two-quadrics-rationality','BCE-BenoistWittenberg2023;BCE-ACMVTwist2026','CH02-CS-BW-311-47;CH02-CS-TWIST-32;CH02-CS-TWIST-33','BW supplies the full arbitrary-field scope, including imperfect characteristic two. The ACMV alternate proof has perfect-field scope, extended to imperfect odd characteristic by its Remark3.3; its imported polarization/Torelli inputs are not recursively audited.','BW Theorem4.7 and proof, author pp42–43; ACMV Theorem3.2 and Steps1–4,pp11–14; Remark3.3,p14.')
a('two-quadrics-line-surface-torsor','For a smooth two-quadric threefold over any field, the surface of lines is the degree-one torsor of the constructed codimension-two Chow group scheme.','known:two-quadrics-rationality','BCE-BenoistWittenberg2023','CH02-CS-BW-45','General Chow-group-scheme foundations are imported; the exact local statement/proof is opened.','Theorem4.5(ii)–(iv),author pp40–42.')
a('two-quadrics-conic-double-torsor','The genus-two conic curve D and the principally polarized identification of the identity group give 2[F]=[Pic^1_D].','known:two-quadrics-rationality','BCE-BenoistWittenberg2023;BCE-ACMVTwist2026','CH02-CS-BW-45;CH02-CS-TWIST-32','Keep the principal polarization and the torsor identity; an unpolarized isogeny is insufficient.','BW Theorem4.5(ii)–(iv),author pp40–42; ACMV Steps1–3,pp11–13.')
a('rational-threefold-picard-torsor','Under BW Theorem3.11(iii), rationality places the relevant torsor in a degree component Pic^d of the principally polarized curve Jacobian.','known:two-quadrics-rationality','BCE-BenoistWittenberg2023','CH02-CS-BW-311-47','Exact smooth projective rational-threefold and genus>=2 principally polarized Jacobian-factor hypotheses; the full preceding construction theorem was not re-audited.','Theorem3.11(iii) and complete local proof,author pp35–36.')
a('two-quadrics-line-blowup','Projection from a K-line in the smooth two-quadric threefold has the common resolution that blows up the line in X and a smooth genus-two curve in P3.','known:two-quadrics-rationality','BCE-BenoistWittenberg2023','CH02-CS-BW-41-43','The K-line hypothesis is material. Author pagination is not journal pagination.','Proposition4.3 and proof,author pp38–40.')
a('kimura-numerical-nilpotence','Numerically trivial endomorphisms of a Kimura-finite rational motive are nilpotent in the precise André–Kahn form used to lift a split inverse.','prop:inverse-nilpotence-scope','BCE-AndreKahn2002Nilpotence','BCE-AndreKahn2002Nilpotence','The sufficient numerical split hypothesis is additional. No arbitrary single-P-group inverse theorem follows.')
a('numerical-motive-finiteness','The numerical-motive theorem supplies finite-dimensional numerical endomorphism algebras and finite-dimensional rational numerical cycle spaces in the stated adequate-equivalence setting.','prop:inverse-nilpotence-scope;prop:finite-family-numerical-consequences','BCE-Jannsen1992','BCE-Jannsen1992','Semisimplicity of numerical motives is not semisimplicity of P-actions; the integral numerical lattice deduction is separately explained.')
a('voevodsky-algebraic-nilpotence','The nilpotence conclusions of Voevodsky apply to algebraically trivial cycles and the correspondence applications in Corollaries3.2–3.4.','sec:cycle-equivalence-unresolved','BCE-Voevodsky1995Nilpotence','BCE-Voevodsky1995Nilpotence','The numerical statement is the separate Conjecture4.2,p194, not an admitted theorem. Original web PDF opened; local fetch failed and no hash is fabricated.')
a('motivic-identity-all-fields','The cited motivic identity criterion tests all rational Chow groups after every field extension.','sec:cycle-equivalence-unresolved','BCE-Huybrechts2017Motives','BCE-Huybrechts2017Motives','It cannot be applied merely from one P-group isomorphism; the exact stronger hypotheses are retained.')
a('ggp-symmetric-square-albanese-kernel','For a genus>=2 curve C over a number field F, Sym^2(C) has a nontorsion Albanese-kernel class over the algebraic closure of F(C).','prop:rectangle-characteristic-zero-scope','BCE-GreenGriffithsParanjape2004','CH02-RECT-GGP2004','The genus-two passage to an abelian surface and extension to any characteristic-zero field of positive transcendence degree are separate current deductions. No explicit formula for the known nonzero class is claimed.')
a('pointed-curve-chow-projectors','The classical point/diagonal formulas pi0=c×C, pi2=C×c and pi1=Delta−pi0−pi2 are explicitly recorded for a pointed smooth projective curve.','lem:curve-middle-projector','BCE-Kimura2007Products','CH02-KIMURA-PROJECTORS','The opened source has complex/rational ambient scope. The chapter’s integral arbitrary-characteristic Chow identities are independently calculated; no earliest-source or full-paper claim.')

by={x['known_atom_id']:x for x in base};added=[]
for x in new:
 if x['known_atom_id'] not in by:added.append(x['known_atom_id'])
 by[x['known_atom_id']]=x
old_friedlander=by['CH02-KNOWN:friedlander-fivefold-existence']['statement_and_hypotheses']
by['CH02-KNOWN:friedlander-fivefold-existence']['statement_and_hypotheses']='There exists a smooth projective complex fivefold with an integral two-cycle gamma of zero integral Betti class and nonzero rational Lawson suspension in L_1 H_4.'
for x in by.values():
 labs=x['current_anchor_labels'].split(';');assert all(l in labels for l in labs)
 x['current_label_lines']=';'.join(labels[l] for l in labs)
 x['chapter_snapshot_sha256']=snap
out=list(by.values())
with P.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]),delimiter='\t');w.writeheader();w.writerows(out)
with (D/'CH02_TAIL_KNOWN_RESULT_ADDITIONS.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(new[0]),delimiter='\t');w.writeheader();w.writerows(new)
receipt={'created_utc':datetime.now(timezone.utc).isoformat(),'prior_crosswalk_sha256':before,
 'prior_atom_count':len(base),'new_atom_ids':added,'tail_atom_count':len(new),'current_atom_count':len(out),
 'opening_scope':'Only exact statements/receipts listed; no recursive complete primary-proof audit asserted.',
 'source_scope_error_corrected':{'atom':'CH02-KNOWN:friedlander-fivefold-existence','old':old_friedlander,'current':by['CH02-KNOWN:friedlander-fivefold-existence']['statement_and_hypotheses'],'reason':'The fivefold gamma has cycle dimension2; its suspension lies in Lawson index1. The chapter was already correct.'},
 'chapter_file_sha256':fh,'chapter_set_sha256':snap,'output_sha256':sha(P),
 'tail_additions_sha256':sha(D/'CH02_TAIL_KNOWN_RESULT_ADDITIONS.tsv'),
 'master_files_written':[],'mathematical_admissions':0,'new_check_events':0,
 'primary_match_counts':dict(Counter(x['primary_match_status'] for x in out))}
(D/'CH02_KNOWN_CROSSWALK_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'atoms':len(out),'new':len(added),'tail':len(new),'sha256':sha(P)},indent=2))
