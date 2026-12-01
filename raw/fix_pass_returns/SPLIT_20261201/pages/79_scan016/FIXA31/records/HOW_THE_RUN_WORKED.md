# How the run worked: FIXA31_79_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA31_79_016

Page: cote 79, scan 16. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:10:42 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-01 15:11:07 UTC  CROP  P01 P01_c01.jpg scan_box=1046,127,1251,210 size=700x283
2026-12-01 15:11:07 UTC  CROP  P02 P02_c01.jpg scan_box=1019,205,1176,285 size=700x357
2026-12-01 15:11:07 UTC  CROP  P03 P03_c01.jpg scan_box=554,519,840,610 size=700x223
2026-12-01 15:11:07 UTC  CROP  P04 P04_c01.jpg scan_box=1299,700,1437,806 size=700x538
2026-12-01 15:11:07 UTC  CROP  P05 P05_c01.jpg scan_box=413,872,620,975 size=700x348
2026-12-01 15:11:07 UTC  CROP  P06 P06_c01.jpg scan_box=732,850,871,934 size=700x423
2026-12-01 15:11:07 UTC  CROP  P07 P07_c01.jpg scan_box=665,943,825,1050 size=700x468
2026-12-01 15:11:07 UTC  CROP  P08 P08_c01.jpg scan_box=672,1331,939,1439 size=700x283
2026-12-01 15:11:07 UTC  CROP  P08 P08_c02.jpg scan_box=1078,1317,1231,1401 size=700x384
2026-12-01 15:11:07 UTC  CROP  P08 P08_c03.jpg scan_box=1424,1284,1660,1389 size=700x311
2026-12-01 15:11:07 UTC  CROP  P11 P11_c01.jpg scan_box=746,1937,907,2025 size=700x383
2026-12-01 15:11:07 UTC  CROP  P12 P12_c01.jpg scan_box=970,1904,1304,2058 size=700x323
2026-12-01 15:11:07 UTC  CROP  P12 P12_c02.jpg scan_box=1270,1888,1636,2008 size=700x230
2026-12-01 15:11:07 UTC  CROP  P13 P13_c01.jpg scan_box=330,2109,565,2201 size=700x274
2026-12-01 15:11:07 UTC  CROP  P14 P14_c01.jpg scan_box=769,2184,868,2262 size=700x552
2026-12-01 15:11:07 UTC  CROP  P14 P14_c02.jpg scan_box=951,2155,1106,2236 size=700x366
2026-12-01 15:11:07 UTC  CROP  P14 P14_c03.jpg scan_box=1313,2130,1479,2220 size=700x380
2026-12-01 15:11:30 UTC  READINGS  places=12 letters=18 seen_sha256=9fbf4635b8d8fca1cf5ee974ef404a544a4af37d9bbafbaf439b809a3390db73
2026-12-01 15:11:50 UTC  CROP  P03 P03_c02.jpg scan_box=672,539,735,590 size=700x567
2026-12-01 15:11:50 UTC  CROP  P11 P11_c02.jpg scan_box=316,1933,905,2098 size=700x196
2026-12-01 15:11:50 UTC  CROP  P12 P12_c03.jpg scan_box=1138,1918,1306,1985 size=700x279
2026-12-01 15:11:50 UTC  CROP  P14 P14_c04.jpg scan_box=756,2175,831,2255 size=656x700
2026-12-01 15:11:50 UTC  CROP  P02 P02_c02.jpg scan_box=1067,235,1122,256 size=700x267
2026-12-01 15:12:47 UTC  APPLY  places=12 changed=3 page_sha256=1650886cbbdce4f115cfe2938ec7c26b66cfcc83b258163bcc02d3cabb73c68a answers_sha256=54408e174653c832c8fca5c8e99ac2540e073e4840e29971255ef82b4eeafdb9 unknown_commands=0
2026-12-01 15:12:49 UTC  DONE  all conditions hold
2026-12-01 15:33:41 UTC  DONE  all conditions hold
```
