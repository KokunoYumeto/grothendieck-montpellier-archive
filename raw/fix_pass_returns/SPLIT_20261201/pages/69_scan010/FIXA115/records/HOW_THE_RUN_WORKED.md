# How the run worked: FIXA115_69_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA115_69_010

Page: cote 69, scan 10. Written by tools/done.py from out/progress.log, 2026-12-01 15:34:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 25 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:18:05 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=32
2026-12-01 15:18:20 UTC  CROP  P01 P01_c01.jpg scan_box=196,42,431,144 size=700x304
2026-12-01 15:18:20 UTC  CROP  P02 P02_c01.jpg scan_box=1125,41,1388,138 size=700x258
2026-12-01 15:18:20 UTC  CROP  P02 P02_c02.jpg scan_box=1384,38,1520,132 size=700x484
2026-12-01 15:18:20 UTC  CROP  P03 P03_c01.jpg scan_box=223,139,446,248 size=700x342
2026-12-01 15:18:20 UTC  CROP  P03 P03_c02.jpg scan_box=444,137,618,235 size=700x394
2026-12-01 15:18:20 UTC  CROP  P03 P03_c03.jpg scan_box=615,137,810,227 size=700x323
2026-12-01 15:18:20 UTC  CROP  P04 P04_c01.jpg scan_box=1091,142,1352,223 size=700x217
2026-12-01 15:18:20 UTC  CROP  P05 P05_c01.jpg scan_box=364,244,678,343 size=700x221
2026-12-01 15:18:20 UTC  CROP  P06 P06_c01.jpg scan_box=1343,238,1449,324 size=700x568
2026-12-01 15:18:20 UTC  CROP  P07 P07_c01.jpg scan_box=435,337,777,428 size=700x186
2026-12-01 15:18:20 UTC  CROP  P08 P08_c01.jpg scan_box=1161,331,1448,429 size=700x239
2026-12-01 15:18:20 UTC  CROP  P09 P09_c01.jpg scan_box=259,435,606,529 size=700x190
2026-12-01 15:18:20 UTC  CROP  P10 P10_c01.jpg scan_box=1206,429,1479,544 size=700x295
2026-12-01 15:18:20 UTC  CROP  P11 P11_c01.jpg scan_box=175,621,701,835 size=700x285
2026-12-01 15:18:21 UTC  CROP  P11 P11_c02.jpg scan_box=721,617,1003,833 size=700x536
2026-12-01 15:18:21 UTC  CROP  P12 P12_c01.jpg scan_box=1379,865,1544,963 size=700x416
2026-12-01 15:18:21 UTC  CROP  P13 P13_c01.jpg scan_box=837,977,1107,1069 size=700x239
2026-12-01 15:18:21 UTC  CROP  P14 P14_c01.jpg scan_box=422,1072,628,1162 size=700x306
2026-12-01 15:18:21 UTC  CROP  P15 P15_c01.jpg scan_box=599,1064,820,1166 size=700x323
2026-12-01 15:18:21 UTC  CROP  P17 P17_c01.jpg scan_box=386,1126,748,1226 size=700x193
2026-12-01 15:18:21 UTC  CROP  P18 P18_c01.jpg scan_box=696,1141,790,1228 size=700x648
2026-12-01 15:18:21 UTC  CROP  P19 P19_c01.jpg scan_box=820,1128,1142,1228 size=700x217
2026-12-01 15:18:21 UTC  CROP  P20 P20_c01.jpg scan_box=316,1225,653,1347 size=700x253
2026-12-01 15:18:21 UTC  CROP  P21 P21_c01.jpg scan_box=705,1225,943,1327 size=700x300
2026-12-01 15:18:21 UTC  CROP  P22 P22_c01.jpg scan_box=936,1223,1182,1333 size=700x313
2026-12-01 15:18:21 UTC  CROP  P23 P23_c01.jpg scan_box=1191,1220,1468,1324 size=700x263
2026-12-01 15:18:35 UTC  CROP  P24 P24_c01.jpg scan_box=381,1433,451,1498 size=700x650
2026-12-01 15:18:35 UTC  CROP  P25 P25_c01.jpg scan_box=529,1432,596,1493 size=700x637
2026-12-01 15:18:35 UTC  CROP  P26 P26_c01.jpg scan_box=626,1429,698,1502 size=690x700
2026-12-01 15:18:35 UTC  CROP  P27 P27_c01.jpg scan_box=724,1417,798,1493 size=682x700
2026-12-01 15:18:35 UTC  CROP  P28 P28_c01.jpg scan_box=860,1413,929,1491 size=619x700
2026-12-01 15:18:35 UTC  CROP  P29 P29_c01.jpg scan_box=964,1409,1049,1485 size=700x626
2026-12-01 15:18:35 UTC  CROP  P30 P30_c01.jpg scan_box=209,1491,642,1692 size=700x325
2026-12-01 15:18:36 UTC  CROP  P30 P30_c02.jpg scan_box=635,1483,962,1689 size=700x441
2026-12-01 15:18:36 UTC  CROP  P30 P30_c03.jpg scan_box=966,1480,1474,1702 size=700x306
2026-12-01 15:18:36 UTC  CROP  P31 P31_c01.jpg scan_box=227,1728,570,1898 size=700x347
2026-12-01 15:18:36 UTC  CROP  P31 P31_c02.jpg scan_box=564,1720,927,1892 size=700x332
2026-12-01 15:18:36 UTC  CROP  P31 P31_c03.jpg scan_box=960,1725,1222,1881 size=700x417
2026-12-01 15:18:36 UTC  CROP  P33 P33_c01.jpg scan_box=246,2001,622,2207 size=700x384
2026-12-01 15:18:36 UTC  CROP  P33 P33_c02.jpg scan_box=619,2007,961,2199 size=700x393
2026-12-01 15:18:36 UTC  CROP  P34 P34_c01.jpg scan_box=267,2203,654,2359 size=700x282
2026-12-01 15:18:36 UTC  CROP  P34 P34_c02.jpg scan_box=654,2184,981,2362 size=700x381
2026-12-01 15:19:18 UTC  READINGS  places=32 letters=54 seen_sha256=32010882d311c4bffcdae59c582ce77795b9c9b321326c181c1f2c4e8a196a51
2026-12-01 15:19:38 UTC  CROP  P08 P08_c02.jpg scan_box=1160,346,1234,416 size=700x662 on=G01
2026-12-01 15:19:38 UTC  CROP  P09 P09_c02.jpg scan_box=456,447,557,508 size=700x423 on=G01
2026-12-01 15:19:38 UTC  CROP  P11 P11_c03.jpg scan_box=591,697,678,771 size=700x595 on=G02
2026-12-01 15:19:39 UTC  CROP  P11 P11_c04.jpg scan_box=1231,624,1407,700 size=700x302 on=G02
2026-12-01 15:19:39 UTC  CROP  P18 P18_c02.jpg scan_box=683,1130,819,1225 size=700x489 on=G03
2026-12-01 15:19:39 UTC  CROP  P30 P30_c04.jpg scan_box=767,1467,872,1571 size=700x693 on=G04
2026-12-01 15:19:39 UTC  CROP  P30 P30_c05.jpg scan_box=377,1494,635,1563 size=700x187 on=G04
2026-12-01 15:19:39 UTC  CROP  P33 P33_c03.jpg scan_box=413,1997,543,2039 size=700x226 on=G06
2026-12-01 15:19:39 UTC  CROP  P31 P31_c04.jpg scan_box=243,1737,337,1898 size=409x700 on=G05
2026-12-01 15:21:26 UTC  APPLY  places=32 changed=8 page_sha256=82e6fbb30b5eac29accdd61c2a48278eae04390d9ca894d498ce5239ee56cec1 answers_sha256=a775eaca6c06f8b626d6eda97f938634275d043c66d59ddcb0e7b93260e4c54b unknown_commands=0
2026-12-01 15:21:28 UTC  DONE  all conditions hold
2026-12-01 15:34:30 UTC  DONE  all conditions hold
```
