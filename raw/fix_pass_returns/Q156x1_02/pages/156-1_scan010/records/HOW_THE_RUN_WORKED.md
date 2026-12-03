# How the run worked: Q156x1_02_156-1_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_02_156-1_010

Page: cote 156-1, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 19:42:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:32:36 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=16
2026-12-03 19:33:12 UTC  CROP  P01 P01_c01.jpg scan_box=1429,69,1642,152 size=700x273
2026-12-03 19:33:12 UTC  CROP  P03 P03_c01.jpg scan_box=461,569,569,671 size=700x661
2026-12-03 19:33:12 UTC  CROP  P04 P04_c01.jpg scan_box=1447,567,1661,656 size=700x291
2026-12-03 19:33:13 UTC  CROP  P04 P04_c02.jpg scan_box=283,697,472,767 size=700x259
2026-12-03 19:33:13 UTC  CROP  P07 P07_c01.jpg scan_box=669,1073,1365,1195 size=700x123
2026-12-03 19:33:13 UTC  CROP  P08 P08_c01.jpg scan_box=1160,1233,1413,1336 size=700x285
2026-12-03 19:33:13 UTC  CROP  P09 P09_c01.jpg scan_box=1154,1331,1457,1415 size=700x194
2026-12-03 19:33:13 UTC  CROP  P10 P10_c01.jpg scan_box=300,1573,544,1666 size=700x267
2026-12-03 19:33:13 UTC  CROP  P11 P11_c01.jpg scan_box=1356,1629,1604,1720 size=700x257
2026-12-03 19:33:13 UTC  CROP  P15 P15_c01.jpg scan_box=646,2061,876,2149 size=700x268
2026-12-03 19:33:13 UTC  CROP  X01 X01_c01.jpg scan_box=283,1961,421,2058 size=700x492 on=G06
2026-12-03 19:34:07 UTC  READINGS  places=9 letters=14 seen_sha256=64302f006d67f4ce7e5b9b7bb9dda9c9c6a9cc88d0026223f79fd6d51f8d3d65
2026-12-03 19:35:06 UTC  APPLY  places=9 changed=8 page_sha256=0a0f139f3c22cd9f9e0e25f1bef1f8e632b5a6d9844ffc501d4c843b74185cd3 answers_sha256=81e9911ba5ba5094101a6ca647145a66a606f9d71a6782d109b91736c48cfbff unknown_commands=0
2026-12-03 19:35:06 UTC  DONE  all conditions hold
2026-12-03 19:42:40 UTC  DONE  all conditions hold
```
