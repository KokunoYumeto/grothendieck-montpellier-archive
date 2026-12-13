"""Rebuild local proposed ledgers only. Inputs are the reading records here."""
import csv
from pathlib import Path

d=Path(__file__).resolve().parent
if not (d/'delayed.tex').is_file():
    d=next(p/'records'/'C2_F14_NEXT' for p in d.parents if (p/'records'/'C2_F14_NEXT'/'delayed.tex').is_file())
def table(name,fields,rows):
    with (d/(name+'.tsv')).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(fields.split())
        for row in rows:
            assert len(row)==len(fields.split())
            w.writerow(row)
    print(name, len(rows))

who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, orbits_reader'
entries=[
('prop:f14-delayed','15:12:16','delayed.tex','fibre49 proposal, project record','Closing record line 811 and chapter finite-ghost factorization, prop:pof-uniform','One late extension retains the required finite-depth annihilation. Repetition on successive smash factors produces a cellular telescope. The quotient is complete and nondiscrete.'),
('cor:f14-nonclosed','15:13:26','delayed2.tex','Finite-stage extension argument','prop:f14-delayed and exactness at the connecting map','A failed extension gives a coset meeting every finite neighborhood but missing the intersection. A closed product of prime fields occurs in the target.'),
('par:f14-closed-gate','15:22:11','closed_gate.tex','Kernel and cokernel of one minus shift','cor:f14-nonclosed, cor:pof-count, thm:pof-card and lem:f14-cross-towers','The first derived limit of the finite-coordinate kernels is the closure of the induced image modulo the image. Vanishing for all the stated depth-one maps is equivalent to the open equality.'),
('lem:f14-bp-multiply','15:15:44','bp.tex','Ravstem38, BMf14matrix, Pupof','Ravenel Theorems 4.1.18–19 and 4.3.2 pp. 113, 120–121. Basterra and Mandell Theorem 1.1 and Corollary 1.2 pp. 1–2. Pützstück Proposition 2.4 pp. 3–4','The left-unit ideal gives zero Hurewicz image. A surviving relative product precludes an absolutely vanishing smash by the bar construction.'),
('prop:f14-bp-path','15:15:44','bp.tex','Pupof, DPf14matrix','Pützstück Construction 2.3 and Proposition 2.4 pp. 3–4. Dwyer and Palmieri Lemma 4.9 pp. 11–12','A forbidden coefficient path detects nonvanishing. Otherwise a filtration by ordinal ranks has bounded-above summands on successive quotients. Lifts use actual scalar matrices.'),
('cor:f14-bp-reorder','15:17:00','bp2.tex','Cofinal prefixes of scalar multiplications','prop:f14-bp-path, comparison with Pupof Construction 2.3 p. 3','Interleaving the finite prefixes permits changing the order of common factors and classifies arbitrary rank-one monomial schedules.'),
('cor:f14-bp-pending','15:18:19','bp3.tex','Quotient schedule and finite monomial labels','prop:f14-bp-path','Delay each truncation until the last use. Evaluating the labels is onto and every kernel element dies at a later finite stage.')]
checks=['Finite product tests die at the later coordinate. Premature stages fail 75 controls.',
'The direct-sum inclusion has nonclosed image despite two complete groups. Prefix tests distinguish the stated strings.',
'The tail kernels in the sum-to-product model give the product modulo the sum. Identical product towers give zero kernels.',
'The top-exponent deficit formula agrees with four primes at fourteen stages. The reverse relative-smash implication fails for complementary summands.',
'All 256 matrix pairs agree with the reachability test. The 47616 coefficient words include cancellations that the entry test misses.',
'Powers one, two and three in the lag-one control respectively leave room, saturate and kill.',
'All 788 squares commute. The 318 differing lifts before the final use require the later-stage kernel argument.']
events=[]
for k,((label,t,file,method,loc,result),control) in enumerate(zip(entries,checks)):
    for time,kind,claim in [(t,'targeted proof check',result),('15:23:22','computation or formal certificate' if k not in [2] else 'targeted proof check',control)]:
        events.append([label,'2026-12-11T'+time+'+00:00',who,kind,claim+' See records/C2_F14_NEXT/'+(file if time==t else 'DECISIVE_STEPS.md')+'.','E:POLES:F.14'])
table('CHECK_EVENTS','statement_id date who type outcome original_statement_id',events)
table('METHOD_CREDITS','label precedent locator method status',[[l,m,loc,r,'Proposed for Chapter 29. See records/C2_F14_NEXT/SOURCES.md and GATE.md.'] for l,t,f,m,loc,r in entries])
table('INVENTORY_AMENDMENTS','row_id source_id field action value',[
 ['B-01681','E:POLES:F.14','printed_components','append','; '.join(e[0] for e in entries)],
 ['B-01681','E:POLES:F.14','place','append','Chapter 29, stable detection, immediately before sec:pof-open. See records/C2_F14_NEXT/GATE.md.'],
 ['B-01681','E:POLES:F.14','status','retain','First assertion false. Equality for all spectra remains open.'],
 ['B-01681','E:POLES:F.14','checks','append',who+' on 11 December 2026. See records/C2_F14_NEXT/CHECK_EVENTS.tsv and DECISIVE_STEPS.md.'],
 ['B-01681','E:POLES:F.14','credited_to','append','Closing record lines 811 and 813 credit fibre49 and ideal49 with proposals. Subsequent derivations by '+who+'. Primary sources in records/C2_F14_NEXT/SOURCES.md.'],
 ['B-01681','E:POLES:F.14','reason','append',r'Equality is equivalent to vanishing of the first derived limit of the finite-coordinate kernels at depth one on countable-source nullifications. A nonzero witness would force a nonclosed image on finite probes. The tested Brown–Peterson quotient telescopes cannot separate the classes. The full equality remains open.']])
prov=[]
for i,(label,t,f,m,loc,res) in enumerate(entries):
    # Separate internal project leads from human bibliographic precedents.
    for role,names,sources,locus in ([
        ('question','Hovey;Palmieri','The structure of the Bousfield lattice (1999), math/9801103v1','Conjecture 9.1 p. 20, Proposition 9.2 p. 21')] if i<3 else ([
        ('rests_on','Ravenel','Complex Cobordism and Stable Homotopy Groups of Spheres (digital third edition 2026)','Theorems 4.1.18 and 4.1.19 p. 113, Theorem 4.3.2 pp. 120–121'),
        ('uses','Basterra;Mandell','The multiplication on BP (2013), arXiv:1101.0023v1','Theorem 1.1 and Corollary 1.2 pp. 1–2')] if i==3 else [])+[
        ('idea','Pützstück','Tensor-Nilpotence and the Size of the Bousfield Lattice (2026), arXiv:2608.06104v1','Construction 2.3 and Proposition 2.4 pp. 3–4')]+([
        ('idea','Dwyer;Palmieri','The Bousfield lattice for truncated polynomial algebras (2008), author version','Lemma 4.9 pp. 11–12')] if i==4 else [])):
        prov.append([label,role,names,sources,locus,res+' Derivation by '+who+'. Project leads credited in records/C2_F14_NEXT/SOURCES.md.','Opened on 11 December 2026 at cited locations. See records/C2_F14_NEXT/SOURCE_RECEIPTS.tsv.','',''])
table('PROVENANCE','statement role names sources locators new_and_whose read checked_by checked_at',prov)
with (d/'SOURCE_RECEIPTS.tsv').open() as f:
    refs={x['key']:x for x in csv.DictReader(f,delimiter='\t')}
table('LITERATURE_ADDITIONS','key access_tier source reading_record scope identifier authors title date used_in how_used',
      [[key,'a','TOME_references.bib','records/C2_F14_NEXT/SOURCES.md',refs[key]['pages_or_locus'],refs[key]['source'],authors,title,date,'chapters/stable_detection.tex ['+label+']',reason] for key,authors,title,date,label,reason in [
          ('BMf14matrix','Basterra, Maria and Mandell, Michael A.','The multiplication on BP','2013','lem:f14-bp-multiply','Ring and derived monoidal structure for scalar maps and relative products.'),
          ('DPf14matrix','Dwyer, William G. and Palmieri, John H.','The Bousfield lattice for truncated polynomial algebras','2008','prop:f14-bp-path','Comparison with bounded-above dual modules constructed from the field.')]])
