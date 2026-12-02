# How the run worked: Q121_05_121_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_05_121_044

Page: cote 121, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 25 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 28 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:28 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=39
2026-12-02 08:54:39 UTC  CROP  P01 P01_c01.jpg scan_box=80,279,190,322 size=700x274
2026-12-02 08:54:39 UTC  CROP  P02 P02_c01.jpg scan_box=594,226,664,273 size=700x470
2026-12-02 08:54:39 UTC  CROP  P03 P03_c01.jpg scan_box=658,325,747,379 size=700x425
2026-12-02 08:54:39 UTC  CROP  P04 P04_c01.jpg scan_box=1186,213,1451,286 size=700x193
2026-12-02 08:54:40 UTC  CROP  P05 P05_c01.jpg scan_box=1511,216,1620,272 size=700x360
2026-12-02 08:54:40 UTC  CROP  P06 P06_c01.jpg scan_box=110,479,320,536 size=700x190
2026-12-02 08:54:40 UTC  CROP  P07 P07_c01.jpg scan_box=149,537,210,585 size=700x551
2026-12-02 08:54:40 UTC  CROP  P08 P08_c01.jpg scan_box=154,597,214,647 size=700x583
2026-12-02 08:54:40 UTC  CROP  P09 P09_c01.jpg scan_box=231,588,312,650 size=700x536
2026-12-02 08:54:40 UTC  CROP  P11 P11_c01.jpg scan_box=151,654,221,718 size=700x640
2026-12-02 08:54:41 UTC  CROP  P12 P12_c01.jpg scan_box=243,652,325,718 size=700x563
2026-12-02 08:54:41 UTC  CROP  P14 P14_c01.jpg scan_box=156,723,235,784 size=700x541
2026-12-02 08:54:41 UTC  CROP  P15 P15_c01.jpg scan_box=244,713,329,785 size=700x593
2026-12-02 08:54:41 UTC  CROP  P17 P17_c01.jpg scan_box=621,706,698,773 size=700x609
2026-12-02 08:54:41 UTC  CROP  P19 P19_c01.jpg scan_box=958,841,1052,910 size=700x514
2026-12-02 08:55:31 UTC  CROP  P20 P20_c01.jpg scan_box=165,903,265,978 size=700x525
2026-12-02 08:55:31 UTC  CROP  P21 P21_c01.jpg scan_box=279,913,356,990 size=700x700
2026-12-02 08:55:31 UTC  CROP  P22 P22_c01.jpg scan_box=754,889,1066,980 size=700x204
2026-12-02 08:55:31 UTC  CROP  P23 P23_c01.jpg scan_box=1109,894,1595,981 size=700x125
2026-12-02 08:55:31 UTC  CROP  P24 P24_c01.jpg scan_box=255,960,542,1020 size=700x146
2026-12-02 08:55:31 UTC  CROP  P26 P26_c01.jpg scan_box=1338,972,1596,1048 size=700x206
2026-12-02 08:55:32 UTC  CROP  P27 P27_c01.jpg scan_box=521,1098,608,1181 size=700x668
2026-12-02 08:55:32 UTC  CROP  P28 P28_c01.jpg scan_box=735,1152,1019,1231 size=700x195
2026-12-02 08:55:32 UTC  CROP  P29 P29_c01.jpg scan_box=578,1303,857,1367 size=700x161
2026-12-02 08:55:32 UTC  CROP  P30 P30_c01.jpg scan_box=676,1364,984,1442 size=700x177
2026-12-02 08:55:32 UTC  CROP  P30 P30_c02.jpg scan_box=928,1371,1198,1478 size=700x277
2026-12-02 08:55:33 UTC  CROP  P31 P31_c01.jpg scan_box=451,1455,530,1539 size=658x700
2026-12-02 08:55:33 UTC  CROP  P32 P32_c01.jpg scan_box=524,1429,724,1528 size=700x346
2026-12-02 08:55:33 UTC  CROP  P35 P35_c01.jpg scan_box=436,1667,518,1759 size=624x700
2026-12-02 08:55:33 UTC  CROP  P36 P36_c01.jpg scan_box=515,1664,751,1767 size=700x306
2026-12-02 08:55:33 UTC  CROP  P37 P37_c01.jpg scan_box=1047,1641,1391,1868 size=700x462
2026-12-02 08:55:33 UTC  CROP  P38 P38_c01.jpg scan_box=388,1757,754,1840 size=700x159
2026-12-02 08:55:34 UTC  CROP  P39 P39_c01.jpg scan_box=502,1833,843,1934 size=700x207
2026-12-02 08:55:34 UTC  CROP  P40 P40_c01.jpg scan_box=109,1076,531,1463 size=700x642 on=G03
2026-12-02 08:55:34 UTC  CROP  P41 P41_c01.jpg scan_box=54,1570,353,2017 size=468x700 on=G05
2026-12-02 08:56:56 UTC  READINGS  places=34 letters=66 seen_sha256=db8eb877c3c43ce0caa5c838374ffc9c09ef6052feb42f2e64c9d922b770901b
2026-12-02 08:59:13 UTC  CROP  P05 P05_c02.jpg scan_box=1572,219,1648,336 size=455x700
2026-12-02 08:59:14 UTC  CROP  P40 P40_c02.jpg scan_box=368,1091,532,1169 size=700x333 on=G03
2026-12-02 09:01:09 UTC  APPLY  places=34 changed=6 page_sha256=138f2e1d75718d955287a5d2f7e518906ebe7334b4721c7137c028f2de34018d answers_sha256=8acd6eac237c6e6415d9840965c54c261dc583ba894fd31c2e5ce5e70e7b09cd unknown_commands=0
2026-12-02 09:01:09 UTC  DONE  all conditions hold
2026-12-02 09:15:20 UTC  DONE  all conditions hold
```
