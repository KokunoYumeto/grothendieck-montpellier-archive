# How the run worked: Q57_04_57_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_04_57_035

Page: cote 57, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 11:55:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:48:49 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=15
2026-12-03 11:50:32 UTC  CROP  P01 P01_c01.jpg scan_box=527,47,1029,139 size=700x128
2026-12-03 11:50:32 UTC  CROP  P01 P01_c02.jpg scan_box=498,210,695,279 size=700x245
2026-12-03 11:50:33 UTC  CROP  P01 P01_c03.jpg scan_box=1138,273,1237,333 size=700x424
2026-12-03 11:50:33 UTC  CROP  P02 P02_c01.jpg scan_box=520,316,578,372 size=700x676
2026-12-03 11:50:33 UTC  CROP  P05 P05_c01.jpg scan_box=669,807,790,881 size=700x428
2026-12-03 11:50:33 UTC  CROP  P06 P06_c01.jpg scan_box=697,982,821,1052 size=700x395
2026-12-03 11:50:33 UTC  CROP  P06 P06_c02.jpg scan_box=1215,970,1366,1037 size=700x311
2026-12-03 11:50:33 UTC  CROP  P08 P08_c01.jpg scan_box=710,1184,903,1255 size=700x258
2026-12-03 11:50:33 UTC  CROP  P09 P09_c01.jpg scan_box=680,1245,931,1321 size=700x212
2026-12-03 11:50:34 UTC  CROP  P10 P10_c01.jpg scan_box=388,1316,512,1369 size=700x299
2026-12-03 11:50:34 UTC  CROP  P12 P12_c01.jpg scan_box=1333,1287,1643,1358 size=700x160
2026-12-03 11:50:34 UTC  CROP  P14 P14_c01.jpg scan_box=1176,1555,1462,1636 size=700x198
2026-12-03 11:50:34 UTC  CROP  P15 P15_c01.jpg scan_box=1034,1635,1606,1741 size=700x130
2026-12-03 11:50:35 UTC  CROP  P15 P15_c02.jpg scan_box=712,1681,973,1764 size=700x223
2026-12-03 11:51:47 UTC  READINGS  places=10 letters=19 seen_sha256=5c39606cc4195dd9967f04f7808c125ba66696ed4ca72b983920c7eb0380dce3
2026-12-03 11:55:05 UTC  APPLY  places=10 changed=7 page_sha256=9ff77a95db254550ca72e16fb9b67873f8017723d969f473178d83f903e3cd5c answers_sha256=5ee532255b7baecf09e7e2b0abac936f138f8bc9d9cd1058bc5c147e1ec984cc unknown_commands=0
2026-12-03 11:55:05 UTC  DONE  all conditions hold
```
