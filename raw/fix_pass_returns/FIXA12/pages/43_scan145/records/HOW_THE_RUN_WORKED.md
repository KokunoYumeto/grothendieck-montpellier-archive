# How the run worked: FIXA12_43_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA12_43_145

Page: cote 43, scan 145. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 49 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| STROKE | 30 |

| confidence | places |
|---|---|
| high | 34 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:37:43 UTC  PLACES  places=38 pictures=5 his=0 placed_by_map=0
2026-12-01 10:38:08 UTC  CROP  P01 P01_c01.jpg scan_box=320,157,409,217 size=700x472
2026-12-01 10:38:08 UTC  CROP  P02 P02_c01.jpg scan_box=1374,162,1586,236 size=700x244
2026-12-01 10:38:09 UTC  CROP  P03 P03_c01.jpg scan_box=854,205,936,282 size=700x657
2026-12-01 10:38:09 UTC  CROP  P04 P04_c01.jpg scan_box=311,264,390,330 size=700x585
2026-12-01 10:38:10 UTC  CROP  P05 P05_c01.jpg scan_box=842,282,918,349 size=700x617
2026-12-01 10:38:10 UTC  CROP  P06 P06_c01.jpg scan_box=244,334,455,409 size=700x249
2026-12-01 10:38:11 UTC  CROP  P07 P07_c01.jpg scan_box=680,343,754,408 size=700x615
2026-12-01 10:38:11 UTC  CROP  P08 P08_c01.jpg scan_box=1033,331,1376,406 size=700x153
2026-12-01 10:38:12 UTC  CROP  P09 P09_c01.jpg scan_box=712,442,1029,520 size=700x172
2026-12-01 10:38:25 UTC  CROP  P10 P10_c01.jpg scan_box=1232,511,1315,574 size=700x531
2026-12-01 10:38:25 UTC  CROP  P11 P11_c01.jpg scan_box=822,579,1019,655 size=700x270
2026-12-01 10:38:26 UTC  CROP  P12 P12_c01.jpg scan_box=570,671,785,748 size=700x251
2026-12-01 10:38:27 UTC  CROP  P12 P12_c02.jpg scan_box=807,657,1066,728 size=700x192
2026-12-01 10:38:27 UTC  CROP  P12 P12_c03.jpg scan_box=1079,655,1348,732 size=700x200
2026-12-01 10:38:27 UTC  CROP  P12 P12_c04.jpg scan_box=904,736,1176,798 size=700x160
2026-12-01 10:38:28 UTC  CROP  P13 P13_c01.jpg scan_box=524,907,885,999 size=700x178
2026-12-01 10:38:28 UTC  CROP  P13 P13_c02.jpg scan_box=536,987,824,1055 size=700x165
2026-12-01 10:38:29 UTC  CROP  P13 P13_c03.jpg scan_box=991,905,1426,1040 size=700x217
2026-12-01 10:38:38 UTC  CROP  P14 P14_c01.jpg scan_box=754,1070,1078,1146 size=700x164
2026-12-01 10:38:39 UTC  CROP  P14 P14_c02.jpg scan_box=1064,1078,1361,1186 size=700x255
2026-12-01 10:38:39 UTC  CROP  P15 P15_c01.jpg scan_box=1049,1159,1232,1231 size=700x275
2026-12-01 10:38:40 UTC  CROP  P15 P15_c02.jpg scan_box=1222,1150,1580,1248 size=700x192
2026-12-01 10:38:40 UTC  CROP  P16 P16_c01.jpg scan_box=904,1241,1045,1307 size=700x328
2026-12-01 10:38:41 UTC  CROP  P17 P17_c01.jpg scan_box=861,1293,940,1360 size=700x594
2026-12-01 10:38:41 UTC  CROP  P18 P18_c01.jpg scan_box=692,1344,827,1422 size=700x404
2026-12-01 10:38:41 UTC  CROP  P19 P19_c01.jpg scan_box=1099,1345,1184,1411 size=700x544
2026-12-01 10:38:42 UTC  CROP  P20 P20_c01.jpg scan_box=666,1410,745,1468 size=700x514
2026-12-01 10:38:42 UTC  CROP  P21 P21_c01.jpg scan_box=1186,1403,1252,1463 size=700x636
2026-12-01 10:41:16 UTC  CROP  P22 P22_c01.jpg scan_box=1285,1408,1352,1469 size=700x637
2026-12-01 10:41:17 UTC  CROP  P23 P23_c01.jpg scan_box=592,1460,655,1514 size=700x600
2026-12-01 10:41:17 UTC  CROP  P24 P24_c01.jpg scan_box=857,1463,1003,1526 size=700x302
2026-12-01 10:41:18 UTC  CROP  P25 P25_c01.jpg scan_box=1051,1459,1251,1529 size=700x245
2026-12-01 10:41:18 UTC  CROP  P26 P26_c01.jpg scan_box=316,1524,532,1593 size=700x224
2026-12-01 10:41:30 UTC  CROP  P27 P27_c01.jpg scan_box=718,1521,826,1597 size=700x493
2026-12-01 10:41:30 UTC  CROP  P28 P28_c01.jpg scan_box=910,1576,1031,1638 size=700x359
2026-12-01 10:41:31 UTC  CROP  P29 P29_c01.jpg scan_box=414,1639,585,1707 size=700x278
2026-12-01 10:41:31 UTC  CROP  P30 P30_c01.jpg scan_box=1298,1638,1558,1713 size=700x202
2026-12-01 10:41:32 UTC  CROP  P30 P30_c02.jpg scan_box=1547,1632,1727,1708 size=700x296
2026-12-01 10:41:39 UTC  CROP  P31 P31_c01.jpg scan_box=536,1755,751,1849 size=700x306
2026-12-01 10:41:40 UTC  CROP  P31 P31_c02.jpg scan_box=749,1746,1018,1839 size=700x242
2026-12-01 10:41:40 UTC  CROP  P31 P31_c03.jpg scan_box=1009,1753,1278,1853 size=700x260
2026-12-01 10:41:41 UTC  CROP  P31 P31_c04.jpg scan_box=981,1771,1085,1873 size=700x687 on=G05
2026-12-01 10:41:41 UTC  CROP  P32 P32_c01.jpg scan_box=451,1853,649,1919 size=700x233
2026-12-01 10:41:42 UTC  CROP  P33 P33_c01.jpg scan_box=1481,1846,1625,1921 size=700x365
2026-12-01 10:41:51 UTC  CROP  P34 P34_c01.jpg scan_box=1482,1908,1582,1969 size=700x427
2026-12-01 10:41:52 UTC  CROP  P35 P35_c01.jpg scan_box=453,1960,540,2031 size=700x571
2026-12-01 10:41:52 UTC  CROP  P36 P36_c01.jpg scan_box=927,1963,1038,2036 size=700x460
2026-12-01 10:41:53 UTC  CROP  P37 P37_c01.jpg scan_box=1259,1963,1359,2020 size=700x399
2026-12-01 10:41:53 UTC  CROP  P38 P38_c01.jpg scan_box=631,2027,699,2086 size=700x607
2026-12-01 10:42:39 UTC  READINGS  places=38 letters=38 seen_sha256=a7a6507e879d04bbafc91080a4c435b0832000d3354c192bc51d06c494cc6eb4
2026-12-01 10:42:52 UTC  CROP  P25 P25_c02.jpg scan_box=1498,1410,1578,1467 size=700x499
2026-12-01 10:42:52 UTC  CROP  P29 P29_c02.jpg scan_box=430,1645,514,1698 size=700x442
2026-12-01 10:42:53 UTC  CROP  P35 P35_c02.jpg scan_box=465,1970,539,2032 size=700x586
2026-12-01 10:43:42 UTC  APPLY  places=38 changed=9 page_sha256=fb49c91481bca2f862b74a367f7937e614fd449c4aa75185c9e6096b90f625e6 answers_sha256=c221ee10a3c7fdd94a3444d009d908350f9d16571008f52e11de959afac7d6ed unknown_commands=0
2026-12-01 10:43:50 UTC  DONE  all conditions hold
2026-12-01 11:08:06 UTC  DONE  all conditions hold
```
