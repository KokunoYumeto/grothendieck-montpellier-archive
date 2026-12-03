# How the run worked: Q156x5_01_156-5_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5_01_156-5_048

Page: cote 156-5, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:01:00 UTC  PLACES  places=28 pictures=6 his=2 placed_by_map=27
2026-12-03 12:02:41 UTC  CROP  P01 P01_c01.jpg scan_box=857,129,1461,218 size=700x103
2026-12-03 12:02:41 UTC  CROP  P03 P03_c01.jpg scan_box=1373,197,1478,281 size=700x560
2026-12-03 12:02:41 UTC  CROP  P04 P04_c01.jpg scan_box=1454,139,1670,275 size=700x441 on=page.jpg
2026-12-03 12:02:41 UTC  CROP  P06 P06_c01.jpg scan_box=1197,416,1319,498 size=700x470
2026-12-03 12:02:42 UTC  CROP  P07 P07_c01.jpg scan_box=1437,406,1529,508 size=631x700
2026-12-03 12:02:42 UTC  CROP  P08 P08_c01.jpg scan_box=382,604,827,735 size=700x206
2026-12-03 12:02:42 UTC  CROP  P08 P08_c02.jpg scan_box=1117,701,1387,789 size=700x228
2026-12-03 12:02:42 UTC  CROP  P09 P09_c01.jpg scan_box=487,1053,753,1137 size=700x221
2026-12-03 12:02:42 UTC  CROP  P10 P10_c01.jpg scan_box=1263,1051,1620,1101 size=700x98
2026-12-03 12:02:42 UTC  CROP  P11 P11_c01.jpg scan_box=297,1187,470,1255 size=700x275
2026-12-03 12:02:43 UTC  CROP  P12 P12_c01.jpg scan_box=710,1142,970,1238 size=700x258
2026-12-03 12:02:43 UTC  CROP  P13 P13_c01.jpg scan_box=646,1271,748,1353 size=700x563
2026-12-03 12:02:43 UTC  CROP  P14 P14_c01.jpg scan_box=1117,1255,1233,1333 size=700x471
2026-12-03 12:02:43 UTC  CROP  P15 P15_c01.jpg scan_box=1578,1228,1678,1364 size=515x700 on=page.jpg
2026-12-03 12:02:43 UTC  CROP  P16 P16_c01.jpg scan_box=344,1352,485,1420 size=700x338
2026-12-03 12:02:43 UTC  CROP  P17 P17_c01.jpg scan_box=1286,1326,1349,1367 size=700x456
2026-12-03 12:02:43 UTC  CROP  P18 P18_c01.jpg scan_box=1347,1319,1406,1369 size=700x593
2026-12-03 12:02:44 UTC  CROP  P19 P19_c01.jpg scan_box=1405,1320,1470,1376 size=700x603
2026-12-03 12:02:44 UTC  CROP  P20 P20_c01.jpg scan_box=307,1381,849,1473 size=700x119
2026-12-03 12:02:44 UTC  CROP  P21 P21_c01.jpg scan_box=1171,1522,1567,1589 size=700x118
2026-12-03 12:02:44 UTC  CROP  P22 P22_c01.jpg scan_box=1112,1655,1450,1728 size=700x151
2026-12-03 12:02:44 UTC  CROP  P23 P23_c01.jpg scan_box=794,1739,1250,1843 size=700x160
2026-12-03 12:02:44 UTC  CROP  P24 P24_c01.jpg scan_box=656,1972,1107,2084 size=700x174
2026-12-03 12:02:45 UTC  CROP  P24 P24_c02.jpg scan_box=1280,1959,1668,2125 size=700x299
2026-12-03 12:02:45 UTC  CROP  P25 P25_c01.jpg scan_box=404,2125,489,2181 size=700x461
2026-12-03 12:02:45 UTC  CROP  P26 P26_c01.jpg scan_box=1087,2088,1243,2145 size=700x256
2026-12-03 12:02:45 UTC  CROP  P27 P27_c01.jpg scan_box=755,2205,1054,2298 size=700x218
2026-12-03 12:02:45 UTC  CROP  P27 P27_c02.jpg scan_box=1156,2180,1623,2314 size=700x201
2026-12-03 12:02:45 UTC  CROP  P28 P28_c01.jpg scan_box=67,339,320,574 size=700x650 on=G01
2026-12-03 12:02:46 UTC  CROP  P29 P29_c01.jpg scan_box=87,884,406,1255 size=602x700
2026-12-03 12:04:45 UTC  CROP  P29 P29_c02.jpg scan_box=63,849,403,1304 size=523x700 on=page.jpg
2026-12-03 12:06:10 UTC  READINGS  places=28 letters=54 seen_sha256=277d13e3e0d74195ceaf4edfbe7268bdd31408b33a1163d2c51bc576c4fedea9
2026-12-03 12:07:24 UTC  CROP  P08 P08_c03.jpg scan_box=840,809,1359,869 size=700x81
2026-12-03 12:07:24 UTC  CROP  P22 P22_c02.jpg scan_box=964,1678,1116,1761 size=700x382
2026-12-03 12:07:24 UTC  CROP  P29 P29_c03.jpg scan_box=163,1160,319,1244 size=700x377 on=page.jpg
2026-12-03 12:10:17 UTC  APPLY  places=28 changed=14 page_sha256=8b89bdc0a1e464fb7493097f1c854f518be82c2c90e1e49105eddf5ae587b5ec answers_sha256=ffd9c85b19de1895c38f6db288d62931f0c807b106c755b99b20276f24faf97e unknown_commands=0
2026-12-03 12:10:18 UTC  DONE  all conditions hold
2026-12-03 12:28:13 UTC  DONE  all conditions hold
```
