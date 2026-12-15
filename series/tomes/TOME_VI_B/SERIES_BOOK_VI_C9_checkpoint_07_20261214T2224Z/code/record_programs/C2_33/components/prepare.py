from pathlib import Path
import csv,re,hashlib,sys
H=Path('.')
B=H/'b'
R=Path(__file__).resolve().parent
X=Path('input/rescd')
csv.field_size_limit(16_000_000)
def rows(p):
    with p.open(encoding='utf-8',newline='') as stream:
        yield from csv.DictReader(stream,delimiter='\t')
def save(p,a):
    with p.open('w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(a)
source={i['eid']:i for i in rows(H/'input/B/index/ENTRIES_TOME.tsv') if re.fullmatch(r'E:RESIDUE:[CD]\.\d+',i['eid'])}
inv={i['source_id']:i['row_id'] for i in rows(B/'INVENTORY.tsv') if i['source_id'] in source}
retr={i['key']:i for i in rows(R/'retrieval.tsv')}
spec=[
("C.1","prop:biloc33-enough thm:rc42-fibre","The comparison square and cancellation give both assertions, even with pullbacks only along intrinsic maps."),
("C.2","thm:rc42-fibre lem:pog41-roof prop:bis37-brown","The full intermediate category has the requisite fibrant pullbacks. Added ordinary fractions and classification diagrams alongside the Cisinski proof."),
("C.3","thm:rc42-minimum ce:biloc33-middle thm:rc42-arrows","Refutes the implication. The same five-object and sixteen-arrow category is now sharp in both counts."),
("C.4","thm:rc42-minimum cor:rc42-ei","Unbounded cyclic groups and iterated fibre powers prove the assertions. The four-type result extends to certain categories with infinite hom-sets."),
("C.5","prop:paths-map-factor prop:rc42-perfect","The earlier two-ended fence supplies the strict replacement. Added a one-ended version with finite cones in both lift tests."),
("C.6","prop:rc42-perfect prop:biloc33-replacement prop:wk27-minimum","Both choices of perfect subcategory work by internal weak coaugmentation, also for infinity-localizations."),
("C.7","cor:rc42-projections thm:rc42-fibre cor:biloc33-products","Both projections retain the correct slice. XII pp. 240–241, scans 290–291. The relative argument needs no global terminal object."),
("C.8","thm:rc42-minimum prop:rc42-meet cor:rc42-ei thm:rc42-arrows cor:rc42-unique","Closed. Five objects and sixteen arrows are sharp without an a priori arrow bound. Full faithfulness in (a) implies (b) for categories of monomorphisms."),
("D.1","prop:rc42-trunc prop:strata32-trunc thm:bis34-spheres","Known. Full, terminal, triangle and one-sided point tests, with a direct reduction to the finite sphere comparisons."),
("D.2","prop:rc42-trunc thm:bis34-spheres","The homotopy-fibre calculation agrees with the supplied proof. With endpoint tests the kernel criterion also works on arbitrary functors."),
("D.3","prop:strata32-trunc prop:rc42-trunc","Exact two conditions, including components with empty inverse image. Existing proof uses labelled zigzags."),
("D.4","ce:rc42-fence","Refutes the right lifting assertion even for arbitrary classes. Product of terminal cones, opposite fibre placement and single bridge give separate tests."),
("D.5","thm:coeff30-covers prop:coeff30-primes prop:coeff30-rational thm:coeff29-types","Known. The given maps on loop chains matter. Sets and groupoids shift truncation by one."),
("D.6","thm:rc42-boundary prop:coeff30-rational","The degree-two boundary is the only rational local-system obstruction. Included the rational homotopy proof and the path construction over a three-sphere."),
("D.7","thm:rc42-boundary cor:rc42-prufer cor:rc42-countable","Closed for arbitrary functors and every nonzero commutative unital ring. The two endpoint tests and the strict fundamental group kernel suffice. Bounded p-exponent is essential over the prime field."),
("D.8","thm:bis34-field thm:rc42-circle prop:rc42-cycle","Refutes forced triviality by the regular prime-order covering. The augmentation filtration works uniformly for infinite sets with a fixed finite p-group of permutations."),
("D.9","thm:rc42-family thm:bis34-dual prop:rc42-transport thm:rc42-hyper thm:rc42-circle thm:rc42-power thm:rc42-finite cor:rc42-dimension thm:bis34-prime","Exact criterion for all small spectra, coverings and functors. The family depends only on base and spectrum. Hypercentrally filtered field tests suffice in particular for bounded below spectra. The elementary prime-only simplification for fully arbitrary theories remains undecided."),
("D.10","prop:bis34-list ce:bis34-twist prop:bis34-coverings","All forty-eight entries agree. The table is already proved for exactly these diagrams. A separate finite verification checks the category laws, lifts, twist and obstruction data."),
("D.11","prop:rc42-table thm:biloc33-eight thm:fib30-ring cor:fib30-sphere thm:fib30-proper prop:pog41-minimum","All thirty entries agree. Added two direct rational factorization obstructions, retaining the properness and local-target argument."),
("D.12","prop:rc42-cycle thm:bis34-field thm:bis34-prime","The circle degree witness and relative differential 2P−1 handle all cycles. The bounded below theorem gives the orbit classification including empty and infinite fibres.")
]
results=[]
for key,labels,comparison in spec:
    eid='E:RESIDUE:'+key
    ref=source[eid]; file=key[0]+'.tex'; s=(X/file).read_bytes(); src=s.decode().splitlines()
    h=hashlib.sha256(s).hexdigest()
    assert h==retr[file]['sha256_or_error']
    head=ref['statement_at'].split(':')[-1]; start,end=map(int,head.split('-'))
    assert r'\begin{claim}{'+key+r'}' in src[start-1] and r'\end{claim}' in src[end-1]
    old=re.search(r'\{(Known|Open|Proved|Refuted)\}',src[start-1])[1]
    proof=''
    if end<len(src) and src[end].startswith(r'\begin{proof}'):
        last=src.index(r'\end{proof}',end)+1
        proof=f'{end+1}-{last}'
        assert not ref['proof_at'] or ref['proof_at'].endswith(':'+proof)
    results.append(dict(eid=eid,row_id=inv[eid],label=labels.split()[0],printed_components=labels,statement_at=ref['statement_at'],proof_at=ref['proof_at'],url=retr[file]['url'],sha256=h,statement_lines=head,proof_lines=proof,original_status=old,comparison=comparison))
assert len(results)==len(inv)==20
save(R/'MAPPING.tsv',results)
print('Mapped all',len(results),'entries after checking original statements, proof boundaries and hashes.')
