# How the run worked: Q57_15_57_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_15_57_204

Page: cote 57, scan 204. Written by tools/done.py from out/progress.log, 2026-12-03 11:58:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:50:07 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=27
2026-12-03 11:51:33 UTC  CROP  P01 P01_c01.jpg scan_box=313,290,413,370 size=700x560
2026-12-03 11:51:33 UTC  CROP  P02 P02_c01.jpg scan_box=851,428,955,526 size=700x660
2026-12-03 11:51:33 UTC  CROP  P03 P03_c01.jpg scan_box=1401,423,1666,504 size=700x214
2026-12-03 11:51:33 UTC  CROP  P05 P05_c01.jpg scan_box=1220,756,1337,835 size=700x473
2026-12-03 11:51:33 UTC  CROP  P06 P06_c01.jpg scan_box=414,870,536,948 size=700x448
2026-12-03 11:51:34 UTC  CROP  P07 P07_c01.jpg scan_box=769,877,1028,993 size=700x314
2026-12-03 11:51:34 UTC  CROP  P08 P08_c01.jpg scan_box=1360,782,1666,937 size=700x355
2026-12-03 11:51:34 UTC  CROP  P09 P09_c01.jpg scan_box=556,957,780,1074 size=700x366
2026-12-03 11:51:34 UTC  CROP  P11 P11_c01.jpg scan_box=347,1197,575,1302 size=700x322
2026-12-03 11:51:34 UTC  CROP  P12 P12_c01.jpg scan_box=1084,1260,1453,1381 size=700x230
2026-12-03 11:51:34 UTC  CROP  P13 P13_c01.jpg scan_box=1120,1379,1562,1470 size=700x144
2026-12-03 11:51:35 UTC  CROP  P14 P14_c01.jpg scan_box=550,1515,666,1598 size=700x501
2026-12-03 11:51:35 UTC  CROP  P15 P15_c01.jpg scan_box=917,1612,1048,1682 size=700x374
2026-12-03 11:51:35 UTC  CROP  P17 P17_c01.jpg scan_box=974,1688,1203,1767 size=700x241
2026-12-03 11:51:35 UTC  CROP  P18 P18_c01.jpg scan_box=585,1779,834,1845 size=700x186
2026-12-03 11:51:35 UTC  CROP  P19 P19_c01.jpg scan_box=898,1878,1097,1965 size=700x306
2026-12-03 11:51:35 UTC  CROP  P21 P21_c01.jpg scan_box=1408,1881,1568,1940 size=700x258
2026-12-03 11:51:36 UTC  CROP  P22 P22_c01.jpg scan_box=983,1971,1234,2038 size=700x187
2026-12-03 11:51:36 UTC  CROP  P23 P23_c01.jpg scan_box=1001,2032,1121,2092 size=700x350
2026-12-03 11:51:36 UTC  CROP  P24 P24_c01.jpg scan_box=1400,2022,1517,2096 size=700x443
2026-12-03 11:51:36 UTC  CROP  P25 P25_c01.jpg scan_box=459,2094,612,2149 size=700x252
2026-12-03 11:51:37 UTC  CROP  P26 P26_c01.jpg scan_box=1141,2088,1257,2133 size=700x272
2026-12-03 11:51:37 UTC  CROP  P27 P27_c01.jpg scan_box=1337,2078,1484,2138 size=700x286
2026-12-03 11:51:37 UTC  CROP  P28 P28_c01.jpg scan_box=41,784,244,936 size=700x524 on=G01
2026-12-03 11:51:37 UTC  CROP  P29 P29_c01.jpg scan_box=30,1368,366,1773 size=581x700 on=page.jpg
2026-12-03 11:53:55 UTC  READINGS  places=25 letters=50 seen_sha256=17a3cd2ac7b8604563370d034bcab33de393a89ea751d0e311c0088b4f8e12c4
2026-12-03 11:56:03 UTC  CROP  P27 P27_c02.jpg scan_box=1480,2068,1606,2123 size=700x306 on=G04
2026-12-03 11:58:09 UTC  APPLY  places=25 changed=6 page_sha256=578d98f793935e3a7a75edf20594ddfcde75ff46e564b964c1a812e49c3382ac answers_sha256=93953c1235b32eddd76c469b14f65619539be25abcc21646656548e7e05b60f0 unknown_commands=0
2026-12-03 11:58:09 UTC  DONE  all conditions hold
```
