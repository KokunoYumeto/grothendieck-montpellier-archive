# How the run worked: Q156x8_02_156-8_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_02_156-8_011

Page: cote 156-8, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 08:55:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 44 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

44 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 14 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 10 |
| STROKE | 25 |

| confidence | places |
|---|---|
| high | 38 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| changed, without a close-up | 1 |
| kept, on a close-up | 21 |
| kept, without a close-up | 5 |

Changed without a close-up: P12 (none (G02 x0.97)).

## The log

```
2026-12-03 08:48:53 UTC  PLACES  places=44 pictures=5 his=0 placed_by_map=51
2026-12-03 08:49:36 UTC  CROP  P01 P01_c01.jpg scan_box=583,62,754,126 size=700x262
2026-12-03 08:49:36 UTC  CROP  P02 P02_c01.jpg scan_box=562,150,683,215 size=700x376
2026-12-03 08:49:36 UTC  CROP  P05 P05_c01.jpg scan_box=951,350,1291,417 size=700x138
2026-12-03 08:49:36 UTC  CROP  P06 P06_c01.jpg scan_box=1289,331,1600,430 size=700x223
2026-12-03 08:49:36 UTC  CROP  P07 P07_c01.jpg scan_box=328,450,488,542 size=700x402
2026-12-03 08:49:37 UTC  CROP  P08 P08_c01.jpg scan_box=572,434,1232,516 size=700x87
2026-12-03 08:49:37 UTC  CROP  P09 P09_c01.jpg scan_box=521,608,848,682 size=700x158
2026-12-03 08:49:37 UTC  CROP  P10 P10_c01.jpg scan_box=425,678,571,750 size=700x345
2026-12-03 08:49:37 UTC  CROP  P13 P13_c01.jpg scan_box=987,667,1283,727 size=700x142
2026-12-03 08:49:37 UTC  CROP  P14 P14_c01.jpg scan_box=1342,653,1553,721 size=700x226
2026-12-03 08:49:38 UTC  CROP  P17 P17_c01.jpg scan_box=1241,795,1429,870 size=700x279
2026-12-03 08:49:38 UTC  CROP  P19 P19_c01.jpg scan_box=1093,865,1148,938 size=527x700 on=G03
2026-12-03 08:49:38 UTC  CROP  P20 P20_c01.jpg scan_box=226,775,479,941 size=700x459 on=G03
2026-12-03 08:49:38 UTC  CROP  P22 P22_c01.jpg scan_box=1068,964,1155,1034 size=700x563
2026-12-03 08:49:38 UTC  CROP  P23 P23_c01.jpg scan_box=1475,953,1577,1039 size=700x590
2026-12-03 08:49:39 UTC  CROP  P24 P24_c01.jpg scan_box=572,1059,649,1134 size=700x682
2026-12-03 08:49:39 UTC  CROP  P25 P25_c01.jpg scan_box=1022,1041,1115,1119 size=700x587
2026-12-03 08:50:11 UTC  CROP  P27 P27_c01.jpg scan_box=587,1137,686,1224 size=700x615
2026-12-03 08:50:11 UTC  CROP  P29 P29_c01.jpg scan_box=303,1200,865,1319 size=700x148
2026-12-03 08:50:11 UTC  CROP  P30 P30_c01.jpg scan_box=766,1220,981,1304 size=700x273
2026-12-03 08:50:11 UTC  CROP  P31 P31_c01.jpg scan_box=1209,1201,1390,1276 size=700x290
2026-12-03 08:50:11 UTC  CROP  P32 P32_c01.jpg scan_box=678,1287,976,1375 size=700x207
2026-12-03 08:50:12 UTC  CROP  P35 P35_c01.jpg scan_box=1095,1364,1299,1443 size=700x271
2026-12-03 08:50:12 UTC  CROP  P36 P36_c01.jpg scan_box=1334,1364,1554,1423 size=700x188
2026-12-03 08:50:12 UTC  CROP  P37 P37_c01.jpg scan_box=907,1457,1040,1522 size=700x342
2026-12-03 08:50:12 UTC  CROP  P38 P38_c01.jpg scan_box=1106,1438,1289,1508 size=700x268
2026-12-03 08:50:12 UTC  CROP  P39 P39_c01.jpg scan_box=556,1508,933,1704 size=700x364
2026-12-03 08:50:12 UTC  CROP  P40 P40_c01.jpg scan_box=910,1700,1008,1773 size=700x521
2026-12-03 08:50:13 UTC  CROP  P41 P41_c01.jpg scan_box=1055,1686,1193,1760 size=700x375
2026-12-03 08:50:13 UTC  CROP  P43 P43_c01.jpg scan_box=1069,1746,1192,1808 size=700x353
2026-12-03 08:50:13 UTC  CROP  P45 P45_c01.jpg scan_box=1206,1737,1648,1806 size=700x109
2026-12-03 08:50:13 UTC  CROP  P46 P46_c01.jpg scan_box=388,1818,451,1883 size=678x700
2026-12-03 08:50:13 UTC  CROP  P47 P47_c01.jpg scan_box=428,1814,492,1883 size=649x700
2026-12-03 08:50:14 UTC  CROP  P48 P48_c01.jpg scan_box=591,1813,743,1883 size=700x322
2026-12-03 08:50:14 UTC  CROP  P49 P49_c01.jpg scan_box=816,1793,928,1874 size=700x506
2026-12-03 08:50:14 UTC  CROP  P50 P50_c01.jpg scan_box=663,1867,823,1925 size=700x254
2026-12-03 08:50:14 UTC  CROP  P51 P51_c01.jpg scan_box=786,1860,963,1937 size=700x305
2026-12-03 08:50:47 UTC  CROP  P39 P39_c02.jpg scan_box=1329,1435,1544,1511 size=700x247
2026-12-03 08:50:47 UTC  CROP  P42 P42_c01.jpg scan_box=1310,1681,1441,1748 size=700x358
2026-12-03 08:50:47 UTC  CROP  P14 P14_c02.jpg scan_box=645,744,874,812 size=700x208
2026-12-03 08:50:48 UTC  CROP  P08 P08_c02.jpg scan_box=1356,337,1597,425 size=700x256
2026-12-03 08:50:48 UTC  CROP  X01 X01_c01.jpg scan_box=265,359,572,456 size=700x221 on=G01
2026-12-03 08:51:39 UTC  READINGS  places=44 letters=83 seen_sha256=736110ce6ead5bb9623000186d27b1f55bda71d465885120931ce565fd9a2cc9
2026-12-03 08:52:50 UTC  CROP  P32 P32_c02.jpg scan_box=857,1305,921,1356 size=700x558
2026-12-03 08:52:50 UTC  CROP  P50 P50_c02.jpg scan_box=706,1867,860,1935 size=700x309
2026-12-03 08:53:43 UTC  CROP  X02 X02_c01.jpg scan_box=804,1695,1008,1773 size=700x268 on=G05
2026-12-03 08:54:04 UTC  CROP  X03 X03_c01.jpg scan_box=557,1543,923,1610 size=700x128 on=G05
2026-12-03 08:55:51 UTC  APPLY  places=44 changed=21 page_sha256=d39794e08e126da28c2b9b7f69355f011db65c29ff747d0e27e8b03fb1eb2312 answers_sha256=49b1e895f5844c92e46cb18b1cb071b62b23b852e34e1d2dbd750136cbfd13d1 unknown_commands=0
2026-12-03 08:55:52 UTC  DONE  all conditions hold
```
