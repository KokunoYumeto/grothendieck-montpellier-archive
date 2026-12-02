# How the run worked: Q161x2_10_161-2_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_10_161-2_091

Page: cote 161-2, scan 91. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 51 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 56 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

51 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 9 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 16 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 25 |

| confidence | places |
|---|---|
| high | 35 |
| low | 10 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 34 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:42 UTC  PLACES  places=51 pictures=6 his=0 placed_by_map=62
2026-12-02 08:44:59 UTC  CROP  P02 P02_c01.jpg scan_box=251,262,920,336 size=700x77 on=G01
2026-12-02 08:44:59 UTC  CROP  P02 P02_c02.jpg scan_box=1051,175,1650,326 size=700x176 on=G01
2026-12-02 08:44:59 UTC  CROP  P02 P02_c03.jpg scan_box=973,853,1179,951 size=700x333 on=G03
2026-12-02 08:44:59 UTC  CROP  P03 P03_c01.jpg scan_box=206,1014,731,1130 size=700x155 on=G03
2026-12-02 08:45:00 UTC  CROP  P05 P05_c01.jpg scan_box=38,1087,205,1172 size=700x356 on=G04
2026-12-02 08:45:00 UTC  CROP  P06 P06_c01.jpg scan_box=334,1085,558,1167 size=700x256 on=G04
2026-12-02 08:45:00 UTC  CROP  P07 P07_c01.jpg scan_box=622,1076,770,1143 size=700x317 on=G04
2026-12-02 08:45:00 UTC  CROP  P09 P09_c01.jpg scan_box=924,1093,1062,1151 size=700x294 on=G04
2026-12-02 08:45:00 UTC  CROP  P10 P10_c01.jpg scan_box=825,1143,940,1185 size=700x256 on=G04
2026-12-02 08:45:00 UTC  CROP  P11 P11_c01.jpg scan_box=1070,1060,1278,1116 size=700x188 on=G04
2026-12-02 08:45:01 UTC  CROP  P13 P13_c01.jpg scan_box=1068,1151,1212,1220 size=700x335 on=G04
2026-12-02 08:45:01 UTC  CROP  P14 P14_c01.jpg scan_box=1211,1142,1316,1210 size=700x453 on=G04
2026-12-02 08:45:01 UTC  CROP  P15 P15_c01.jpg scan_box=1302,1142,1476,1210 size=700x274 on=G04
2026-12-02 08:45:11 UTC  CROP  P17 P17_c01.jpg scan_box=1241,1181,1349,1245 size=700x415 on=G04
2026-12-02 08:45:12 UTC  CROP  P18 P18_c01.jpg scan_box=1294,1202,1363,1272 size=690x700 on=G04
2026-12-02 08:45:13 UTC  CROP  P19 P19_c01.jpg scan_box=1508,1026,1659,1150 size=700x575 on=G04
2026-12-02 08:45:13 UTC  CROP  P20 P20_c01.jpg scan_box=1507,1164,1676,1227 size=700x261 on=G04
2026-12-02 08:45:13 UTC  CROP  P21 P21_c01.jpg scan_box=28,1183,201,1284 size=700x409 on=G04
2026-12-02 08:45:14 UTC  CROP  P22 P22_c01.jpg scan_box=28,1296,197,1374 size=700x323 on=G04
2026-12-02 08:45:14 UTC  CROP  P23 P23_c01.jpg scan_box=28,1362,216,1445 size=700x309 on=G04
2026-12-02 08:45:14 UTC  CROP  P24 P24_c01.jpg scan_box=210,1326,577,1416 size=700x172
2026-12-02 08:45:15 UTC  CROP  P25 P25_c01.jpg scan_box=329,1400,572,1471 size=700x205
2026-12-02 08:45:15 UTC  CROP  P26 P26_c01.jpg scan_box=481,1407,588,1465 size=700x379
2026-12-02 08:45:15 UTC  CROP  P27 P27_c01.jpg scan_box=416,1446,577,1506 size=700x261
2026-12-02 08:45:15 UTC  CROP  P28 P28_c01.jpg scan_box=614,1338,982,1418 size=700x152
2026-12-02 08:45:16 UTC  CROP  P29 P29_c01.jpg scan_box=1064,1332,1503,1415 size=700x132
2026-12-02 08:45:16 UTC  CROP  P30 P30_c01.jpg scan_box=1077,1408,1413,1474 size=700x138
2026-12-02 08:45:16 UTC  CROP  P31 P31_c01.jpg scan_box=1324,1466,1492,1528 size=700x258
2026-12-02 08:45:16 UTC  CROP  P32 P32_c01.jpg scan_box=1221,1512,1494,1573 size=700x156 on=G05
2026-12-02 08:45:16 UTC  CROP  P33 P33_c01.jpg scan_box=1059,1559,1388,1622 size=700x134 on=G05
2026-12-02 08:45:17 UTC  CROP  P34 P34_c01.jpg scan_box=1056,1614,1392,1681 size=700x140 on=G05
2026-12-02 08:45:17 UTC  CROP  P36 P36_c01.jpg scan_box=1497,1495,1675,1571 size=700x299 on=G05
2026-12-02 08:45:17 UTC  CROP  P37 P37_c01.jpg scan_box=1485,1549,1679,1645 size=700x346 on=G05
2026-12-02 08:45:17 UTC  CROP  P39 P39_c01.jpg scan_box=19,1505,441,1629 size=700x206 on=page.jpg
2026-12-02 08:45:18 UTC  CROP  P40 P40_c01.jpg scan_box=19,1613,430,1726 size=700x192 on=page.jpg
2026-12-02 08:45:18 UTC  CROP  P41 P41_c01.jpg scan_box=15,1691,437,1857 size=700x275 on=page.jpg
2026-12-02 08:45:18 UTC  CROP  P42 P42_c01.jpg scan_box=1230,1676,1659,1795 size=700x194
2026-12-02 08:45:18 UTC  CROP  P43 P43_c01.jpg scan_box=11,1954,209,2082 size=700x453 on=page.jpg
2026-12-02 08:45:18 UTC  CROP  P44 P44_c01.jpg scan_box=201,1861,449,1981 size=700x339 on=page.jpg
2026-12-02 08:45:18 UTC  CROP  P45 P45_c01.jpg scan_box=286,1849,588,1973 size=700x287 on=page.jpg
2026-12-02 08:45:19 UTC  CROP  P46 P46_c01.jpg scan_box=352,2116,515,2198 size=700x352 on=page.jpg
2026-12-02 08:45:19 UTC  CROP  P48 P48_c01.jpg scan_box=783,1864,960,1941 size=700x305
2026-12-02 08:45:19 UTC  CROP  P49 P49_c01.jpg scan_box=1185,1835,1365,1908 size=700x284
2026-12-02 08:45:19 UTC  CROP  P50 P50_c01.jpg scan_box=1295,1835,1488,1913 size=700x283
2026-12-02 08:45:19 UTC  CROP  P51 P51_c01.jpg scan_box=1050,1889,1285,1980 size=700x271
2026-12-02 08:45:19 UTC  CROP  P52 P52_c01.jpg scan_box=1235,1888,1470,2015 size=700x378
2026-12-02 08:45:20 UTC  CROP  P53 P53_c01.jpg scan_box=1252,2013,1482,2065 size=700x158
2026-12-02 08:45:20 UTC  CROP  P55 P55_c01.jpg scan_box=1270,2090,1425,2143 size=700x239
2026-12-02 08:45:20 UTC  CROP  P57 P57_c01.jpg scan_box=1485,1836,1647,1911 size=700x324
2026-12-02 08:45:20 UTC  CROP  P58 P58_c01.jpg scan_box=1498,1886,1657,1952 size=700x291
2026-12-02 08:45:20 UTC  CROP  P60 P60_c01.jpg scan_box=1489,1999,1630,2063 size=700x318
2026-12-02 08:45:20 UTC  CROP  P61 P61_c01.jpg scan_box=1489,2061,1659,2161 size=700x412
2026-12-02 08:45:20 UTC  CROP  P62 P62_c01.jpg scan_box=1525,2161,1628,2195 size=700x231
2026-12-02 08:46:49 UTC  CROP  P15 P15_c02.jpg scan_box=1206,1148,1486,1238 size=700x225 on=G04
2026-12-02 08:46:49 UTC  CROP  P39 P39_c02.jpg scan_box=178,1524,399,1672 size=700x469 on=page.jpg
2026-12-02 08:46:50 UTC  CROP  P46 P46_c02.jpg scan_box=267,2116,515,2194 size=700x220 on=page.jpg
2026-12-02 08:48:02 UTC  READINGS  places=51 letters=102 seen_sha256=a075d3f9677894b327f69d3b687ae8a9bfdc45bc95550666a2ed0018077c754f
2026-12-02 08:50:23 UTC  CROP  X01 X01_c01.jpg scan_box=1204,1151,1458,1235 size=700x231 on=G04
2026-12-02 08:50:24 UTC  CROP  X02 X02_c01.jpg scan_box=1280,1691,1412,1771 size=700x424 on=G05
2026-12-02 09:02:08 UTC  APPLY  places=51 changed=19 page_sha256=603884fb6dec1c224841e1eb27955d941fe48f415b5f67c50e45223c588898d9 answers_sha256=723e5b62cd36786534f49aa88648fd14b35f9fcd41cf617fc836ebf29000c287 unknown_commands=0
2026-12-02 09:02:09 UTC  DONE  all conditions hold
2026-12-02 09:03:38 UTC  DONE  all conditions hold
```
