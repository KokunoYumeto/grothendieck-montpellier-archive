# How the run worked: Q29_28_29_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_28_29_187

Page: cote 29, scan 187. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:50 UTC  PLACES  places=25 pictures=5 his=8 placed_by_map=40
2026-12-03 15:12:53 UTC  CROP  P02 P02_c01.jpg scan_box=814,150,1010,216 size=700x236
2026-12-03 15:12:54 UTC  CROP  P03 P03_c01.jpg scan_box=975,338,1200,414 size=700x236
2026-12-03 15:12:54 UTC  CROP  P03 P03_c02.jpg scan_box=583,396,909,530 size=700x288
2026-12-03 15:12:55 UTC  CROP  P04 P04_c01.jpg scan_box=829,714,907,800 size=635x700
2026-12-03 15:12:55 UTC  CROP  P05 P05_c01.jpg scan_box=609,768,1184,869 size=700x123
2026-12-03 15:12:55 UTC  CROP  P06 P06_c01.jpg scan_box=1297,850,1461,923 size=700x312
2026-12-03 15:12:56 UTC  CROP  P07 P07_c01.jpg scan_box=1177,985,1477,1072 size=700x203
2026-12-03 15:12:56 UTC  CROP  P08 P08_c01.jpg scan_box=1382,1237,1519,1312 size=700x383
2026-12-03 15:12:56 UTC  CROP  P09 P09_c01.jpg scan_box=659,1297,754,1351 size=700x398
2026-12-03 15:12:57 UTC  CROP  P10 P10_c01.jpg scan_box=753,1300,1008,1384 size=700x231
2026-12-03 15:12:57 UTC  CROP  P15 P15_c01.jpg scan_box=1108,1476,1627,1572 size=700x129
2026-12-03 15:12:57 UTC  CROP  P17 P17_c01.jpg scan_box=996,1604,1119,1662 size=700x330
2026-12-03 15:12:58 UTC  CROP  P20 P20_c01.jpg scan_box=701,1686,930,1772 size=700x263
2026-12-03 15:12:58 UTC  CROP  P22 P22_c01.jpg scan_box=1281,1680,1657,1760 size=700x149
2026-12-03 15:13:35 UTC  CROP  P23 P23_c01.jpg scan_box=323,1770,701,1852 size=700x152
2026-12-03 15:13:35 UTC  CROP  P26 P26_c01.jpg scan_box=323,1933,567,1996 size=700x181
2026-12-03 15:13:35 UTC  CROP  P28 P28_c01.jpg scan_box=1420,1926,1611,1990 size=700x235
2026-12-03 15:13:35 UTC  CROP  P31 P31_c01.jpg scan_box=908,1987,1132,2057 size=700x219
2026-12-03 15:13:36 UTC  CROP  P34 P34_c01.jpg scan_box=666,2040,873,2112 size=700x243
2026-12-03 15:13:36 UTC  CROP  P35 P35_c01.jpg scan_box=903,2057,978,2109 size=700x485
2026-12-03 15:13:36 UTC  CROP  P36 P36_c01.jpg scan_box=1023,2036,1116,2106 size=700x527
2026-12-03 15:13:37 UTC  CROP  P37 P37_c01.jpg scan_box=358,2093,437,2151 size=700x514
2026-12-03 15:13:37 UTC  CROP  P38 P38_c01.jpg scan_box=438,2104,617,2150 size=700x180
2026-12-03 15:13:37 UTC  CROP  P39 P39_c01.jpg scan_box=878,2097,952,2157 size=700x568
2026-12-03 15:13:38 UTC  CROP  P40 P40_c01.jpg scan_box=1080,2097,1433,2148 size=700x101
2026-12-03 15:13:38 UTC  CROP  P41 P41_c01.jpg scan_box=141,861,429,1233 size=542x700 on=page.jpg
2026-12-03 15:14:18 UTC  CROP  P09 P09_c02.jpg scan_box=500,1286,845,1347 size=700x124
2026-12-03 15:14:18 UTC  CROP  P05 P05_c02.jpg scan_box=1073,767,1413,841 size=700x152
2026-12-03 15:15:16 UTC  READINGS  places=25 letters=48 seen_sha256=18aeb49a99187d377868700b3baa7d9a21e1caabd7bcdb763fb668f68fefe576
2026-12-03 15:17:54 UTC  CROP  X01 X01_c01.jpg scan_box=1456,719,1516,816 size=433x700 on=G03
2026-12-03 15:19:32 UTC  APPLY  places=25 changed=13 page_sha256=6cdbd9c3e9a722de3afac56c43088cd4b1aac151a5e52a49b3a0da8d4f6f0cd2 answers_sha256=1c75381025e0386bb1ddf15f0f946a848724dc9bf797878555203483013531f2 unknown_commands=0
2026-12-03 15:19:32 UTC  DONE  all conditions hold
2026-12-03 15:21:49 UTC  DONE  all conditions hold
2026-12-03 15:22:16 UTC  DONE  all conditions hold
```
