# How the run worked: Q156x9_22_156-9_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_22_156-9_108

Page: cote 156-9, scan 108. Written by tools/done.py from out/progress.log, 2026-12-03 14:47:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 5 |
| SKELETON | 7 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:43:38 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=22
2026-12-03 14:44:17 UTC  CROP  P01 P01_c01.jpg scan_box=1112,113,1540,206 size=700x152
2026-12-03 14:44:17 UTC  CROP  P03 P03_c01.jpg scan_box=642,280,733,386 size=601x700
2026-12-03 14:44:17 UTC  CROP  P04 P04_c01.jpg scan_box=1091,367,1405,447 size=700x178
2026-12-03 14:44:17 UTC  CROP  P05 P05_c01.jpg scan_box=286,483,866,579 size=700x116
2026-12-03 14:44:17 UTC  CROP  P06 P06_c01.jpg scan_box=1188,452,1559,551 size=700x187
2026-12-03 14:44:17 UTC  CROP  P07 P07_c01.jpg scan_box=994,583,1088,648 size=700x484
2026-12-03 14:44:18 UTC  CROP  P08 P08_c01.jpg scan_box=1500,559,1593,648 size=700x670
2026-12-03 14:44:18 UTC  CROP  P09 P09_c01.jpg scan_box=278,725,610,800 size=700x158
2026-12-03 14:44:18 UTC  CROP  P12 P12_c01.jpg scan_box=827,901,1092,973 size=700x190
2026-12-03 14:44:18 UTC  CROP  P13 P13_c01.jpg scan_box=1356,972,1451,1067 size=700x700
2026-12-03 14:44:18 UTC  CROP  P14 P14_c01.jpg scan_box=788,1164,1313,1273 size=700x145
2026-12-03 14:44:18 UTC  CROP  P15 P15_c01.jpg scan_box=1052,1284,1132,1362 size=700x682
2026-12-03 14:44:19 UTC  CROP  P16 P16_c01.jpg scan_box=1421,1293,1533,1366 size=700x456
2026-12-03 14:44:19 UTC  CROP  P21 P21_c01.jpg scan_box=294,1834,516,1892 size=700x183
2026-12-03 14:44:19 UTC  CROP  P22 P22_c01.jpg scan_box=1145,1675,1336,1780 size=700x385
2026-12-03 14:45:03 UTC  CROP  P02 P02_c01.jpg scan_box=403,315,494,377 size=700x477
2026-12-03 14:45:03 UTC  CROP  P14 P14_c02.jpg scan_box=1322,1153,1610,1245 size=700x224
2026-12-03 14:45:28 UTC  READINGS  places=15 letters=27 seen_sha256=d8c01a4d889750daaea55eede4d3dce41bdf1d08b21c77c0bc01d992e30e35ae
2026-12-03 14:47:41 UTC  APPLY  places=15 changed=11 page_sha256=8880ca6d6f1550a13d0baa7aed51d7ff1d3513cd095a2c2ad742a5001c9fd7e2 answers_sha256=557251a5fe37ce376defce734a461f419aedcb314935006905f008853560ed70 unknown_commands=0
2026-12-03 14:47:41 UTC  DONE  all conditions hold
```
