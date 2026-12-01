# How the run worked: FIXA99_78_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA99_78_104

Page: cote 78, scan 104. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:36:57 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=9
2026-12-01 15:37:15 UTC  CROP  P01 P01_c01.jpg scan_box=1081,54,1195,155 size=700x620
2026-12-01 15:37:15 UTC  CROP  P02 P02_c01.jpg scan_box=307,170,407,270 size=700x700
2026-12-01 15:37:15 UTC  CROP  P03 P03_c01.jpg scan_box=832,169,927,269 size=665x700
2026-12-01 15:37:15 UTC  CROP  P04 P04_c01.jpg scan_box=1524,537,1625,595 size=700x402
2026-12-01 15:37:15 UTC  CROP  P05 P05_c01.jpg scan_box=639,860,819,978 size=700x459
2026-12-01 15:37:15 UTC  CROP  P05 P05_c02.jpg scan_box=806,875,1072,973 size=700x258
2026-12-01 15:37:15 UTC  CROP  P06 P06_c01.jpg scan_box=1065,1019,1200,1125 size=700x550
2026-12-01 15:37:15 UTC  CROP  P06 P06_c02.jpg scan_box=1186,1025,1427,1117 size=700x267
2026-12-01 15:37:15 UTC  CROP  P07 P07_c01.jpg scan_box=1437,1094,1661,1195 size=700x316
2026-12-01 15:37:15 UTC  CROP  P08 P08_c01.jpg scan_box=994,1227,1174,1301 size=700x288
2026-12-01 15:37:15 UTC  CROP  P09 P09_c01.jpg scan_box=1283,1326,1377,1400 size=700x551
2026-12-01 15:37:36 UTC  CROP  P05 P05_c03.jpg scan_box=721,866,814,971 size=620x700
2026-12-01 15:37:36 UTC  CROP  P06 P06_c03.jpg scan_box=1315,1030,1428,1108 size=700x483
2026-12-01 15:37:36 UTC  CROP  P07 P07_c02.jpg scan_box=1515,1116,1599,1174 size=700x483
2026-12-01 15:37:36 UTC  CROP  P08 P08_c02.jpg scan_box=1002,1234,1071,1290 size=700x568
2026-12-01 15:37:51 UTC  READINGS  places=9 letters=14 seen_sha256=c19fa99dd404970238d0b950e56e0ac8d02135ed55984705c2de82cf6d945267
2026-12-01 15:38:05 UTC  CROP  P05 P05_c04.jpg scan_box=1103,887,1505,985 size=700x171
2026-12-01 15:38:05 UTC  CROP  P09 P09_c02.jpg scan_box=1263,1314,1414,1406 size=700x426
2026-12-01 15:38:05 UTC  CROP  P06 P06_c04.jpg scan_box=1365,1072,1422,1108 size=700x442
2026-12-01 15:38:57 UTC  APPLY  places=9 changed=5 page_sha256=ad5af3452f78df589806b839be5aef92feb8a43c82ff2c396a0817ff56eb8e08 answers_sha256=9fcd445b8c8c677719ec27121ddc37b6b0d2e77ecef71d6fe1e09f6fc1ac0aaa unknown_commands=0
2026-12-01 15:38:57 UTC  DONE  all conditions hold
2026-12-01 15:39:12 UTC  DONE  all conditions hold
```
