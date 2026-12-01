# How the run worked: FIXA18_161-2_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA18_161-2_009

Page: cote 161-2, scan 9. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 43 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

43 places listed.

| by choice | places |
|---|---|
| a letter | 37 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 29 |

| confidence | places |
|---|---|
| high | 40 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 11:03:43 UTC  PLACES  places=43 pictures=6 his=0 placed_by_map=42
2026-12-01 11:03:54 UTC  CROP  P01 P01_c01.jpg scan_box=319,88,384,148 size=700x646
2026-12-01 11:03:54 UTC  CROP  P02 P02_c01.jpg scan_box=480,87,544,147 size=700x656
2026-12-01 11:03:55 UTC  CROP  P03 P03_c01.jpg scan_box=611,202,808,267 size=700x231
2026-12-01 11:03:55 UTC  CROP  P04 P04_c01.jpg scan_box=1130,203,1369,268 size=700x190
2026-12-01 11:03:55 UTC  CROP  P05 P05_c01.jpg scan_box=276,280,915,350 size=700x77
2026-12-01 11:03:56 UTC  CROP  P07 P07_c01.jpg scan_box=558,342,781,458 size=700x364
2026-12-01 11:03:56 UTC  CROP  P07 P07_c02.jpg scan_box=915,342,1198,438 size=700x237
2026-12-01 11:03:57 UTC  CROP  P08 P08_c01.jpg scan_box=251,495,472,562 size=700x212
2026-12-01 11:04:12 UTC  CROP  P09 P09_c01.jpg scan_box=1383,560,1579,633 size=700x261
2026-12-01 11:04:13 UTC  CROP  P10 P10_c01.jpg scan_box=371,655,468,706 size=700x368
2026-12-01 11:04:13 UTC  CROP  P10 P10_c02.jpg scan_box=600,645,1079,756 size=700x162
2026-12-01 11:04:14 UTC  CROP  P10 P10_c03.jpg scan_box=1086,659,1386,742 size=700x194
2026-12-01 11:04:14 UTC  CROP  P11 P11_c01.jpg scan_box=759,761,834,812 size=700x476
2026-12-01 11:04:14 UTC  CROP  P12 P12_c01.jpg scan_box=629,825,893,895 size=700x186
2026-12-01 11:04:15 UTC  CROP  P12 P12_c02.jpg scan_box=1110,815,1467,896 size=700x159
2026-12-01 11:04:15 UTC  CROP  P15 P15_c01.jpg scan_box=792,974,1056,1042 size=700x180
2026-12-01 11:04:16 UTC  CROP  P16 P16_c01.jpg scan_box=1074,936,1597,1008 size=700x96
2026-12-01 11:04:47 UTC  CROP  P18 P18_c01.jpg scan_box=1304,1049,1422,1106 size=700x338
2026-12-01 11:04:47 UTC  CROP  P19 P19_c01.jpg scan_box=1427,1045,1583,1097 size=700x233
2026-12-01 11:04:47 UTC  CROP  P20 P20_c01.jpg scan_box=519,1128,630,1183 size=700x347
2026-12-01 11:04:48 UTC  CROP  P21 P21_c01.jpg scan_box=276,1164,919,1227 size=700x69
2026-12-01 11:04:48 UTC  CROP  P22 P22_c01.jpg scan_box=473,1273,557,1332 size=700x492
2026-12-01 11:04:49 UTC  CROP  P25 P25_c01.jpg scan_box=1441,1277,1549,1341 size=700x415
2026-12-01 11:04:49 UTC  CROP  P26 P26_c01.jpg scan_box=398,1357,525,1414 size=700x314
2026-12-01 11:04:50 UTC  CROP  P27 P27_c01.jpg scan_box=740,1425,919,1485 size=700x235
2026-12-01 11:04:50 UTC  CROP  P28 P28_c01.jpg scan_box=738,1501,1073,1551 size=700x104
2026-12-01 11:04:50 UTC  CROP  P29 P29_c01.jpg scan_box=1195,1467,1276,1512 size=700x389
2026-12-01 11:05:20 UTC  CROP  P30 P30_c01.jpg scan_box=620,1574,838,1644 size=700x225
2026-12-01 11:05:20 UTC  CROP  P31 P31_c01.jpg scan_box=877,1569,1168,1641 size=700x173
2026-12-01 11:05:20 UTC  CROP  P31 P31_c02.jpg scan_box=1154,1573,1482,1634 size=700x130
2026-12-01 11:05:21 UTC  CROP  P34 P34_c01.jpg scan_box=684,1656,795,1715 size=700x372
2026-12-01 11:05:21 UTC  CROP  P35 P35_c01.jpg scan_box=821,1648,1155,1719 size=700x149
2026-12-01 11:05:22 UTC  CROP  P37 P37_c01.jpg scan_box=854,1730,987,1782 size=700x274
2026-12-01 11:05:22 UTC  CROP  P38 P38_c01.jpg scan_box=708,1828,891,1881 size=700x203
2026-12-01 11:05:22 UTC  CROP  P40 P40_c01.jpg scan_box=1391,1817,1454,1881 size=689x700
2026-12-01 11:05:23 UTC  CROP  P41 P41_c01.jpg scan_box=692,1897,759,1959 size=700x648
2026-12-01 11:05:23 UTC  CROP  P42 P42_c01.jpg scan_box=1027,1895,1258,1957 size=700x188
2026-12-01 11:05:45 UTC  CROP  P32 P32_c01.jpg scan_box=425,1657,536,1712 size=700x347
2026-12-01 11:05:46 UTC  CROP  P33 P33_c01.jpg scan_box=553,1654,665,1715 size=700x381
2026-12-01 11:05:46 UTC  CROP  P36 P36_c01.jpg scan_box=1191,1637,1359,1714 size=700x321
2026-12-01 11:05:46 UTC  CROP  P39 P39_c01.jpg scan_box=1043,1817,1135,1881 size=700x487
2026-12-01 11:05:47 UTC  CROP  P43 P43_c01.jpg scan_box=25,1602,220,1813 size=647x700
2026-12-01 11:05:47 UTC  CROP  P43 P43_c02.jpg scan_box=22,1801,229,2056 size=568x700
2026-12-01 11:05:49 UTC  READINGS  places=43 letters=70 seen_sha256=18ef1309acdce00dc72135397dd02477a68902da0ab3d738625efc24f71a3cc9
2026-12-01 11:06:07 UTC  CROP  P25 P25_c02.jpg scan_box=1431,1288,1572,1352 size=700x318
2026-12-01 11:06:08 UTC  CROP  P28 P28_c02.jpg scan_box=570,1499,965,1565 size=700x117
2026-12-01 11:06:08 UTC  CROP  P37 P37_c02.jpg scan_box=874,1733,977,1780 size=700x319
2026-12-01 11:06:08 UTC  CROP  P39 P39_c02.jpg scan_box=1032,1815,1254,1884 size=700x218
2026-12-01 11:06:09 UTC  CROP  P14 P14_c01.jpg scan_box=1475,886,1628,964 size=700x357
2026-12-01 11:06:09 UTC  CROP  P17 P17_c01.jpg scan_box=853,1047,1045,1110 size=700x230
2026-12-01 11:06:46 UTC  APPLY  places=43 changed=11 page_sha256=96ef578691d13710555eb2a3703e7e486dd79bbe8f7298ab78fe06ad5df9ca5e answers_sha256=acca5e2337d86f0c6edbee0c1313e4ea1007ad03fe2f143e1bd2b63e8e2efdf9 unknown_commands=0
2026-12-01 11:06:59 UTC  DONE  all conditions hold
2026-12-01 11:34:26 UTC  DONE  all conditions hold
2026-12-01 11:35:14 UTC  DONE  all conditions hold
```
