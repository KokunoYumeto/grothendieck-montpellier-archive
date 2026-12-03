# How the run worked: Q134x8_08_134-8_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x8_08_134-8_041

Page: cote 134-8, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 18:58:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:56:58 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-03 18:57:23 UTC  CROP  P01 P01_c01.jpg scan_box=1080,127,1410,284 size=700x333
2026-12-03 18:57:23 UTC  CROP  P07 P07_c01.jpg scan_box=517,2330,648,2448 size=700x631
2026-12-03 18:57:24 UTC  CROP  P07 P07_c02.jpg scan_box=1245,2288,1372,2414 size=700x694
2026-12-03 18:58:04 UTC  READINGS  places=2 letters=2 seen_sha256=6317cc9506bcad8a4d319bd65a903c00e6c2382931c2e6cc4bf2138fd16b97c7
2026-12-03 18:58:44 UTC  APPLY  places=2 changed=2 page_sha256=bed12225d5bf9943f6c77b56c476405ff7f7716130d4acc4c2a260ec9ebe2992 answers_sha256=ae0c21222ca54691cfcc09a760b62b5a2ce99f5172c21a649009fe64d7b23ab6 unknown_commands=0
2026-12-03 18:58:44 UTC  DONE  all conditions hold
```
