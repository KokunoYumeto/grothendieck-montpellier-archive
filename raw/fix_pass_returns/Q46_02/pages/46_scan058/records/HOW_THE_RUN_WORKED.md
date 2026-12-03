# How the run worked: Q46_02_46_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_02_46_058

Page: cote 46, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 11:54:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 15 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 12 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 21 |
| low | 5 |
| medium | 13 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:44:43 UTC  PLACES  places=39 pictures=5 his=0 placed_by_map=46
2026-12-03 11:46:23 UTC  CROP  P01 P01_c01.jpg scan_box=247,159,732,239 size=700x115
2026-12-03 11:46:23 UTC  CROP  P03 P03_c01.jpg scan_box=1070,141,1220,202 size=700x285
2026-12-03 11:46:23 UTC  CROP  P03 P03_c02.jpg scan_box=1339,140,1481,206 size=700x325
2026-12-03 11:46:23 UTC  CROP  P04 P04_c01.jpg scan_box=1483,170,1642,247 size=700x339
2026-12-03 11:46:24 UTC  CROP  P05 P05_c01.jpg scan_box=285,239,598,329 size=700x201
2026-12-03 11:46:24 UTC  CROP  P07 P07_c01.jpg scan_box=1621,204,1816,295 size=700x327
2026-12-03 11:46:24 UTC  CROP  P08 P08_c01.jpg scan_box=278,338,430,406 size=700x313
2026-12-03 11:46:24 UTC  CROP  P11 P11_c01.jpg scan_box=272,430,639,525 size=700x181
2026-12-03 11:46:24 UTC  CROP  P13 P13_c01.jpg scan_box=1263,434,1443,513 size=700x307
2026-12-03 11:46:25 UTC  CROP  P14 P14_c01.jpg scan_box=1450,409,1819,526 size=700x222
2026-12-03 11:46:25 UTC  CROP  P14 P14_c02.jpg scan_box=1123,487,1813,561 size=700x75
2026-12-03 11:46:25 UTC  CROP  P15 P15_c01.jpg scan_box=699,540,813,601 size=700x375
2026-12-03 11:46:25 UTC  CROP  P16 P16_c01.jpg scan_box=1024,522,1195,585 size=700x258
2026-12-03 11:46:25 UTC  CROP  P17 P17_c01.jpg scan_box=1237,539,1696,601 size=700x95
2026-12-03 11:46:26 UTC  CROP  P18 P18_c01.jpg scan_box=543,611,713,707 size=700x395
2026-12-03 11:46:26 UTC  CROP  P19 P19_c01.jpg scan_box=712,624,803,692 size=700x523
2026-12-03 11:46:26 UTC  CROP  P20 P20_c01.jpg scan_box=1073,625,1146,699 size=691x700
2026-12-03 11:46:26 UTC  CROP  P22 P22_c01.jpg scan_box=1241,721,1426,787 size=700x250
2026-12-03 11:46:27 UTC  CROP  P23 P23_c01.jpg scan_box=927,772,1703,879 size=700x97
2026-12-03 11:46:53 UTC  CROP  P24 P24_c01.jpg scan_box=1437,905,1573,969 size=700x329
2026-12-03 11:46:53 UTC  CROP  P26 P26_c01.jpg scan_box=986,1001,1109,1074 size=700x415
2026-12-03 11:46:54 UTC  CROP  P27 P27_c01.jpg scan_box=1701,1077,1823,1179 size=700x585
2026-12-03 11:46:55 UTC  CROP  P27 P27_c02.jpg scan_box=1275,1063,1546,1172 size=700x282
2026-12-03 11:46:55 UTC  CROP  P28 P28_c01.jpg scan_box=381,1180,734,1264 size=700x167
2026-12-03 11:46:55 UTC  CROP  P29 P29_c01.jpg scan_box=733,1180,983,1256 size=700x213
2026-12-03 11:46:55 UTC  CROP  P30 P30_c01.jpg scan_box=1460,1182,1774,1264 size=700x183
2026-12-03 11:46:56 UTC  CROP  P31 P31_c01.jpg scan_box=1276,1276,1416,1360 size=700x420
2026-12-03 11:46:56 UTC  CROP  P32 P32_c01.jpg scan_box=1579,1273,1806,1362 size=700x274
2026-12-03 11:46:56 UTC  CROP  P33 P33_c01.jpg scan_box=1644,1367,1798,1446 size=700x359 on=G04
2026-12-03 11:46:56 UTC  CROP  P34 P34_c01.jpg scan_box=532,1454,661,1535 size=700x440
2026-12-03 11:46:56 UTC  CROP  P35 P35_c01.jpg scan_box=1182,1461,1448,1532 size=700x187
2026-12-03 11:46:57 UTC  CROP  P36 P36_c01.jpg scan_box=371,1564,754,1641 size=700x141
2026-12-03 11:46:57 UTC  CROP  P38 P38_c01.jpg scan_box=849,1663,965,1723 size=700x362
2026-12-03 11:46:57 UTC  CROP  P39 P39_c01.jpg scan_box=1433,1640,1811,1731 size=700x169
2026-12-03 11:46:57 UTC  CROP  P40 P40_c01.jpg scan_box=500,1745,671,1839 size=700x385
2026-12-03 11:46:57 UTC  CROP  P41 P41_c01.jpg scan_box=916,1744,1154,1821 size=700x226
2026-12-03 11:46:57 UTC  CROP  P42 P42_c01.jpg scan_box=390,1846,706,1922 size=700x168
2026-12-03 11:46:58 UTC  CROP  P44 P44_c01.jpg scan_box=1000,1993,1268,2086 size=700x243
2026-12-03 11:46:58 UTC  CROP  P44 P44_c02.jpg scan_box=1275,1996,1420,2102 size=700x512
2026-12-03 11:46:58 UTC  CROP  P45 P45_c01.jpg scan_box=1146,2147,1372,2205 size=700x180
2026-12-03 11:46:58 UTC  CROP  P46 P46_c01.jpg scan_box=1608,2037,1748,2088 size=700x255
2026-12-03 11:46:58 UTC  CROP  P47 P47_c01.jpg scan_box=73,471,176,539 size=700x462 on=G01
2026-12-03 11:46:58 UTC  CROP  P48 P48_c01.jpg scan_box=28,2164,198,2213 size=700x202 on=page.jpg
2026-12-03 11:49:12 UTC  READINGS  places=39 letters=70 seen_sha256=85850254cf876c39cfa7b069980fe41924b70c58aa768c91867d1b4b2ad9ca20
2026-12-03 11:54:27 UTC  APPLY  places=39 changed=25 page_sha256=561a4a262cf9a995ebe73aa00ddf90453e7bc1ee0cde3105e132b58512978119 answers_sha256=6fbf56771366c059ed20d269f8dbc0e7968b305a8fdae15d83844d5cdb3a9e00 unknown_commands=0
2026-12-03 11:54:27 UTC  DONE  all conditions hold
```
