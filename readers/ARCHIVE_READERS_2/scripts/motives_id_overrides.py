import json,csv,hashlib
from pathlib import Path
R=Path('/workspace/scratch/11746215f628/final_work/reports');O=R.parent
cs=json.loads((R/'motives_ID_SEMANTIC_CANDIDATES.json').read_text());inv=json.loads((R/'motives_ID_INVENTORY.json').read_text())
accepted=[0,1,4,5,6,10,11,19,21,22,23,24,25,26,27,29,30,31,33,34,35,36,37,38]
codes={'unsure':'U','deleted':'D','inserted':'I','illegible':'L','margin':'M'}
by_page={};rows=[]
for i in accepted:
 r=cs[i];pg=r['page'];kind=r['kind'];m={int(k):v for k,v in r['permutation'].items()}
 if pg=='10_scan078' and kind=='deleted':m={3:5,4:6,5:3,6:4}
 assert set(m)==set(m.values()),(pg,kind,m)
 target=by_page.setdefault(pg,{}).setdefault(kind,{})
 for en,fr in m.items():
  assert str(en) not in target;target[str(en)]=fr
  f=next(x for x in inv[pg]['fr'] if x['kind']==kind and x['n']==fr);e=next(x for x in inv[pg]['en'] if x['kind']==kind and x['n']==en)
  assert f['line']==e['line']==r['line']
  rows.append([pg,r['line'],kind,en,fr,e['arg'].replace('\n',' ⏎ '),f['arg'].replace('\n',' ⏎ '),'Entire translated word/phrase moved to English order; nested marks follow their original parent.'])
(R/'motives_SOURCE_ID_OVERRIDES.json').write_text(json.dumps(by_page,ensure_ascii=False,indent=2)+'\n')
with (R/'motives_SOURCE_ID_OVERRIDES.tsv').open('w',newline='') as f:w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['page','line','macro','English occurrence','French occurrence','English argument','French argument','reason']);w.writerows(rows)
(R/'motives_SOURCE_ID_REVIEW.md').write_text('''# Bilingual source-ID correspondence audit

The JSON maps **English occurrence ordinal → French occurrence ordinal**, separately for each page and macro. Unlisted ordinals retain identity. Ordinals count braced occurrences in source preorder, excluding comments, and are one-based. The 24 reviewed macro groups on 20 pages require 52 moved-ordinal entries. The companion TSV supplies the exact current English/French arguments for independent review.

The full inventory covers all 373 owned pages. No per-page occurrence-count mismatch was found for unsure, deleted, inserted, illegible or margin. One insertion moves from French12_scan017:27 to English12_scan017:26 because the adjective unipotent precedes group in English; its global source ordinal remains unchanged. This adjacent-line move needs no permutation override. Ten exact-anchor candidate groups,39 semantic-assignment candidate groups, five additional low-score groups, and394 remaining paired prose-bearing groups were inspected. The accepted mappings move whole translated words/phrases; spelling-level adaptations inside a word keep their source-position identity, even where an English deleted letter happens to equal a different source letter. In 10:78, nested deleted marks follow their parent uncertainty; duplicate letter x is not matched solely by its spelling.

The raw English page files remain unchanged by this audit. The master builder must apply the mapping when assigning IDs; it must not reorder the translated prose.
''')
print('pages',len(by_page),'macro groups',len(accepted),'moved ordinals',len(rows))
