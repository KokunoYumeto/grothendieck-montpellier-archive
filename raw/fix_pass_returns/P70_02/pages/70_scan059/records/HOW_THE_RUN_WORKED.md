# How the run worked: P70_02_70_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_02_70_059

Page: cote 70, scan 59. Written by tools/done.py from out/progress.log, 2026-12-01 18:41:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:33:48 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=33
2026-12-01 18:34:59 UTC  CROP  P01 P01_c01.jpg scan_box=169,57,261,153 size=671x700
2026-12-01 18:34:59 UTC  CROP  P02 P02_c01.jpg scan_box=367,21,626,79 size=700x157
2026-12-01 18:35:00 UTC  CROP  P03 P03_c01.jpg scan_box=746,70,928,150 size=700x308
2026-12-01 18:35:00 UTC  CROP  P04 P04_c01.jpg scan_box=994,84,1208,162 size=700x255
2026-12-01 18:35:01 UTC  CROP  P06 P06_c01.jpg scan_box=292,209,383,277 size=700x523
2026-12-01 18:35:01 UTC  CROP  P07 P07_c01.jpg scan_box=744,165,829,270 size=567x700
2026-12-01 18:35:01 UTC  CROP  P09 P09_c01.jpg scan_box=85,264,458,325 size=700x114
2026-12-01 18:35:02 UTC  CROP  P10 P10_c01.jpg scan_box=159,332,423,429 size=700x257
2026-12-01 18:35:02 UTC  CROP  P11 P11_c01.jpg scan_box=175,436,264,536 size=623x700
2026-12-01 18:35:02 UTC  CROP  P12 P12_c01.jpg scan_box=619,414,828,484 size=700x234
2026-12-01 18:35:03 UTC  CROP  P13 P13_c01.jpg scan_box=264,524,357,739 size=303x700
2026-12-01 18:35:03 UTC  CROP  P13 P13_c02.jpg scan_box=464,678,689,770 size=700x286
2026-12-01 18:35:04 UTC  CROP  P14 P14_c01.jpg scan_box=1159,603,1563,823 size=700x381 on=page.jpg
2026-12-01 18:35:05 UTC  CROP  P16 P16_c01.jpg scan_box=506,835,812,912 size=700x176
2026-12-01 18:35:05 UTC  CROP  P20 P20_c01.jpg scan_box=297,1099,565,1151 size=700x136
2026-12-01 18:35:06 UTC  CROP  P21 P21_c01.jpg scan_box=491,1182,614,1294 size=700x637
2026-12-01 18:35:08 UTC  CROP  P22 P22_c01.jpg scan_box=699,1180,1018,1256 size=700x167
2026-12-01 18:35:08 UTC  CROP  P22 P22_c02.jpg scan_box=1069,1177,1261,1247 size=700x255
2026-12-01 18:35:09 UTC  CROP  P23 P23_c01.jpg scan_box=286,1387,575,1474 size=700x211
2026-12-01 18:35:09 UTC  CROP  P25 P25_c01.jpg scan_box=599,1416,692,1504 size=700x662
2026-12-01 18:35:10 UTC  CROP  P27 P27_c01.jpg scan_box=234,1549,568,1675 size=700x264
2026-12-01 18:35:10 UTC  CROP  P28 P28_c01.jpg scan_box=1402,1527,1615,1625 size=700x322
2026-12-01 18:35:11 UTC  CROP  P29 P29_c01.jpg scan_box=642,1762,805,1857 size=700x408
2026-12-01 18:35:11 UTC  CROP  P30 P30_c01.jpg scan_box=774,1745,901,1827 size=700x452
2026-12-01 18:35:12 UTC  CROP  P30 P30_c02.jpg scan_box=1196,1750,1446,1869 size=700x333
2026-12-01 18:35:13 UTC  CROP  P31 P31_c01.jpg scan_box=415,1940,716,2035 size=700x221
2026-12-01 18:35:14 UTC  CROP  P32 P32_c01.jpg scan_box=845,1886,1179,1978 size=700x193
2026-12-01 18:35:14 UTC  CROP  P32 P32_c02.jpg scan_box=1246,1873,1650,1998 size=700x217
2026-12-01 18:35:14 UTC  CROP  P33 P33_c01.jpg scan_box=677,1975,1053,2094 size=700x222
2026-12-01 18:35:14 UTC  CROP  P33 P33_c02.jpg scan_box=996,1988,1399,2097 size=700x189
2026-12-01 18:35:15 UTC  CROP  P34 P34_c01.jpg scan_box=513,2106,803,2190 size=700x203
2026-12-01 18:35:15 UTC  CROP  P34 P34_c02.jpg scan_box=779,2099,1027,2287 size=700x531
2026-12-01 18:35:15 UTC  CROP  P35 P35_c01.jpg scan_box=1113,2194,1330,2323 size=700x416
2026-12-01 18:37:10 UTC  READINGS  places=28 letters=55 seen_sha256=93b9b50e9e936da0a9a54abd16c0994c581001e4fea4543e73f0147c9fd11f8e
2026-12-01 18:37:47 UTC  CROP  P07 P07_c02.jpg scan_box=768,225,830,268 size=700x485
2026-12-01 18:37:48 UTC  CROP  P27 P27_c02.jpg scan_box=288,1610,355,1665 size=700x575
2026-12-01 18:37:48 UTC  CROP  P31 P31_c02.jpg scan_box=576,1930,670,2053 size=535x700
2026-12-01 18:37:49 UTC  CROP  P34 P34_c03.jpg scan_box=728,2108,917,2195 size=700x322
2026-12-01 18:41:24 UTC  APPLY  places=28 changed=16 page_sha256=8ea1afb9775e6bcc4c4377f2a0fa3bd04a8e7431cc0db9b2fcd7d2433671f12d answers_sha256=0d873083539b6beed390720c074b5d549d853bb2c96c504bb7bf9f9946d746ec unknown_commands=0
2026-12-01 18:41:24 UTC  DONE  all conditions hold
```
