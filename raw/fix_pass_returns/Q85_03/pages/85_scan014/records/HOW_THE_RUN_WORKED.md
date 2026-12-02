# How the run worked: Q85_03_85_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_03_85_014

Page: cote 85, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 08:52:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 1 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 22 |
| low | 7 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 29 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:02:45 UTC  PLACES  places=35 pictures=5 his=0 placed_by_map=53
2026-12-02 08:04:26 UTC  CROP  P01 P01_c01.jpg scan_box=290,78,565,141 size=700x160
2026-12-02 08:04:27 UTC  CROP  P04 P04_c01.jpg scan_box=802,120,973,172 size=700x213
2026-12-02 08:04:27 UTC  CROP  P05 P05_c01.jpg scan_box=1013,163,1083,219 size=700x560
2026-12-02 08:04:27 UTC  CROP  P06 P06_c01.jpg scan_box=1115,165,1178,211 size=700x511
2026-12-02 08:04:27 UTC  CROP  P10 P10_c01.jpg scan_box=450,387,540,483 size=656x700
2026-12-02 08:04:27 UTC  CROP  P13 P13_c01.jpg scan_box=818,485,853,508 size=700x460
2026-12-02 08:04:27 UTC  CROP  P14 P14_c01.jpg scan_box=278,561,370,661 size=644x700
2026-12-02 08:04:27 UTC  CROP  P15 P15_c01.jpg scan_box=968,555,1219,661 size=700x296
2026-12-02 08:04:27 UTC  CROP  P20 P20_c01.jpg scan_box=315,934,600,1023 size=700x219
2026-12-02 08:04:28 UTC  CROP  P22 P22_c01.jpg scan_box=1374,934,1496,1009 size=700x430
2026-12-02 08:04:28 UTC  CROP  P23 P23_c01.jpg scan_box=646,1110,1039,1190 size=700x142
2026-12-02 08:04:28 UTC  CROP  P25 P25_c01.jpg scan_box=1135,1079,1629,1195 size=700x164
2026-12-02 08:04:28 UTC  CROP  P26 P26_c01.jpg scan_box=323,1227,1000,1303 size=700x79
2026-12-02 08:04:28 UTC  CROP  P27 P27_c01.jpg scan_box=1130,1178,1440,1273 size=700x215
2026-12-02 08:04:28 UTC  CROP  P30 P30_c01.jpg scan_box=845,1419,905,1470 size=700x595
2026-12-02 08:04:28 UTC  CROP  P32 P32_c01.jpg scan_box=1243,1386,1427,1473 size=700x331
2026-12-02 08:04:29 UTC  CROP  P33 P33_c01.jpg scan_box=944,1479,1295,1558 size=700x158
2026-12-02 08:04:29 UTC  CROP  P34 P34_c01.jpg scan_box=1292,1475,1407,1549 size=700x450
2026-12-02 08:04:29 UTC  CROP  P35 P35_c01.jpg scan_box=927,1584,994,1636 size=700x543
2026-12-02 08:04:29 UTC  CROP  P36 P36_c01.jpg scan_box=320,1686,413,1754 size=700x512
2026-12-02 08:04:29 UTC  CROP  P37 P37_c01.jpg scan_box=990,1618,1055,1672 size=700x582
2026-12-02 08:04:29 UTC  CROP  P38 P38_c01.jpg scan_box=1106,1618,1173,1676 size=700x606
2026-12-02 08:04:29 UTC  CROP  P39 P39_c01.jpg scan_box=1388,1626,1621,1702 size=700x228
2026-12-02 08:04:30 UTC  CROP  P40 P40_c01.jpg scan_box=322,1750,506,1820 size=700x266
2026-12-02 08:04:30 UTC  CROP  P41 P41_c01.jpg scan_box=632,1736,738,1825 size=700x588
2026-12-02 08:04:30 UTC  CROP  P43 P43_c01.jpg scan_box=982,1854,1311,1925 size=700x151
2026-12-02 08:04:30 UTC  CROP  P45 P45_c01.jpg scan_box=1276,2029,1618,2111 size=700x168
2026-12-02 08:04:30 UTC  CROP  P46 P46_c01.jpg scan_box=325,2109,655,2190 size=700x172
2026-12-02 08:04:30 UTC  CROP  P47 P47_c01.jpg scan_box=1304,2101,1373,2164 size=700x639
2026-12-02 08:04:30 UTC  CROP  P48 P48_c01.jpg scan_box=1361,2080,1433,2137 size=700x554
2026-12-02 08:04:31 UTC  CROP  P49 P49_c01.jpg scan_box=670,2187,885,2252 size=700x212
2026-12-02 08:04:31 UTC  CROP  P50 P50_c01.jpg scan_box=1405,2184,1499,2256 size=700x536
2026-12-02 08:04:31 UTC  CROP  P53 P53_c01.jpg scan_box=1064,2258,1283,2324 size=700x211
2026-12-02 08:06:36 UTC  READINGS  places=35 letters=69 seen_sha256=b27647fa36da3f41947b8a1b58d41cf34d4cac2a23a48d613893b384fef7b9bb
2026-12-02 08:08:21 UTC  CROP  P33 P33_c02.jpg scan_box=699,1489,952,1572 size=700x230
2026-12-02 08:08:21 UTC  CROP  P45 P45_c02.jpg scan_box=1198,2011,1573,2094 size=700x155 on=G05
2026-12-02 08:08:22 UTC  CROP  P51 P51_c01.jpg scan_box=1484,2188,1585,2271 size=700x575
2026-12-02 08:09:06 UTC  CROP  X01 X01_c01.jpg scan_box=753,937,1051,1035 size=700x230 on=G02
2026-12-02 08:11:30 UTC  APPLY  places=35 changed=6 page_sha256=66f2bda59b4868c585a4721daa57d85f06b86fed4b8a01b6d8b5f9ec67d2f14b answers_sha256=d95074ebc5c0c6d34bb605bc9e018a356799e0f8d90a6d0a4e83cbac79a83ff9 unknown_commands=0
2026-12-02 08:11:30 UTC  DONE  all conditions hold
2026-12-02 08:52:11 UTC  DONE  all conditions hold
```
