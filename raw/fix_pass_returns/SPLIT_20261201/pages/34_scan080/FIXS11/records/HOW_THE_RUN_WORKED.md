# How the run worked: FIXS11_34_080

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS11_34_080

Page: cote 34, scan 80. Written by tools/done.py from out/progress.log, 2026-12-01 10:34:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 42 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 17 |
| crops refused (the page's crops used up) | 0 |

## Places

42 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 18 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 24 |
| low | 5 |
| medium | 13 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:29:26 UTC  PLACES  places=42 pictures=5 his=0 placed_by_map=0
2026-12-01 10:30:12 UTC  CROP  P01 P01_c01.jpg scan_box=543,69,651,138 size=700x447
2026-12-01 10:30:13 UTC  CROP  P02 P02_c01.jpg scan_box=899,69,1349,137 size=700x106
2026-12-01 10:30:13 UTC  CROP  P03 P03_c01.jpg scan_box=305,153,383,230 size=700x691
2026-12-01 10:30:13 UTC  CROP  P04 P04_c01.jpg scan_box=1049,128,1413,215 size=700x167
2026-12-01 10:30:13 UTC  CROP  P05 P05_c01.jpg scan_box=626,229,865,323 size=700x275
2026-12-01 10:30:13 UTC  CROP  P07 P07_c01.jpg scan_box=692,325,848,391 size=700x296
2026-12-01 10:30:14 UTC  CROP  P09 P09_c01.jpg scan_box=706,433,1009,520 size=700x201
2026-12-01 10:30:14 UTC  CROP  P09 P09_c02.jpg scan_box=1060,433,1454,528 size=700x169
2026-12-01 10:30:14 UTC  CROP  P09 P09_c03.jpg scan_box=1494,452,1662,533 size=700x338
2026-12-01 10:30:15 UTC  CROP  P10 P10_c01.jpg scan_box=534,591,913,725 size=700x247
2026-12-01 10:30:15 UTC  CROP  P10 P10_c02.jpg scan_box=1231,586,1654,743 size=700x260
2026-12-01 10:30:15 UTC  CROP  P12 P12_c01.jpg scan_box=717,808,1101,862 size=700x98
2026-12-01 10:30:15 UTC  CROP  P14 P14_c01.jpg scan_box=721,930,1119,996 size=700x116
2026-12-01 10:30:16 UTC  CROP  P14 P14_c02.jpg scan_box=1092,937,1407,1008 size=700x158
2026-12-01 10:30:16 UTC  CROP  P15 P15_c01.jpg scan_box=322,991,681,1068 size=700x150
2026-12-01 10:30:16 UTC  CROP  P16 P16_c01.jpg scan_box=1064,974,1307,1053 size=700x228
2026-12-01 10:30:16 UTC  CROP  P17 P17_c01.jpg scan_box=688,1074,1021,1129 size=700x116
2026-12-01 10:30:16 UTC  CROP  P18 P18_c01.jpg scan_box=1212,1031,1439,1092 size=700x188
2026-12-01 10:30:17 UTC  CROP  P19 P19_c01.jpg scan_box=527,1125,797,1179 size=700x140
2026-12-01 10:30:17 UTC  CROP  P20 P20_c01.jpg scan_box=512,1183,767,1235 size=700x143
2026-12-01 10:30:17 UTC  CROP  P21 P21_c01.jpg scan_box=798,1123,980,1196 size=700x281
2026-12-01 10:30:17 UTC  CROP  P22 P22_c01.jpg scan_box=1190,1118,1422,1195 size=700x232
2026-12-01 10:30:18 UTC  CROP  P23 P23_c01.jpg scan_box=724,1220,1019,1286 size=700x157
2026-12-01 10:30:18 UTC  CROP  P24 P24_c01.jpg scan_box=1076,1215,1383,1275 size=700x137
2026-12-01 10:30:18 UTC  CROP  P26 P26_c01.jpg scan_box=546,1361,893,1449 size=700x178
2026-12-01 10:30:18 UTC  CROP  P26 P26_c02.jpg scan_box=1069,1346,1628,1464 size=700x148
2026-12-01 10:30:19 UTC  CROP  P27 P27_c01.jpg scan_box=585,1503,670,1570 size=700x552
2026-12-01 10:30:19 UTC  CROP  P29 P29_c01.jpg scan_box=1370,1423,1646,1554 size=700x332
2026-12-01 10:30:19 UTC  CROP  P31 P31_c01.jpg scan_box=584,1647,1160,1739 size=700x112
2026-12-01 10:30:19 UTC  CROP  P32 P32_c01.jpg scan_box=1183,1723,1358,1812 size=700x356 on=G05
2026-12-01 10:30:20 UTC  CROP  P34 P34_c01.jpg scan_box=321,1828,738,1929 size=700x170 on=G05
2026-12-01 10:30:20 UTC  CROP  P35 P35_c01.jpg scan_box=322,1931,580,2026 size=700x258
2026-12-01 10:30:20 UTC  CROP  P37 P37_c01.jpg scan_box=1267,1856,1567,1990 size=700x313
2026-12-01 10:30:21 UTC  CROP  P38 P38_c01.jpg scan_box=740,2008,863,2062 size=700x307
2026-12-01 10:30:21 UTC  CROP  P40 P40_c01.jpg scan_box=335,2032,805,2121 size=700x133
2026-12-01 10:30:21 UTC  CROP  P41 P41_c01.jpg scan_box=803,2027,1335,2095 size=700x89
2026-12-01 10:32:00 UTC  READINGS  places=42 letters=69 seen_sha256=80884707c46e76aa48926283d22eb626ee25dd2c8c63d56751c99632dbe125ff
2026-12-01 10:32:14 UTC  CROP  P09 P09_c04.jpg scan_box=311,549,867,637 size=700x111
2026-12-01 10:32:14 UTC  CROP  P09 P09_c05.jpg scan_box=850,538,1442,638 size=700x118
2026-12-01 10:32:14 UTC  CROP  P10 P10_c03.jpg scan_box=1279,643,1423,714 size=700x345
2026-12-01 10:32:15 UTC  CROP  P13 P13_c01.jpg scan_box=1058,889,1264,967 size=700x265
2026-12-01 10:32:15 UTC  CROP  P16 P16_c02.jpg scan_box=928,986,1227,1057 size=700x166
2026-12-01 10:32:15 UTC  CROP  P23 P23_c02.jpg scan_box=856,1221,1006,1274 size=700x247
2026-12-01 10:32:16 UTC  CROP  P25 P25_c01.jpg scan_box=1037,1302,1120,1358 size=700x472
2026-12-01 10:32:16 UTC  CROP  P34 P34_c02.jpg scan_box=400,1856,473,1920 size=700x614 on=G05
2026-12-01 10:32:16 UTC  CROP  P39 P39_c01.jpg scan_box=148,2029,329,2118 size=700x344
2026-12-01 10:32:16 UTC  CROP  P40 P40_c02.jpg scan_box=630,2041,794,2112 size=700x303
2026-12-01 10:32:55 UTC  CROP  P01 P01_c02.jpg scan_box=543,69,644,120 size=700x353
2026-12-01 10:32:55 UTC  CROP  P13 P13_c02.jpg scan_box=748,989,1058,1068 size=700x178
2026-12-01 10:32:55 UTC  CROP  P10 P10_c04.jpg scan_box=1279,599,1430,684 size=700x394
2026-12-01 10:32:55 UTC  CROP  P26 P26_c03.jpg scan_box=1068,1366,1209,1443 size=700x382
2026-12-01 10:32:56 UTC  CROP  P33 P33_c01.jpg scan_box=1344,1757,1479,1808 size=700x264 on=G05
2026-12-01 10:32:56 UTC  CROP  P40 P40_c03.jpg scan_box=525,2030,590,2080 size=700x538
2026-12-01 10:32:56 UTC  CROP  P41 P41_c02.jpg scan_box=1045,2014,1329,2082 size=700x168
2026-12-01 10:34:57 UTC  APPLY  places=42 changed=16 page_sha256=85f690dcc4cfb0a4b81df957abb999dfb80573b2e2937c356eb099d9e4a06f85 answers_sha256=09e1b34b6a37ba7a5f597dd304f406322e3686df4db5ccf4ad9975746ab947b9 unknown_commands=0
2026-12-01 10:34:58 UTC  DONE  all conditions hold
```
