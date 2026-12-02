"""Freeze isolated scan080–122 review fragments; never writes final English."""
from pathlib import Path
import csv, hashlib, json, sys

ROOT = Path(__file__).resolve().parents[2]
R = ROOT / 'archive_work'
O = ROOT / 'final_work'
REPORT = O / 'reports'
SNAP = ROOT / 'translation_other_142_snapshot'
CAND = ROOT / 'translation_other_142_candidates'
CAND.mkdir(exist_ok=True)
sys.path.insert(0, str(R / 'tools'))
import check_pages as cp

def load(name, default):
    p = REPORT / ('topology_other_' + name + '.json')
    return json.loads(p.read_text()) if p.exists() else default

def tsv(name, header, rows):
    with (REPORT / ('topology_other_' + name + '.tsv')).open('w', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(header)
        w.writerows([[str(x).replace('\n', ' ⏎ ') for x in row] for row in rows])

reviewed = load('reviewed', {})
assert len(reviewed) == 41
pages = {r['page']: r for r in csv.DictReader((R/'records/PAGES.tsv').open(), delimiter='\t') if r['page'] in reviewed}
ov = load('overrides', {})
fresh = ['142_scan105', '142_scan107', '142_scan119', '142_scan122']
already = ['142_scan106', '142_scan108', '142_scan110']
checks, manifest, candidates, alerts = [], [], {}, {}
for p in sorted(reviewed):
    fr = (R/'french/142'/(p+'.tex')).read_text()
    ls = (SNAP/(p+'.tex')).read_text().split('\n')
    for k, v in ov.items():
        page, n = k.rsplit(':', 1)
        if page == p:
            ls[int(n)-1] = v
    en = '\n'.join(ls)
    assert fr.count('\n') == en.count('\n') and fr.endswith('\n') == en.endswith('\n'), p
    if p in already:
        assert fr == en, p
    if p in fresh:
        # Complete lines, including unchanged mathematical and drawing lines.
        for n, line in enumerate(ls, 1):
            if line:
                ov[f'{p}:{n}'] = line
    (CAND/(p+'.tex')).write_text(en)
    candidates[p] = en
    bad = cp.compare(fr, en)
    if bad:
        alerts[p] = bad
    checks.append([p, 'OK' if not bad else '; '.join(x[0] for x in bad), ' | '.join(x[1] for x in bad), 'raw line counts and trailing newline match'])
    manifest.append([p, len(fr.split('\n')), len(en.split('\n')), en.endswith('\n'), hashlib.sha256(en.encode()).hexdigest(), reviewed[p]])
assert set(alerts) == {'142_scan097', '142_scan104', '142_scan118'}
(REPORT/'topology_other_overrides.json').write_text(json.dumps(ov, ensure_ascii=False, indent=2)+'\n')
tsv('checks', ['page','result','detail','note'], checks)
tsv('review_complete', ['page','French raw lines','English raw lines','trailing newline','candidate sha256','reading record'], manifest)
terms = load('term_changes', {})
rows = [[d['page'],d['line'],d['French'],d['before'],candidates[d['page']].splitlines()[int(d['line'])-1],d['rule']] for d in sorted(terms.values(), key=lambda d:(d['page'],int(d['line'])))]
tsv('terms_changed', ['page','line','French','English before','English now','rule or glossary row'], rows)
tsv('terms_added', ['French','English','pages','why'], [
    ['rondelle (locale épointée)','disk (punctured local disk)','142_scan099:3','The informal local geometric term is rendered disk; the source quotation marks and punctured qualification remain.'],
    ['thèse de 3ème cycle','third-cycle thesis','142_scan107:24','Preserves the historical French degree category; does not silently identify it with a modern doctorate.'],
    ['s-grp plein (groupoid context)','full subgroupoid','142_scan093:8','The category is explicitly a full connected subcategory of a groupoid; expansion extends the supplied sub-/groupoid conventions.'],
])
suspects = sorted(load('suspects', {}).values(), key=lambda r:(r[0],int(r[1])))
for s in suspects:
    assert s[2] == (R/'french/142'/(s[0]+'.tex')).read_text().splitlines()[int(s[1])-1]
tsv('suspects', ['page','line','text as it stands','why it looks misread','most likely reading','misreading or slip','certainty'], suspects)
events = list(load('check_events', {}).values())
tsv('check_events', ['statement id','date','who (model, effort, run)','type','outcome'], events)
notes = []
for page, line, why in sorted(load('notes', {}).values(), key=lambda x:(x[0],int(x[1]))):
    fr = (R/'french/142'/(page+'.tex')).read_text().splitlines()[int(line)-1]
    en = candidates[page].splitlines()[int(line)-1]
    notes.append([page,line,'reading',fr,en,why])
tsv('notes', ['page','line','kind','French','English','reason'], notes)
tsv('EN_WRITTEN_HERE', ['page','lines'], [[p,len(candidates[p].split('\n'))] for p in fresh])
exceptions = [
    ['142_scan097','formulas','3;9;16',r'$\frac12$; $2^e$; $2^{\text{ième}}$','semidirect; second; second','Prescribed expansion of verbal semi- and ordinal endings. The checker SIGN accepts the half sign, but not the numeric ordinal forms, including its masked $2^{#}$. No mathematical formula changed.'],
    ['142_scan104','formulas','13',r'$ /K$',r'over $K$','The supplied rat/K rule expands rational over K: only the verbal slash goes. The checker compares $/K$ with $K$ and flags the prescribed translation.'],
    ['142_scan118','formulas','190',r'{par $\sigma_1r$}',r'{by $\sigma_1r$}','The display-math regex absorbs a TikZ prose node in the large display. Its masked formula differs only in the translated node word par/by; drawing code and every formula are identical.'],
]
tsv('exceptions', ['page','check','lines','French fragment','English fragment','precise reason'], exceptions)
summary = {'pages':41,'fresh_pages':4,'alreadyEnglish_pages':3,'full_line_overrides':len(ov),'terms_changed':len(rows),'terms_added':3,'suspect_readings':len(suspects),'check_events':len(events),'notes':len(notes),'compare_clean':38,'compare_alert_pages':3,'raw_line_or_newline_mismatches':0}
(REPORT/'topology_other_counts.json').write_text(json.dumps(summary,indent=2)+'\n')
(REPORT/'topology_other_decisions.md').write_text('''# Independent review of cote 142, scans 080–122

All 41 existing pages in this interval were read in full in French and the current English draft. Scans 109 and 113 are absent from PAGES; no pages were invented. HUNKS was read with QUOTE_NONE to preserve literal TeX quotation marks. There are no changed-French hunks in this interval. The review concerns current English, terminology, and four missing-English pages.

`topology_other_overrides.json` contains complete replacement lines. For the four missing-English pages 105, 107, 119, and 122, it includes every nonblank source line so that the complete translation is reproducible. It does not modify any shared topology JSON or final English file. Candidate SHA256 values and raw line counts are in `topology_other_review_complete.tsv`.

## Source English and third-party material

PAGES marks 106, 108, and 110 as alreadyEnglish. Their whole files remain byte-identical to current French, following the topology owner's instruction, although some diagram labels are French. This metadata/content conflict is documented rather than silently corrected. Page 107 is a printed seminar announcement: all text has been translated for Part A; the parent excludes its contents from the books.

## Terminology and uncertain readings

Verbal equality signs, semi-, superscript word endings, and ordinals have been written out. American center/fiber spelling and the supplied side and MD conventions, plus the topology owner’s repère = frame / drapeau = flag distinction are applied. The parent chose iff for ssi/sss across the package; no unresolved ssi/sss or if-and-only-if variants remain in these 41 translated pages. Ambiguous source fragments are translated only to the extent their text supports: for example, scan104:2's que is that, without silently replacing it with conjectural chaque. The incomplete l on scan098:3 and p.e. alternative on scan098:7 remain with notes.

## Verification

The actual supplied check_pages.compare was run on every candidate. All raw line counts and trailing-newline states match current French. There are 38 clean pages and three formula alerts, detailed in `topology_other_exceptions.tsv`: ordinal word-sign expansion on 097, rational-over-K slash expansion on 104, and the translated prose node inside a display on 118. No marks, page marks, drawing skeleton, or brace-count alerts remain.

One mathematical computation was actually performed, on scan111:115. With cyclic labels omega i=j and omega squared i=k, v=(1,-1,0), w=(0,-1,1), and q=(-2,1,1), the quotient relation gives 2v-w=-q, while the linear functional b-c separates v from w. Thus the source's equality has a factor-of-two issue in characteristic zero. The source formula is unchanged; the proposed correction is only in SUSPECT_READINGS and the performed computation in CHECK_EVENTS. The other suspects arise from local textual/notation comparisons, not claimed independent proofs.
''')
print(json.dumps(summary,indent=2))
