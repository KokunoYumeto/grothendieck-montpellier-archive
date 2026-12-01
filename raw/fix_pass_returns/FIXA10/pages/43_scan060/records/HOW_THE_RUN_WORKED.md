# How the run worked: FIXA10_43_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA10_43_060

Page: cote 43, scan 60. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 54 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 18 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:19:09 UTC  PLACES  places=29 pictures=4 his=0 placed_by_map=0
2026-12-01 10:19:32 UTC  CROP  P01 P01_c01.jpg scan_box=279,100,655,163 size=700x117
2026-12-01 10:19:32 UTC  CROP  P02 P02_c01.jpg scan_box=1336,96,1552,163 size=700x217
2026-12-01 10:19:32 UTC  CROP  P03 P03_c01.jpg scan_box=1433,99,1644,168 size=700x229 on=page.jpg
2026-12-01 10:19:32 UTC  CROP  P04 P04_c01.jpg scan_box=307,257,405,338 size=700x579
2026-12-01 10:19:32 UTC  CROP  P05 P05_c01.jpg scan_box=964,232,1054,300 size=700x529
2026-12-01 10:19:32 UTC  CROP  P06 P06_c01.jpg scan_box=694,305,1071,373 size=700x126
2026-12-01 10:19:32 UTC  CROP  P06 P06_c02.jpg scan_box=1069,306,1508,380 size=700x118
2026-12-01 10:19:32 UTC  CROP  P07 P07_c01.jpg scan_box=1263,358,1352,422 size=700x503
2026-12-01 10:19:32 UTC  CROP  P08 P08_c01.jpg scan_box=1387,353,1552,420 size=700x284
2026-12-01 10:19:33 UTC  CROP  P09 P09_c01.jpg scan_box=1312,455,1437,516 size=700x342
2026-12-01 10:19:33 UTC  CROP  P10 P10_c01.jpg scan_box=1467,435,1579,509 size=700x462
2026-12-01 10:19:50 UTC  CROP  P11 P11_c01.jpg scan_box=309,534,455,626 size=700x441 on=page.jpg
2026-12-01 10:19:50 UTC  CROP  P12 P12_c01.jpg scan_box=997,523,1174,615 size=700x364 on=page.jpg
2026-12-01 10:19:50 UTC  CROP  P13 P13_c01.jpg scan_box=672,588,826,691 size=700x468 on=page.jpg
2026-12-01 10:19:51 UTC  CROP  P14 P14_c01.jpg scan_box=1437,595,1614,703 size=700x427 on=page.jpg
2026-12-01 10:19:51 UTC  CROP  P15 P15_c01.jpg scan_box=325,698,696,794 size=700x181 on=page.jpg
2026-12-01 10:19:51 UTC  CROP  P16 P16_c01.jpg scan_box=454,798,641,857 size=700x221 on=G02
2026-12-01 10:19:51 UTC  CROP  P16 P16_c02.jpg scan_box=580,850,680,1006 size=449x700 on=G02
2026-12-01 10:19:51 UTC  CROP  P16 P16_c03.jpg scan_box=675,798,984,881 size=700x188 on=G02
2026-12-01 10:19:51 UTC  CROP  P16 P16_c04.jpg scan_box=1084,800,1229,928 size=700x618 on=G02
2026-12-01 10:19:51 UTC  CROP  P16 P16_c05.jpg scan_box=1228,800,1433,881 size=700x277 on=G02
2026-12-01 10:19:51 UTC  CROP  P17 P17_c01.jpg scan_box=1351,1034,1567,1133 size=700x321 on=G03
2026-12-01 10:20:04 UTC  CROP  P18 P18_c01.jpg scan_box=515,1165,614,1237 size=700x509 on=G03
2026-12-01 10:20:04 UTC  CROP  P19 P19_c01.jpg scan_box=673,1177,1041,1283 size=700x202 on=G03
2026-12-01 10:20:04 UTC  CROP  P19 P19_c02.jpg scan_box=1041,1178,1493,1297 size=700x184 on=G03
2026-12-01 10:20:04 UTC  CROP  P19 P19_c03.jpg scan_box=352,1290,763,1384 size=700x160 on=G03
2026-12-01 10:20:05 UTC  CROP  P19 P19_c04.jpg scan_box=713,1294,1170,1381 size=700x133 on=G03
2026-12-01 10:20:05 UTC  CROP  P19 P19_c05.jpg scan_box=1194,1305,1641,1379 size=700x116 on=G03
2026-12-01 10:20:05 UTC  CROP  P20 P20_c01.jpg scan_box=364,1410,552,1486 size=700x283
2026-12-01 10:20:05 UTC  CROP  P21 P21_c01.jpg scan_box=772,1474,1208,1558 size=700x135 on=page.jpg
2026-12-01 10:20:05 UTC  CROP  P22 P22_c01.jpg scan_box=611,1573,925,1841 size=700x597 on=page.jpg
2026-12-01 10:20:05 UTC  CROP  P23 P23_c01.jpg scan_box=1300,1634,1522,1757 size=700x388 on=page.jpg
2026-12-01 10:20:05 UTC  CROP  P24 P24_c01.jpg scan_box=273,1902,589,1983 size=700x179
2026-12-01 10:22:24 UTC  CROP  P25 P25_c01.jpg scan_box=817,1837,1095,1922 size=700x214
2026-12-01 10:22:24 UTC  CROP  P25 P25_c02.jpg scan_box=762,1956,960,2033 size=700x272
2026-12-01 10:22:24 UTC  CROP  P25 P25_c03.jpg scan_box=921,1897,1028,1973 size=700x497
2026-12-01 10:22:24 UTC  CROP  P25 P25_c04.jpg scan_box=1070,1983,1205,2056 size=700x379
2026-12-01 10:22:24 UTC  CROP  P25 P25_c05.jpg scan_box=911,2006,1101,2123 size=700x431
2026-12-01 10:22:32 UTC  CROP  P26 P26_c01.jpg scan_box=1091,1872,1261,2030 size=700x651
2026-12-01 10:22:32 UTC  CROP  P26 P26_c02.jpg scan_box=1277,1882,1468,2040 size=700x579 on=page.jpg
2026-12-01 10:22:32 UTC  CROP  P27 P27_c01.jpg scan_box=1296,2028,1438,2108 size=700x394 on=page.jpg
2026-12-01 10:22:32 UTC  CROP  P28 P28_c01.jpg scan_box=1353,2020,1598,2112 size=700x263 on=page.jpg
2026-12-01 10:22:39 UTC  CROP  P29 P29_c01.jpg scan_box=564,18,963,92 size=700x130 on=G01
2026-12-01 10:22:39 UTC  CROP  P29 P29_c02.jpg scan_box=949,9,1304,98 size=700x175 on=G01
2026-12-01 10:22:39 UTC  CROP  P29 P29_c03.jpg scan_box=1294,19,1622,97 size=700x166 on=G01
2026-12-01 10:22:55 UTC  CROP  P29 P29_c04.jpg scan_box=531,15,1029,95 size=700x112 on=page.jpg
2026-12-01 10:22:55 UTC  CROP  P29 P29_c05.jpg scan_box=898,34,1629,134 size=700x96 on=page.jpg
2026-12-01 10:22:55 UTC  CROP  P03 P03_c02.jpg scan_box=1481,103,1589,157 size=700x350 on=G01
2026-12-01 10:23:10 UTC  CROP  P03 P03_c03.jpg scan_box=1564,111,1630,164 size=700x562 on=G01
2026-12-01 10:23:10 UTC  CROP  P09 P09_c02.jpg scan_box=1312,455,1437,504 size=700x274 on=G01
2026-12-01 10:23:10 UTC  CROP  P29 P29_c06.jpg scan_box=756,76,1115,124 size=700x94 on=G01
2026-12-01 10:23:10 UTC  CROP  P29 P29_c07.jpg scan_box=1109,73,1464,125 size=700x103 on=G01
2026-12-01 10:23:10 UTC  CROP  P29 P29_c08.jpg scan_box=1431,70,1633,132 size=700x215 on=G01
2026-12-01 10:23:10 UTC  CROP  P28 P28_c02.jpg scan_box=1223,2051,1518,2131 size=700x190 on=page.jpg
2026-12-01 10:23:52 UTC  READINGS  places=29 letters=47 seen_sha256=998cf6700488ddf2dc2a7988c523618f2ec55c2e080ed10c43c5d88535306c31
2026-12-01 10:24:16 UTC  CROP  P16 P16_c06.jpg scan_box=1179,785,1287,858 size=700x473 on=G02
2026-12-01 10:24:16 UTC  CROP  P06 P06_c03.jpg scan_box=1272,307,1489,370 size=700x203 on=G01
2026-12-01 10:24:16 UTC  CROP  P22 P22_c02.jpg scan_box=611,1692,826,1810 size=700x384 on=page.jpg
2026-12-01 10:24:16 UTC  CROP  P25 P25_c06.jpg scan_box=925,2016,1059,2120 size=700x543 on=page.jpg
2026-12-01 10:24:16 UTC  CROP  P20 P20_c02.jpg scan_box=210,1443,551,1493 size=700x103 on=page.jpg
2026-12-01 10:25:23 UTC  APPLY  places=29 changed=17 page_sha256=cf77ec96cc287a3d185b8ed9ee710666919e9f3fc3c1a9edc9c943c2f90d3484 answers_sha256=18fd46d3fa2e9705d9c44a38a0db9bc107af42bb1d27f3471165f2c221060b2e unknown_commands=0
2026-12-01 10:25:33 UTC  DONE  all conditions hold
2026-12-01 10:52:38 UTC  DONE  all conditions hold
```
