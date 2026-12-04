"""Assemble the agreed narrative sequence and its reader-authored assignments."""
import csv,re
from collections import defaultdict
from pathlib import Path
root=Path('work')
ed=root/'editorial'
def rows(p):
    return list(csv.reader(p.open(),delimiter='\t'))[1:]
places=defaultdict(list)
chapter={}
with open('source/map/NAMES_BOOK_VI.tsv') as f:
    for r in csv.DictReader(f,delimiter='\t'):
        if r['kind']=='chapter': chapter[r['key']]=r['title_en']
with open('source/map/MAP_BOOK_VI.tsv') as f:
    for n,r in enumerate(csv.DictReader(f,delimiter='\t')):
        places[r['cote']].append((r['chapter'],n,r['scans']))
def locate(s):
    m=re.match(r'\s*(\d+(?:-\d+)?)\s*(?:/|\s+)\s*([0-9]+)',s)
    if not m:raise ValueError(s)
    cote,scan=m.groups()
    locations=places[cote]
    def fits(s):
        for a in re.findall(r'\d+(?:\s*[-–]\s*\d+)?',s):
            ns=[int(t) for t in re.findall(r'\d+',a)]
            if ns[0]<=int(scan)<=ns[-1]:return True
        return False
    return next(((c,p,int(scan)) for c,p,ss in locations if fits(ss)),(*locations[0][:2],int(scan)))
material=[]
for who in ('root','algebra','topos','descent'):
    for r in rows(ed/f'PLAN_{who}.tsv'):
        rid,source,section,lesson,example,lit,result,*title=r
        c,ordinal,scan=locate(source)
        material.append((int(c.split('.')[1]),ordinal,scan,rid,who,r))
material.sort()
ordered_sections={}
for _,_,_,_,_,r in material:ordered_sections.setdefault(r[2],len(ordered_sections)+1)
volume=rows(ed/'planning/volume_topics.tsv')
out=['# The Pursuit of Stacks','', '## Opening matter','',
'The opening identifies the edition as a reference work for 4 December 2026, credits the archival witnesses, and explains the two reading editions. New findings lists each research result with its status and the page of its argument. A short guide then describes what a reader can calculate at the end of each part. The first substantive section follows unit and counit on 161-1/004–008.','',
'The entries below give the order and the assignments for IDEAS, READING, LITERATURE, RESULTS_CITED and FIELD. An arc occurring again in a later physical witness is cross-referenced there. Primary page assignments, including nonmathematical leaves and granular subsection anchors, are listed in READING.tsv. The result assignment table following the chapters includes separate manuscript versions.','']
for n in range(1,8):
    out.extend([f'## VI.{n} · {chapter[f"VI.{n}"]}',''])
    by=defaultdict(list)
    for cn,p,s,ident,who,r in material:
        if cn==n:by[r[2]].append((who,r))
    for sec,entries in by.items():
        a=entries[0][1]
        out.extend([f'### {a[7] if len(a)>7 else sec.split(":")[1].replace("-"," ").capitalize()} ({sec})',''])
        for who,r in entries:
            id,source,section,lesson,example,lit,result=r[:7]
            out.extend([f'**{id} · {source}.** {lesson} {example} Sources and status — {lit} {result}',''])
        if sec=='sec:filteredindices':
            out+=['The calculation of total asphericity opens into the following sequence of distinct mathematical sections.','']
            for vsec,key,title,ex,proof in volume:out.extend([f'- **{title}** ({vsec}). {ex} {proof}',''])
out.extend(['## Works and research results','',
'The three anchors are assigned individually. D11-10046 is a concordance with 123/040 at sec:points-and-morphisms; the unquoted underlying named item is absent. The two relative-rank assertions from 161-2 are assigned to the presentability section, with their separate source and proof records. The early and revised weak-test linearization theorems are distinguished in the statement register and explained together when their proofs coincide. The finite-model assertions belong at the comparison with density and finite shapes, including the upgrade to v2 of the CP² paper. The strict and homotopy variants of divided powers are assigned to sec:divided-powers.','',
'All numbered statements classified as principal and all additional major findings in the two volume plans have their own proof pointers. The register of source locators in editorial/result-sources/SOURCE_LOCATORS.tsv preserves the printed numbering. Detailed colimit assignments are listed above.','',
'## Field assignments','',
'- 2611.01424, sec:fundamental-localizers. Weak localizers, descent and accessible generation; distinguish the article’s undecided entries from editorial work.','- 2611.00879, sec:theories. The shape of opens in a single classifying topos.','- 2611.00532, sec:derlocalcoeff. Objectwise versus internal groupoids, and torsors under a group sheaf.','- 2611.00400, sec:derbase. Exact loci under dependent product.','- 2611.01042 and 2611.01426, sec:density-and-finite-models. Finite monoids and the complex projective plane, with standing and versions.','- 2610.00030 and 2611.00017. Place the shifted-Poisson and motivic purity assertions in the series’ derived and motivic material. Their standing and lack of dependency are identified independently.','',
'## Closing matter','',
'The last chapter returns from model structures to the manuscript’s projects for general foundations. The methodological afterword distinguishes transcribers, translators, paper authors and independent section readers and their settings. Each result of our work points to the precise statement or the in-preparation manuscript. The bibliography is ordered by source author and title.'])
(root/'OUTLINE.md').write_text('\n'.join(out)+'\n')
