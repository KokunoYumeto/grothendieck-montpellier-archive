# How the run worked: FIXA73_83_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA73_83_165

Page: cote 83, scan 165. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:57:42 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=0
2026-12-01 10:58:14 UTC  CROP  P01 P01_c01.jpg scan_box=1558,144,1651,226 size=700x617
2026-12-01 10:58:14 UTC  CROP  P02 P02_c01.jpg scan_box=824,231,1310,328 size=700x140
2026-12-01 10:58:14 UTC  CROP  P02 P02_c02.jpg scan_box=1266,237,1597,330 size=700x197
2026-12-01 10:58:14 UTC  CROP  P03 P03_c01.jpg scan_box=806,347,896,411 size=700x498
2026-12-01 10:58:14 UTC  CROP  P04 P04_c01.jpg scan_box=476,483,724,552 size=700x195
2026-12-01 10:58:14 UTC  CROP  P05 P05_c01.jpg scan_box=1115,441,1306,506 size=700x238
2026-12-01 10:58:15 UTC  CROP  P05 P05_c02.jpg scan_box=1366,439,1553,504 size=700x243
2026-12-01 10:58:15 UTC  CROP  P06 P06_c01.jpg scan_box=258,621,498,757 size=700x397 on=page
2026-12-01 10:58:15 UTC  CROP  P07 P07_c01.jpg scan_box=609,677,734,732 size=700x308
2026-12-01 10:58:32 UTC  CROP  P08 P08_c01.jpg scan_box=821,673,1114,732 size=700x141
2026-12-01 10:58:33 UTC  CROP  P09 P09_c01.jpg scan_box=1030,857,1390,954 size=700x189
2026-12-01 10:58:33 UTC  CROP  P10 P10_c01.jpg scan_box=599,966,778,1034 size=700x266 on=G04
2026-12-01 10:58:33 UTC  CROP  P11 P11_c01.jpg scan_box=843,1043,1009,1126 size=700x350 on=G04
2026-12-01 10:58:33 UTC  CROP  P12 P12_c01.jpg scan_box=1297,1043,1457,1103 size=700x262 on=G04
2026-12-01 10:58:33 UTC  CROP  P13 P13_c01.jpg scan_box=712,1249,872,1293 size=700x192 on=G05
2026-12-01 10:58:33 UTC  CROP  P14 P14_c01.jpg scan_box=525,1338,655,1394 size=700x302 on=G05
2026-12-01 10:58:33 UTC  CROP  P15 P15_c01.jpg scan_box=848,1338,987,1401 size=700x317 on=G05
2026-12-01 10:58:33 UTC  CROP  P16 P16_c01.jpg scan_box=697,1415,951,1504 size=700x245 on=G06
2026-12-01 10:58:48 UTC  CROP  P13 P13_c02.jpg scan_box=905,1248,1045,1298 size=700x250 on=G05
2026-12-01 10:58:48 UTC  CROP  P17 P17_c01.jpg scan_box=891,1508,986,1625 size=568x700 on=G06
2026-12-01 10:58:48 UTC  CROP  P18 P18_c01.jpg scan_box=1316,1458,1549,1569 size=700x333 on=G06
2026-12-01 10:58:48 UTC  CROP  P18 P18_c02.jpg scan_box=265,1572,704,1729 size=700x250 on=G06
2026-12-01 10:58:48 UTC  CROP  P19 P19_c01.jpg scan_box=679,1661,890,1775 size=700x378
2026-12-01 10:58:48 UTC  CROP  P19 P19_c02.jpg scan_box=996,1655,1127,1732 size=700x411
2026-12-01 10:58:48 UTC  CROP  P20 P20_c01.jpg scan_box=584,1862,749,1969 size=700x454 on=G07
2026-12-01 10:58:49 UTC  CROP  P20 P20_c02.jpg scan_box=1225,1824,1520,1907 size=700x197 on=G07
2026-12-01 10:58:49 UTC  CROP  P21 P21_c01.jpg scan_box=858,1935,1120,2006 size=700x190
2026-12-01 10:59:00 UTC  CROP  P22 P22_c01.jpg scan_box=1168,1934,1429,2015 size=700x217
2026-12-01 10:59:00 UTC  CROP  P23 P23_c01.jpg scan_box=286,2028,347,2141 size=378x700
2026-12-01 10:59:00 UTC  CROP  P24 P24_c01.jpg scan_box=463,2034,603,2151 size=700x585
2026-12-01 10:59:00 UTC  CROP  P25 P25_c01.jpg scan_box=525,2084,876,2220 size=700x271 on=page
2026-12-01 10:59:00 UTC  CROP  P25 P25_c02.jpg scan_box=844,2072,1135,2196 size=700x298 on=page
2026-12-01 10:59:01 UTC  CROP  P26 P26_c01.jpg scan_box=545,2191,900,2319 size=700x252 on=page
2026-12-01 10:59:01 UTC  CROP  P26 P26_c02.jpg scan_box=832,2183,1139,2307 size=700x283 on=page
2026-12-01 10:59:01 UTC  CROP  P26 P26_c03.jpg scan_box=1087,2199,1589,2327 size=700x178 on=page
2026-12-01 10:59:19 UTC  CROP  P03 P03_c02.jpg scan_box=1286,270,1673,418 size=700x268 on=page
2026-12-01 10:59:20 UTC  CROP  P03 P03_c03.jpg scan_box=219,334,948,478 size=700x138 on=page
2026-12-01 10:59:20 UTC  CROP  P12 P12_c02.jpg scan_box=283,1118,483,1203 size=700x298 on=G04
2026-12-01 10:59:20 UTC  CROP  P26 P26_c04.jpg scan_box=545,2251,773,2327 size=700x233 on=page
2026-12-01 10:59:20 UTC  CROP  P26 P26_c05.jpg scan_box=924,2227,1111,2319 size=700x344 on=page
2026-12-01 10:59:20 UTC  CROP  P26 P26_c06.jpg scan_box=963,2267,1227,2339 size=700x191 on=page
2026-12-01 10:59:54 UTC  READINGS  places=26 letters=48 seen_sha256=8f6c3d997ef1091c1b617311f1736a1d39b1f0e4eade8b9c5730df9d9ea44bf6
2026-12-01 11:00:14 UTC  CROP  P01 P01_c02.jpg scan_box=1517,127,1645,227 size=700x547 on=page
2026-12-01 11:00:14 UTC  CROP  P06 P06_c02.jpg scan_box=246,657,390,749 size=700x447 on=page
2026-12-01 11:00:14 UTC  CROP  P12 P12_c03.jpg scan_box=293,1107,487,1202 size=700x343 on=G04
2026-12-01 11:00:14 UTC  CROP  P25 P25_c03.jpg scan_box=840,2080,976,2192 size=700x576 on=page
2026-12-01 11:01:14 UTC  APPLY  places=26 changed=12 page_sha256=b96ca81fd96e3c57133fea4783d0981debec94768351d8dd41b3ad90a54e1aad answers_sha256=d18d1949ff7e2846b01c54046b6868f0ca644588e15b8de9cb95d36b26d714bd unknown_commands=0
2026-12-01 11:01:16 UTC  DONE  all conditions hold
2026-12-01 11:35:01 UTC  APPLY  places=26 changed=12 page_sha256=517ff76a7f573add32aed765d02929a4185f993705a2dbea7f6c65a72fd4c60a answers_sha256=658d53e600bd2ff707b6c4a7c541a2d131a4fd12c4bb3d1f394dba2c6236ee15 unknown_commands=0
2026-12-01 11:35:01 UTC  DONE  all conditions hold
2026-12-01 11:35:56 UTC  DONE  all conditions hold
```
