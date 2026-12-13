"""Integrate seven independently checked sphere-null and operation statements.

Only REVLOC C.1 (with explicit positive-power correction) and C.3 receive
whole-entry decisions. The unrecovered Nul and named-axiom conventions stay open.
"""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil

b=Path(__file__).resolve().parents[1]
w=Path('/workspace/scratch/09f3b1492ff9/work/supplementary/nul')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
writer='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; supplementary_nul_continuation'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
    tmp=p.with_suffix(p.suffix+'.tmp')
    with tmp.open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');out.writeheader();out.writerows(rows)
    tmp.replace(p)
assert not (b/'chapters/sphere_nullity.tex').exists()
assert sha(w/'SPHERE_NULL_TWO.tex')=='42fdd89f0aaf8cdd8ba0aad282cd9474d9531d71f38f59b8b123aa406cd9cd89'
assert sha(w/'REVERSIBLE_OPERATIONS.tex')=='5447fee64cb4054fa91cd5ee34ba1fa5157ecf884483bd9b5c93a61e3aec9756'
s=(w/'SPHERE_NULL_TWO.tex').read_text()
t=(w/'REVERSIBLE_OPERATIONS.tex').read_text()
s=s.replace('The top cellular boundary is\nmultiplication by two.', 'The top cellular boundary is\nmultiplication by two; this is the standard cellular calculation\nin Hatcher, Example~2.42, p.~144, \\cite{Hatcher2002}.')
t=t.replace('is false, even for connected finite \\(X\\).\n\\end{proposition}', 'is false, even for connected finite \\(X\\). The zeroth-power\nconvention \\(D_0X=S^0\\) gives a space outside \\(\\mathcal A_2\\).\n\\end{proposition}')
assert '$' not in s+t
(b/'chapters/sphere_nullity.tex').write_text(s)
(b/'chapters/reversible_operations.tex').write_text(t)
p=b/'TOME.tex';front=p.read_text()
front=front.replace(r'\input{chapters/bounded_nullification}',r'''\input{chapters/bounded_nullification}
\input{chapters/sphere_nullity}
\input{chapters/reversible_operations}''')
front=front.replace("Bousfield's\nsuspension identity gives an exact bounded-suspension membership test.","""Bousfield's
suspension identity gives an exact bounded-suspension membership test.
James's two-local EHP theorem and Miller's Sullivan theorem supply a
sphere-target separator: the lower reversible class excludes the real
projective plane even though it contains all of its stabilized suspensions.
May's little-cubes theorem gives the remaining closure operations and
the exact finite loop-suspension converse.""")
front=front.replace("identity yields an exact bounded-suspension test. The general strict bifibration and reversible-localizer existence\nquestions remain open.","""identity yields an exact bounded-suspension test. James's EHP theorem
and Miller's Sullivan theorem give a reversible sphere-null class excluding
the real projective plane, while Levy's comparison puts its stabilized
suspensions in the lower class. May's approximation theorem proves the
finite loop-suspension closure and converse. The general strict-bifibration
question and the existence of a reversible localizer strictly between the
two primary endpoints remain open.""")
front=front.replace('These are the proved deductions and constructions supplied in this text.',r'''The sphere-target localizer is Theorem~\ref{thm:sphere-null-two-localizer},
page~\pageref{thm:sphere-null-two-localizer}; the lower-class separation is
Corollary~\ref{cor:unstable-moore-separation},
page~\pageref{cor:unstable-moore-separation}. Its finite loop-suspension
criterion and closure operations are Proposition~\ref{prop:reversible-class-operations},
page~\pageref{prop:reversible-class-operations}.
These are the proved deductions and constructions supplied in this text.''')
p.write_text(front)
with (b/'TOME_references.bib').open('a') as f:f.write('\n'+(w/'REFERENCES.bib').read_text())

pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
stm={}
for n,m in enumerate(pat.findall(s+t),17):
    stm[m[2]]={'kind':m[0],'title':m[1],'body':m[3].strip(),'number':f'5.{n}','ordinal':n}
assert len(stm)==7
reasons={
 'lem:sphere-null-two-desuspension':'The full two-local EHP fibre sequence gives the converse on every mapping-space component; an S0 retract excludes disconnected sources.',
 'prop:sphere-null-two-closure':'Mapping out of a pointed homotopy colimit gives a homotopy limit; Puppe rotation and the actual desuspension lemma give the third cofiber implication.',
 'thm:sphere-null-two-localizer':'The exact cofiber recognition theorem applies; Miller includes BZ2, while the nonzero top localized integral cohomology class excludes every even real projective space.',
 'lem:seven-object-projective-plane':'The face-occurrence category has seven objects and twenty-five arrows. Barycentric gluing proves BP homeomorphic to RP2; homology alone is not used to identify its type.',
 'cor:unstable-moore-separation':'The minimal reversible class lies in the sphere-null class, excluding RP2; the already proved Levy bridge includes Q(Sigma^m RP2) for every m>=0.',
 'prop:sphere-null-two-stable-defect':'The augmented stable cofiber of a collapse is the suspension of the reduced spectrum; the stable Moore ideal equality forces the named RP2 witness into RT but not W.',
 'prop:reversible-class-operations':'Smash and homotopy-orbit closure, May filtration/approximation and the finite unit-counit retraction give the full operation list for positive extended powers. The zeroth-power reading is explicitly false; the Q converse fails on RP2.'}
mapping={'E:REVLOC:C.1':'prop:reversible-class-operations','E:REVLOC:C.3':'cor:unstable-moore-separation'}
inv=tab(b/'INVENTORY.tsv')
for label,q in stm.items():
    r={k:'' for k in inv[0]}
    r.update(row_id=f'B-PRINTED-PRIMARY-{q["ordinal"]:02d}',source='printed statement',source_id=label,
        kind=q['kind'],statement=q['body'],place='Chapter 5',printed_label=label,status='proved',
        checks='Distinct-writer root full proof and primary-source review '+now+'; records/sphere_nullity/ROOT_REVIEW.md',
        credited_to='Human results at exact printed loci; inherited and current AI deductions credited separately',
        reason=reasons[label],processing_state='mathematically checked; production delta pending',
        source_title=q['title'],printed_components=label)
    inv.append(r)
for eid,label in mapping.items():
    q=stm[label];r=next(x for x in inv if x['source_id']==eid)
    assert not r['status']
    r.update(statement=q['body'],place='Chapter 5',printed_label=label,
        status='proved' if eid.endswith('C.3') else 'proved for positive extended powers; zeroth-power reading refuted',
        checks='Distinct-writer root review '+now+'; records/sphere_nullity/ROOT_REVIEW.md',
        credited_to='Exact human inputs in printed proof; AI reconstruction in PROVENANCE.tsv',reason=reasons[label],
        processing_state='decided at complete explicit scope; production delta pending',printed_components=label)
for r in inv:
    if r['source_id'] in ['E:DER_LOCALIZERS:A5','E:DER_LOCALIZERS:A6']:
        r['processing_state']='partial proof recorded: explicit Nul_2 and stable defect proved; exact inherited named-axiom or T convention still being checked'
    if r['source_id'] in ['E:REVLOC:A1','E:REVLOC:A2','E:REVLOC:A3','E:REVLOC:A4','E:REVLOC:A5']:
        r['processing_state']='partial comparison only: explicit Nul_2 theorem proved; inherited Nul defining paragraph not recovered, so no whole-entry promotion'
write(b/'INVENTORY.tsv',inv)
prov=tab(b/'PROVENANCE.tsv')
for r in tab(w/'PROVENANCE_CANDIDATES.tsv'):
    label=re.search(r'\[([^]]+)\]$',r['statement']).group(1);q=stm[label]
    r['statement']=f'{q["kind"].title()} {q["number"]} ({q["title"]}) [{label}]'
    if label=='thm:sphere-null-two-localizer':
        r['names']+=';Hatcher'
        r['sources']+='; Hatcher Algebraic Topology (2002)'
        r['locators']+='; Example2.42 p144, full cellular calculation read by root'
    r['checked_by']=who+', distinct from section writer'
    r['checked_at']=now
    r['read']+=' Root read both complete proofs; Boyde/Ravenel full two-local statements; Miller Theorem C and Theorem1.5 proof, entire five-page correction; May retyped8–9 and27–37 including both full local proofs. May credits the contraction argument in Theorem7.1 to Snaith; that imported attribution is retained here. No claim of reading the entire deep Miller proof or James1957 original.'
    if label=='prop:reversible-class-operations':
        r['new_and_whose']+=' Root makes the positive-power convention and D0 countercontrol explicit in the printed statement; no silent source ambiguity.'
    prov.append(r)
prov.append(dict(zip(prov[0],['paper','rests_on','James;Miller;May',
    'Boyde2023 and Ravenel2005 for the classical James EHP statement; Miller1984 with1985 correction; May1972 author-hosted2007 retyping',
    'BoydeTheorem2.2; Ravenelslides2–4; MillerTheoremC p40; MayConstruction2.4/Proposition2.6 pp8–9 andTheorem6.1/7.1/7.3 pp27–37',
    'Inherited sphere-null and reversible-operation deductions reconstructed with full application proofs by the present AI workers; no priority claim.',
    'Root and distinct section writer read the listed primary loci at the precisely limited scope recorded per statement. The permitted subject-title exception applies; all three principal names occur in abstract and introduction.',who,now])))
write(b/'PROVENANCE.tsv',prov)
tiers=tab(b/'SOURCE_TIERS.tsv')
events=tab(b/'CHECK_EVENTS.tsv')
for label in stm:
    tiers.append(dict(zip(tiers[0],[label,'d','current printed statement only','a: listed primary EHP, Sullivan and little-cubes statements and recorded proofs','Compound application or finite construction; no inspected source claims to prove the entire literal statement','records/sphere_nullity/READING_AND_REVIEW.md'])))
    r={k:'' for k in events[0]};r.update(statement_id=label,date=now,who=who,type='distinct-worker targeted proof and source check',outcome='PASS. '+reasons[label],original_statement_id=';'.join(e for e,l in mapping.items() if l==label));events.append(r)
write(b/'SOURCE_TIERS.tsv',tiers);write(b/'CHECK_EVENTS.tsv',events)
dest=b/'records/sphere_nullity';dest.mkdir(parents=True,exist_ok=True)
for p in w.iterdir():
    if p.is_file() and p.suffix in {'.md','.json','.tsv','.tex','.bib','.py'}:shutil.copy2(p,dest/p.name)
(dest/'ROOT_REVIEW.md').write_text(f'''# Sphere-nullity and operations: distinct-writer review

Completed {now} by {who}; writer {writer}. All seven full proofs have
been read and checked at their displayed scopes. PASS is mathematical;
the next production build and delta admission are separate. This is AI
review, not human peer review or formal verification.

The desuspension proof uses the full two-local EHP fibre sequence, including
all mapping-space components. The base tested sphere is dimension two.
The reverse cofiber implication uses Puppe rotation rather than inferring
pi0 from a contractible loop space. A disconnected CW source has an S0
retract. Miller's theorem applies directly to the localized simply connected
sphere because its mod-two homology is bounded; it is not incorrectly
applied only to a finite CW target or replaced by a completion statement.
The top-cell quotient is detected in localized integral cohomology, not
in nonexistent top integral homology of an even projective space.

For the finite category, the two triangular disk sectors have equally
oriented boundary edges identified to one loop. The face-occurrence
category retains each injection, giving25 arrows and the genuine
barycentric quotient homeomorphism. The writer independently ran the
finite category laws and integer-chain check and compared the recovered
JSON. Its finite result supports the presentation; the topological type
comes from the written gluing proof. Root does not claim to have rerun
that writer computation. The earlier finite-category machinery and the
new script/receipt remain separately attributed.

For the stable defect, the reduced/augmented distinction gives precisely
one extra suspension for a collapse. The Moore comparison supplies its
entire stable ideal; it asserts no unstable retraction. The lower-class
separation is the minimality inclusion followed by the explicit RP2
exclusion. Its positive Q assertion uses the already admitted Levy bridge.

Every lower-class member is connected by reduced Z[1/2] homology. Smash
closure follows from the pointed-cell generation by S0; finite products
use the standard wedge-product-smash cofiber sequence. Homotopy orbits
are pointed homotopy colimits. May's free parameter action justifies the
derived-orbit comparison for each filtration quotient. The filtration
cofibrations and approximation retain well-pointedness and connectedness.
The finite converse is the actual unit/counit retraction after r
suspensions. There is no finite retraction for Q; RP2 is its counterexample.

Primary readings: root read Ravenel slides2–4, BoydeTheorem2.2 and
two-local convention; MillerTheoremC p40 and Theorem1.5 with its proof p45,
and the complete1985 correction pp605–609; May author-hosted retyping,
Construction2.4/Proposition2.6 and proof pp8–9 and all §§6–7 pp27–37
through Theorem7.3. May's explicit credit to Snaith for the corrected
contraction in Theorem7.1 is noted. James1957 original was not obtained;
the whole deep Miller proof is not claimed independently audited.

Original-row scope: C3 is fully proved. C1 is decided with the explicit
positive extended-power convention; if its unqualified phrase includes
D0, that branch is refuted by D0X=S0, also now inside the printed statement.
The old Nul macro is not silently identified with Nul2. The four historical
axiom names and the inherited T convention remain separate source gates,
so A5/A6 and REVLOC A1–A5 receive no invented full admission.
''')
with (b/'OPEN_DECISIONS.md').open('a') as f:f.write(f'''
## OD-013 — extended-power convention ({now})

The inherited C1 says “extended powers” without an index bound. Standard
positive reduced powers preserve the connected lower class; the zeroth
power is S0 and cannot. The printed proposition states both conclusions,
and the inventory records a two-branch decision rather than silently
treating the unqualified phrase as including or excluding zero. All other
C1 clauses are proved at their stated scopes. This does not affect the
independent complete C3 decision.
''')
receipt={'at_utc':now,'new_printed_statements':7,'new_index_decisions':list(mapping),
    'index_decisions':sum(r['source']=='index' and bool(r['status']) for r in inv),
    'printed_statements':sum(r['source']!='index' and bool(r['status']) and r['printed_label']!='not printed' for r in inv),
    'source_sha256':{p.name:sha(p) for p in [w/'SPHERE_NULL_TWO.tex',w/'REVERSIBLE_OPERATIONS.tex']},
    'chapter_sha256':{p.name:sha(p) for p in [b/'chapters/sphere_nullity.tex',b/'chapters/reversible_operations.tex']},
    'production_status':'pending next build and visual review'}
(b/'records/SPHERE_NULLITY_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
