# How the run worked: Q137_13_137_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_13_137_060

Page: cote 137, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 08:59:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 4 |
| SKELETON | 9 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 11 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:50:22 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=34
2026-12-03 08:51:44 UTC  CROP  P01 P01_c01.jpg scan_box=200,42,308,121 size=700x512
2026-12-03 08:51:44 UTC  CROP  P02 P02_c01.jpg scan_box=732,122,1110,200 size=700x144
2026-12-03 08:51:44 UTC  CROP  P03 P03_c01.jpg scan_box=404,217,534,284 size=700x361
2026-12-03 08:51:45 UTC  CROP  P03 P03_c02.jpg scan_box=999,402,1195,465 size=700x225
2026-12-03 08:51:45 UTC  CROP  P06 P06_c01.jpg scan_box=846,652,1092,744 size=700x262
2026-12-03 08:51:46 UTC  CROP  P07 P07_c01.jpg scan_box=219,763,327,844 size=700x525
2026-12-03 08:51:46 UTC  CROP  P08 P08_c01.jpg scan_box=379,767,689,831 size=700x145
2026-12-03 08:51:47 UTC  CROP  P09 P09_c01.jpg scan_box=369,812,813,894 size=700x129
2026-12-03 08:51:47 UTC  CROP  P10 P10_c01.jpg scan_box=1128,762,1358,886 size=700x377
2026-12-03 08:51:48 UTC  CROP  P12 P12_c01.jpg scan_box=524,979,646,1057 size=700x448
2026-12-03 08:51:48 UTC  CROP  P14 P14_c01.jpg scan_box=236,1080,404,1162 size=700x342
2026-12-03 08:51:49 UTC  CROP  P15 P15_c01.jpg scan_box=343,1164,447,1237 size=700x491
2026-12-03 08:51:49 UTC  CROP  P16 P16_c01.jpg scan_box=586,1144,666,1219 size=700x656
2026-12-03 08:51:50 UTC  CROP  P17 P17_c01.jpg scan_box=232,1227,606,1306 size=700x148
2026-12-03 08:51:50 UTC  CROP  P17 P17_c02.jpg scan_box=1161,1127,1402,1184 size=700x166
2026-12-03 08:52:36 UTC  CROP  P12 P12_c02.jpg scan_box=607,992,721,1044 size=700x319
2026-12-03 08:52:37 UTC  CROP  P19 P19_c01.jpg scan_box=1282,1295,1451,1374 size=700x327
2026-12-03 08:52:37 UTC  CROP  P19 P19_c02.jpg scan_box=222,1336,1323,1502 size=700x106
2026-12-03 08:52:38 UTC  CROP  P20 P20_c01.jpg scan_box=897,1436,1019,1495 size=700x339
2026-12-03 08:52:38 UTC  CROP  P21 P21_c01.jpg scan_box=257,1529,333,1605 size=700x700
2026-12-03 08:52:39 UTC  CROP  P22 P22_c01.jpg scan_box=884,1471,1037,1555 size=700x384
2026-12-03 08:52:39 UTC  CROP  P23 P23_c01.jpg scan_box=1078,1451,1330,1539 size=700x244
2026-12-03 08:52:39 UTC  CROP  P23 P23_c02.jpg scan_box=1316,1449,1504,1542 size=700x346
2026-12-03 08:52:40 UTC  CROP  P24 P24_c01.jpg scan_box=1235,1683,1311,1751 size=700x626
2026-12-03 08:52:40 UTC  CROP  P25 P25_c01.jpg scan_box=1303,1683,1369,1750 size=690x700
2026-12-03 08:52:41 UTC  CROP  P26 P26_c01.jpg scan_box=731,1859,835,1935 size=700x512
2026-12-03 08:52:41 UTC  CROP  P27 P27_c01.jpg scan_box=1042,1852,1115,1917 size=700x623
2026-12-03 08:52:41 UTC  CROP  P28 P28_c01.jpg scan_box=515,1952,765,2021 size=700x193
2026-12-03 08:52:42 UTC  CROP  P28 P28_c02.jpg scan_box=825,1931,1098,2003 size=700x185
2026-12-03 08:52:42 UTC  CROP  P29 P29_c01.jpg scan_box=798,1991,990,2057 size=700x241
2026-12-03 08:52:42 UTC  CROP  P30 P30_c01.jpg scan_box=1194,1989,1375,2058 size=700x267
2026-12-03 08:52:43 UTC  CROP  P31 P31_c01.jpg scan_box=576,2120,725,2166 size=700x216
2026-12-03 08:52:43 UTC  CROP  P34 P34_c01.jpg scan_box=1359,2147,1429,2202 size=700x550
2026-12-03 08:52:44 UTC  CROP  P35 P35_c01.jpg scan_box=29,694,244,868 size=700x567 on=page.jpg
2026-12-03 08:52:44 UTC  CROP  P36 P36_c01.jpg scan_box=48,1946,417,2179 size=700x442 on=page.jpg
2026-12-03 08:53:53 UTC  CROP  P09 P09_c02.jpg scan_box=753,727,850,793 size=700x476
2026-12-03 08:53:54 UTC  CROP  P19 P19_c03.jpg scan_box=1116,1304,1310,1390 size=700x310
2026-12-03 08:53:54 UTC  CROP  P35 P35_c02.jpg scan_box=25,694,240,912 size=690x700 on=page.jpg
2026-12-03 08:54:50 UTC  READINGS  places=34 letters=64 seen_sha256=4cc1a4a910e39ed1f9a14e646e72560105a7f0951d88f96c210a01dfc35789e8
2026-12-03 08:56:13 UTC  CROP  P20 P20_c02.jpg scan_box=883,1410,1038,1496 size=700x388
2026-12-03 08:56:13 UTC  CROP  P36 P36_c02.jpg scan_box=234,1997,425,2096 size=700x363 on=G05
2026-12-03 08:57:11 UTC  CROP  X01 X01_c01.jpg scan_box=690,1635,818,1704 size=700x377 on=G04
2026-12-03 08:59:19 UTC  APPLY  places=34 changed=19 page_sha256=ca263dc2947e3b7680ded46becead56acc956d8a3e63b4498fe7b6c4289138e8 answers_sha256=d15e662c82458752e78ff0eeab6a5b133a82ac559ca25d69f5fbb107d19d3b43 unknown_commands=0
2026-12-03 08:59:19 UTC  DONE  all conditions hold
```
