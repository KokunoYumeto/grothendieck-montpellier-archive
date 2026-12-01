# How the run worked: P78_10_78_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_10_78_047

Page: cote 78, scan 47. Written by tools/done.py from out/progress.log, 2026-12-01 18:37:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 12 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 19 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:32:42 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=34
2026-12-01 18:33:44 UTC  CROP  P01 P01_c01.jpg scan_box=1112,15,1402,123 size=700x261
2026-12-01 18:33:45 UTC  CROP  P02 P02_c01.jpg scan_box=1150,82,1565,185 size=700x174
2026-12-01 18:33:45 UTC  CROP  P07 P07_c01.jpg scan_box=570,354,872,429 size=700x174
2026-12-01 18:33:46 UTC  CROP  P08 P08_c01.jpg scan_box=267,516,503,626 size=700x326
2026-12-01 18:33:46 UTC  CROP  P14 P14_c01.jpg scan_box=1012,897,1402,990 size=700x167
2026-12-01 18:33:47 UTC  CROP  P16 P16_c01.jpg scan_box=1423,894,1666,1001 size=700x308
2026-12-01 18:33:47 UTC  CROP  P17 P17_c01.jpg scan_box=1087,975,1458,1075 size=700x189
2026-12-01 18:33:48 UTC  CROP  P18 P18_c01.jpg scan_box=546,1098,735,1201 size=700x381
2026-12-01 18:33:48 UTC  CROP  P18 P18_c02.jpg scan_box=256,1094,521,1205 size=700x293
2026-12-01 18:33:49 UTC  CROP  P22 P22_c01.jpg scan_box=295,1562,468,1661 size=700x401
2026-12-01 18:33:49 UTC  CROP  P23 P23_c01.jpg scan_box=491,1573,655,1664 size=700x388
2026-12-01 18:33:50 UTC  CROP  P25 P25_c01.jpg scan_box=1014,1564,1122,1650 size=700x557
2026-12-01 18:33:50 UTC  CROP  P26 P26_c01.jpg scan_box=1092,1574,1377,1643 size=700x169
2026-12-01 18:33:51 UTC  CROP  P28 P28_c01.jpg scan_box=552,1632,1259,1744 size=700x111
2026-12-01 18:33:53 UTC  CROP  P30 P30_c01.jpg scan_box=739,1850,891,1941 size=700x419
2026-12-01 18:33:54 UTC  CROP  P31 P31_c01.jpg scan_box=1007,1961,1195,2054 size=700x346
2026-12-01 18:33:54 UTC  CROP  P32 P32_c01.jpg scan_box=330,2068,449,2161 size=700x547
2026-12-01 18:33:55 UTC  CROP  P33 P33_c01.jpg scan_box=1088,2084,1207,2150 size=700x388
2026-12-01 18:35:07 UTC  READINGS  places=26 letters=52 seen_sha256=17bb76ae47ab80e0aea1de799712a9a73ce785ce05a2c0adaf1ea1e6c80964fa
2026-12-01 18:35:54 UTC  CROP  P18 P18_c03.jpg scan_box=1526,1006,1655,1106 size=700x543
2026-12-01 18:37:42 UTC  APPLY  places=26 changed=3 page_sha256=5445fd12c297b9a2eb364520df3372903bff1a52319f567323a170636da64d27 answers_sha256=307930621e691d01a031adf03b46acb7896f585eeeebb06175cbf3c8f23908d7 unknown_commands=0
2026-12-01 18:37:43 UTC  DONE  all conditions hold
```
