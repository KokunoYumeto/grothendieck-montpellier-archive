# How the run worked: Q157x2_64_157-2_322

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_64_157-2_322

Page: cote 157-2, scan 322. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:33 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=14
2026-12-03 15:48:02 UTC  CROP  P02 P02_c01.jpg scan_box=583,385,786,506 size=700x417
2026-12-03 15:48:03 UTC  CROP  P03 P03_c01.jpg scan_box=1405,538,1537,614 size=700x403
2026-12-03 15:48:03 UTC  CROP  P04 P04_c01.jpg scan_box=855,777,1040,843 size=700x250
2026-12-03 15:48:03 UTC  CROP  P05 P05_c01.jpg scan_box=1339,810,1471,895 size=700x451
2026-12-03 15:48:03 UTC  CROP  P06 P06_c01.jpg scan_box=266,1024,409,1141 size=700x573
2026-12-03 15:48:03 UTC  CROP  P09 P09_c01.jpg scan_box=1039,1333,1320,1421 size=700x219
2026-12-03 15:48:04 UTC  CROP  P09 P09_c02.jpg scan_box=931,1426,1360,1515 size=700x145
2026-12-03 15:48:04 UTC  CROP  P10 P10_c01.jpg scan_box=703,1556,960,1644 size=700x240
2026-12-03 15:48:04 UTC  CROP  P12 P12_c01.jpg scan_box=1362,2103,1501,2161 size=700x292
2026-12-03 15:48:04 UTC  CROP  P14 P14_c01.jpg scan_box=805,2244,1013,2340 size=700x323
2026-12-03 15:48:05 UTC  CROP  P15 P15_c01.jpg scan_box=32,1545,287,1759 size=700x587
2026-12-03 15:48:05 UTC  CROP  P15 P15_c02.jpg scan_box=299,1093,594,1408 size=656x700 on=G02
2026-12-03 15:48:05 UTC  CROP  P15 P15_c03.jpg scan_box=173,1513,336,1694 size=630x700
2026-12-03 15:49:57 UTC  READINGS  places=10 letters=10 seen_sha256=34e4cf7aae9e2af9da1392b40b014008196cef27a0ad7348a2b9aa399d2a4064
2026-12-03 15:52:13 UTC  CROP  X01 X01_c01.jpg scan_box=770,170,1069,261 size=700x213 on=G01
2026-12-03 15:52:14 UTC  CROP  X02 X02_c01.jpg scan_box=1070,1731,1309,1838 size=700x313 on=G03
2026-12-03 15:55:44 UTC  APPLY  places=10 changed=9 page_sha256=8d4dd6dac85222796a2f8d9fb91ddf704902b9936103e176f53b0f6ad49acb17 answers_sha256=7d326be8d7065764a43a3d6438983ece33aed6a05f2ea8aac1a8ae851f2cf896 unknown_commands=0
2026-12-03 15:55:45 UTC  DONE  all conditions hold
2026-12-03 15:56:31 UTC  DONE  all conditions hold
```
