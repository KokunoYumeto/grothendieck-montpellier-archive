# How the run worked: Q156x8_03_156-8_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_03_156-8_019

Page: cote 156-8, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 09:30:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:20:27 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=30
2026-12-03 09:22:01 UTC  CROP  P01 P01_c01.jpg scan_box=802,57,1008,117 size=700x204
2026-12-03 09:22:01 UTC  CROP  P02 P02_c01.jpg scan_box=934,301,1090,381 size=700x359
2026-12-03 09:22:02 UTC  CROP  P03 P03_c01.jpg scan_box=497,393,771,537 size=700x368
2026-12-03 09:22:02 UTC  CROP  P04 P04_c01.jpg scan_box=871,422,1058,495 size=700x273
2026-12-03 09:22:02 UTC  CROP  P05 P05_c01.jpg scan_box=919,546,1428,625 size=700x109
2026-12-03 09:22:02 UTC  CROP  P06 P06_c01.jpg scan_box=710,627,869,721 size=700x414
2026-12-03 09:22:02 UTC  CROP  P13 P13_c01.jpg scan_box=335,998,1430,1118 size=700x77
2026-12-03 09:22:02 UTC  CROP  P14 P14_c01.jpg scan_box=287,1075,589,1183 size=700x250
2026-12-03 09:22:02 UTC  CROP  P15 P15_c01.jpg scan_box=317,1213,919,1365 size=700x177
2026-12-03 09:22:03 UTC  CROP  P16 P16_c01.jpg scan_box=882,1166,1303,1285 size=700x198
2026-12-03 09:22:03 UTC  CROP  P18 P18_c01.jpg scan_box=1217,1266,1377,1374 size=700x472
2026-12-03 09:22:03 UTC  CROP  P19 P19_c01.jpg scan_box=315,1409,811,1514 size=700x148
2026-12-03 09:22:03 UTC  CROP  P20 P20_c01.jpg scan_box=834,1363,1572,1481 size=700x112
2026-12-03 09:22:03 UTC  CROP  P21 P21_c01.jpg scan_box=752,1461,1125,1553 size=700x173
2026-12-03 09:22:03 UTC  CROP  P22 P22_c01.jpg scan_box=319,1552,543,1678 size=700x394
2026-12-03 09:22:03 UTC  CROP  P23 P23_c01.jpg scan_box=544,1552,767,1667 size=700x361
2026-12-03 09:22:04 UTC  CROP  P24 P24_c01.jpg scan_box=854,1590,1495,1700 size=700x120
2026-12-03 09:22:04 UTC  CROP  P25 P25_c01.jpg scan_box=510,1993,785,2105 size=700x285
2026-12-03 09:22:04 UTC  CROP  P27 P27_c01.jpg scan_box=1044,2056,1584,2142 size=700x111
2026-12-03 09:22:04 UTC  CROP  P28 P28_c01.jpg scan_box=996,2016,1172,2103 size=700x346
2026-12-03 09:22:04 UTC  CROP  P29 P29_c01.jpg scan_box=671,2130,1159,2240 size=700x158
2026-12-03 09:22:04 UTC  CROP  P30 P30_c01.jpg scan_box=803,2213,896,2290 size=700x580
2026-12-03 09:22:05 UTC  CROP  P31 P31_c01.jpg scan_box=15,986,412,1650 size=419x700 on=page.jpg
2026-12-03 09:22:05 UTC  CROP  P32 P32_c01.jpg scan_box=11,1597,296,2269 size=297x700 on=page.jpg
2026-12-03 09:24:17 UTC  CROP  P31 P31_c02.jpg scan_box=231,914,499,1222 size=609x700 on=page.jpg
2026-12-03 09:24:17 UTC  CROP  P32 P32_c02.jpg scan_box=47,1681,256,2201 size=281x700 on=page.jpg
2026-12-03 09:24:17 UTC  CROP  P30 P30_c02.jpg scan_box=791,2209,917,2305 size=700x533
2026-12-03 09:24:18 UTC  CROP  P05 P05_c02.jpg scan_box=935,554,1220,625 size=700x174
2026-12-03 09:25:31 UTC  READINGS  places=24 letters=48 seen_sha256=dac8fb0b8b95c17b11375b9b90cb83d3e5577aa387217261a86158378c2a1a67
2026-12-03 09:27:21 UTC  CROP  X01 X01_c01.jpg scan_box=939,2018,1192,2141 size=700x340 on=G04
2026-12-03 09:27:21 UTC  CROP  X02 X02_c01.jpg scan_box=656,2124,1023,2234 size=700x210 on=G04
2026-12-03 09:29:31 UTC  APPLY  places=24 changed=17 page_sha256=8e8256446440dbb80e3da734365f64520f34ed3a69f589da1a7e71e38eea61b9 answers_sha256=d1c41ea71575be69c33e1aa835b4ba13a1d30c9c587dabb8b626f1e74c24b5a2 unknown_commands=0
2026-12-03 09:29:31 UTC  DONE  all conditions hold
2026-12-03 09:30:12 UTC  DONE  all conditions hold
```
