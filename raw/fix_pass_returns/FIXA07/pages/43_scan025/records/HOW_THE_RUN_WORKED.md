# How the run worked: FIXA07_43_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA07_43_025

Page: cote 43, scan 25. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 11 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 24 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:37:07 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=0
2026-12-01 10:37:41 UTC  CROP  P13 P13_c01.jpg scan_box=652,856,822,958 size=700x420
2026-12-01 10:37:42 UTC  CROP  P22 P22_c01.jpg scan_box=724,1481,900,1583 size=700x406
2026-12-01 10:37:43 UTC  CROP  P23 P23_c01.jpg scan_box=940,1593,1110,1687 size=700x387
2026-12-01 10:37:44 UTC  CROP  P24 P24_c01.jpg scan_box=655,1751,836,1862 size=700x429
2026-12-01 10:37:45 UTC  CROP  P24 P24_c02.jpg scan_box=960,1749,1163,1862 size=700x390
2026-12-01 10:37:57 UTC  CROP  P01 P01_c01.jpg scan_box=151,95,657,203 size=700x149 on=page.jpg
2026-12-01 10:37:58 UTC  CROP  P02 P02_c01.jpg scan_box=23,219,139,343 size=655x700 on=page.jpg
2026-12-01 10:37:59 UTC  CROP  P03 P03_c01.jpg scan_box=287,370,341,425 size=687x700
2026-12-01 10:38:00 UTC  CROP  P04 P04_c01.jpg scan_box=293,430,340,483 size=621x700
2026-12-01 10:38:01 UTC  CROP  P05 P05_c01.jpg scan_box=693,421,1013,494 size=700x160
2026-12-01 10:38:12 UTC  CROP  P08 P08_c01.jpg scan_box=1599,555,1748,638 size=700x390
2026-12-01 10:38:13 UTC  CROP  P09 P09_c01.jpg scan_box=1623,631,1755,700 size=700x366 on=G02
2026-12-01 10:38:14 UTC  CROP  P10 P10_c01.jpg scan_box=1509,678,1754,735 size=700x163 on=G02
2026-12-01 10:38:15 UTC  CROP  P11 P11_c01.jpg scan_box=866,651,1101,705 size=700x161
2026-12-01 10:38:16 UTC  CROP  P12 P12_c01.jpg scan_box=433,859,613,924 size=700x253
2026-12-01 10:38:29 UTC  CROP  P14 P14_c01.jpg scan_box=1065,1070,1129,1137 size=669x700
2026-12-01 10:38:30 UTC  CROP  P15 P15_c01.jpg scan_box=1192,1071,1260,1134 size=700x649
2026-12-01 10:38:31 UTC  CROP  P16 P16_c01.jpg scan_box=459,1186,639,1279 size=700x362
2026-12-01 10:38:32 UTC  CROP  P17 P17_c01.jpg scan_box=1212,1119,1439,1207 size=700x271
2026-12-01 10:38:33 UTC  CROP  P17 P17_c02.jpg scan_box=1414,1120,1730,1212 size=700x204
2026-12-01 10:38:42 UTC  CROP  P18 P18_c01.jpg scan_box=1675,1180,1759,1252 size=700x600
2026-12-01 10:38:43 UTC  CROP  P19 P19_c01.jpg scan_box=502,1294,575,1374 size=639x700
2026-12-01 10:38:44 UTC  CROP  P20 P20_c01.jpg scan_box=1097,1261,1230,1334 size=700x384
2026-12-01 10:38:45 UTC  CROP  P21 P21_c01.jpg scan_box=636,1391,1094,1472 size=700x124
2026-12-01 10:38:46 UTC  CROP  P22 P22_c02.jpg scan_box=994,1477,1187,1583 size=700x384
2026-12-01 10:38:55 UTC  CROP  P24 P24_c03.jpg scan_box=1285,1747,1393,1838 size=700x590
2026-12-01 10:38:56 UTC  CROP  P25 P25_c01.jpg scan_box=254,1887,358,1954 size=700x451
2026-12-01 10:38:57 UTC  CROP  P26 P26_c01.jpg scan_box=1151,1845,1568,1925 size=700x134
2026-12-01 10:38:58 UTC  CROP  P27 P27_c01.jpg scan_box=730,1964,917,2047 size=700x311
2026-12-01 10:38:59 UTC  CROP  P27 P27_c02.jpg scan_box=1029,1947,1168,2031 size=700x423
2026-12-01 10:39:10 UTC  CROP  P28 P28_c01.jpg scan_box=843,2102,1021,2200 size=700x385
2026-12-01 10:39:11 UTC  CROP  P28 P28_c02.jpg scan_box=1150,2088,1280,2195 size=700x576
2026-12-01 10:39:12 UTC  CROP  P29 P29_c01.jpg scan_box=15,617,315,920 size=693x700 on=page.jpg
2026-12-01 10:39:13 UTC  CROP  P30 P30_c01.jpg scan_box=23,1115,239,1263 size=700x480 on=page.jpg
2026-12-01 10:39:14 UTC  CROP  P31 P31_c01.jpg scan_box=19,665,287,801 size=700x355 on=page.jpg
2026-12-01 10:39:26 UTC  CROP  P32 P32_c01.jpg scan_box=15,768,227,920 size=700x502 on=page.jpg
2026-12-01 10:39:27 UTC  CROP  P30 P30_c02.jpg scan_box=59,1143,211,1251 size=700x497 on=page.jpg
2026-12-01 10:39:28 UTC  CROP  P29 P29_c02.jpg scan_box=1158,1119,1704,1231 size=700x144 on=page.jpg
2026-12-01 10:39:29 UTC  CROP  P22 P22_c03.jpg scan_box=1161,1487,1264,1559 size=700x489
2026-12-01 10:39:30 UTC  CROP  P08 P08_c02.jpg scan_box=1574,544,1759,692 size=700x560
2026-12-01 10:40:11 UTC  READINGS  places=32 letters=54 seen_sha256=2d54df693f40f08a5463eade2fc5aa9c6fa915ffebd207274e9bf79392cf5d73
2026-12-01 10:40:39 UTC  CROP  P26 P26_c02.jpg scan_box=1380,1844,1571,1907 size=700x231
2026-12-01 10:40:40 UTC  CROP  P09 P09_c02.jpg scan_box=1386,675,1749,738 size=700x121 on=G02
2026-12-01 10:40:41 UTC  CROP  P06 P06_c01.jpg scan_box=291,497,340,558 size=562x700
2026-12-01 10:40:42 UTC  CROP  P07 P07_c01.jpg scan_box=289,572,339,632 size=583x700
2026-12-01 10:40:43 UTC  CROP  P29 P29_c03.jpg scan_box=19,215,151,343 size=700x679 on=page.jpg
2026-12-01 10:41:49 UTC  APPLY  places=32 changed=13 page_sha256=9a6d2d77414b19202eb31ca92cae78f5a8013059a3e25117fa4a3166a505cbd7 answers_sha256=0d752cc52d9c45f63983bd57cab2ba4fa5894eb9711e2591e6cd54b4da13e715 unknown_commands=0
2026-12-01 10:42:12 UTC  CROP  P12 P12_c02.jpg scan_box=424,875,486,923 size=700x542
2026-12-01 10:42:13 UTC  CROP  P12 P12_c03.jpg scan_box=726,571,823,625 size=700x390 on=G02
2026-12-01 10:42:21 UTC  APPLY  places=32 changed=13 page_sha256=9a6d2d77414b19202eb31ca92cae78f5a8013059a3e25117fa4a3166a505cbd7 answers_sha256=e8a26395c5edba70b3a8c1c9a4ba16e175437191464003565726ec30232733a9 unknown_commands=0
2026-12-01 10:42:36 UTC  DONE  all conditions hold
2026-12-01 10:56:56 UTC  DONE  all conditions hold
2026-12-01 10:58:15 UTC  DONE  all conditions hold
```
