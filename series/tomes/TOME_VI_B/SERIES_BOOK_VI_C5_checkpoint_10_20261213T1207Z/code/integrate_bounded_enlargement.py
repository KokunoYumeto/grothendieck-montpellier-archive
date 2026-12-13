"""Six statements checked at their full scopes; production admission follows."""
from pathlib import Path
import csv,datetime,hashlib,json,re,shutil
b=Path(__file__).resolve().parents[1]
w=Path('/workspace/scratch/09f3b1492ff9/work/supplementary/nul')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; root'
writer='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; supplementary_nul_continuation'
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,rows):
    t=p.with_suffix(p.suffix+'.tmp')
    with t.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');z.writeheader();z.writerows(rows)
    t.replace(p)
assert not (b/'chapters/bounded_enlargement.tex').exists()
assert sha(w/'BOUNDED_ENLARGEMENT.tex')=='f97752907412748469f7fdf443221ef69dd19fd652691f9a1428645bc91f34b5'
assert sha(w/'REVERSIBLE_COROLLARIES.tex')=='309963bcc815b3fd5af2423d0b581ad72f9ca6be852c132b1cd8a16f3cc94f2f'
s=(w/'REVERSIBLE_COROLLARIES.tex').read_text()
t=(w/'BOUNDED_ENLARGEMENT.tex').read_text()
s=s[s.index('\\section'):]
t=t[t.index('\\section'):]
(b/'chapters/reversible_corollaries.tex').write_text(s)
(b/'chapters/bounded_enlargement.tex').write_text(t)
p=b/'TOME.tex';front=p.read_text()
old=r'\input{chapters/span_axiom_crosswalk}'
assert front.count(old)==1
front=front.replace(old,old+'\n'+r'\input{chapters/reversible_corollaries}'+'\n'+r'\input{chapters/bounded_enlargement}')
front=front.replace('the exact finite loop-suspension converse.','the exact finite loop-suspension converse.\nHatcher\'s compact-subcomplex lemma supports a bounded enlargement\nconstruction: it gives accessible reversible sublocalizers and the\nexplicit countable sphere-null counterexample to stable recovery.',1)
front=front.replace('finite loop-suspension closure and converse. The general strict-bifibration',"finite loop-suspension closure and converse. Using Hatcher's\ncompact-subcomplex lemma, a bounded enlargement construction proves that\nreversible closure of a small set is accessible and gives an explicit\ncountable-subcomplex example that is not recovered from its stable closure.\nThe general strict-bifibration",1)
front=front.replace('These are the proved deductions and constructions supplied in this text.',r'''The accessible countable-subcomplex separator and the accessibility of
small reversible closures are Corollary~\ref{cor:accessible-reversible-closure-and-separator},
page~\pageref{cor:accessible-reversible-closure-and-separator}.
These are the proved deductions and constructions supplied in this text.''',1)
p.write_text(front)
with (b/'TOME_references.bib').open('a') as f:f.write('\n'+(w/'COROLLARIES_REFERENCES.bib').read_text())
pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
stm={}
for n,m in enumerate(pat.findall(s+t),26):stm[m[2]]={'kind':m[0],'title':m[1],'body':m[3].strip(),'number':f'5.{n}','ordinal':n}
assert len(stm)==6
mapping={'E:DER_LOCALIZERS:A4':'cor:integral-minimum-reversible',
 'E:DER_LOCALIZERS:A48':'cor:general-reversible-finite-loops',
 'E:REVLOC:C.4':'cor:remaining-primary-space-tests',
 'E:REVLOC:B1':'prop:bounded-enlargement-closure',
 'E:REVLOC:B2':'prop:bounded-enlargement-accessible',
 'E:REVLOC:B4':'cor:accessible-reversible-closure-and-separator',
 'E:DER_LOCALIZERS:A7':'cor:accessible-reversible-closure-and-separator'}
reasons={
 'cor:integral-minimum-reversible':'An integrally acyclic connected space has simply connected acyclic suspension; homological Whitehead and desuspension put it in every reversible class. The integral homology class itself has every required closure.',
 'cor:general-reversible-finite-loops':'The May filtration and finite unit/counit retraction work for every reversible class. Applying the same membership result to the primary homology endpoint verifies the simply connected double-loop replacement for both set and outer-class presentations.',
 'cor:remaining-primary-space-tests':'The stunted-space cofiber sequence reduces membership to excluded finite projective spaces. For every spherical map the Serre spectral sequence detects nonzero localized homology of its fiber; n=1 is checked by both possible covering-space cases.',
 'prop:bounded-enlargement-closure':'Countable closure of restricted homotopies gives model independence. Strict bar subdiagrams give arbitrary homotopy colimits. Lifting quotient cells and alternating small subpairs prove both reverse cofiber implications. Regular uncountable kappa controls every union.',
 'prop:bounded-enlargement-accessible':'Every relevant arrow is a filtered union of small subpairs with cofiber in C. The generating set uses all small arrows, and empty source gives B-plus; no collapse-only generation inference is made.',
 'cor:accessible-reversible-closure-and-separator':'Minimality identifies a small-generated reversible class with one bounded sublocalizer. Taking C=Nul2 and kappa=aleph1 proves the exact countable-subcomplex formula, its independence, accessibility, all four reverse axioms and the RP2 stable discrepancy.'}
inv=tab(b/'INVENTORY.tsv')
for label,q in stm.items():
    r={k:'' for k in inv[0]}
    r.update(row_id=f'B-PRINTED-PRIMARY-{q["ordinal"]:02d}',source='printed statement',source_id=label,
      kind=q['kind'],statement=q['body'],place='Chapter 5',printed_label=label,status='proved',
      checks='Distinct-worker root full proof and source check '+now+'; records/bounded_enlargement/ROOT_REVIEW.md',
      credited_to='Human inputs at exact printed loci; inherited/current AI deductions separately credited in PROVENANCE.tsv',
      reason=reasons[label],processing_state='mathematically checked; production delta pending',source_title=q['title'],printed_components=label)
    inv.append(r)
for eid,label in mapping.items():
    r=next(x for x in inv if x['source_id']==eid);assert not r['status']
    r.update(statement=stm[label]['body'],place='Chapter 5',printed_label=label,status='proved',
      checks='Distinct-worker root exact-scope check '+now+'; records/bounded_enlargement/ROOT_REVIEW.md',
      credited_to='Exact human inputs in printed proof; inherited and current AI reconstruction in PROVENANCE.tsv',
      reason=reasons[label],processing_state='decided at exact original scope; production delta pending',printed_components=label)
write(b/'INVENTORY.tsv',inv)
prov=tab(b/'PROVENANCE.tsv')
for name in ['COROLLARIES_PROVENANCE.tsv','BOUNDED_ENLARGEMENT_PROVENANCE.tsv']:
    for r in tab(w/name):
        label=r['statement'];q=stm[label]
        r['statement']=f'{q["kind"].title()} {q["number"]} ({q["title"]}) [{label}]'
        r['role']='uses'
        r['names']=';'.join(n.strip() for n in r['names'].split(';'))
        r['new_and_whose']+=' Current complete proof reconstruction: '+writer+'. Distinct full review: '+who+'.'
        r['checked_by']=who+', distinct from writer; no human expert review or formal proof certificate'
        r['checked_at']=now
        r['read']+=' Root read all six complete proofs and all exact original statements; Hatcher A.1 p520 and full proof, Cor4.33 pp367–368 and proof, UCT3A.3 p264, SerreSS1.3 p8 and full local proof pp11–13, Lemmas1.9–1.10 pp15–16. The previously recorded May §§6–7 review is reused, not claimed repeated.'
        prov.append(r)
write(b/'PROVENANCE.tsv',prov)
tiers=tab(b/'SOURCE_TIERS.tsv');events=tab(b/'CHECK_EVENTS.tsv')
for label in stm:
    tiers.append(dict(zip(tiers[0],[label,'d','current printed statement only','a: human inputs read directly at the recorded loci','Compound statement reconstructed from cited human results, with inherited/current AI contributions separately credited; no priority claim','records/bounded_enlargement/ROOT_REVIEW.md'])))
    r={k:'' for k in events[0]};r.update(statement_id=label,date=now,who=who,type='distinct-worker targeted full proof and primary-source check',outcome='PASS. '+reasons[label],original_statement_id=';'.join(e for e,l in mapping.items() if l==label));events.append(r)
write(b/'SOURCE_TIERS.tsv',tiers);write(b/'CHECK_EVENTS.tsv',events)
dest=b/'records/bounded_enlargement';dest.mkdir(parents=True,exist_ok=True)
for name in ['REVERSIBLE_COROLLARIES.tex','COROLLARIES_PROVENANCE.tsv','COROLLARIES_REFERENCES.bib','COROLLARIES_RECEIPT.json','BOUNDED_ENLARGEMENT.tex','BOUNDED_ENLARGEMENT_PROVENANCE.tsv','BOUNDED_ENLARGEMENT_RECEIPT.json']:
    shutil.copy2(w/name,dest/name)
(dest/'ROOT_REVIEW.md').write_text(f'''# Small-subcomplex construction and three consequences

Distinct full mathematical review by {who}, {now}. Writer: {writer}.
All six statements and every paragraph of their proofs were read. PASS
at the printed scope; production build/visual admission remains separate.
This is an AI mathematical review, not a formal certificate or human review.

## Bounded enlargement

The compactness input concerns the image of each closed cell and each
cell-times-I homotopy track, not the cardinality of the underlying space.
Hatcher A.1 p520 and its entire proof were read directly. Regularity
controls fewer-than-kappa unions, and uncountability controls the omega
iteration. Both homotopies must be closed on both sides; the alternating
construction does this before taking the union. The union of increasing
CW subcomplexes is its homotopy colimit, so the enlarged A remains in C.

For arbitrary homotopy colimits, a small seed in the cellular bar model
uses fewer than kappa input cells and finite arrow strings. Closing the
selected arrows under composition still leaves fewer than kappa arrows.
All their images are included in successive valuewise C-enlargements.
The resulting strict subdiagram has a CW subcomplex bar realization,
contains the seed and has fewer than kappa cells. This is the actual
homotopy-colimit argument; mere filtered-union closure is insufficient.

For A and B/A in the bounded class, lift a C-enlargement of the quotient
seed to L, then enlarge L intersect A inside A; adjoining that enlargement
does not alter the quotient. For B and B/A in the bounded class, alternate
enlargements upstairs and downstairs. At the union the quotient is exactly
the union V, so the reverse cofiber implication gives A intersect B_infty
in C. The equality is justified cell by cell, not by a weak approximation
to the quotient. Any preset small subpair can be retained in this process.
Empty A gives B-plus with the isolated apex retained, so the argument does
not lose the empty-source convention.

The set S consists of all small arrows with C-cofiber, rather than only
collapse maps. Every target arrow is a filtered union of S-arrows by the
same quotient lifting. The previously proved fundamental-localizer
homotopy-colimit lemma supplies exactly the required saturation. CW cell
count does not bound the number of singular simplices, but only a set of
chosen models and maps is needed, so no such bound is asserted. The
bounded closure is reversible; minimality therefore identifies it with
the reversible closure of any prescribed small generator set.

For kappa=aleph1 and C=Nul2 this proves the literal original A7 formula.
Sigma BC2 has a countable CW model in Nul2, hence its collapse is included.
The projective-plane collapse is excluded by containment in Nul2 and is
included in RT by the earlier Moore-ideal theorem. This does not prove
that every Nul2 member has the countable-enlargement property. No assertion
of accessibility of the full sphere-null localizer or equality with its
bounded sublocalizer is made.

## Three corollaries

Integral acyclicity implies connectedness, and suspension is then simply
connected. Hatcher Cor4.33 pp367–368 and its proof establish the precise
Whitehead step. Desuspension gives the minimum integral localizer. The May
filtration proof and adjunction retraction work for every reversible class;
the simply connected primary double-loop replacement follows by applying
the same result to the primary homology class, without exchanging a loop
functor with localization. Set and outer-class presentations are handled
by the identical membership predicate.

The stunted convention RP-infinity/RP-(k-1) is explicit. All k>=2 reduce
by the cofiber sequence to excluded finite projective spaces. For spherical
fibers, the base is simply connected for n>=2, and its positive integral
homology is finite2-primary. UCT makes this homology vanish with every
Z[1/2]-module, including each fiber-homology coefficient. The Serre sequence
is first-quadrant and concentrated at base-degree0, hence gives the stated
isomorphism. Both n=1 homomorphisms are checked separately by coverings.

Root primary readings: Hatcher AT A.1 p520, Cor4.33 pp367–368,
Theorem3A.3 p264 and their displayed proofs; SerreSS Theorem1.3 p8 with
full local proof pp11–13, Lemmas1.9–1.10 pp15–16. Earlier actual May and
projective-cellular readings remain separately dated, and are not recast
as new reads. The bounded nearest-work searches used the exact phrases
acyclic classes/subcomplex, reversible localizer/accessibility, and
homotopy colimits/regular cardinal. They located no exact whole theorem;
this is not an exhaustive search or a novelty claim. The direct compact
subcomplex proof is the human comparison used here. AI project results
and the inherited A34 sketch are lineage only, not human provenance.

Exact source scopes now decided: DER_LOCALIZERS A4,A48,A7 and REVLOC
C.4,B1,B2,B4. The separate DER_LOCALIZERS B1 proper-class inclusion is
not the REVLOC B1 bounded-subcomplex lemma and remains unresolved.
''')
receipt={'at_utc':now,'new_printed_statements':6,'new_index_decisions':list(mapping),
 'index_decisions':sum(r['source']=='index' and bool(r['status']) for r in inv),
 'printed_statements':sum(r['source'] not in ['index','idea'] and bool(r['status']) and r['printed_label']!='not printed' for r in inv),
 'inventory_rows':len(inv),'source_sha256':{n:sha(w/n) for n in ['REVERSIBLE_COROLLARIES.tex','BOUNDED_ENLARGEMENT.tex']},
 'production_status':'pending next build and actual visual review'}
(b/'records/BOUNDED_ENLARGEMENT_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
