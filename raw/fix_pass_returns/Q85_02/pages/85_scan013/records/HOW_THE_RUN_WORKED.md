# How the run worked: Q85_02_85_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_02_85_013

Page: cote 85, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 09:07:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 52 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 57 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

52 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| mine | 13 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 15 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 16 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 33 |
| low | 3 |
| medium | 16 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 34 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:48:09 UTC  PLACES  places=52 pictures=8 his=0 placed_by_map=72
2026-12-03 08:49:50 UTC  CROP  P01 P01_c01.jpg scan_box=224,20,394,117 size=700x399
2026-12-03 08:49:51 UTC  CROP  P02 P02_c01.jpg scan_box=607,17,937,85 size=700x144
2026-12-03 08:49:51 UTC  CROP  P08 P08_c01.jpg scan_box=1160,207,1245,294 size=684x700
2026-12-03 08:49:51 UTC  CROP  P11 P11_c01.jpg scan_box=1138,296,1266,353 size=700x312
2026-12-03 08:49:51 UTC  CROP  P12 P12_c01.jpg scan_box=1485,295,1637,365 size=700x322
2026-12-03 08:49:51 UTC  CROP  P13 P13_c01.jpg scan_box=558,358,689,400 size=700x224
2026-12-03 08:49:51 UTC  CROP  P14 P14_c01.jpg scan_box=1090,357,1265,422 size=700x260
2026-12-03 08:49:51 UTC  CROP  P15 P15_c01.jpg scan_box=567,409,828,466 size=700x153
2026-12-03 08:49:52 UTC  CROP  P16 P16_c01.jpg scan_box=841,404,1030,470 size=700x244
2026-12-03 08:49:52 UTC  CROP  P18 P18_c01.jpg scan_box=1010,492,1318,563 size=700x161
2026-12-03 08:49:52 UTC  CROP  P18 P18_c02.jpg scan_box=1263,494,1648,610 size=700x211
2026-12-03 08:49:52 UTC  CROP  P20 P20_c01.jpg scan_box=450,673,674,737 size=700x200
2026-12-03 08:49:52 UTC  CROP  P21 P21_c01.jpg scan_box=840,768,1000,871 size=700x451
2026-12-03 08:49:52 UTC  CROP  P21 P21_c02.jpg scan_box=613,951,1008,1036 size=700x151
2026-12-03 08:49:52 UTC  CROP  P22 P22_c01.jpg scan_box=384,1046,481,1137 size=700x657
2026-12-03 08:49:53 UTC  CROP  P26 P26_c01.jpg scan_box=1130,1142,1274,1217 size=700x365
2026-12-03 08:49:53 UTC  CROP  P30 P30_c01.jpg scan_box=376,1189,474,1292 size=666x700
2026-12-03 08:49:53 UTC  CROP  P31 P31_c01.jpg scan_box=482,1180,1022,1275 size=700x123
2026-12-03 08:49:53 UTC  CROP  P32 P32_c01.jpg scan_box=589,1254,752,1327 size=700x313
2026-12-03 08:51:14 UTC  CROP  P34 P34_c01.jpg scan_box=937,1250,1101,1314 size=700x273
2026-12-03 08:51:15 UTC  CROP  P35 P35_c01.jpg scan_box=1059,1241,1316,1304 size=700x172
2026-12-03 08:51:15 UTC  CROP  P36 P36_c01.jpg scan_box=1395,1242,1594,1315 size=700x257
2026-12-03 08:51:15 UTC  CROP  P37 P37_c01.jpg scan_box=1561,1230,1672,1310 size=700x505
2026-12-03 08:51:15 UTC  CROP  P39 P39_c01.jpg scan_box=310,1296,413,1365 size=700x469
2026-12-03 08:51:15 UTC  CROP  P40 P40_c01.jpg scan_box=1102,1283,1190,1361 size=700x620
2026-12-03 08:51:15 UTC  CROP  P41 P41_c01.jpg scan_box=591,1352,1093,1448 size=700x134
2026-12-03 08:51:15 UTC  CROP  P42 P42_c01.jpg scan_box=402,1449,498,1517 size=700x496
2026-12-03 08:51:16 UTC  CROP  P43 P43_c01.jpg scan_box=1583,1443,1675,1522 size=700x601
2026-12-03 08:51:16 UTC  CROP  P44 P44_c01.jpg scan_box=434,1667,529,1738 size=700x523
2026-12-03 08:51:16 UTC  CROP  P45 P45_c01.jpg scan_box=831,1659,990,1745 size=700x379
2026-12-03 08:51:16 UTC  CROP  P46 P46_c01.jpg scan_box=1447,1653,1657,1749 size=700x320
2026-12-03 08:51:16 UTC  CROP  P48 P48_c01.jpg scan_box=563,1712,775,1778 size=700x218
2026-12-03 08:51:16 UTC  CROP  P49 P49_c01.jpg scan_box=828,1720,1071,1785 size=700x187
2026-12-03 08:51:17 UTC  CROP  P51 P51_c01.jpg scan_box=1475,1722,1670,1794 size=700x258
2026-12-03 08:51:17 UTC  CROP  P52 P52_c01.jpg scan_box=462,1765,913,1842 size=700x120
2026-12-03 08:51:17 UTC  CROP  P53 P53_c01.jpg scan_box=894,1761,1034,1841 size=700x400
2026-12-03 08:51:17 UTC  CROP  P54 P54_c01.jpg scan_box=1022,1770,1093,1827 size=700x562
2026-12-03 08:51:17 UTC  CROP  P55 P55_c01.jpg scan_box=1088,1762,1246,1835 size=700x323
2026-12-03 08:51:17 UTC  CROP  P56 P56_c01.jpg scan_box=1263,1767,1426,1834 size=700x288
2026-12-03 08:51:17 UTC  CROP  P57 P57_c01.jpg scan_box=1418,1770,1675,1837 size=700x182
2026-12-03 08:52:25 UTC  CROP  P58 P58_c01.jpg scan_box=744,1829,1048,1889 size=700x138
2026-12-03 08:52:25 UTC  CROP  P60 P60_c01.jpg scan_box=721,1886,895,1978 size=700x370
2026-12-03 08:52:25 UTC  CROP  P61 P61_c01.jpg scan_box=890,1886,1138,1971 size=700x240
2026-12-03 08:52:25 UTC  CROP  P63 P63_c01.jpg scan_box=1377,1881,1666,1967 size=700x208
2026-12-03 08:52:25 UTC  CROP  P64 P64_c01.jpg scan_box=493,1950,645,2008 size=700x267
2026-12-03 08:52:26 UTC  CROP  P66 P66_c01.jpg scan_box=1491,1948,1555,2009 size=700x667
2026-12-03 08:52:26 UTC  CROP  P67 P67_c01.jpg scan_box=1215,2058,1615,2167 size=700x191
2026-12-03 08:52:26 UTC  CROP  P68 P68_c01.jpg scan_box=1116,2088,1516,2222 size=700x234
2026-12-03 08:52:26 UTC  CROP  P69 P69_c01.jpg scan_box=521,2232,800,2309 size=700x193
2026-12-03 08:52:26 UTC  CROP  P72 P72_c01.jpg scan_box=1434,2236,1519,2304 size=700x560
2026-12-03 08:52:26 UTC  CROP  P73 P73_c01.jpg scan_box=17,841,458,1065 size=700x356 on=G04
2026-12-03 08:52:26 UTC  CROP  P74 P74_c01.jpg scan_box=16,1081,388,1294 size=700x401 on=G04
2026-12-03 08:52:27 UTC  CROP  P75 P75_c01.jpg scan_box=15,1303,207,1838 size=251x700 on=page.jpg
2026-12-03 08:52:27 UTC  CROP  P03 P03_c01.jpg scan_box=967,71,1209,144 size=700x211
2026-12-03 08:52:27 UTC  CROP  P57 P57_c02.jpg scan_box=1507,1767,1677,1821 size=700x222
2026-12-03 08:52:27 UTC  CROP  P41 P41_c02.jpg scan_box=423,1351,660,1446 size=700x281
2026-12-03 08:52:58 UTC  CROP  P73 P73_c02.jpg scan_box=17,847,99,925 size=700x666 on=G04
2026-12-03 08:55:47 UTC  READINGS  places=52 letters=104 seen_sha256=dc8d45cd48b30575e458186ef2dec61224e3f88165f4a6c384d720fcca9f1723
2026-12-03 09:00:07 UTC  CROP  X01 X01_c01.jpg scan_box=601,2008,810,2079 size=700x238 on=G07
2026-12-03 09:00:07 UTC  CROP  X02 X02_c01.jpg scan_box=487,1059,819,1151 size=700x194 on=G04
2026-12-03 09:04:28 UTC  APPLY  places=52 changed=18 page_sha256=a30f04d9c80199f0287048b559b6f9d9bbac10c881fa727fe2ea2c192941a4df answers_sha256=cc31d358ac47be3821817ad49e0f324a7f3d239a340ae22a73be3c0735c5c192 unknown_commands=0
2026-12-03 09:04:28 UTC  DONE  all conditions hold
2026-12-03 09:07:22 UTC  DONE  all conditions hold
```
