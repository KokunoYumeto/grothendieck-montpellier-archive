# How the run worked: P79_22_79_229

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_22_79_229

Page: cote 79, scan 229. Written by tools/done.py from out/progress.log, 2026-12-02 08:38:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 21 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:40:04 UTC  PLACES  places=30 pictures=7 his=0 placed_by_map=35
2026-12-01 18:41:16 UTC  CROP  P02 P02_c01.jpg scan_box=599,177,874,270 size=700x237
2026-12-01 18:41:17 UTC  CROP  P02 P02_c02.jpg scan_box=960,177,1337,273 size=700x178
2026-12-01 18:41:17 UTC  CROP  P03 P03_c01.jpg scan_box=437,355,520,403 size=700x405
2026-12-01 18:41:18 UTC  CROP  P04 P04_c01.jpg scan_box=677,390,1130,492 size=700x158
2026-12-01 18:41:18 UTC  CROP  P05 P05_c01.jpg scan_box=831,493,1096,567 size=700x195
2026-12-01 18:41:18 UTC  CROP  P06 P06_c01.jpg scan_box=1221,508,1302,556 size=700x415
2026-12-01 18:41:19 UTC  CROP  P07 P07_c01.jpg scan_box=1588,484,1664,563 size=673x700
2026-12-01 18:41:19 UTC  CROP  P08 P08_c01.jpg scan_box=284,601,730,672 size=700x111
2026-12-01 18:41:20 UTC  CROP  P09 P09_c01.jpg scan_box=590,564,795,636 size=700x246
2026-12-01 18:41:21 UTC  CROP  P11 P11_c01.jpg scan_box=1450,580,1634,658 size=700x297
2026-12-01 18:41:22 UTC  CROP  P15 P15_c01.jpg scan_box=562,967,884,1054 size=700x189
2026-12-01 18:41:23 UTC  CROP  P16 P16_c01.jpg scan_box=348,1056,765,1153 size=700x163
2026-12-01 18:41:23 UTC  CROP  P17 P17_c01.jpg scan_box=839,1041,1171,1110 size=700x145
2026-12-01 18:41:24 UTC  CROP  P18 P18_c01.jpg scan_box=654,1196,1104,1291 size=700x148
2026-12-01 18:41:24 UTC  CROP  P19 P19_c01.jpg scan_box=1275,1231,1539,1328 size=700x257
2026-12-01 18:41:24 UTC  CROP  P19 P19_c02.jpg scan_box=701,1323,1207,1483 size=700x221
2026-12-01 18:41:25 UTC  CROP  P19 P19_c03.jpg scan_box=271,1424,751,1593 size=700x246
2026-12-01 18:41:25 UTC  CROP  P20 P20_c01.jpg scan_box=380,1557,616,1642 size=700x252
2026-12-01 18:41:26 UTC  CROP  P22 P22_c01.jpg scan_box=497,1550,779,1644 size=700x233
2026-12-01 18:41:26 UTC  CROP  P23 P23_c01.jpg scan_box=1087,1493,1320,1573 size=700x240
2026-12-01 18:41:27 UTC  CROP  P24 P24_c01.jpg scan_box=496,1732,690,1834 size=700x368
2026-12-01 18:41:27 UTC  CROP  P25 P25_c01.jpg scan_box=737,1791,947,1959 size=700x560
2026-12-01 18:41:27 UTC  CROP  P26 P26_c01.jpg scan_box=273,1985,414,2052 size=700x333
2026-12-01 18:41:28 UTC  CROP  P27 P27_c01.jpg scan_box=698,1942,896,2026 size=700x297
2026-12-01 18:41:28 UTC  CROP  P28 P28_c01.jpg scan_box=1155,1882,1430,1973 size=700x232
2026-12-01 18:41:29 UTC  CROP  P29 P29_c01.jpg scan_box=285,2044,477,2107 size=700x230
2026-12-01 18:41:30 UTC  CROP  P30 P30_c01.jpg scan_box=630,1968,1114,2075 size=700x155
2026-12-01 18:41:31 UTC  CROP  P31 P31_c01.jpg scan_box=1517,1898,1653,2004 size=700x546
2026-12-01 18:41:32 UTC  CROP  P32 P32_c01.jpg scan_box=558,2121,943,2218 size=700x176
2026-12-01 18:41:33 UTC  CROP  P32 P32_c02.jpg scan_box=1210,2080,1526,2170 size=700x199
2026-12-01 18:41:33 UTC  CROP  P33 P33_c01.jpg scan_box=564,2268,738,2338 size=700x282
2026-12-01 18:41:34 UTC  CROP  P34 P34_c01.jpg scan_box=802,2252,1018,2320 size=700x220
2026-12-01 18:41:34 UTC  CROP  P35 P35_c01.jpg scan_box=1027,2241,1238,2319 size=700x259
2026-12-01 18:41:35 UTC  CROP  P36 P36_c01.jpg scan_box=7,1443,291,1819 size=529x700 on=page.jpg
2026-12-01 18:42:57 UTC  CROP  P19 P19_c04.jpg scan_box=1020,1370,1590,1465 size=700x117
2026-12-01 18:43:00 UTC  CROP  P32 P32_c03.jpg scan_box=704,2192,1222,2271 size=700x107
2026-12-01 18:43:02 UTC  CROP  P22 P22_c02.jpg scan_box=552,1569,618,1636 size=690x700
2026-12-01 18:43:05 UTC  CROP  P02 P02_c03.jpg scan_box=875,24,965,79 size=700x428
2026-12-02 08:05:14 UTC  READINGS  places=30 letters=60 seen_sha256=14516e9994587ecc7d2fb6804247c60c3d0e2d761c594db678143d14f61511c6
2026-12-02 08:08:28 UTC  APPLY  places=30 changed=9 page_sha256=25398e19da0739ab7c790809bd2053a3cbec6bf47e89ef4ed4291ff60ba09bc9 answers_sha256=c5d4b2c98ea52466e55155662f5c27f951c84add2fc31882f650e424e0a70bbf unknown_commands=0
2026-12-02 08:08:28 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:11:31 UTC  CROP  X01 X01_c01.jpg scan_box=578,569,825,692 size=700x349 on=G02
2026-12-02 08:12:01 UTC  PLACES  places=30 pictures=7 his=0 placed_by_map=35
2026-12-02 08:12:19 UTC  APPLY  places=30 changed=9 page_sha256=25398e19da0739ab7c790809bd2053a3cbec6bf47e89ef4ed4291ff60ba09bc9 answers_sha256=c5d4b2c98ea52466e55155662f5c27f951c84add2fc31882f650e424e0a70bbf unknown_commands=0
2026-12-02 08:12:19 UTC  DONE  all conditions hold
2026-12-02 08:35:01 UTC  READINGS  places=30 letters=60 seen_sha256=adfeacbd60fd4d5c11710a0fac9b2b86c2793e8b90ae7ed0a4a206f9c7cddec1
2026-12-02 08:35:01 UTC  APPLY  places=30 changed=9 page_sha256=25398e19da0739ab7c790809bd2053a3cbec6bf47e89ef4ed4291ff60ba09bc9 answers_sha256=cd2e3dbf757f36306c17e8eb846f3068073c0121cc23119213d90c44d7ee2a96 unknown_commands=0
2026-12-02 08:35:01 UTC  DONE  all conditions hold
2026-12-02 08:38:30 UTC  APPLY  places=30 changed=9 page_sha256=25398e19da0739ab7c790809bd2053a3cbec6bf47e89ef4ed4291ff60ba09bc9 answers_sha256=86250d57d0d50c66d111c5265fcf876c6404c3abb882d8ca6962b0b36a8df007 unknown_commands=0
2026-12-02 08:38:30 UTC  DONE  all conditions hold
```
