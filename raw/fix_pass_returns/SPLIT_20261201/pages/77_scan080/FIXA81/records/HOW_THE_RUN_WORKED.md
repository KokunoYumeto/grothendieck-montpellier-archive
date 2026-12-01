# How the run worked: FIXA81_77_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA81_77_080

Page: cote 77, scan 80. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 47 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:39:10 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=22
2026-12-01 15:39:34 UTC  CROP  P01 P01_c01.jpg scan_box=474,51,758,162 size=700x274
2026-12-01 15:39:34 UTC  CROP  P01 P01_c02.jpg scan_box=762,48,1220,170 size=700x186
2026-12-01 15:39:34 UTC  CROP  P01 P01_c03.jpg scan_box=1344,46,1599,156 size=700x302
2026-12-01 15:39:34 UTC  CROP  P02 P02_c01.jpg scan_box=1104,168,1211,259 size=700x595
2026-12-01 15:39:34 UTC  CROP  P04 P04_c01.jpg scan_box=363,275,618,385 size=700x302
2026-12-01 15:39:34 UTC  CROP  P04 P04_c02.jpg scan_box=621,276,976,386 size=700x217
2026-12-01 15:39:34 UTC  CROP  P05 P05_c01.jpg scan_box=1185,393,1291,481 size=700x581
2026-12-01 15:39:34 UTC  CROP  P06 P06_c01.jpg scan_box=1525,388,1613,480 size=670x700
2026-12-01 15:39:34 UTC  CROP  P07 P07_c01.jpg scan_box=643,523,1022,611 size=700x163
2026-12-01 15:39:42 UTC  CROP  P09 P09_c01.jpg scan_box=1268,623,1388,729 size=700x618
2026-12-01 15:39:42 UTC  CROP  P10 P10_c01.jpg scan_box=581,803,1037,899 size=700x147
2026-12-01 15:39:42 UTC  CROP  P10 P10_c02.jpg scan_box=1152,761,1633,899 size=700x201
2026-12-01 15:39:42 UTC  CROP  P12 P12_c01.jpg scan_box=599,944,871,1132 size=700x484
2026-12-01 15:39:42 UTC  CROP  P12 P12_c02.jpg scan_box=888,951,1252,1121 size=700x327
2026-12-01 15:39:42 UTC  CROP  P12 P12_c03.jpg scan_box=1211,947,1562,1120 size=700x345
2026-12-01 15:39:42 UTC  CROP  P14 P14_c01.jpg scan_box=606,1175,1172,1318 size=700x177
2026-12-01 15:39:42 UTC  CROP  P14 P14_c02.jpg scan_box=1348,1170,1579,1311 size=700x427
2026-12-01 15:39:42 UTC  CROP  P15 P15_c01.jpg scan_box=227,1374,357,1451 size=700x415
2026-12-01 15:39:55 UTC  CROP  P16 P16_c01.jpg scan_box=697,1366,914,1484 size=700x381
2026-12-01 15:39:55 UTC  CROP  P17 P17_c01.jpg scan_box=642,1523,1009,1632 size=700x208
2026-12-01 15:39:55 UTC  CROP  P19 P19_c01.jpg scan_box=1436,1475,1598,1618 size=700x618
2026-12-01 15:39:55 UTC  CROP  P20 P20_c01.jpg scan_box=224,1666,615,1814 size=700x265
2026-12-01 15:39:55 UTC  CROP  P20 P20_c02.jpg scan_box=611,1670,1152,1813 size=700x185
2026-12-01 15:39:55 UTC  CROP  P20 P20_c03.jpg scan_box=1155,1659,1425,1754 size=700x246
2026-12-01 15:39:56 UTC  CROP  P21 P21_c01.jpg scan_box=93,1772,405,1858 size=700x193
2026-12-01 15:39:56 UTC  CROP  P22 P22_c01.jpg scan_box=836,1764,1626,1858 size=700x83
2026-12-01 15:39:56 UTC  CROP  P23 P23_c01.jpg scan_box=214,1844,444,1920 size=700x231
2026-12-01 15:40:04 UTC  CROP  P24 P24_c01.jpg scan_box=229,1915,355,1989 size=700x411
2026-12-01 15:40:04 UTC  CROP  P24 P24_c02.jpg scan_box=673,1844,1165,1956 size=700x159
2026-12-01 15:40:04 UTC  CROP  P24 P24_c03.jpg scan_box=1276,1858,1521,1946 size=700x251
2026-12-01 15:40:04 UTC  CROP  P25 P25_c01.jpg scan_box=1296,1982,1437,2060 size=700x387
2026-12-01 15:40:04 UTC  CROP  P26 P26_c01.jpg scan_box=245,2056,733,2189 size=700x191
2026-12-01 15:40:04 UTC  CROP  P26 P26_c02.jpg scan_box=748,2049,1212,2167 size=700x178
2026-12-01 15:40:04 UTC  CROP  P26 P26_c03.jpg scan_box=1206,2075,1573,2171 size=700x183
2026-12-01 15:40:04 UTC  CROP  P26 P26_c04.jpg scan_box=238,2186,747,2268 size=700x113
2026-12-01 15:40:04 UTC  CROP  P26 P26_c05.jpg scan_box=721,2180,1403,2270 size=700x92
2026-12-01 15:40:04 UTC  CROP  P28 P28_c01.jpg scan_box=734,2253,1116,2326 size=700x134
2026-12-01 15:40:04 UTC  CROP  P28 P28_c02.jpg scan_box=1157,2246,1617,2324 size=700x119
2026-12-01 15:40:31 UTC  CROP  P04 P04_c03.jpg scan_box=363,274,463,376 size=686x700
2026-12-01 15:40:31 UTC  CROP  P10 P10_c03.jpg scan_box=1308,770,1637,896 size=700x268
2026-12-01 15:40:31 UTC  CROP  P12 P12_c04.jpg scan_box=759,981,850,1115 size=475x700
2026-12-01 15:40:31 UTC  CROP  P20 P20_c04.jpg scan_box=417,1681,1017,1798 size=700x136
2026-12-01 15:40:31 UTC  CROP  P20 P20_c05.jpg scan_box=1067,1652,1397,1754 size=700x216
2026-12-01 15:40:31 UTC  CROP  P22 P22_c02.jpg scan_box=1421,1752,1608,1838 size=700x322
2026-12-01 15:40:31 UTC  CROP  P24 P24_c04.jpg scan_box=968,1836,1125,1895 size=700x263
2026-12-01 15:40:31 UTC  CROP  P26 P26_c06.jpg scan_box=243,2096,832,2191 size=700x113
2026-12-01 15:40:32 UTC  CROP  P28 P28_c03.jpg scan_box=1352,2248,1625,2322 size=700x190
2026-12-01 15:41:21 UTC  READINGS  places=22 letters=32 seen_sha256=15230d3ea9f5c6d7593bc888877de9d90b8775abbe78ce7c3207674cbc53091a
2026-12-01 15:41:46 UTC  CROP  P12 P12_c05.jpg scan_box=1462,979,1550,1067 size=700x700
2026-12-01 15:41:46 UTC  CROP  P20 P20_c06.jpg scan_box=1056,1660,1271,1766 size=700x345
2026-12-01 15:41:46 UTC  CROP  P20 P20_c07.jpg scan_box=1251,1670,1421,1752 size=700x338
2026-12-01 15:41:46 UTC  CROP  P19 P19_c02.jpg scan_box=1453,1534,1589,1623 size=700x458
2026-12-01 15:41:46 UTC  CROP  P24 P24_c05.jpg scan_box=1287,1860,1508,1941 size=700x257
2026-12-01 15:41:46 UTC  CROP  P25 P25_c02.jpg scan_box=1316,1994,1401,2051 size=700x469
2026-12-01 15:41:46 UTC  CROP  P28 P28_c04.jpg scan_box=1335,2242,1638,2321 size=700x183
2026-12-01 15:41:46 UTC  CROP  P28 P28_c05.jpg scan_box=1164,2257,1326,2313 size=700x242
2026-12-01 15:43:42 UTC  APPLY  places=22 changed=5 page_sha256=eddbe72eb40c84fa3e1a8eaba9fd1ae5246bbbd937263500bf065ba3d05493d8 answers_sha256=06fdbbb84bd80a383ec598562668cdfcfa26d800f6fcd2d6e84b6b08f5eb81c5 unknown_commands=0
2026-12-01 15:44:23 UTC  DONE  all conditions hold
2026-12-01 15:44:45 UTC  DONE  all conditions hold
```
