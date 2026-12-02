# How the run worked: Q85_14_85_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_14_85_076

Page: cote 85, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 7 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 25 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:56 UTC  PLACES  places=34 pictures=7 his=0 placed_by_map=46
2026-12-02 08:44:18 UTC  CROP  P02 P02_c01.jpg scan_box=623,152,1273,245 size=700x100
2026-12-02 08:44:18 UTC  CROP  P02 P02_c02.jpg scan_box=254,279,1035,358 size=700x71
2026-12-02 08:44:18 UTC  CROP  P03 P03_c01.jpg scan_box=429,481,779,572 size=700x182
2026-12-02 08:44:19 UTC  CROP  P04 P04_c01.jpg scan_box=252,656,606,791 size=700x267
2026-12-02 08:44:19 UTC  CROP  P06 P06_c01.jpg scan_box=966,797,1051,855 size=700x478
2026-12-02 08:44:19 UTC  CROP  P08 P08_c01.jpg scan_box=1408,806,1469,860 size=700x620
2026-12-02 08:44:19 UTC  CROP  P09 P09_c01.jpg scan_box=825,848,1022,911 size=700x224
2026-12-02 08:44:19 UTC  CROP  P10 P10_c01.jpg scan_box=991,872,1167,918 size=700x183
2026-12-02 08:44:19 UTC  CROP  P12 P12_c01.jpg scan_box=896,941,969,994 size=700x508
2026-12-02 08:44:19 UTC  CROP  P13 P13_c01.jpg scan_box=1014,938,1161,1002 size=700x305
2026-12-02 08:44:20 UTC  CROP  P14 P14_c01.jpg scan_box=1303,936,1367,988 size=700x569
2026-12-02 08:44:20 UTC  CROP  P16 P16_c01.jpg scan_box=216,1086,463,1219 size=700x377
2026-12-02 08:44:20 UTC  CROP  P17 P17_c01.jpg scan_box=232,1258,403,1325 size=700x274
2026-12-02 08:44:20 UTC  CROP  P18 P18_c01.jpg scan_box=632,1296,1188,1376 size=700x101
2026-12-02 08:44:20 UTC  CROP  P19 P19_c01.jpg scan_box=926,1370,1188,1445 size=700x200
2026-12-02 08:44:20 UTC  CROP  P20 P20_c01.jpg scan_box=1419,1347,1580,1468 size=700x526
2026-12-02 08:44:21 UTC  CROP  P25 P25_c01.jpg scan_box=407,1764,827,1836 size=700x120
2026-12-02 08:44:21 UTC  CROP  P27 P27_c01.jpg scan_box=860,1764,1123,1844 size=700x213
2026-12-02 08:44:21 UTC  CROP  P29 P29_c01.jpg scan_box=1402,1765,1651,1844 size=700x222
2026-12-02 08:44:21 UTC  CROP  P32 P32_c01.jpg scan_box=1219,1815,1603,1899 size=700x153
2026-12-02 08:44:21 UTC  CROP  P33 P33_c01.jpg scan_box=578,1879,683,1956 size=700x513
2026-12-02 08:44:21 UTC  CROP  P35 P35_c01.jpg scan_box=669,1938,923,2030 size=700x254
2026-12-02 08:44:21 UTC  CROP  P36 P36_c01.jpg scan_box=967,1932,1418,2027 size=700x147
2026-12-02 08:44:22 UTC  CROP  P37 P37_c01.jpg scan_box=1047,1985,1450,2050 size=700x113
2026-12-02 08:44:22 UTC  CROP  P39 P39_c01.jpg scan_box=857,2053,1030,2137 size=700x340
2026-12-02 08:44:22 UTC  CROP  P40 P40_c01.jpg scan_box=595,2133,847,2207 size=700x206
2026-12-02 08:44:22 UTC  CROP  P41 P41_c01.jpg scan_box=1038,2119,1342,2201 size=700x189
2026-12-02 08:44:22 UTC  CROP  P43 P43_c01.jpg scan_box=454,2220,860,2298 size=700x134
2026-12-02 08:44:22 UTC  CROP  P44 P44_c01.jpg scan_box=713,2265,833,2321 size=700x327
2026-12-02 08:44:23 UTC  CROP  P47 P47_c01.jpg scan_box=11,1476,248,1597 size=700x357 on=page.jpg
2026-12-02 08:44:23 UTC  CROP  P48 P48_c01.jpg scan_box=0,1604,272,1880 size=690x700 on=page.jpg
2026-12-02 08:44:23 UTC  CROP  P49 P49_c01.jpg scan_box=15,1860,308,2112 size=700x602 on=page.jpg
2026-12-02 08:44:23 UTC  CROP  P49 P49_c02.jpg scan_box=0,2083,316,2339 size=700x567 on=page.jpg
2026-12-02 08:45:27 UTC  CROP  P47 P47_c02.jpg scan_box=7,1297,212,1485 size=700x642 on=page.jpg
2026-12-02 08:45:27 UTC  CROP  P49 P49_c03.jpg scan_box=15,1824,336,1972 size=700x323 on=page.jpg
2026-12-02 08:46:42 UTC  READINGS  places=34 letters=67 seen_sha256=a3232eef74508df00d49f428ed887fad8646a7fb85e1e9c751dc5ebe15df420c
2026-12-02 08:48:20 UTC  CROP  P22 P22_c01.jpg scan_box=1326,1469,1567,1557 size=700x256
2026-12-02 08:48:20 UTC  CROP  P24 P24_c01.jpg scan_box=461,1694,541,1756 size=700x542
2026-12-02 08:48:20 UTC  CROP  P32 P32_c02.jpg scan_box=1119,1847,1384,1926 size=700x209
2026-12-02 08:48:20 UTC  CROP  P39 P39_c02.jpg scan_box=960,2059,1195,2128 size=700x206
2026-12-02 08:48:20 UTC  CROP  P45 P45_c01.jpg scan_box=1280,2258,1385,2320 size=700x413
2026-12-02 08:49:33 UTC  CROP  X01 X01_c01.jpg scan_box=765,1448,932,1545 size=700x407 on=G05
2026-12-02 08:53:23 UTC  APPLY  places=34 changed=13 page_sha256=0d576088a64838d354ed6036b44afcaf9ec9a15c73b47ea4ae6783ace7f587a5 answers_sha256=97317212d311fc2af04bef6f9718725c9072d2499aad94b092073c0bad3b8db9 unknown_commands=0
2026-12-02 08:53:23 UTC  DONE  all conditions hold
2026-12-02 09:16:15 UTC  DONE  all conditions hold
```
