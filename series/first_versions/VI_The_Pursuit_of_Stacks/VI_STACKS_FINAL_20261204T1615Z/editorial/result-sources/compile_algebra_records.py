from pathlib import Path
import csv, re, shutil
d=Path('work/editorial')
def rows(name):
    with (d/name).open() as f: return list(csv.reader(f,delimiter='\t'))
def save(name,records):
    with (d/name).open('w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(records)
plan=rows('PLAN_algebra.tsv')
save('IDEAS_algebra.tsv',[r[:5] for r in plan])
res=rows('PLAN_results_algebra.tsv')
res[46][1]+=' Its exact countable sums case also gives the coherent equivalence.'
save('RESULTS_CITED_algebra.tsv',res)
names='''sphere-family sphere-lattice sphere-lower sphere-small wedge-minimum euler-pairing euler-noninvariance wedge-lattice moore-family
cp2-22 cp2-compression cp2-32 cp2-census cp2-23 cp2-retract cp2-permutation
linear-counterexample linear-positive linear-literal weak-test acyclic-groups bounded-rings bounded-source bounded-field tail-realization linear-normalized-defect double-dual linear-fullness linear-coproducts linear-products
linear-coherent raw-test low-sums raw-criterion raw-disk-bound raw-disk-coproducts raw-disk-finite raw-split raw-pure-bound raw-pure-descent raw-finite-hom raw-fpinfty raw-outer raw-star weak-test linear-positive linear-literal linear-counterexample acyclic-groups bounded-rings bounded-source bounded-field tail-realization linear-normalized-defect double-dual
DIRECT anchor-i4 anchor-i10'''.split()
assert len(names)==len(res)-1
alllabels=set().union(*(set(re.findall(r'\\label\{([^}]+)',p.read_text())) for p in (d/'chapters').glob('*.tex')))
labels=['proof:topos-direct-image' if n=='DIRECT' else 'proof:alg-'+n for n in names]
assert not(set(labels)-alllabels),set(labels)-alllabels
save('RESULT_LABELS_algebra.tsv',[['id','proof_label']]+[[r[0],l] for r,l in zip(res[1:],labels,strict=True)])
sources=[['id','section','cotes_scans','works_cited']]
for r in plan[1:]:
    tex=(d/'chapters'/f'{r[0]}.tex').read_text()
    closing=tex.split(r'\paragraph{Sources.}')[-1].strip()
    assert len(closing)<1700
    sources.append([r[0],r[2],r[1],' '.join(closing.split())])
save('SOURCES_algebra.tsv',sources)
