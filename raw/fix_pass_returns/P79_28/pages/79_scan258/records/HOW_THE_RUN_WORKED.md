# How the run worked: P79_28_79_258

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_28_79_258

Page: cote 79, scan 258. Written by tools/done.py from out/progress.log, 2026-12-01 18:41:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:35:46 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=14
2026-12-01 18:36:32 UTC  CROP  P01 P01_c01.jpg scan_box=786,212,1024,302 size=700x265
2026-12-01 18:36:33 UTC  CROP  P01 P01_c02.jpg scan_box=645,67,861,183 size=700x376
2026-12-01 18:36:34 UTC  CROP  P02 P02_c01.jpg scan_box=812,484,1175,576 size=700x177
2026-12-01 18:36:35 UTC  CROP  P04 P04_c01.jpg scan_box=1041,532,1328,638 size=700x259
2026-12-01 18:36:36 UTC  CROP  P05 P05_c01.jpg scan_box=1318,530,1522,634 size=700x357
2026-12-01 18:36:38 UTC  CROP  P08 P08_c01.jpg scan_box=361,914,634,1075 size=700x413
2026-12-01 18:36:39 UTC  CROP  P09 P09_c01.jpg scan_box=670,1072,770,1153 size=700x567
2026-12-01 18:36:40 UTC  CROP  P09 P09_c02.jpg scan_box=749,1133,1131,1292 size=700x291
2026-12-01 18:36:42 UTC  CROP  P10 P10_c01.jpg scan_box=557,1349,974,1509 size=700x269
2026-12-01 18:36:44 UTC  CROP  P10 P10_c02.jpg scan_box=1243,1285,1615,1456 size=700x322
2026-12-01 18:36:46 UTC  CROP  P11 P11_c01.jpg scan_box=728,1600,1046,1774 size=700x383
2026-12-01 18:36:48 UTC  CROP  P11 P11_c02.jpg scan_box=1332,1689,1611,1769 size=700x201
2026-12-01 18:36:50 UTC  CROP  P12 P12_c01.jpg scan_box=743,1903,1011,2024 size=700x316
2026-12-01 18:36:50 UTC  CROP  P14 P14_c01.jpg scan_box=895,2132,1139,2291 size=700x456
2026-12-01 18:38:10 UTC  READINGS  places=10 letters=20 seen_sha256=04c4bd44f04cfc9ca5321a13c4ecc76fad53e5ff492ca3c689c36b96bcfbd082
2026-12-01 18:38:59 UTC  CROP  P12 P12_c02.jpg scan_box=249,1943,414,2055 size=700x475
2026-12-01 18:41:17 UTC  APPLY  places=10 changed=4 page_sha256=536dd20d972b1974c1c41469b22fbcb7efdc184c6c40193643d7ac6fdedc006e answers_sha256=6e8c3ee2f2e5cc638e47cf97e3154befc0bfcaf70a7f6f01106cfec9054f5532 unknown_commands=0
2026-12-01 18:41:18 UTC  DONE  all conditions hold
```
