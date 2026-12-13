"""Preserve original incidence eids while pointing to their verified cleanup survivors."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, re

root=Path(__file__).resolve().parents[1]
p=root/'LIBRARY_LINKS.tsv';before=p.read_bytes()
reader=csv.DictReader(io.StringIO(before.decode()),delimiter='\t')
fields=reader.fieldnames;rows=list(reader)
specs=[
 ('E:VOL_III_A_MOTIVES_papers:lem-height-incidence-detection','E:VOL_III_A_MOTIVES:lem-height-incidence-detection','433.11',['lem:ch04-incidence-odd-detection','cor:ch04-incidence-parameter-detection']),
 ('E:VOL_III_A_MOTIVES_papers:thm-height-hyperplane','E:VOL_III_A_MOTIVES:thm-height-hyperplane','433.8',['thm:ch04-incidence-hyperplane-restriction','thm:ch04-incidence-smooth-axis-fixed-part','cor:ch04-incidence-abelian']),
]
wanted={s[0] for s in specs}|{s[1] for s in specs}
units={}
for line in (root.parent/'source/index/LIBRARY_UNITS.jsonl').open():
    r=json.loads(line)
    if r.get('id') in wanted:units[r['id']]={'same_as':r.get('same_as'),'clean':r.get('clean')}
catalog={r['eid']:r for r in csv.DictReader((root.parent/'source/index/LIBRARY.tsv').open(),delimiter='\t')}
bindings=[]
for alias,survivor,number,labels in specs:
    assert units[alias]['same_as']==survivor and not units[survivor]['same_as']
    assert catalog[survivor]['library_number']==number
    for label in labels:
        match=[r for r in rows if r['eid']==survivor and r['label']==label]
        assert len(match)==1 and match[0]['library_number']==number
        assert not any(r['eid']==alias and r['label']==label for r in rows)
        row=dict(match[0]);row['eid']=alias;rows.append(row)
    bindings.append({'alias':alias,'survivor':survivor,
                     'old_catalog_number':catalog[alias]['library_number'],
                     'printed_survivor_number':number,'labels':labels})
aux=(root/'TOME.aux').read_text()
for row in rows:
    found=re.findall(r'\\newlabel\{'+re.escape(row['label'])+r'\}\{\{([^{}]*)\}\{([^{}]*)\}',aux)
    assert len(found)==1
    assert [row['theorem_number'],row['page']]==list(found[0])
history=root/'records/history/ch04_library_links_before_incidence_aliases_20261206.tsv'
assert not history.exists();history.write_bytes(before)
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
now=datetime.now(timezone.utc).isoformat()
receipt={'at_utc':now,'rows':len(rows),'added_alias_rows':5,
         'prior_sha256':hashlib.sha256(before).hexdigest(),
         'new_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
         'bindings':bindings,'cleanup_evidence':units,
         'reason':'The unchanged checker identified two newly placed original eids without back-link rows. The older flat catalog has blank survivor fields and obsolete numbers 508.12 and 508.8. The explicit later same_as records identify survivors 433.11 and 433.8. Both eids are retained, and the table uses the number actually printed, following the established bivariant-alias decision.',
         'scope':'Cross-link correction only. No mathematical statement, source id, prior event or admission status changes.'}
(root/'records/CH04_INCIDENCE_ALIAS_LINKS_2026-12-06.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (root/'REPORT.md').open('a') as f:
    f.write(f'\n## {now} - Incidence back-link alias correction\n\nThe first checkpoint-19 checker found two placed incidence eids absent from LIBRARY_LINKS.tsv. The proofs already print the verified cleanup survivors 433.11 and 433.8. Five alias/printed-label rows now retain both original eids while using those actual survivor numbers. The stale flat catalog numbers 508.12 and 508.8 and the exact same_as evidence are retained in records/CH04_INCIDENCE_ALIAS_LINKS_2026-12-06.json. No proof, event, statement or admission status was changed. The table now has 107 rows.\n')
print(json.dumps({k:receipt[k] for k in ['at_utc','rows','added_alias_rows','new_sha256']},indent=2))
