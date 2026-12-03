# How the run worked: Q157x5_55_157-5_279

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_55_157-5_279

Page: cote 157-5, scan 279. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:17:08 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=9
2026-12-03 20:17:22 UTC  CROP  P01 P01_c01.jpg scan_box=723,12,935,116 size=700x343 on=page.jpg
2026-12-03 20:17:22 UTC  CROP  P02 P02_c01.jpg scan_box=686,114,1032,405 size=700x589
2026-12-03 20:17:22 UTC  CROP  P03 P03_c01.jpg scan_box=257,516,681,761 size=700x404
2026-12-03 20:17:22 UTC  CROP  P03 P03_c02.jpg scan_box=667,499,1111,703 size=700x322
2026-12-03 20:17:23 UTC  CROP  P03 P03_c03.jpg scan_box=676,690,1129,809 size=700x184
2026-12-03 20:17:23 UTC  CROP  P04 P04_c01.jpg scan_box=1266,758,1622,909 size=700x297
2026-12-03 20:17:23 UTC  CROP  P05 P05_c01.jpg scan_box=299,1141,518,1280 size=700x444
2026-12-03 20:17:23 UTC  CROP  P06 P06_c01.jpg scan_box=1041,1233,1292,1385 size=700x424
2026-12-03 20:17:23 UTC  CROP  P07 P07_c01.jpg scan_box=319,1494,944,1734 size=700x269
2026-12-03 20:17:23 UTC  CROP  P07 P07_c02.jpg scan_box=1064,1375,1619,1646 size=700x342
2026-12-03 20:17:23 UTC  CROP  P09 P09_c01.jpg scan_box=730,2101,1486,2267 size=700x154
2026-12-03 20:17:42 UTC  READINGS  places=8 letters=8 seen_sha256=b644a1d934a45825a02c09f7ae9d0c80450513df719ec9d8ae6d0ddfc22a09c7
2026-12-03 20:18:35 UTC  APPLY  places=8 changed=7 page_sha256=fd0da54fe20cd08f16f0af7b480f1cbcee7626cc831f3c5d45e47b8f4b0945c6 answers_sha256=7bf2ce598077c12b398be1f6fb0d148c613ac93f7693d6af18023a4734ee1b69 unknown_commands=0
2026-12-03 20:18:35 UTC  DONE  all conditions hold
2026-12-03 20:18:49 UTC  DONE  all conditions hold
```
