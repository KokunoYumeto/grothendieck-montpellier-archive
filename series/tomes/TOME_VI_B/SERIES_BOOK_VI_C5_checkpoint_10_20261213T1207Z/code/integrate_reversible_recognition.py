"""Integrate the reviewed cofiber, finite-addition and bounded-nullity proofs.

Exactly five inherited entries are decided. Partial matches remain pending.
"""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil
b = Path(__file__).resolve().parents[1]
w = Path('/workspace/scratch/09f3b1492ff9/work/supplementary')
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
writer = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; supplementary_inventory'

def tab(p): return list(csv.DictReader(p.open(), delimiter='\t'))
def write(p, rows):
    with p.open('w', newline='') as f:
        z=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t');z.writeheader();z.writerows(rows)
def math(s):
    parts=re.split(r'(?<!\\)\$',s);assert len(parts)%2==1
    return ''.join(v if i%2==0 else r'\('+v+r'\)' for i,v in enumerate(parts))
pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|remark)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
def statements(s):return {m[2]:dict(env=m[0].title(),title=m[1],body=m[3].strip()) for m in pat.findall(s)}

assert not (b/'chapters/cofiber_recognition.tex').exists()
frozen=json.loads((w/'REVLOC_FROZEN_PACKAGE.json').read_text())
for p in frozen['proofs']:
    assert hashlib.sha256(Path(p['path']).read_bytes()).hexdigest()==p['sha256']
s=math((w/'REVLOC_COFIBER_RECOGNITION.tex').read_text())
s=s.replace('Corollary~4.2.19, page~187.', 'Corollary~4.2.19, page~187, \\cite{Cisinski2006}.')
s=s.replace('pages~59--63.', 'pages~59--63, \\cite{ChacholskiScherer2001}.')
s=s.replace('axiom. The equivalence of these two additional axioms will be', 'axiom, \\cite{GrothendieckDerivateursXII}. The equivalence of these two additional axioms will be')
s+=r'''
The relative-Theorem-A convention is essential to this formulation.
Grothendieck's Proposition~6 gives the cube-to-square implication;
the reverse implication here uses the cofiber recognition argument.
The minimal-localizer and homotopy-colimit inputs are Cisinski's and
Thomason's results at the locators above. No accessibility assertion
is part of this recognition theorem.
'''
(b/'chapters/cofiber_recognition.tex').write_text(s)
t=math((w/'REVLOC_FINITE_ADDITION.tex').read_text())
t=t.replace('The recognition theorem\nidentifies this class', 'Theorem~\\ref{thm:reversible-cofiber-recognition}\nidentifies this class')
t=t.replace('In particular, divisible primary homology', '\\cite{Hatcher2002}. In particular, divisible primary homology')
t=t.replace('There is no restriction on the finite chromatic type of \\(V\\).',
'''Consequently, a proper intermediate reversible localizer between
the lower classifying-space localizer and \\(W_{\\mathbb Z[1/p]}\\)
cannot make any such finite complex aspherical.
There is no restriction on the finite chromatic type of \\(V\\).''')
t=t.replace('The primary spaces form a class with the defining closure',
'''Here \\(W_{\\mathbb Z[1/p]}\\) is the class of functors inducing
isomorphisms on homology with coefficients in \\(\\mathbb Z[1/p]\\).
For a localizing class \\(\\mathcal L\\) of spectra, we use
\\[
 R(\\mathcal L)=\\{f:\\operatorname{cofib}
 (\\Sigma^\\infty(Bf)_+)\\in\\mathcal L\\}.
\\]
The notation \\(\\mathbb S/p\\) denotes the Moore spectrum \\(M_p\\).
The primary spaces form a class with the defining closure''')
t=t.replace('Hopkins--Smith, Lemma~2.1, page~15, gives', 'Hopkins--Smith, Lemma~2.1, page~15, \\cite{HopkinsSmith1998}, gives')
t=t.replace("Arone--Mahowald's Theorem~4.1, pages~777--780, states", "Arone--Mahowald's Theorem~4.1, pages~777--780, \\cite{AroneMahowald1999}, states")
t=t.replace('Barthel--Heuts--Meier, Theorem~3.1, page~8:', 'Barthel--Heuts--Meier, Theorem~3.1, page~8, \\cite{BarthelHeutsMeier2021}:')
t=t.replace('his Section~4.3.', 'his Section~4.3, \\cite{Bousfield2001Telescopic}.')
t=t.replace('theorem, applied to this equality of aspherical classes.',
'''theorem, applied to this equality of aspherical classes.
Finally, Proposition~\\ref{prop:projective-generator-stable-class}
identifies \\(\\operatorname{loc}(M_p)\\) with the kernel of
inverting \\(p\\). A connective spectrum is zero after inverting
\\(p\\) exactly when its homology over \\(\\mathbb Z[1/p]\\)
vanishes: if nonzero, its first nonzero homotopy group is detected
by the stable Hurewicz theorem. Applied to the connective cofiber
of \\(\\Sigma^\\infty(Bf)_+\\), this proves
\\(R(\\operatorname{loc}(M_p))=W_{\\mathbb Z[1/p]}\\).''')
t=t.replace(r'\begin{corollary}[H-space presentations with finite Steenrod generation]',r'\begin{corollary}[Finite homology and finite Steenrod generation]')
t=t.replace('Put \\(W_0=\\min\\operatorname{Rev}(B\\mathbb Z/p\\to *)\\).\nIf \\(H\\)',
'''Put \\(W_0=\\min\\operatorname{Rev}(B\\mathbb Z/p\\to *)\\).
The following assertions hold.
\\begin{enumerate}
\\item If \\(X\\) is primary and its total reduced mod-\\(p\\)
homology has positive finite dimension, then \\(\\mathcal R(X)\\)
contains a noncontractible finite simply connected primary complex.
\\item For every finite connected primary complex \\(V\\) with
nonzero reduced integral homology,
\\[
 \\min\\operatorname{Rev}(B\\mathbb Z/p\\vee V\\to *)
 =W_{\\mathbb Z[1/p]}.
\\]
The same equality holds with \\(V\\) replaced by any \\(X\\)
satisfying the first assertion.
\\item If \\(H\\)''')
t=t.replace('therefore gives one of these two endpoints.\n\\end{corollary}', 'therefore gives one of these two endpoints.\n\\end{enumerate}\n\\end{corollary}')
t=t.replace('Let \\(Z=P_{B\\mathbb Z/p}H\\). The cone construction',
'''The first two assertions are Lemma~\\ref{lem:finite-primary-extraction}
and Proposition~\\ref{prop:finite-primary-addition}.
For the third, let \\(Z=P_{B\\mathbb Z/p}H\\). The cone construction''')
t=t.replace('pages~15--16 of the published version,', 'pages~15--16 of the publisher version, \\cite{CastellanaCrespoScherer2007},')
t+=r'''
Arone--Mahowald compute the periodic tower of odd spheres;
Barthel--Heuts--Meier supply the precise finite-nullification
comparison. The finite-addition conclusion combines these inputs
with Levy's connective theorem and Bousfield's comparison, then
passes from ordinary nullity to the reversible cofiber class.
The H-space clause uses Castellana--Crespo--Scherer's finiteness
theorem at its stated finite-generation hypothesis.
'''
(b/'chapters/finite_primary.tex').write_text(t)
u=math((w/'REVLOC_BOUNDED_NULLIFICATION.tex').read_text())
u=u.replace('homology groups of \\(X\\).\n\\end{proposition}',
'''homology groups of \\(X\\). In particular,
\\(P_A(\\Sigma^dX)\\not\\simeq *\\) excludes \\(X\\) from the
reversible aspherical class. Failure of \\(P_AX\\simeq *\\) alone
does not give that exclusion.
\\end{proposition}''')
u=u.replace(r'\emph{Unstable localization and periodicity}, page~39.',r'\emph{Unstable localization and periodicity}, page~39, \cite{Bousfield1996ULP}.')
(b/'chapters/bounded_nullification.tex').write_text(u)
p=b/'chapters/primary_reversible.tex';v=p.read_text()
v=v.replace('examples, and distinguish this closure statement from the further\nrecognition of a class of categorical weak equivalences.',
'''examples. A cofiber recognition theorem then identifies the corresponding
fundamental localizer. Combining Arone--Mahowald's odd-sphere theorem,
+Barthel--Heuts--Meier's nullification comparison and Levy's theorem shows
that every nonzero finite primary addition gives the homology endpoint.
Bousfield's suspension identity supplies an exact bounded-suspension test.''')
v=v.replace('Apply the reverse implication in the cofiber sequence',
'''The same tower proves, for arbitrary \\(X\\), that
\\(\\operatorname{cofib}(X\\to P_AX)\\in\\mathcal C\\).
Apply the reverse implication in the cofiber sequence''')
start=v.index('Here \\(\\mathcal A_{\\mathrm{rev}}\\) denotes exactly the pointed')
v=v[:start]+r'''
Corollary~\ref{cor:minimal-reversible-cofiber-closure} below
identifies \(\mathcal A_p\) with the aspherical class of
\(\min\operatorname{Rev}(B\mathbb Z/p\to *)\).
Thus the examples above also describe aspherical objects of that
fundamental localizer, without an accessibility assumption.
'''
p.write_text(v)
p=b/'TOME.tex';v=p.read_text();v=v.replace(r'\input{chapters/primary_reversible}',r'''\input{chapters/primary_reversible}
\input{chapters/cofiber_recognition}
\input{chapters/finite_primary}
\input{chapters/bounded_nullification}''');p.write_text(v)

stm={};n=7
for z in [s,t,u]:
    for label,q in statements(z).items():
        q['number']=f'5.{n}';q['ordinal']=n;stm[label]=q;n+=1
assert len(stm)==10,(len(stm),list(stm))
inv=tab(b/'INVENTORY.tsv');fields=list(inv[0])
reasons={
 'lem:localizer-hocolimits-and-spans':'Relative Theorem A and explicit slice adjunctions give pointwise homotopy-colimit invariance; the Grothendieck construction of a span gives the full-sieve model.',
 'prop:reversible-cofiber-detection':'Reverse sieve excision extends to homotopy pushouts and detects a map by its pointed cofiber; the basepoint-section cofiber proves closure under pointed homotopy colimits.',
 'thm:reversible-cofiber-recognition':'All relative fundamental-localizer axioms are proved from the stated pointed class; the slice cofiber homotopy-colimit formula verifies relative Theorem A without accessibility.',
 'cor:reversible-full-cube':'The four cofibers form a pointed homotopy pushout. The actual sequence C1 wedge C2 → C3 → Sigma C0 proves all three cube implications; the degenerate cube recovers reverse excision.',
 'cor:minimal-reversible-cofiber-closure':'The inclusion-preserving inverse constructions commute with intersections; retract closure follows from the pointed idempotent telescope.',
 'lem:finite-primary-extraction':'The cofiber of multiplication by p on Sigma X has nonzero finite primary homology in finitely many degrees; Hatcher4C.1 gives a finite simply connected CW model.',
 'prop:finite-primary-addition':'HS2.1 supplies finite type; the odd-sphere Goodwillie theorem and BHM3.1 at explicit connectivity combine with Levy to obtain a Moore space. Moore nullification kills every simply connected primary space.',
 'cor:steenrod-finite-primary-endpoints':'The three clauses combine the preceding finite extraction and addition results with CCS7.2. The nullification unit belongs to the reversible class, so the nontrivial finite mod-p result forces the upper endpoint.',
 'prop:bounded-reversible-nullification':'Bousfield3.3 and the exact primary-GEM premise prove desuspension closure of the bounded-nullity class; minimality and the cone-tower bridge give equality without cardinality restrictions.',
 'cor:primary-classifying-nullification-test':'Levy and Bousfield kill all simply connected primary GEMs ordinarily; transitivity verifies the bounded-nullity premise with d=1.'}
for label,q in stm.items():
    inv.append(dict(zip(fields,[f"B-PRINTED-PRIMARY-{q['ordinal']:02d}",'printed statement',label,q['env'].lower(),q['body'],'Chapter 5',label,'proved','Distinct-worker root full proof/source review '+now+'; records/reversible_recognition/ROOT_REVIEW.md','Named human tools at exact cited loci; inherited AI deductions separately credited',reasons[label],'mathematically checked; whole-chapter admission pending',q['title']])))
mapping={'E:DER_LOCALIZERS:A2':'prop:reversible-cofiber-detection','E:REVLOC:C.2':'cor:revloc-eilenberg-maclane-and-sphere','E:REVLOC:D.3.3':'prop:finite-primary-addition','E:DER_LOCALIZERS:A47':'cor:steenrod-finite-primary-endpoints','E:DER_LOCALIZERS:A341':'prop:bounded-reversible-nullification'}
prior=statements((b/'chapters/primary_reversible.tex').read_text())
for eid,label in mapping.items():
    q=stm.get(label,prior.get(label));assert q
    r=next(x for x in inv if x['source_id']==eid)
    r.update(statement=q['body'],place='Chapter 5',printed_label=label,status='proved',
        checks='Distinct-worker root review '+now+'; records/reversible_recognition/ROOT_REVIEW.md',
        credited_to='Exact human sources in the printed proof; current and inherited AI contributions in PROVENANCE.tsv',
        reason=reasons.get(label,'The previously proved primary infinite-loop examples now have the proved recognition of the least reversible localizer; the disconnected case is excluded by reduced homology.'),
        processing_state='decided at literal mathematical scope; whole-chapter admission pending')
write(b/'INVENTORY.tsv',inv)
prov=tab(b/'PROVENANCE.tsv')
def display(label):
    q=stm[label];return f"{q['env']} {q['number']} ({q['title']}) [{label}]"
for r in tab(w/'REVLOC_PROVENANCE_ADDITIONS.tsv'):
    label=re.search(r'\[([^]]+)\]$',r['statement']).group(1)
    r['statement']=display(label);r['role']='uses'
    r['names']=';'.join(x.strip() for x in r['names'].split(';'))
    r['new_and_whose']+=' Writer: '+writer+'. Root integration expands the finite-Steenrod corollary into the three explicitly proved clauses and defines the stable pullback notation.'
    r['checked_by']=who+', distinct from supplementary_inventory'
    r['checked_at']=now
    r['read']+=' Root read each complete candidate proof, the new full-cube argument, exact Cisinski4.2.19 and XII75–78, Chacholski–Scherer26.8/26.9, Hatcher4C.1 with proof, AM2.1/3.1/4.1 with their printed arguments, BHM3.1, HS2.1 (image), CCS7.1/7.2 with proof, and Bousfield1996§1/3.3 with proof and p39 image; earlier Levy/Bousfield bridge readings retained. No audit of original Dold–Thom, Johnson, Mitchell–Priddy or upstream Andre–Quillen papers is claimed.'
    prov.append(r)
write(b/'PROVENANCE.tsv',prov)
tiers=tab(b/'SOURCE_TIERS.tsv')
for label in stm:tiers.append(dict(zip(tiers[0],[label,'d','current printed statement only','a: primary human sources at each exact locator','Compound proof assembled from cited human theorems; no novelty claim','records/reversible_recognition/ROOT_NEAREST_SEARCH.json'])))
write(b/'SOURCE_TIERS.tsv',tiers)
ev=tab(b/'CHECK_EVENTS.tsv')
for label in stm:ev.append(dict(zip(ev[0],[label,now,who,'distinct-worker targeted proof and source check',reasons[label],';'.join(e for e,l in mapping.items() if l==label)])))
write(b/'CHECK_EVENTS.tsv',ev)
dest=b/'records/reversible_recognition';dest.mkdir(parents=True,exist_ok=True)
for p in w.glob('REVLOC_*'):
    if p.is_file():shutil.copy2(p,dest/p.name)
(dest/'ROOT_REVIEW.md').write_text(f'''# Reversible recognition and primary applications

Completed {now} by {who}, distinct from {writer}. PASS for the ten printed statements and exactly the five inherited EIDs listed in the integration receipt. Full candidate proofs, including all new cube and bounded-nullification sections, were read. Exact primary readings and their limits are recorded in the corresponding PROVENANCE.tsv rows. This is targeted mathematical/source review, not human peer review or formal verification.

The cofiber convention is the cofiber of f-plus, including empty spaces. Relative Theorem A is verified by an explicit categorical homotopy-colimit model of the slices. The square axiom is precisely XII W(7bis); the full-cube reverse implication is proved using C1 wedge C2 → C3 → Sigma C0, without an unavailable unstable difference map. The minimal closure requires no accessibility theorem. The contractible-only pointed class fails reverse suspension (the earlier acyclic noncontractible example is a control), whereas ordinary homology-acyclic and total classes satisfy the advertised construction.

Finite extraction uses the two outer finite Fp-vector spaces in the integral exact sequence, without asserting that their extension has exponent p. Hatcher supplies the finite CW model. The finite-addition proof uses an arbitrary finite suspension in BHM3.1, not the minimal-connectivity nullifier of Bousfield2001. All tower terms are sufficiently connected; the layers and the rationalization fiber are positive primary spectra, so the earlier ordinary-nullity result applies. The final Moore-space argument only requires injectivity on pi2. The sphere-tower theorem is not applied to a Moore-space tower. The direct Moore-nullification argument supplies the type-one known-case control. The finite-Steenrod argument uses total finite cohomology after CCS7.2, not finite type alone.

For bounded nullity, desuspension is the only missing closure property. Primary homology forces connectedness of X, and the GEM of Sigma-d X has precisely the assumed connectivity. Bousfield3.3 then supplies the reverse suspension implication. The actual hypothesis is retained; no cardinality or exponent restriction is introduced. The classifying-space corollary verifies that premise through Levy and Bousfield. A341 is decided at this exact implication scope.

Unresolved whole-entry clauses stay unresolved: the specific sphere-null class in A3; the full operation list in C1; RP2 exclusion in C3; the additional Eilenberg–Mac Lane families in A342 and D27; accessibility and the strict-intermediate existence problem. The inherited D3.3 proof was recovered indirectly through its full A4.7 recheck; the original direct D3_finite.tex file is not claimed read.
''')
bib=r'''
@misc{ChacholskiScherer2001,
 author={Wojciech Chach\'olski and J\'er\^ome Scherer}, title={Homotopy theory of diagrams},
 year={2001},eprint={math/0110316v1},archivePrefix={arXiv},
 url={https://www.epfl.ch/labs/hessbellwald-lab/wp-content/uploads/2018/10/ChacholskiSchererMemoirs.pdf},
 note={Version 1; Section26, pp59--63},keywords={verified}}
@article{AroneMahowald1999,
 author={Greg Arone and Mark Mahowald},
 title={The Goodwillie tower of the identity functor and the unstable periodic homotopy of spheres},
 year={1999},journal={Inventiones Mathematicae},
 note={Theorem2.1 pp755--757; Proposition3.1 pp758--759; Theorem4.1 pp777--780},keywords={verified}}
@article{BarthelHeutsMeier2021,
 author={Tobias Barthel and Gijs Heuts and Lennart Meier},
 title={A Whitehead theorem for periodic homotopy groups},
 journal={Israel Journal of Mathematics},volume={241},year={2021},pages={1--16},
 doi={10.1007/s11856-021-2086-4},note={Theorem3.1 p8},keywords={verified}}
@article{HopkinsSmith1998,
 author={Michael J. Hopkins and Jeffrey H. Smith},
 title={Nilpotence and stable homotopy theory II},year={1998},
 journal={Annals of Mathematics},note={Lemma2.1 p15, statement and proof inspected},keywords={verified}}
@article{CastellanaCrespoScherer2007,
 author={Nat\`alia Castellana and Juan A. Crespo and J\'er\^ome Scherer},
 title={Deconstructing Hopf spaces},journal={Inventiones Mathematicae},year={2007},
 doi={10.1007/s00222-006-0518-8},
 url={https://www.epfl.ch/labs/hessbellwald-lab/wp-content/uploads/2018/10/CCSdeconstructingPublished.pdf},
 note={Publisher version online28June2006; Lemma7.1 and Theorem7.2 with proof, PDFpp15--16},keywords={verified}}
'''
with (b/'TOME_references.bib').open('a') as f:f.write(bib)
with (b/'LITERATURE.tsv').open('a') as f:
    for key in ['ChacholskiScherer2001','AroneMahowald1999','BarthelHeutsMeier2021','HopkinsSmith1998','CastellanaCrespoScherer2007']:
        f.write(key+'\ta\tTOME_references.bib\tPROVENANCE.tsv\tExact primary loci and reading boundaries recorded per statement\n')
receipt={'at_utc':now,'new_index_decisions':list(mapping),'new_printed_statements':len(stm),
 'total_printed_statements':sum(r['source']!='index' and bool(r['status']) and r['printed_label']!='not printed' for r in inv),
 'index_decisions':sum(bool(r['status']) for r in inv if r['source']=='index'),
 'sha256':{n:hashlib.sha256((b/'chapters'/n).read_bytes()).hexdigest() for n in ['cofiber_recognition.tex','finite_primary.tex','bounded_nullification.tex']}}
(b/'records/REVERSIBLE_RECOGNITION_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
