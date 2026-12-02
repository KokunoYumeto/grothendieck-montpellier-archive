# How the run worked: Q19_06_19_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_06_19_031

Page: cote 19, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 62 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 65 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

62 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 17 |
| open | 20 |

| decided by | places |
|---|---|
| INK | 16 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 25 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 41 |
| low | 13 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 35 |
| kept, on a close-up | 25 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:25 UTC  PLACES  places=62 pictures=4 his=0 placed_by_map=68
2026-12-02 08:18:48 UTC  CROP  P01 P01_c01.jpg scan_box=76,25,190,101 size=700x467
2026-12-02 08:18:48 UTC  CROP  P02 P02_c01.jpg scan_box=291,110,485,180 size=700x253
2026-12-02 08:18:48 UTC  CROP  P03 P03_c01.jpg scan_box=379,338,822,415 size=700x122
2026-12-02 08:18:48 UTC  CROP  P05 P05_c01.jpg scan_box=1524,373,1626,423 size=700x343
2026-12-02 08:18:48 UTC  CROP  P06 P06_c01.jpg scan_box=1306,426,1547,493 size=700x195
2026-12-02 08:18:49 UTC  CROP  P07 P07_c01.jpg scan_box=1172,554,1283,619 size=700x410
2026-12-02 08:18:49 UTC  CROP  P08 P08_c01.jpg scan_box=870,631,1037,690 size=700x247
2026-12-02 08:18:49 UTC  CROP  P10 P10_c01.jpg scan_box=812,759,873,838 size=541x700
2026-12-02 08:18:49 UTC  CROP  P12 P12_c01.jpg scan_box=1229,849,1302,898 size=700x470
2026-12-02 08:18:49 UTC  CROP  P13 P13_c01.jpg scan_box=1343,857,1465,920 size=700x361
2026-12-02 08:18:49 UTC  CROP  P15 P15_c01.jpg scan_box=841,954,1250,1045 size=700x156
2026-12-02 08:18:49 UTC  CROP  P16 P16_c01.jpg scan_box=1025,987,1193,1047 size=700x250
2026-12-02 08:18:50 UTC  CROP  P17 P17_c01.jpg scan_box=975,1043,1146,1120 size=700x315
2026-12-02 08:18:50 UTC  CROP  P20 P20_c01.jpg scan_box=864,1185,1174,1263 size=700x176
2026-12-02 08:18:50 UTC  CROP  P21 P21_c01.jpg scan_box=1102,1217,1260,1281 size=700x284
2026-12-02 08:18:50 UTC  CROP  P22 P22_c01.jpg scan_box=1162,1260,1407,1331 size=700x203
2026-12-02 08:18:50 UTC  CROP  P23 P23_c01.jpg scan_box=987,1329,1092,1388 size=700x393
2026-12-02 08:18:50 UTC  CROP  P26 P26_c01.jpg scan_box=1171,1428,1258,1484 size=700x451
2026-12-02 08:18:50 UTC  CROP  P27 P27_c01.jpg scan_box=1266,1419,1578,1485 size=700x148
2026-12-02 08:18:51 UTC  CROP  P28 P28_c01.jpg scan_box=878,1438,1511,1527 size=700x98
2026-12-02 08:18:51 UTC  CROP  P31 P31_c01.jpg scan_box=1212,1527,1405,1599 size=700x261
2026-12-02 08:18:51 UTC  CROP  P32 P32_c01.jpg scan_box=1543,1469,1680,1529 size=700x307 on=G04
2026-12-02 08:18:51 UTC  CROP  P33 P33_c01.jpg scan_box=1046,1535,1297,1600 size=700x181 on=G04
2026-12-02 08:20:00 UTC  CROP  P32 P32_c02.jpg scan_box=1513,1507,1668,1575 size=700x307 on=G04
2026-12-02 08:20:01 UTC  CROP  P33 P33_c02.jpg scan_box=1038,1578,1303,1637 size=700x156 on=G04
2026-12-02 08:20:01 UTC  CROP  P34 P34_c01.jpg scan_box=991,1659,1252,1711 size=700x139 on=G04
2026-12-02 08:20:01 UTC  CROP  P35 P35_c01.jpg scan_box=1413,1626,1576,1668 size=700x180 on=G04
2026-12-02 08:20:01 UTC  CROP  P36 P36_c01.jpg scan_box=1236,1651,1472,1695 size=700x131 on=G04
2026-12-02 08:20:01 UTC  CROP  P37 P37_c01.jpg scan_box=1509,1632,1667,1683 size=700x226 on=G04
2026-12-02 08:20:02 UTC  CROP  P39 P39_c01.jpg scan_box=1245,1673,1426,1713 size=700x155 on=G04
2026-12-02 08:20:02 UTC  CROP  P40 P40_c01.jpg scan_box=1536,1664,1590,1697 size=700x428 on=G04
2026-12-02 08:20:02 UTC  CROP  P41 P41_c01.jpg scan_box=1566,1665,1622,1699 size=700x425 on=G04
2026-12-02 08:20:02 UTC  CROP  P42 P42_c01.jpg scan_box=1594,1659,1669,1699 size=700x373 on=G04
2026-12-02 08:20:02 UTC  CROP  P43 P43_c01.jpg scan_box=130,1125,840,1216 size=700x90
2026-12-02 08:20:03 UTC  CROP  P44 P44_c01.jpg scan_box=105,1195,636,1301 size=700x140
2026-12-02 08:20:03 UTC  CROP  P45 P45_c01.jpg scan_box=419,1242,795,1311 size=700x128
2026-12-02 08:20:03 UTC  CROP  P46 P46_c01.jpg scan_box=85,1270,427,1326 size=700x115
2026-12-02 08:20:03 UTC  CROP  P47 P47_c01.jpg scan_box=368,1289,609,1336 size=700x137
2026-12-02 08:20:04 UTC  CROP  P48 P48_c01.jpg scan_box=394,1294,721,1343 size=700x105
2026-12-02 08:20:04 UTC  CROP  P49 P49_c01.jpg scan_box=615,1279,798,1338 size=700x226
2026-12-02 08:20:04 UTC  CROP  P50 P50_c01.jpg scan_box=336,1331,604,1396 size=700x170
2026-12-02 08:20:04 UTC  CROP  P51 P51_c01.jpg scan_box=140,1368,343,1428 size=700x207
2026-12-02 08:20:04 UTC  CROP  P52 P52_c01.jpg scan_box=493,1351,771,1412 size=700x154
2026-12-02 08:20:04 UTC  CROP  P53 P53_c01.jpg scan_box=580,1363,776,1413 size=700x179
2026-12-02 08:20:04 UTC  CROP  P54 P54_c01.jpg scan_box=453,1383,545,1430 size=700x358
2026-12-02 08:20:05 UTC  CROP  P55 P55_c01.jpg scan_box=523,1384,704,1433 size=700x190
2026-12-02 08:20:05 UTC  CROP  P56 P56_c01.jpg scan_box=364,1404,681,1474 size=700x155
2026-12-02 08:20:05 UTC  CROP  P57 P57_c01.jpg scan_box=441,1505,574,1569 size=700x337
2026-12-02 08:20:05 UTC  CROP  P58 P58_c01.jpg scan_box=605,1607,853,1674 size=700x189
2026-12-02 08:20:06 UTC  CROP  P59 P59_c01.jpg scan_box=1177,1745,1533,1806 size=700x120
2026-12-02 08:20:06 UTC  CROP  P60 P60_c01.jpg scan_box=446,1829,693,1894 size=700x184
2026-12-02 08:20:06 UTC  CROP  P61 P61_c01.jpg scan_box=813,1818,933,1889 size=700x414
2026-12-02 08:20:06 UTC  CROP  P62 P62_c01.jpg scan_box=881,1873,1045,1935 size=700x265
2026-12-02 08:20:06 UTC  CROP  P63 P63_c01.jpg scan_box=1140,1846,1412,1916 size=700x180
2026-12-02 08:20:06 UTC  CROP  P64 P64_c01.jpg scan_box=1249,1742,1488,1797 size=700x161
2026-12-02 08:20:07 UTC  CROP  P66 P66_c01.jpg scan_box=446,1987,785,2054 size=700x138
2026-12-02 08:20:07 UTC  CROP  P67 P67_c01.jpg scan_box=821,1960,1200,2029 size=700x127
2026-12-02 08:20:07 UTC  CROP  P68 P68_c01.jpg scan_box=1033,2010,1598,2135 size=700x155
2026-12-02 08:20:07 UTC  CROP  P69 P69_c01.jpg scan_box=25,1031,330,1187 size=700x358 on=G03
2026-12-02 08:21:31 UTC  CROP  P22 P22_c02.jpg scan_box=1177,1224,1404,1316 size=700x284
2026-12-02 08:21:31 UTC  CROP  P40 P40_c02.jpg scan_box=1486,1661,1587,1699 size=700x263 on=G04
2026-12-02 08:21:31 UTC  CROP  P45 P45_c02.jpg scan_box=418,1205,795,1291 size=700x160
2026-12-02 08:21:31 UTC  CROP  P53 P53_c02.jpg scan_box=100,1394,448,1460 size=700x133
2026-12-02 08:21:32 UTC  CROP  P58 P58_c02.jpg scan_box=404,1615,724,1699 size=700x184 on=G04
2026-12-02 08:21:32 UTC  CROP  P64 P64_c02.jpg scan_box=456,1918,743,2001 size=700x202
2026-12-02 08:23:07 UTC  READINGS  places=62 letters=124 seen_sha256=b86749629c5c7013f194388315d3e2903019dea9e0860301d5e29473d09d8d30
2026-12-02 08:25:09 UTC  CROP  X01 X01_c01.jpg scan_box=846,315,1258,384 size=700x117 on=G01
2026-12-02 08:25:09 UTC  CROP  X02 X02_c01.jpg scan_box=1227,1403,1660,1472 size=700x112 on=G03
2026-12-02 08:25:09 UTC  CROP  X03 X03_c01.jpg scan_box=308,1551,798,1659 size=700x154 on=G04
2026-12-02 08:28:06 UTC  CROP  X04 X04_c01.jpg scan_box=980,1374,1462,1443 size=700x100 on=G03
2026-12-02 08:28:06 UTC  CROP  X05 X05_c01.jpg scan_box=112,1239,786,1321 size=700x85 on=G03
2026-12-02 08:31:07 UTC  APPLY  places=62 changed=35 page_sha256=aaffc86d85b04b5b2a6a13e43a12f2bd8886ea4d3320db1543dcfd6f114f8a6b answers_sha256=d3483d67c360cc90df7b27a7261d17d7ae9b2e0e0111613f86d489af02dfb5fc unknown_commands=0
2026-12-02 08:31:07 UTC  DONE  all conditions hold
2026-12-02 08:53:55 UTC  DONE  all conditions hold
```
