# How the run worked: FIXA117_69_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA117_69_025

Page: cote 69, scan 25. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 29 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:56:23 UTC  PLACES  places=39 pictures=6 his=0 placed_by_map=0
2026-12-01 10:56:51 UTC  CROP  P01 P01_c01.jpg scan_box=852,85,925,143 size=700x556
2026-12-01 10:56:51 UTC  CROP  P02 P02_c01.jpg scan_box=938,151,1025,211 size=700x483
2026-12-01 10:56:51 UTC  CROP  P03 P03_c01.jpg scan_box=1233,149,1526,219 size=700x167
2026-12-01 10:56:51 UTC  CROP  P05 P05_c01.jpg scan_box=566,275,930,338 size=700x121
2026-12-01 10:56:52 UTC  CROP  P06 P06_c01.jpg scan_box=870,342,954,413 size=700x592
2026-12-01 10:56:52 UTC  CROP  P08 P08_c01.jpg scan_box=1408,366,1647,426 size=700x176
2026-12-01 10:56:52 UTC  CROP  P09 P09_c01.jpg scan_box=619,425,916,493 size=700x160
2026-12-01 10:56:53 UTC  CROP  P10 P10_c01.jpg scan_box=1288,443,1531,496 size=700x153
2026-12-01 10:56:53 UTC  CROP  P11 P11_c01.jpg scan_box=344,509,613,598 size=700x232
2026-12-01 10:56:54 UTC  CROP  P12 P12_c01.jpg scan_box=668,510,816,560 size=700x236
2026-12-01 10:56:54 UTC  CROP  P13 P13_c01.jpg scan_box=846,579,1116,646 size=700x174
2026-12-01 10:56:54 UTC  CROP  P14 P14_c01.jpg scan_box=382,679,517,731 size=700x270
2026-12-01 10:56:55 UTC  CROP  P15 P15_c01.jpg scan_box=923,655,1017,724 size=700x514
2026-12-01 10:56:55 UTC  CROP  P17 P17_c01.jpg scan_box=629,749,1034,836 size=700x150
2026-12-01 10:56:56 UTC  CROP  P19 P19_c01.jpg scan_box=1490,855,1615,909 size=700x302
2026-12-01 10:56:56 UTC  CROP  P20 P20_c01.jpg scan_box=778,925,1428,1025 size=700x108 on=page.jpg
2026-12-01 10:56:56 UTC  CROP  P21 P21_c01.jpg scan_box=328,997,774,1153 size=700x245 on=page.jpg
2026-12-01 10:56:57 UTC  CROP  P21 P21_c02.jpg scan_box=770,993,1196,1125 size=700x217 on=page.jpg
2026-12-01 10:56:57 UTC  CROP  P22 P22_c01.jpg scan_box=1143,1157,1372,1254 size=700x297 on=page.jpg
2026-12-01 10:56:57 UTC  CROP  P23 P23_c01.jpg scan_box=1343,1242,1570,1307 size=700x200
2026-12-01 10:57:04 UTC  CROP  P24 P24_c01.jpg scan_box=534,1329,659,1397 size=700x381
2026-12-01 10:57:04 UTC  CROP  P25 P25_c01.jpg scan_box=1405,1381,1594,1463 size=700x304
2026-12-01 10:57:04 UTC  CROP  P26 P26_c01.jpg scan_box=739,1531,920,1606 size=700x290
2026-12-01 10:57:05 UTC  CROP  P27 P27_c01.jpg scan_box=920,1512,1002,1580 size=700x580
2026-12-01 10:57:06 UTC  CROP  P28 P28_c01.jpg scan_box=1337,1511,1424,1574 size=700x507
2026-12-01 10:57:09 UTC  CROP  P30 P30_c01.jpg scan_box=1369,1570,1654,1666 size=700x236
2026-12-01 10:57:09 UTC  CROP  P31 P31_c01.jpg scan_box=373,1661,668,1779 size=700x280
2026-12-01 10:57:09 UTC  CROP  P31 P31_c02.jpg scan_box=750,1717,1186,1798 size=700x130 on=G05
2026-12-01 10:57:35 UTC  CROP  P03 P03_c02.jpg scan_box=368,51,513,92 size=700x198 on=G01
2026-12-01 10:57:36 UTC  CROP  P13 P13_c02.jpg scan_box=923,609,985,641 size=700x361
2026-12-01 10:57:37 UTC  CROP  P20 P20_c02.jpg scan_box=369,1001,730,1141 size=700x271 on=page.jpg
2026-12-01 10:57:39 UTC  CROP  P21 P21_c03.jpg scan_box=341,997,602,1137 size=700x375 on=page.jpg
2026-12-01 10:57:40 UTC  CROP  P22 P22_c02.jpg scan_box=1207,1169,1364,1250 size=700x361 on=page.jpg
2026-12-01 10:57:45 UTC  CROP  P31 P31_c03.jpg scan_box=599,1667,644,1726 size=534x700
2026-12-01 10:57:46 UTC  CROP  P32 P32_c01.jpg scan_box=528,1835,624,1894 size=700x430
2026-12-01 10:57:48 UTC  CROP  P33 P33_c01.jpg scan_box=1476,1797,1584,1890 size=700x603
2026-12-01 10:57:50 UTC  CROP  P34 P34_c01.jpg scan_box=493,1926,596,2009 size=700x564
2026-12-01 10:57:51 UTC  CROP  P35 P35_c01.jpg scan_box=604,1931,806,2001 size=700x243
2026-12-01 10:57:52 UTC  CROP  P36 P36_c01.jpg scan_box=1088,2032,1168,2098 size=700x578
2026-12-01 10:57:53 UTC  CROP  P37 P37_c01.jpg scan_box=1199,1970,1669,2111 size=700x210 on=page.jpg
2026-12-01 10:57:54 UTC  CROP  P38 P38_c01.jpg scan_box=1389,2101,1486,2183 size=700x592
2026-12-01 10:57:54 UTC  CROP  P39 P39_c01.jpg scan_box=799,2203,964,2270 size=700x284
2026-12-01 10:58:31 UTC  READINGS  places=39 letters=66 seen_sha256=7d2964e895c788c938686a47be0d3a074f451ae9159ebc861537a65b1cf66abd
2026-12-01 10:59:03 UTC  CROP  P21 P21_c04.jpg scan_box=569,1005,666,1101 size=700x693 on=page.jpg
2026-12-01 10:59:05 UTC  CROP  P20 P20_c03.jpg scan_box=778,921,1031,1013 size=700x255 on=page.jpg
2026-12-01 10:59:06 UTC  CROP  P20 P20_c04.jpg scan_box=1043,913,1400,1009 size=700x188 on=page.jpg
2026-12-01 10:59:09 UTC  CROP  P31 P31_c04.jpg scan_box=389,1731,492,1791 size=700x408 on=G05
2026-12-01 10:59:16 UTC  CROP  P31 P31_c05.jpg scan_box=833,1714,940,1765 size=700x334 on=G05
2026-12-01 10:59:20 UTC  CROP  P31 P31_c06.jpg scan_box=1054,1722,1154,1772 size=700x350 on=G05
2026-12-01 10:59:23 UTC  CROP  P37 P37_c02.jpg scan_box=1299,1978,1669,2067 size=700x168 on=page.jpg
2026-12-01 11:00:56 UTC  APPLY  places=39 changed=8 page_sha256=c02a3c432e746eb221b3f9534ff6195f8dad1b7ca7fcf2dd07ad52a219cae63a answers_sha256=ae0ee000e5635124ac2360086ba86afd1059cbc23bd75f82dc360d3ed2f0f1d4 unknown_commands=0
2026-12-01 11:01:33 UTC  DONE  all conditions hold
2026-12-01 15:44:44 UTC  DONE  all conditions hold
```
