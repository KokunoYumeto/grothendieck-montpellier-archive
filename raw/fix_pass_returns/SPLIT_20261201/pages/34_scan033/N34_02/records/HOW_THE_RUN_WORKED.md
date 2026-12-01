# How the run worked: N34_02_34_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_02_34_033

Page: cote 34, scan 33. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |

| decided by | places |
|---|---|
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:59:27 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=5
2026-12-01 17:59:54 UTC  CROP  P01 P01_c01.jpg scan_box=1477,45,1588,124 size=700x498
2026-12-01 17:59:55 UTC  CROP  P02 P02_c01.jpg scan_box=238,186,509,307 size=700x313
2026-12-01 17:59:55 UTC  CROP  P03 P03_c01.jpg scan_box=1432,213,1552,278 size=700x379
2026-12-01 17:59:55 UTC  CROP  P05 P05_c01.jpg scan_box=688,294,801,362 size=700x421
2026-12-01 17:59:55 UTC  CROP  P05 P05_c02.jpg scan_box=1088,281,1224,355 size=700x381
2026-12-01 17:59:55 UTC  CROP  P07 P07_c01.jpg scan_box=733,442,1006,517 size=700x192
2026-12-01 18:00:27 UTC  READINGS  places=5 letters=10 seen_sha256=cad182b3a7474c034b20c6c1d7ddfe20fc36a2f201670efde3bd1dccdbc12cd0
2026-12-01 18:01:35 UTC  APPLY  places=5 changed=2 page_sha256=6962d35c6160a45eebf0c6991ec41429d05c7cf2943488a5b5f52ddd2e6555a6 answers_sha256=b7ef937008b6490c5fe4f3baa2193428a45850f9ce1e955c5dfbcc3b35028fe3 unknown_commands=0
2026-12-01 18:01:35 UTC  DONE  all conditions hold
2026-12-01 18:05:25 UTC  DONE  all conditions hold
```
