# How the run worked: FIXA82_77_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA82_77_084

Page: cote 77, scan 84. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 52 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 26 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:05:51 UTC  PLACES  places=46 pictures=5 his=0 placed_by_map=0
2026-12-01 11:06:31 UTC  CROP  P01 P01_c01.jpg scan_box=498,35,786,152 size=700x284 on=page.jpg
2026-12-01 11:06:31 UTC  CROP  P01 P01_c02.jpg scan_box=834,43,1181,140 size=700x196 on=page.jpg
2026-12-01 11:06:31 UTC  CROP  P02 P02_c01.jpg scan_box=502,207,1145,351 size=700x157 on=page.jpg
2026-12-01 11:06:31 UTC  CROP  P03 P03_c01.jpg scan_box=1208,397,1316,458 size=700x395
2026-12-01 11:06:31 UTC  CROP  P04 P04_c01.jpg scan_box=1428,391,1553,456 size=700x364
2026-12-01 11:06:31 UTC  CROP  P06 P06_c01.jpg scan_box=690,456,794,537 size=700x545
2026-12-01 11:06:31 UTC  CROP  P07 P07_c01.jpg scan_box=874,461,1191,538 size=700x170
2026-12-01 11:06:32 UTC  CROP  P07 P07_c02.jpg scan_box=1242,465,1581,544 size=700x163
2026-12-01 11:06:32 UTC  CROP  P09 P09_c01.jpg scan_box=768,669,854,747 size=700x635
2026-12-01 11:06:32 UTC  CROP  P11 P11_c01.jpg scan_box=95,634,519,1041 size=700x672 on=page.jpg
2026-12-01 11:06:32 UTC  CROP  P12 P12_c01.jpg scan_box=630,833,1177,969 size=700x174 on=page.jpg
2026-12-01 11:06:32 UTC  CROP  P13 P13_c01.jpg scan_box=462,1161,720,1243 size=700x222
2026-12-01 11:06:32 UTC  CROP  P14 P14_c01.jpg scan_box=985,1117,1406,1198 size=700x135
2026-12-01 11:06:32 UTC  CROP  P15 P15_c01.jpg scan_box=1148,1170,1243,1241 size=700x523
2026-12-01 11:06:32 UTC  CROP  P17 P17_c01.jpg scan_box=217,1292,493,1384 size=700x233
2026-12-01 11:06:32 UTC  CROP  P18 P18_c01.jpg scan_box=647,1292,858,1365 size=700x242
2026-12-01 11:06:32 UTC  CROP  P19 P19_c01.jpg scan_box=1219,1278,1323,1341 size=700x424
2026-12-01 11:06:32 UTC  CROP  P20 P20_c01.jpg scan_box=1378,1263,1491,1339 size=700x471
2026-12-01 11:06:32 UTC  CROP  P21 P21_c01.jpg scan_box=327,1399,470,1483 size=700x411
2026-12-01 11:06:32 UTC  CROP  P21 P21_c02.jpg scan_box=462,1350,731,1417 size=700x174
2026-12-01 11:06:54 UTC  CROP  P22 P22_c01.jpg scan_box=709,1381,818,1467 size=700x552
2026-12-01 11:06:54 UTC  CROP  P23 P23_c01.jpg scan_box=1168,1368,1529,1452 size=700x163
2026-12-01 11:06:54 UTC  CROP  P24 P24_c01.jpg scan_box=239,1485,726,1563 size=700x112
2026-12-01 11:06:54 UTC  CROP  P25 P25_c01.jpg scan_box=1320,1448,1516,1523 size=700x268
2026-12-01 11:06:54 UTC  CROP  P26 P26_c01.jpg scan_box=250,1554,795,1679 size=700x161
2026-12-01 11:06:54 UTC  CROP  P27 P27_c01.jpg scan_box=618,1675,715,1745 size=700x505
2026-12-01 11:06:54 UTC  CROP  P28 P28_c01.jpg scan_box=243,1771,456,1852 size=700x266
2026-12-01 11:06:54 UTC  CROP  P29 P29_c01.jpg scan_box=470,1832,965,1920 size=700x124
2026-12-01 11:06:54 UTC  CROP  P31 P31_c01.jpg scan_box=1143,1850,1267,1934 size=700x474
2026-12-01 11:06:54 UTC  CROP  P33 P33_c01.jpg scan_box=821,1955,940,2038 size=700x488
2026-12-01 11:06:54 UTC  CROP  P33 P33_c02.jpg scan_box=1076,1945,1249,2024 size=700x320
2026-12-01 11:06:54 UTC  CROP  P35 P35_c01.jpg scan_box=277,2064,644,2143 size=700x151
2026-12-01 11:06:54 UTC  CROP  P36 P36_c01.jpg scan_box=718,2039,1028,2139 size=700x226
2026-12-01 11:06:54 UTC  CROP  P37 P37_c01.jpg scan_box=450,2139,545,2222 size=700x612
2026-12-01 11:06:54 UTC  CROP  P38 P38_c01.jpg scan_box=558,2160,642,2235 size=700x625
2026-12-01 11:06:54 UTC  CROP  P39 P39_c01.jpg scan_box=1228,2117,1445,2216 size=700x319
2026-12-01 11:06:54 UTC  CROP  P40 P40_c01.jpg scan_box=278,2208,397,2297 size=700x524
2026-12-01 11:06:54 UTC  CROP  P42 P42_c01.jpg scan_box=1062,2183,1173,2282 size=700x624
2026-12-01 11:06:54 UTC  CROP  P44 P44_c01.jpg scan_box=1391,2199,1662,2287 size=700x227
2026-12-01 11:06:54 UTC  CROP  P45 P45_c01.jpg scan_box=19,1555,267,1787 size=700x655 on=page.jpg
2026-12-01 11:06:54 UTC  CROP  P46 P46_c01.jpg scan_box=15,2189,615,2345 size=700x182 on=page.jpg
2026-12-01 11:06:54 UTC  CROP  P46 P46_c02.jpg scan_box=582,2229,830,2345 size=700x327 on=page.jpg
2026-12-01 11:07:35 UTC  CROP  P45 P45_c02.jpg scan_box=7,1563,287,1874 size=630x700 on=page.jpg
2026-12-01 11:07:35 UTC  CROP  P46 P46_c03.jpg scan_box=7,2129,543,2309 size=700x235 on=page.jpg
2026-12-01 11:07:35 UTC  CROP  P46 P46_c04.jpg scan_box=67,2281,559,2353 size=700x102 on=page.jpg
2026-12-01 11:07:35 UTC  CROP  P07 P07_c03.jpg scan_box=1017,462,1628,598 size=700x156 on=page.jpg
2026-12-01 11:07:35 UTC  CROP  P23 P23_c02.jpg scan_box=1364,1344,1660,1436 size=700x218 on=page.jpg
2026-12-01 11:07:35 UTC  CROP  P16 P16_c01.jpg scan_box=1428,1166,1573,1237 size=700x343 on=G03
2026-12-01 11:07:36 UTC  CROP  P01 P01_c03.jpg scan_box=343,43,508,137 size=700x399 on=G01
2026-12-01 11:07:36 UTC  CROP  P11 P11_c02.jpg scan_box=175,905,515,1097 size=700x395 on=page.jpg
2026-12-01 11:07:36 UTC  CROP  P41 P41_c01.jpg scan_box=845,2188,1032,2275 size=700x326
2026-12-01 11:07:36 UTC  CROP  P01 P01_c04.jpg scan_box=1254,53,1512,138 size=700x231 on=G01
2026-12-01 11:08:56 UTC  READINGS  places=46 letters=81 seen_sha256=5e1d444aae360d3a9113420b497a967a6cf6b12f4efe48ee2fcff1d7ea3ddabe
2026-12-01 11:10:10 UTC  CROP  P11 P11_c03.jpg scan_box=367,929,507,1009 size=700x400 on=page.jpg
2026-12-01 11:10:10 UTC  CROP  P18 P18_c02.jpg scan_box=647,1279,866,1361 size=700x262 on=G03
2026-12-01 11:10:10 UTC  CROP  P28 P28_c02.jpg scan_box=259,1742,443,1858 size=700x441 on=page.jpg
2026-12-01 11:10:10 UTC  CROP  P45 P45_c03.jpg scan_box=27,1651,235,1791 size=700x471 on=page.jpg
2026-12-01 11:10:10 UTC  CROP  P46 P46_c05.jpg scan_box=51,2293,467,2349 size=700x94 on=page.jpg
2026-12-01 15:06:17 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=33
2026-12-01 15:07:08 UTC  READINGS  places=36 letters=63 seen_sha256=99fd36b937c3ea42e16d4a861cd1b39acb5df49a6baa63cd0d0f978de5a7c39a
2026-12-01 15:07:28 UTC  CROP  P42 P42_c02.jpg scan_box=1066,2190,1174,2280 size=700x583
2026-12-01 15:07:28 UTC  CROP  P44 P44_c02.jpg scan_box=1564,2209,1663,2266 size=700x403
2026-12-01 15:07:28 UTC  CROP  P24 P24_c02.jpg scan_box=236,1500,338,1562 size=700x425 on=G04
2026-12-01 15:07:28 UTC  CROP  P46 P46_c06.jpg scan_box=419,2289,794,2349 size=700x112 on=page.jpg
2026-12-01 15:09:04 UTC  APPLY  places=36 changed=9 page_sha256=1719d121fb7c1fe4d32f23af64e83fbfa3c86dfae98ec73e021d974920cc4425 answers_sha256=5b39560fde197f1547a7233af30e3e039a84c57babebf5a7758bec5d1e4f8355 unknown_commands=0
2026-12-01 15:09:05 UTC  DONE  all conditions hold
2026-12-01 15:39:20 UTC  DONE  all conditions hold
```
