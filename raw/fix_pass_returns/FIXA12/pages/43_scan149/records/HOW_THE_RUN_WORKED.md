# How the run worked: FIXA12_43_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA12_43_149

Page: cote 43, scan 149. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 16 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:51:56 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=0
2026-12-01 10:52:27 UTC  CROP  P12 P12_c01.jpg scan_box=330,1044,493,1145 size=700x434
2026-12-01 10:52:27 UTC  CROP  P12 P12_c02.jpg scan_box=1171,97,1451,185 size=700x220 on=G01
2026-12-01 10:52:28 UTC  CROP  P12 P12_c03.jpg scan_box=286,1566,561,1704 size=700x351 on=page.jpg
2026-12-01 10:52:28 UTC  CROP  P01 P01_c01.jpg scan_box=575,53,835,172 size=700x320 on=page.jpg
2026-12-01 10:52:29 UTC  CROP  P02 P02_c01.jpg scan_box=419,170,579,238 size=700x298
2026-12-01 10:52:29 UTC  CROP  P03 P03_c01.jpg scan_box=1159,165,1439,279 size=700x285
2026-12-01 10:52:44 UTC  CROP  P04 P04_c01.jpg scan_box=1125,276,1468,370 size=700x192
2026-12-01 10:52:45 UTC  CROP  P05 P05_c01.jpg scan_box=802,356,1010,454 size=700x330
2026-12-01 10:52:45 UTC  CROP  P06 P06_c01.jpg scan_box=1214,388,1375,475 size=700x378
2026-12-01 10:52:46 UTC  CROP  P07 P07_c01.jpg scan_box=280,472,409,549 size=700x418
2026-12-01 10:52:46 UTC  CROP  P08 P08_c01.jpg scan_box=1104,468,1255,551 size=700x385
2026-12-01 10:52:47 UTC  CROP  P09 P09_c01.jpg scan_box=551,699,790,793 size=700x275
2026-12-01 10:53:04 UTC  CROP  P10 P10_c01.jpg scan_box=1252,784,1346,887 size=639x700 on=G01
2026-12-01 10:53:04 UTC  CROP  P11 P11_c01.jpg scan_box=762,926,869,1006 size=700x523
2026-12-01 10:53:05 UTC  CROP  P12 P12_c04.jpg scan_box=321,1176,657,1282 size=700x221
2026-12-01 10:53:05 UTC  CROP  P12 P12_c05.jpg scan_box=660,1176,797,1279 size=700x526
2026-12-01 10:53:06 UTC  CROP  P12 P12_c06.jpg scan_box=818,1170,1041,1284 size=700x358
2026-12-01 10:53:06 UTC  CROP  P13 P13_c01.jpg scan_box=1180,1181,1368,1282 size=700x376
2026-12-01 10:53:35 UTC  CROP  P14 P14_c01.jpg scan_box=319,1320,516,1421 size=700x359
2026-12-01 10:53:36 UTC  CROP  P15 P15_c01.jpg scan_box=956,1312,1279,1414 size=700x221
2026-12-01 10:53:36 UTC  CROP  P16 P16_c01.jpg scan_box=324,1500,491,1575 size=700x314
2026-12-01 10:53:37 UTC  CROP  P17 P17_c01.jpg scan_box=1228,1661,1339,1731 size=700x441
2026-12-01 10:53:37 UTC  CROP  P17 P17_c02.jpg scan_box=884,1612,1125,1742 size=700x378 on=page.jpg
2026-12-01 10:53:38 UTC  CROP  P18 P18_c01.jpg scan_box=308,1692,446,1792 size=700x507 on=page.jpg
2026-12-01 10:53:57 UTC  CROP  P19 P19_c01.jpg scan_box=740,1739,1005,1817 size=700x206
2026-12-01 10:53:57 UTC  CROP  P19 P19_c02.jpg scan_box=1011,1737,1175,1845 size=700x461
2026-12-01 10:53:58 UTC  CROP  P19 P19_c03.jpg scan_box=1246,1752,1460,1844 size=700x301
2026-12-01 10:53:58 UTC  CROP  P19 P19_c04.jpg scan_box=1457,1725,1654,1830 size=700x373
2026-12-01 10:53:59 UTC  CROP  P20 P20_c01.jpg scan_box=687,1885,916,1972 size=700x266
2026-12-01 10:53:59 UTC  CROP  P20 P20_c02.jpg scan_box=835,1897,1091,1970 size=700x200
2026-12-01 10:54:00 UTC  CROP  P21 P21_c01.jpg scan_box=1373,1913,1623,2033 size=700x336
2026-12-01 10:54:18 UTC  CROP  P19 P19_c05.jpg scan_box=1461,1773,1638,1824 size=700x202
2026-12-01 10:54:18 UTC  CROP  P20 P20_c03.jpg scan_box=699,1893,1087,1974 size=700x146
2026-12-01 10:54:19 UTC  CROP  P20 P20_c04.jpg scan_box=326,1505,1391,1581 size=700x50 on=G03
2026-12-01 10:54:19 UTC  CROP  P18 P18_c02.jpg scan_box=1298,587,1443,675 size=700x425 on=G01
2026-12-01 10:54:20 UTC  CROP  P21 P21_c02.jpg scan_box=1382,1979,1558,2023 size=700x175
2026-12-01 10:54:20 UTC  CROP  P09 P09_c02.jpg scan_box=556,705,660,780 size=700x505
2026-12-01 10:54:40 UTC  CROP  P20 P20_c05.jpg scan_box=318,1494,502,1574 size=700x304 on=G03
2026-12-01 10:54:41 UTC  CROP  P20 P20_c06.jpg scan_box=716,1550,961,1608 size=700x166 on=G03
2026-12-01 10:54:41 UTC  CROP  P07 P07_c02.jpg scan_box=282,348,414,434 size=700x456 on=G01
2026-12-01 10:54:42 UTC  CROP  P19 P19_c06.jpg scan_box=1514,1722,1597,1774 size=700x439
2026-12-01 10:54:42 UTC  CROP  P15 P15_c02.jpg scan_box=1120,1346,1262,1392 size=700x227
2026-12-01 10:55:09 UTC  READINGS  places=21 letters=33 seen_sha256=7d54ecf99a852e553262e6e395658756373828e01a1b331647e5165e5376f3bc
2026-12-01 10:55:28 UTC  CROP  P16 P16_c02.jpg scan_box=293,1471,793,1594 size=700x172 on=page.jpg
2026-12-01 10:55:28 UTC  CROP  P16 P16_c03.jpg scan_box=774,1463,1236,1586 size=700x186 on=page.jpg
2026-12-01 10:55:29 UTC  CROP  P16 P16_c04.jpg scan_box=1220,1448,1606,1578 size=700x236 on=page.jpg
2026-12-01 10:55:30 UTC  CROP  P16 P16_c05.jpg scan_box=293,1563,790,1666 size=700x145 on=page.jpg
2026-12-01 10:55:30 UTC  CROP  P16 P16_c06.jpg scan_box=774,1559,1224,1662 size=700x160 on=page.jpg
2026-12-01 10:55:30 UTC  CROP  P16 P16_c07.jpg scan_box=1212,1547,1610,1662 size=700x202 on=page.jpg
2026-12-01 10:56:01 UTC  CROP  P16 P16_c08.jpg scan_box=506,1578,718,1638 size=700x198
2026-12-01 10:56:01 UTC  CROP  P16 P16_c09.jpg scan_box=708,1585,940,1637 size=700x157
2026-12-01 10:56:02 UTC  CROP  P16 P16_c10.jpg scan_box=945,1586,1206,1640 size=700x145
2026-12-01 10:56:02 UTC  CROP  P16 P16_c11.jpg scan_box=1201,1577,1530,1635 size=700x123
2026-12-01 10:56:03 UTC  CROP  P16 P16_c12.jpg scan_box=1212,1620,1568,1716 size=700x189 on=page.jpg
2026-12-01 10:56:03 UTC  CROP  P12 P12_c07.jpg scan_box=666,1191,785,1259 size=700x400
2026-12-01 10:56:42 UTC  CROP  P16 P16_c13.jpg scan_box=1356,1550,1556,1636 size=700x301
2026-12-01 10:56:42 UTC  CROP  P06 P06_c02.jpg scan_box=1235,398,1369,459 size=700x319
2026-12-01 10:56:43 UTC  CROP  P05 P05_c02.jpg scan_box=802,371,891,446 size=700x590
2026-12-01 10:56:43 UTC  CROP  P16 P16_c14.jpg scan_box=1227,1506,1381,1554 size=700x218
2026-12-01 10:58:16 UTC  APPLY  places=21 changed=12 page_sha256=c15243b8bcaa5719ca815e2352624fd0be9b0892dc2367eb867f588960142f26 answers_sha256=462e8376f1fa5a05af09c9719b2a94402c4cc782519fc39577880993eccfa5a8 unknown_commands=0
2026-12-01 10:58:26 UTC  DONE  all conditions hold
2026-12-01 11:08:07 UTC  DONE  all conditions hold
```
