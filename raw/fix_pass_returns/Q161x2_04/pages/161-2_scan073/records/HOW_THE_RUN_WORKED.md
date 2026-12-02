# How the run worked: Q161x2_04_161-2_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_04_161-2_073

Page: cote 161-2, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 6 |
| SKELETON | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 16 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 27 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:05 UTC  PLACES  places=36 pictures=8 his=0 placed_by_map=44
2026-12-02 08:33:51 UTC  CROP  P03 P03_c01.jpg scan_box=173,309,522,375 size=700x132
2026-12-02 08:33:51 UTC  CROP  P05 P05_c01.jpg scan_box=262,358,443,451 size=700x360
2026-12-02 08:33:51 UTC  CROP  P06 P06_c01.jpg scan_box=1234,386,1711,452 size=700x97
2026-12-02 08:33:52 UTC  CROP  P07 P07_c01.jpg scan_box=179,462,801,518 size=700x63
2026-12-02 08:33:52 UTC  CROP  P08 P08_c01.jpg scan_box=590,532,695,588 size=700x373
2026-12-02 08:33:52 UTC  CROP  P09 P09_c01.jpg scan_box=938,509,1185,606 size=700x275
2026-12-02 08:33:52 UTC  CROP  P10 P10_c01.jpg scan_box=1466,525,1561,581 size=700x413
2026-12-02 08:33:52 UTC  CROP  P11 P11_c01.jpg scan_box=574,581,806,652 size=700x214
2026-12-02 08:33:52 UTC  CROP  P13 P13_c01.jpg scan_box=884,661,1100,725 size=700x207
2026-12-02 08:33:52 UTC  CROP  P14 P14_c01.jpg scan_box=838,790,1121,864 size=700x183
2026-12-02 08:33:53 UTC  CROP  P15 P15_c01.jpg scan_box=1381,863,1500,924 size=700x359
2026-12-02 08:33:53 UTC  CROP  P16 P16_c01.jpg scan_box=912,927,1085,996 size=700x279
2026-12-02 08:33:53 UTC  CROP  P17 P17_c01.jpg scan_box=1474,925,1706,995 size=700x211
2026-12-02 08:33:53 UTC  CROP  P18 P18_c01.jpg scan_box=1058,1008,1143,1064 size=700x461
2026-12-02 08:33:53 UTC  CROP  P19 P19_c01.jpg scan_box=1231,997,1516,1069 size=700x177
2026-12-02 08:33:53 UTC  CROP  P21 P21_c01.jpg scan_box=1305,1081,1401,1149 size=700x496
2026-12-02 08:33:54 UTC  CROP  P22 P22_c01.jpg scan_box=554,1134,761,1201 size=700x227
2026-12-02 08:33:54 UTC  CROP  P24 P24_c01.jpg scan_box=579,1215,660,1267 size=700x449
2026-12-02 08:33:54 UTC  CROP  P25 P25_c01.jpg scan_box=773,1270,1216,1402 size=700x209
2026-12-02 08:33:54 UTC  CROP  P25 P25_c02.jpg scan_box=1188,1267,1543,1338 size=700x140
2026-12-02 08:35:04 UTC  CROP  P13 P13_c02.jpg scan_box=703,661,876,716 size=700x223
2026-12-02 08:35:04 UTC  CROP  P28 P28_c01.jpg scan_box=398,1450,983,1516 size=700x79
2026-12-02 08:35:05 UTC  CROP  P29 P29_c01.jpg scan_box=217,1496,566,1557 size=700x122
2026-12-02 08:35:05 UTC  CROP  P29 P29_c02.jpg scan_box=746,1496,1142,1570 size=700x131
2026-12-02 08:35:05 UTC  CROP  P29 P29_c03.jpg scan_box=1393,1491,1571,1553 size=700x244
2026-12-02 08:35:05 UTC  CROP  P30 P30_c01.jpg scan_box=278,1545,355,1602 size=700x518
2026-12-02 08:35:05 UTC  CROP  P31 P31_c01.jpg scan_box=740,1553,965,1609 size=700x174
2026-12-02 08:35:05 UTC  CROP  P32 P32_c01.jpg scan_box=514,1693,606,1746 size=700x403
2026-12-02 08:35:05 UTC  CROP  P33 P33_c01.jpg scan_box=602,1741,1304,1838 size=700x97
2026-12-02 08:35:06 UTC  CROP  P34 P34_c01.jpg scan_box=625,1834,784,1896 size=700x273
2026-12-02 08:35:06 UTC  CROP  P35 P35_c01.jpg scan_box=1098,1832,1374,1880 size=700x122
2026-12-02 08:35:06 UTC  CROP  P36 P36_c01.jpg scan_box=230,1878,770,1951 size=700x95
2026-12-02 08:35:06 UTC  CROP  P37 P37_c01.jpg scan_box=773,1882,936,1951 size=700x296
2026-12-02 08:35:06 UTC  CROP  P38 P38_c01.jpg scan_box=1041,1868,1678,1953 size=700x93
2026-12-02 08:35:06 UTC  CROP  P39 P39_c01.jpg scan_box=349,1935,432,1988 size=700x447
2026-12-02 08:35:07 UTC  CROP  P40 P40_c01.jpg scan_box=1264,1957,1613,2021 size=700x128
2026-12-02 08:35:07 UTC  CROP  P41 P41_c01.jpg scan_box=1144,2098,1351,2164 size=700x223
2026-12-02 08:35:07 UTC  CROP  P42 P42_c01.jpg scan_box=266,2160,479,2216 size=700x184
2026-12-02 08:35:07 UTC  CROP  P44 P44_c01.jpg scan_box=1164,2147,1490,2206 size=700x127
2026-12-02 08:35:07 UTC  CROP  P45 P45_c01.jpg scan_box=7,1699,472,2041 size=700x515 on=page.jpg
2026-12-02 08:35:41 UTC  CROP  P33 P33_c02.jpg scan_box=704,1752,889,1833 size=700x306
2026-12-02 08:36:37 UTC  READINGS  places=36 letters=72 seen_sha256=fe53c993a4f5f1843c3568a6f2938d8bba81c03ded54fb0b6cd2404c35b7d7e3
2026-12-02 08:40:30 UTC  CROP  X01 X01_c01.jpg scan_box=1240,656,1524,728 size=700x177 on=G02
2026-12-02 08:42:51 UTC  APPLY  places=36 changed=9 page_sha256=ae482b2fe75c456347da563ab643e2fdfdda9bcaa33a6a856ccb5c2956ade97b answers_sha256=c3a8f5e56a0c84d9d5c6840946b7e662c0e52e5a5df22ca6905ad8f7a1650510 unknown_commands=0
2026-12-02 08:42:51 UTC  DONE  all conditions hold
2026-12-02 08:55:06 UTC  DONE  all conditions hold
```
