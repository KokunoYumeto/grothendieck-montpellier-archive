# How the run worked: Q118_02_118_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_02_118_015

Page: cote 118, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 52 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 56 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

52 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 15 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 12 |
| STROKE | 24 |

| confidence | places |
|---|---|
| high | 35 |
| low | 4 |
| medium | 13 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 28 |
| kept, on a close-up | 26 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:11 UTC  PLACES  places=52 pictures=7 his=0 placed_by_map=64
2026-12-02 08:40:25 UTC  CROP  P01 P01_c01.jpg scan_box=392,37,618,137 size=700x310
2026-12-02 08:40:25 UTC  CROP  P02 P02_c01.jpg scan_box=1021,56,1449,166 size=700x180
2026-12-02 08:40:25 UTC  CROP  P04 P04_c01.jpg scan_box=825,128,1086,183 size=700x148
2026-12-02 08:40:25 UTC  CROP  P05 P05_c01.jpg scan_box=1347,171,1526,231 size=700x235
2026-12-02 08:40:26 UTC  CROP  P07 P07_c01.jpg scan_box=1522,159,1727,227 size=700x232
2026-12-02 08:40:26 UTC  CROP  P09 P09_c01.jpg scan_box=952,266,1404,338 size=700x112
2026-12-02 08:40:26 UTC  CROP  P11 P11_c01.jpg scan_box=241,322,355,402 size=700x491 on=G02
2026-12-02 08:40:26 UTC  CROP  P12 P12_c01.jpg scan_box=563,325,756,452 size=700x461
2026-12-02 08:40:26 UTC  CROP  P13 P13_c01.jpg scan_box=891,331,1161,516 size=700x480
2026-12-02 08:40:26 UTC  CROP  P13 P13_c02.jpg scan_box=969,427,1368,549 size=700x214
2026-12-02 08:40:27 UTC  CROP  P14 P14_c01.jpg scan_box=1375,320,1596,443 size=700x390
2026-12-02 08:40:27 UTC  CROP  P15 P15_c01.jpg scan_box=546,525,1102,599 size=700x93
2026-12-02 08:40:27 UTC  CROP  P17 P17_c01.jpg scan_box=1434,543,1740,611 size=700x156
2026-12-02 08:40:27 UTC  CROP  P19 P19_c01.jpg scan_box=947,618,1057,691 size=700x465
2026-12-02 08:40:27 UTC  CROP  P20 P20_c01.jpg scan_box=1042,620,1261,684 size=700x205
2026-12-02 08:40:28 UTC  CROP  P21 P21_c01.jpg scan_box=1244,611,1366,679 size=700x390
2026-12-02 08:40:28 UTC  CROP  P22 P22_c01.jpg scan_box=1343,617,1521,683 size=700x260
2026-12-02 08:40:28 UTC  CROP  P24 P24_c01.jpg scan_box=1049,680,1221,747 size=700x273
2026-12-02 08:40:28 UTC  CROP  P27 P27_c01.jpg scan_box=243,695,430,837 size=700x532
2026-12-02 08:40:28 UTC  CROP  P28 P28_c01.jpg scan_box=583,746,786,930 size=700x634
2026-12-02 08:40:28 UTC  CROP  P29 P29_c01.jpg scan_box=988,737,1140,826 size=700x410
2026-12-02 08:52:48 UTC  CROP  P22 P22_c02.jpg scan_box=1476,608,1724,685 size=700x217
2026-12-02 08:52:48 UTC  CROP  P30 P30_c01.jpg scan_box=1379,841,1506,922 size=700x446
2026-12-02 08:52:48 UTC  CROP  P31 P31_c01.jpg scan_box=1485,849,1537,913 size=569x700
2026-12-02 08:52:48 UTC  CROP  P32 P32_c01.jpg scan_box=1527,839,1629,920 size=700x556
2026-12-02 08:52:48 UTC  CROP  P33 P33_c01.jpg scan_box=855,891,1112,983 size=700x251
2026-12-02 08:52:49 UTC  CROP  P34 P34_c01.jpg scan_box=722,962,1082,1081 size=700x231
2026-12-02 08:52:49 UTC  CROP  P35 P35_c01.jpg scan_box=1229,969,1356,1051 size=700x452
2026-12-02 08:52:49 UTC  CROP  P36 P36_c01.jpg scan_box=1485,962,1637,1040 size=700x359
2026-12-02 08:52:49 UTC  CROP  P37 P37_c01.jpg scan_box=1294,1058,1441,1139 size=700x386
2026-12-02 08:52:49 UTC  CROP  P41 P41_c01.jpg scan_box=1508,1245,1691,1323 size=700x298
2026-12-02 08:52:49 UTC  CROP  P42 P42_c01.jpg scan_box=1143,1364,1592,1613 size=700x388
2026-12-02 08:52:50 UTC  CROP  P43 P43_c01.jpg scan_box=1484,1355,1679,1434 size=700x284
2026-12-02 08:52:50 UTC  CROP  P46 P46_c01.jpg scan_box=1078,1587,1411,1690 size=700x217
2026-12-02 08:52:50 UTC  CROP  P48 P48_c01.jpg scan_box=755,1691,988,1774 size=700x249
2026-12-02 08:52:50 UTC  CROP  P52 P52_c01.jpg scan_box=1532,1756,1746,1853 size=700x317
2026-12-02 08:52:50 UTC  CROP  P53 P53_c01.jpg scan_box=261,1889,386,2026 size=639x700
2026-12-02 08:52:50 UTC  CROP  P54 P54_c01.jpg scan_box=1627,1894,1744,1985 size=700x544
2026-12-02 08:52:51 UTC  CROP  P55 P55_c01.jpg scan_box=273,2025,411,2116 size=700x462
2026-12-02 08:52:51 UTC  CROP  P56 P56_c01.jpg scan_box=596,1970,858,2073 size=700x275
2026-12-02 08:52:51 UTC  CROP  P56 P56_c02.jpg scan_box=629,2047,1016,2185 size=700x250
2026-12-02 08:52:51 UTC  CROP  P57 P57_c01.jpg scan_box=1365,2044,1742,2163 size=700x221
2026-12-02 08:52:51 UTC  CROP  P58 P58_c01.jpg scan_box=562,2165,887,2246 size=700x174
2026-12-02 08:52:51 UTC  CROP  P59 P59_c01.jpg scan_box=954,2233,1428,2321 size=700x130
2026-12-02 08:52:52 UTC  CROP  P60 P60_c01.jpg scan_box=264,2306,366,2409 size=693x700
2026-12-02 08:52:52 UTC  CROP  P61 P61_c01.jpg scan_box=638,2277,773,2375 size=700x508
2026-12-02 08:52:52 UTC  CROP  P63 P63_c01.jpg scan_box=859,2277,1001,2362 size=700x419
2026-12-02 08:52:52 UTC  CROP  P64 P64_c01.jpg scan_box=1503,2284,1744,2409 size=700x363
2026-12-02 08:52:52 UTC  CROP  P65 P65_c01.jpg scan_box=15,232,273,604 size=485x700 on=G02
2026-12-02 08:52:52 UTC  CROP  P65 P65_c02.jpg scan_box=20,524,276,888 size=492x700 on=G02
2026-12-02 08:52:52 UTC  CROP  P67 P67_c01.jpg scan_box=275,951,813,1282 size=700x431 on=G04
2026-12-02 08:52:53 UTC  CROP  P67 P67_c02.jpg scan_box=275,1251,862,1562 size=700x371 on=G04
2026-12-02 08:52:53 UTC  CROP  P68 P68_c01.jpg scan_box=132,2114,441,2321 size=700x469 on=G05
2026-12-02 08:53:55 UTC  CROP  P54 P54_c02.jpg scan_box=1656,1847,1744,1927 size=700x636
2026-12-02 08:53:55 UTC  CROP  P36 P36_c02.jpg scan_box=1609,953,1715,1038 size=700x561
2026-12-02 08:53:56 UTC  CROP  P09 P09_c02.jpg scan_box=897,257,1253,337 size=700x157 on=G01
2026-12-02 08:55:39 UTC  READINGS  places=52 letters=100 seen_sha256=487c059b4a0a396e53f9a960c31a5a2a220d2872971c8adddaf9bc57569317cc
2026-12-02 08:57:45 UTC  CROP  P45 P45_c01.jpg scan_box=945,1619,1060,1693 size=700x450
2026-12-02 08:57:45 UTC  CROP  P02 P02_c02.jpg scan_box=1381,66,1486,143 size=700x513
2026-12-02 08:57:45 UTC  CROP  P33 P33_c02.jpg scan_box=1583,838,1730,904 size=700x314 on=G03
2026-12-02 08:57:45 UTC  CROP  P33 P33_c03.jpg scan_box=928,900,1286,969 size=700x135 on=G04
2026-12-02 08:57:45 UTC  CROP  P44 P44_c01.jpg scan_box=809,1153,976,1216 size=700x264
2026-12-02 08:59:34 UTC  CROP  X02 X02_c01.jpg scan_box=177,847,512,973 size=700x263 on=G03
2026-12-02 09:02:04 UTC  APPLY  places=52 changed=27 page_sha256=4183342816805d276ee28fcc86bfe13ff3e8165806c5176182cde221e11f9fc7 answers_sha256=f721a5fd1d3b8019444e9246a7d4e3ade20d7a57f2e41ee24bb5ec25d993b4fe unknown_commands=0
2026-12-02 09:02:04 UTC  DONE  all conditions hold
2026-12-02 09:09:39 UTC  CROP  X03 X03_c01.jpg scan_box=330,328,466,394 size=700x340 on=G02
2026-12-02 09:11:53 UTC  APPLY  places=52 changed=28 page_sha256=36c64a177b5d28872f935bca3b1f3a3d1aea6e155e60e3b098615c95b1c17771 answers_sha256=f721a5fd1d3b8019444e9246a7d4e3ade20d7a57f2e41ee24bb5ec25d993b4fe unknown_commands=0
2026-12-02 09:11:53 UTC  DONE  all conditions hold
2026-12-02 09:24:56 UTC  DONE  all conditions hold
```
