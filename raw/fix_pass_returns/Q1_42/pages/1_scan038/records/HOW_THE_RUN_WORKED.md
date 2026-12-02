# How the run worked: Q1_42_1_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_42_1_038

Page: cote 1, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 46 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

46 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| mine | 9 |
| open | 11 |

| decided by | places |
|---|---|
| HIS | 4 |
| INK | 14 |
| PAGE | 6 |
| PLAIN | 1 |
| SKELETON | 12 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 33 |
| low | 8 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 24 |
| kept, without a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:44 UTC  PLACES  places=46 pictures=6 his=7 placed_by_map=53
2026-12-02 08:56:08 UTC  CROP  P01 P01_c01.jpg scan_box=506,37,765,222 size=700x500
2026-12-02 08:56:08 UTC  CROP  P02 P02_c01.jpg scan_box=360,301,743,397 size=700x175
2026-12-02 08:56:08 UTC  CROP  P05 P05_c01.jpg scan_box=1478,405,1737,575 size=700x459
2026-12-02 08:56:09 UTC  CROP  P06 P06_c01.jpg scan_box=874,519,1098,580 size=700x191
2026-12-02 08:56:09 UTC  CROP  P07 P07_c01.jpg scan_box=1208,526,1336,588 size=700x339
2026-12-02 08:56:09 UTC  CROP  P10 P10_c01.jpg scan_box=1136,579,1411,653 size=700x188
2026-12-02 08:56:09 UTC  CROP  P13 P13_c01.jpg scan_box=656,720,1207,791 size=700x90
2026-12-02 08:56:09 UTC  CROP  P14 P14_c01.jpg scan_box=707,794,997,853 size=700x142
2026-12-02 08:56:09 UTC  CROP  P15 P15_c01.jpg scan_box=1070,846,1420,947 size=700x202
2026-12-02 08:56:10 UTC  CROP  P18 P18_c01.jpg scan_box=795,953,957,1020 size=700x290
2026-12-02 08:56:10 UTC  CROP  P19 P19_c01.jpg scan_box=953,939,1171,1014 size=700x241
2026-12-02 08:56:10 UTC  CROP  P21 P21_c01.jpg scan_box=1586,970,1741,1037 size=700x303
2026-12-02 08:56:10 UTC  CROP  P23 P23_c01.jpg scan_box=901,982,1541,1057 size=700x82
2026-12-02 08:56:10 UTC  CROP  P25 P25_c01.jpg scan_box=937,1028,1253,1100 size=700x159
2026-12-02 08:56:10 UTC  CROP  P26 P26_c01.jpg scan_box=515,1087,762,1174 size=700x247
2026-12-02 08:56:11 UTC  CROP  P27 P27_c01.jpg scan_box=820,1092,1151,1174 size=700x173
2026-12-02 08:56:11 UTC  CROP  P29 P29_c01.jpg scan_box=854,1180,1119,1280 size=700x264
2026-12-02 08:56:11 UTC  CROP  P30 P30_c01.jpg scan_box=986,1248,1336,1346 size=700x196
2026-12-02 08:56:11 UTC  CROP  P32 P32_c01.jpg scan_box=1558,1409,1704,1500 size=700x436
2026-12-02 08:56:11 UTC  CROP  P33 P33_c01.jpg scan_box=801,1490,923,1546 size=700x321
2026-12-02 08:56:11 UTC  CROP  P34 P34_c01.jpg scan_box=428,1652,798,1723 size=700x134
2026-12-02 08:56:12 UTC  CROP  P35 P35_c01.jpg scan_box=1147,1680,1241,1744 size=700x477
2026-12-02 08:56:12 UTC  CROP  P37 P37_c01.jpg scan_box=504,1738,644,1800 size=700x310
2026-12-02 08:56:12 UTC  CROP  P38 P38_c01.jpg scan_box=665,1812,993,1886 size=700x158
2026-12-02 08:56:12 UTC  CROP  P39 P39_c01.jpg scan_box=838,1864,991,1909 size=700x206
2026-12-02 08:56:12 UTC  CROP  P40 P40_c01.jpg scan_box=1249,1879,1342,1932 size=700x399
2026-12-02 08:56:12 UTC  CROP  P41 P41_c01.jpg scan_box=1502,1883,1716,1959 size=700x249
2026-12-02 08:56:13 UTC  CROP  P43 P43_c01.jpg scan_box=934,1922,1118,2017 size=700x361
2026-12-02 08:56:13 UTC  CROP  P44 P44_c01.jpg scan_box=1426,1947,1618,2031 size=700x306
2026-12-02 08:56:13 UTC  CROP  P45 P45_c01.jpg scan_box=434,1980,515,2055 size=700x648
2026-12-02 08:56:13 UTC  CROP  P46 P46_c01.jpg scan_box=885,2097,1298,2179 size=700x139
2026-12-02 08:56:13 UTC  CROP  P47 P47_c01.jpg scan_box=1560,2176,1690,2243 size=700x361
2026-12-02 08:56:13 UTC  CROP  P48 P48_c01.jpg scan_box=691,2237,768,2305 size=700x618
2026-12-02 08:56:14 UTC  CROP  P49 P49_c01.jpg scan_box=417,2297,521,2347 size=700x337
2026-12-02 08:56:14 UTC  CROP  P51 P51_c01.jpg scan_box=1037,2368,1267,2452 size=700x256
2026-12-02 08:56:14 UTC  CROP  P52 P52_c01.jpg scan_box=716,2470,831,2531 size=700x371
2026-12-02 08:56:14 UTC  CROP  P53 P53_c01.jpg scan_box=1426,2484,1521,2550 size=700x486
2026-12-02 08:56:14 UTC  CROP  P56 P56_c01.jpg scan_box=307,1766,539,2104 size=480x700 on=page.jpg
2026-12-02 08:57:35 UTC  CROP  P29 P29_c02.jpg scan_box=1122,1205,1331,1274 size=700x231 on=G04
2026-12-02 08:57:35 UTC  CROP  P14 P14_c02.jpg scan_box=917,790,1149,863 size=700x220 on=G02
2026-12-02 08:57:36 UTC  CROP  P38 P38_c02.jpg scan_box=1259,1822,1724,1916 size=700x142
2026-12-02 08:57:36 UTC  CROP  P43 P43_c02.jpg scan_box=630,1900,748,1962 size=700x368
2026-12-02 08:57:36 UTC  CROP  X01 X01_c01.jpg scan_box=1443,886,1599,948 size=700x278 on=G03
2026-12-02 08:59:41 UTC  READINGS  places=46 letters=90 seen_sha256=0eb71554be8384988a790303a0c79c9b79f93ecc3e81c2daf781a016b8efd532
2026-12-02 09:02:04 UTC  CROP  P10 P10_c02.jpg scan_box=1353,584,1517,668 size=700x359
2026-12-02 09:02:04 UTC  CROP  P21 P21_c02.jpg scan_box=1574,953,1758,1048 size=700x361 on=page.jpg
2026-12-02 09:02:04 UTC  CROP  P41 P41_c02.jpg scan_box=1596,1926,1708,1978 size=700x325
2026-12-02 09:02:04 UTC  CROP  X02 X02_c01.jpg scan_box=630,1347,1256,1408 size=700x68 on=G04
2026-12-02 09:02:04 UTC  CROP  P30 P30_c02.jpg scan_box=977,1267,1163,1330 size=700x237 on=G04
2026-12-02 09:02:05 UTC  CROP  P52 P52_c02.jpg scan_box=437,2453,724,2538 size=700x207
2026-12-02 09:05:30 UTC  CROP  P52 P52_c03.jpg scan_box=551,2460,913,2541 size=700x157
2026-12-02 09:05:30 UTC  CROP  P38 P38_c03.jpg scan_box=416,1798,680,1880 size=700x217
2026-12-02 09:13:35 UTC  APPLY  places=46 changed=14 page_sha256=f7376da985774d3518553d86decea7f4bcaa00ecb260228e428255d37487df45 answers_sha256=7e5ad414919a1c0dcb713f156611b125fbfabbb3d3d00a5f39f47f21ac8cb1ce unknown_commands=0
2026-12-02 09:13:35 UTC  DONE  all conditions hold
2026-12-02 09:14:13 UTC  DONE  all conditions hold
```
