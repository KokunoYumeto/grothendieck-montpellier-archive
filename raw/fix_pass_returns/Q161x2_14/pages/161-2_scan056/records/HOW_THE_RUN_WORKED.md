# How the run worked: Q161x2_14_161-2_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_14_161-2_056

Page: cote 161-2, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 60 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 61 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

60 places listed.

| by choice | places |
|---|---|
| a letter | 35 |
| mine | 6 |
| open | 19 |

| decided by | places |
|---|---|
| INK | 15 |
| PAGE | 7 |
| SENSE | 3 |
| SKELETON | 10 |
| STROKE | 25 |

| confidence | places |
|---|---|
| high | 33 |
| low | 13 |
| medium | 14 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 46 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:18 UTC  PLACES  places=60 pictures=13 his=0 placed_by_map=78
2026-12-02 08:12:32 UTC  CROP  P01 P01_c01.jpg scan_box=103,139,494,210 size=700x127
2026-12-02 08:12:32 UTC  CROP  P02 P02_c01.jpg scan_box=170,195,530,273 size=700x152
2026-12-02 08:12:32 UTC  CROP  P06 P06_c01.jpg scan_box=759,448,988,514 size=700x202
2026-12-02 08:12:33 UTC  CROP  P07 P07_c01.jpg scan_box=358,615,628,673 size=700x150
2026-12-02 08:12:33 UTC  CROP  P09 P09_c01.jpg scan_box=1145,611,1221,668 size=700x525
2026-12-02 08:12:33 UTC  CROP  P10 P10_c01.jpg scan_box=522,668,630,732 size=700x415
2026-12-02 08:12:33 UTC  CROP  P11 P11_c01.jpg scan_box=687,731,888,789 size=700x202
2026-12-02 08:12:33 UTC  CROP  P12 P12_c01.jpg scan_box=1358,715,1416,779 size=634x700
2026-12-02 08:12:33 UTC  CROP  P13 P13_c01.jpg scan_box=1562,718,1702,776 size=700x290
2026-12-02 08:12:33 UTC  CROP  P14 P14_c01.jpg scan_box=524,786,620,838 size=700x379
2026-12-02 08:12:34 UTC  CROP  P15 P15_c01.jpg scan_box=799,781,859,834 size=700x618
2026-12-02 08:12:34 UTC  CROP  P17 P17_c01.jpg scan_box=1501,780,1595,834 size=700x402
2026-12-02 08:12:34 UTC  CROP  P18 P18_c01.jpg scan_box=1597,778,1703,840 size=700x409
2026-12-02 08:12:34 UTC  CROP  P19 P19_c01.jpg scan_box=257,819,580,864 size=700x98
2026-12-02 08:12:34 UTC  CROP  P21 P21_c01.jpg scan_box=381,888,666,946 size=700x142 on=G03
2026-12-02 08:12:34 UTC  CROP  P22 P22_c01.jpg scan_box=629,893,685,944 size=700x638 on=G03
2026-12-02 08:12:34 UTC  CROP  P23 P23_c01.jpg scan_box=830,892,959,944 size=700x282 on=G03
2026-12-02 08:12:35 UTC  CROP  P24 P24_c01.jpg scan_box=869,854,1012,931 size=700x377 on=G03
2026-12-02 08:12:35 UTC  CROP  P25 P25_c01.jpg scan_box=1117,888,1247,947 size=700x318 on=G03
2026-12-02 08:12:35 UTC  CROP  P28 P28_c01.jpg scan_box=630,951,736,1001 size=700x330
2026-12-02 08:12:35 UTC  CROP  P29 P29_c01.jpg scan_box=812,948,945,998 size=700x263
2026-12-02 08:12:35 UTC  CROP  P30 P30_c01.jpg scan_box=930,945,985,1001 size=688x700
2026-12-02 08:12:35 UTC  CROP  P31 P31_c01.jpg scan_box=1260,941,1355,992 size=700x376
2026-12-02 08:12:35 UTC  CROP  P32 P32_c01.jpg scan_box=436,1005,785,1062 size=700x114 on=G04
2026-12-02 08:12:36 UTC  CROP  P34 P34_c01.jpg scan_box=440,1003,680,1063 size=700x175 on=G04
2026-12-02 08:12:36 UTC  CROP  P35 P35_c01.jpg scan_box=728,999,926,1061 size=700x219 on=G04
2026-12-02 08:13:07 UTC  CROP  P36 P36_c01.jpg scan_box=439,1032,526,1088 size=700x451
2026-12-02 08:13:07 UTC  CROP  P37 P37_c01.jpg scan_box=672,1035,773,1090 size=700x381
2026-12-02 08:13:07 UTC  CROP  P38 P38_c01.jpg scan_box=350,1080,466,1131 size=700x308
2026-12-02 08:13:07 UTC  CROP  P39 P39_c01.jpg scan_box=385,1115,985,1166 size=700x60
2026-12-02 08:13:08 UTC  CROP  P41 P41_c01.jpg scan_box=884,1256,1155,1326 size=700x181
2026-12-02 08:13:08 UTC  CROP  P42 P42_c01.jpg scan_box=1142,1309,1464,1355 size=700x100 on=G05
2026-12-02 08:13:08 UTC  CROP  P43 P43_c01.jpg scan_box=702,1338,1284,1424 size=700x103
2026-12-02 08:13:08 UTC  CROP  P44 P44_c01.jpg scan_box=777,1472,853,1523 size=700x470
2026-12-02 08:13:08 UTC  CROP  P45 P45_c01.jpg scan_box=277,1515,490,1560 size=700x148
2026-12-02 08:13:08 UTC  CROP  P46 P46_c01.jpg scan_box=1043,1533,1586,1599 size=700x85
2026-12-02 08:13:09 UTC  CROP  P47 P47_c01.jpg scan_box=1193,1679,1593,1798 size=700x208
2026-12-02 08:13:09 UTC  CROP  P48 P48_c01.jpg scan_box=831,1794,945,1839 size=700x276
2026-12-02 08:13:09 UTC  CROP  P49 P49_c01.jpg scan_box=950,1792,1353,1842 size=700x87
2026-12-02 08:13:09 UTC  CROP  P50 P50_c01.jpg scan_box=1427,1793,1566,1842 size=700x247
2026-12-02 08:13:09 UTC  CROP  P51 P51_c01.jpg scan_box=784,1933,1065,2000 size=700x167
2026-12-02 08:13:09 UTC  CROP  P51 P51_c02.jpg scan_box=1082,1941,1570,2013 size=700x103
2026-12-02 08:13:09 UTC  CROP  P52 P52_c01.jpg scan_box=353,1996,450,2051 size=700x397
2026-12-02 08:13:10 UTC  CROP  P53 P53_c01.jpg scan_box=723,1998,1296,2048 size=700x61
2026-12-02 08:13:10 UTC  CROP  P54 P54_c01.jpg scan_box=1548,1986,1709,2052 size=700x287
2026-12-02 08:13:10 UTC  CROP  P55 P55_c01.jpg scan_box=1284,2044,1614,2112 size=700x144
2026-12-02 08:13:10 UTC  CROP  P58 P58_c01.jpg scan_box=631,2160,732,2224 size=700x444
2026-12-02 08:13:10 UTC  CROP  P59 P59_c01.jpg scan_box=1259,2150,1635,2211 size=700x114
2026-12-02 08:13:43 UTC  CROP  P60 P60_c01.jpg scan_box=1329,2291,1410,2351 size=700x519
2026-12-02 08:13:43 UTC  CROP  P61 P61_c01.jpg scan_box=306,2441,647,2517 size=700x156
2026-12-02 08:13:43 UTC  CROP  P62 P62_c01.jpg scan_box=982,2442,1302,2515 size=700x160
2026-12-02 08:13:43 UTC  CROP  P64 P64_c01.jpg scan_box=1571,2445,1698,2513 size=700x375
2026-12-02 08:13:43 UTC  CROP  P66 P66_c01.jpg scan_box=659,2499,856,2561 size=700x220
2026-12-02 08:13:43 UTC  CROP  P67 P67_c01.jpg scan_box=448,2552,536,2617 size=700x517
2026-12-02 08:13:44 UTC  CROP  P70 P70_c01.jpg scan_box=1495,2548,1698,2599 size=700x176
2026-12-02 08:13:44 UTC  CROP  P72 P72_c01.jpg scan_box=979,2617,1077,2667 size=700x357
2026-12-02 08:13:44 UTC  CROP  P74 P74_c01.jpg scan_box=795,2676,849,2732 size=675x700
2026-12-02 08:13:44 UTC  CROP  P79 P79_c01.jpg scan_box=39,26,155,115 size=700x537 on=page.jpg
2026-12-02 08:13:44 UTC  CROP  P82 P82_c01.jpg scan_box=15,409,400,710 size=700x547 on=M01
2026-12-02 08:13:44 UTC  CROP  P85 P85_c01.jpg scan_box=26,2599,331,2798 size=700x457 on=page.jpg
2026-12-02 08:13:44 UTC  CROP  P86 P86_c01.jpg scan_box=26,2599,331,2798 size=700x457 on=page.jpg
2026-12-02 08:15:22 UTC  READINGS  places=60 letters=120 seen_sha256=d6cf3fd96fc78f3c7c14579a7e498fa218b339376123ac973ec6ca4ccda58045
2026-12-02 08:17:07 UTC  CROP  P79 P79_c02.jpg scan_box=1316,223,1561,302 size=700x226 on=G01
2026-12-02 08:17:07 UTC  CROP  P85 P85_c02.jpg scan_box=1331,1176,1702,1309 size=700x251 on=G04
2026-12-02 08:17:07 UTC  CROP  X01 X01_c01.jpg scan_box=1335,231,1561,308 size=700x238 on=G01
2026-12-02 08:17:07 UTC  CROP  X02 X02_c01.jpg scan_box=1536,884,1641,943 size=700x393 on=G03
2026-12-02 08:17:07 UTC  CROP  P23 P23_c02.jpg scan_box=762,888,857,950 size=700x457 on=G03
2026-12-02 08:21:18 UTC  APPLY  places=60 changed=15 page_sha256=303a256eae7a9df438116c100a937b028b271fd4e13b0d637ebe2a4486ecc73c answers_sha256=f4309d08fa31dad98961a1dde915014479fcb8237bd54bea79d1095c9247d3c3 unknown_commands=0
2026-12-02 08:21:18 UTC  DONE  all conditions hold
2026-12-02 08:48:35 UTC  DONE  all conditions hold
```
