"""Assemble the original delivery documentation and publication action list."""
import csv,json
from pathlib import Path
out=Path(__file__).resolve().parents[1]
work=out.parent/'work'
if not work.exists():work=out/'audit/readers'
rows=[]
for part in ['crystalline','cycles']:
    for r in json.loads((work/part/'to_post.json').read_text()):
        rows.append(dict(title=r['title'],identifier=r.get('identifier',r.get('status','in preparation')),citation_key=r.get('citation_key',''),paper_key=r.get('paper_key',''),source=r.get('source',''),action=r['action'],reason=r.get('reason','Current prepared paper is recorded as not yet posted.')))
keys={'E_IIIA_02_HEIGHTS':'aHeights','E_IIIA_07_LOCAL':'aLocal','E_IIIA_08_CHOW':'aChow','E_IIIA_09_BRAUER':'aBrauer','E_IIIA_10_HEIGHTS':'aFormalHeights'}
# Recover the authoritative key from the bibliography rather than relying on aliases.
import re
abib=(work/'cycles/literature.bib').read_text()
for row in rows:
    if row['paper_key']:
        title=row['title']
        for m in re.finditer(r'@\w+\{([^,]+),(.*?)(?=\n@|\Z)',abib,re.S):
            norm=lambda s:re.sub('[^a-z0-9]','',s.lower())
            if norm(title) in norm(m.group(2)):
                row['citation_key']=m.group(1);break
        if not row['citation_key']:raise ValueError(title)
        row['source']='sources/ours/'+row['paper_key']+'/src/paper.tex'
rows.append(dict(title="Grothendieck's standard conjectures and Tate classes on powers of complete intersections in abelian varieties",identifier='in preparation; expanded volume manuscript',citation_key='rAxes',paper_key='',source='sources/volumes/VOL_III_A_MOTIVES/continuation/axes_integration/full_geometry_referee/stage/VOL_III_A_MOTIVES_papers_axes.tex',action='Post the exact cited version and insert its permanent identifier, or remove the citation before permanent publication.',reason='Substantial all-power, lifting, Fermat and equivariant extensions are cited from the supplied volume manuscript.'))
rows.sort(key=lambda r:r['title'].casefold())
with (out/'TO_POST.tsv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=['title','identifier','citation_key','paper_key','source','action','reason'],delimiter='\t');writer.writeheader();writer.writerows(rows)
print(json.dumps({'to_post':len(rows),'unique_titles':len({r['title'] for r in rows})}))
