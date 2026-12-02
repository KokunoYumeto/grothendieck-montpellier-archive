# How the run worked: Q115_01_115_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q115_01_115_012

Page: cote 115, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 20:07:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 14 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 22 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:45:47 UTC  PLACES  places=33 pictures=8 his=0 placed_by_map=28
2026-12-02 19:47:57 UTC  CROP  P02 P02_c01.jpg scan_box=363,108,687,224 size=700x251
2026-12-02 19:47:57 UTC  CROP  P03 P03_c01.jpg scan_box=355,244,503,376 size=700x624
2026-12-02 19:47:58 UTC  CROP  P04 P04_c01.jpg scan_box=861,241,1054,378 size=700x497
2026-12-02 19:47:58 UTC  CROP  P05 P05_c01.jpg scan_box=495,396,789,519 size=700x293
2026-12-02 19:47:58 UTC  CROP  P06 P06_c01.jpg scan_box=697,497,775,588 size=600x700
2026-12-02 19:47:59 UTC  CROP  P07 P07_c01.jpg scan_box=904,407,1164,715 size=591x700
2026-12-02 19:47:59 UTC  CROP  P08 P08_c01.jpg scan_box=521,672,840,953 size=700x617
2026-12-02 19:48:00 UTC  CROP  P09 P09_c01.jpg scan_box=836,705,1086,860 size=700x434
2026-12-02 19:48:00 UTC  CROP  P10 P10_c01.jpg scan_box=1126,747,1623,848 size=700x142
2026-12-02 19:48:01 UTC  CROP  P11 P11_c01.jpg scan_box=1635,767,1843,862 size=700x320
2026-12-02 19:48:02 UTC  CROP  P12 P12_c01.jpg scan_box=1015,834,1609,922 size=700x104
2026-12-02 19:48:02 UTC  CROP  P13 P13_c01.jpg scan_box=634,1003,1117,1233 size=700x333
2026-12-02 19:48:03 UTC  CROP  P13 P13_c02.jpg scan_box=861,927,1340,1050 size=700x180
2026-12-02 19:48:03 UTC  CROP  P14 P14_c01.jpg scan_box=1199,1032,1544,1131 size=700x201
2026-12-02 19:48:04 UTC  CROP  P15 P15_c01.jpg scan_box=1514,1118,2181,1226 size=700x113
2026-12-02 19:48:04 UTC  CROP  P16 P16_c01.jpg scan_box=804,1266,1479,1387 size=700x125
2026-12-02 19:48:05 UTC  CROP  P17 P17_c01.jpg scan_box=337,1386,437,1492 size=660x700
2026-12-02 19:48:06 UTC  CROP  P18 P18_c01.jpg scan_box=507,1368,983,1505 size=700x201
2026-12-02 19:48:06 UTC  CROP  P18 P18_c02.jpg scan_box=1016,1315,1779,1383 size=700x62
2026-12-02 19:48:07 UTC  CROP  P19 P19_c01.jpg scan_box=1348,1383,1754,1489 size=700x183
2026-12-02 19:49:23 UTC  CROP  P20 P20_c01.jpg scan_box=172,1560,839,1680 size=700x126
2026-12-02 19:49:25 UTC  CROP  P21 P21_c01.jpg scan_box=184,1688,751,1901 size=700x263
2026-12-02 19:49:25 UTC  CROP  P21 P21_c02.jpg scan_box=152,1866,337,1993 size=700x481
2026-12-02 19:49:26 UTC  CROP  P22 P22_c01.jpg scan_box=1024,1655,1196,1785 size=700x529
2026-12-02 19:49:28 UTC  CROP  P23 P23_c01.jpg scan_box=857,1899,1107,2124 size=700x630
2026-12-02 19:49:28 UTC  CROP  P24 P24_c01.jpg scan_box=1438,1902,1629,1993 size=700x334
2026-12-02 19:49:30 UTC  CROP  P25 P25_c01.jpg scan_box=1645,1868,2194,1974 size=700x135
2026-12-02 19:49:31 UTC  CROP  P26 P26_c01.jpg scan_box=1641,1971,2191,2059 size=700x112 on=G05
2026-12-02 19:49:31 UTC  CROP  P27 P27_c01.jpg scan_box=1244,2153,1487,2281 size=700x369 on=G06
2026-12-02 19:49:32 UTC  CROP  P28 P28_c01.jpg scan_box=358,2123,947,2591 size=700x556 on=page.jpg
2026-12-02 19:49:33 UTC  CROP  P29 P29_c01.jpg scan_box=982,2289,1370,2553 size=700x476 on=G06
2026-12-02 19:49:33 UTC  CROP  P29 P29_c02.jpg scan_box=1505,2269,1652,2551 size=365x700 on=G06
2026-12-02 19:49:34 UTC  CROP  P30 P30_c01.jpg scan_box=897,2590,1231,2929 size=690x700 on=G06
2026-12-02 19:49:36 UTC  CROP  P30 P30_c02.jpg scan_box=1241,2583,1424,2927 size=372x700 on=G06
2026-12-02 19:49:37 UTC  CROP  P31 P31_c01.jpg scan_box=1201,108,2022,238 size=700x111 on=G01
2026-12-02 19:49:38 UTC  CROP  P31 P31_c02.jpg scan_box=1320,197,2144,376 size=700x152 on=G01
2026-12-02 19:49:39 UTC  CROP  P32 P32_c01.jpg scan_box=1589,396,1894,567 size=700x392 on=G01
2026-12-02 19:49:39 UTC  CROP  P33 P33_c01.jpg scan_box=78,832,146,931 size=481x700 on=G03
2026-12-02 19:49:40 UTC  CROP  P34 P34_c01.jpg scan_box=177,840,326,934 size=700x442 on=G03
2026-12-02 19:51:21 UTC  READINGS  places=33 letters=62 seen_sha256=9e7e1c76b8f94856f0dea974b6d6fa1450ddb4381b02d3a240b5a62e6727b663
2026-12-02 19:52:23 UTC  CROP  P18 P18_c03.jpg scan_box=1203,1310,1371,1371 size=700x254 on=G03
2026-12-02 19:52:24 UTC  CROP  P26 P26_c02.jpg scan_box=2003,1968,2175,2048 size=700x326 on=G05
2026-12-02 19:52:25 UTC  CROP  P31 P31_c03.jpg scan_box=1418,290,1675,363 size=700x199 on=G01
2026-12-02 19:52:25 UTC  CROP  P31 P31_c04.jpg scan_box=1796,195,2154,304 size=700x213 on=G01
2026-12-02 19:52:26 UTC  CROP  P34 P34_c02.jpg scan_box=642,1046,912,1191 size=700x376 on=G03
2026-12-02 19:57:19 UTC  APPLY  places=33 changed=21 page_sha256=e5e25da571dc49a72f801b0d62e97f01470e8d93b28ce4733f5722ec8cd5a4e5 answers_sha256=0a2d612967191d6794076025925fa738a02b9d9fdf34f0b715d63cf0849e181d unknown_commands=0
2026-12-02 19:57:20 UTC  DONE  all conditions hold
2026-12-02 20:07:00 UTC  DONE  all conditions hold
```
