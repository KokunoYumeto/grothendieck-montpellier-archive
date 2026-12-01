# How the run worked: FIXB02_70_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB02_70_022

Page: cote 70, scan 22. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:29:20 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-01 15:29:47 UTC  CROP  P01 P01_c01.jpg scan_box=420,48,487,132 size=558x700
2026-12-01 15:29:47 UTC  CROP  P01 P01_c02.jpg scan_box=889,50,1005,139 size=700x537
2026-12-01 15:29:47 UTC  CROP  P02 P02_c01.jpg scan_box=1202,40,1489,158 size=700x288
2026-12-01 15:29:47 UTC  CROP  P03 P03_c01.jpg scan_box=237,250,658,361 size=700x185
2026-12-01 15:29:47 UTC  CROP  P03 P03_c02.jpg scan_box=972,257,1263,341 size=700x202
2026-12-01 15:29:47 UTC  CROP  P05 P05_c01.jpg scan_box=237,587,577,675 size=700x181
2026-12-01 15:29:47 UTC  CROP  P05 P05_c02.jpg scan_box=786,568,1061,693 size=700x318
2026-12-01 15:29:47 UTC  CROP  P07 P07_c01.jpg scan_box=665,689,887,789 size=700x315
2026-12-01 15:29:47 UTC  CROP  P08 P08_c01.jpg scan_box=1095,678,1494,774 size=700x168
2026-12-01 15:29:47 UTC  CROP  P09 P09_c01.jpg scan_box=786,794,1116,899 size=700x223
2026-12-01 15:29:47 UTC  CROP  P09 P09_c02.jpg scan_box=1105,791,1236,888 size=700x518
2026-12-01 15:29:47 UTC  CROP  P09 P09_c03.jpg scan_box=1213,774,1540,886 size=700x240
2026-12-01 15:29:47 UTC  CROP  P10 P10_c01.jpg scan_box=899,1018,1080,1134 size=700x449
2026-12-01 15:29:47 UTC  CROP  P11 P11_c01.jpg scan_box=1061,1018,1451,1103 size=700x153
2026-12-01 15:29:47 UTC  CROP  P12 P12_c01.jpg scan_box=247,1153,767,1267 size=700x153
2026-12-01 15:29:47 UTC  CROP  P12 P12_c02.jpg scan_box=706,1118,1256,1257 size=700x177
2026-12-01 15:29:47 UTC  CROP  P12 P12_c03.jpg scan_box=246,1233,959,1362 size=700x127
2026-12-01 15:29:47 UTC  CROP  P12 P12_c04.jpg scan_box=949,1214,1590,1330 size=700x127
2026-12-01 15:29:47 UTC  CROP  P13 P13_c01.jpg scan_box=270,1344,517,1440 size=700x272
2026-12-01 15:29:47 UTC  CROP  P15 P15_c01.jpg scan_box=453,1450,1075,1550 size=700x113
2026-12-01 15:29:47 UTC  CROP  P19 P19_c01.jpg scan_box=381,1832,610,1943 size=700x339
2026-12-01 15:29:47 UTC  CROP  P21 P21_c01.jpg scan_box=815,1934,987,2015 size=700x330
2026-12-01 15:30:23 UTC  CROP  P01 P01_c03.jpg scan_box=851,51,1013,144 size=700x402
2026-12-01 15:30:23 UTC  CROP  P01 P01_c04.jpg scan_box=242,585,330,675 size=684x700 on=G02
2026-12-01 15:30:24 UTC  CROP  P03 P03_c03.jpg scan_box=433,245,658,338 size=700x289
2026-12-01 15:30:24 UTC  CROP  P03 P03_c04.jpg scan_box=975,248,1232,367 size=700x324
2026-12-01 15:30:24 UTC  CROP  P07 P07_c02.jpg scan_box=658,688,823,789 size=700x428
2026-12-01 15:30:24 UTC  CROP  P08 P08_c02.jpg scan_box=1249,683,1373,760 size=700x435
2026-12-01 15:30:24 UTC  CROP  P09 P09_c04.jpg scan_box=978,813,1114,882 size=700x355
2026-12-01 15:30:24 UTC  CROP  P09 P09_c05.jpg scan_box=1346,770,1443,874 size=653x700
2026-12-01 15:30:24 UTC  CROP  P10 P10_c02.jpg scan_box=914,1016,1016,1142 size=567x700
2026-12-01 15:30:24 UTC  CROP  P12 P12_c05.jpg scan_box=597,1051,841,1131 size=700x230
2026-12-01 15:30:24 UTC  CROP  P12 P12_c06.jpg scan_box=1027,1085,1236,1208 size=700x412
2026-12-01 15:30:24 UTC  CROP  P12 P12_c07.jpg scan_box=1168,1194,1572,1328 size=700x232
2026-12-01 15:30:24 UTC  CROP  P15 P15_c02.jpg scan_box=663,1445,761,1553 size=635x700
2026-12-01 15:30:24 UTC  CROP  P19 P19_c02.jpg scan_box=386,1828,713,1945 size=700x250
2026-12-01 15:30:24 UTC  CROP  P21 P21_c02.jpg scan_box=882,1938,998,2012 size=700x447
2026-12-01 15:30:24 UTC  CROP  P21 P21_c03.jpg scan_box=902,1439,1010,1542 size=700x668 on=G03
2026-12-01 15:30:59 UTC  CROP  P12 P12_c08.jpg scan_box=735,1190,1149,1267 size=700x130
2026-12-01 15:30:59 UTC  CROP  P12 P12_c09.jpg scan_box=247,1234,1172,1354 size=700x91
2026-12-01 15:30:59 UTC  CROP  P19 P19_c03.jpg scan_box=370,1834,594,1884 size=700x156
2026-12-01 15:30:59 UTC  CROP  P02 P02_c02.jpg scan_box=1265,45,1445,165 size=700x467
2026-12-01 15:31:30 UTC  READINGS  places=14 letters=26 seen_sha256=a95a920b49d8dc454cd3f927b5b52e6d847d71cfc3f963e8724ba004ed6278ad
2026-12-01 15:34:27 UTC  APPLY  places=14 changed=9 page_sha256=02276a883a321a0d969a3ffeb4bb7f01ccb2cb629a74dba86d0ee2dcf7f32092 answers_sha256=3d2b2ea2c8b10d066c9937ecaa3ef9f3dbea3ab5c7580fbdd95807a4c5ef25ed unknown_commands=0
2026-12-01 15:34:27 UTC  DONE  all conditions hold
2026-12-01 15:38:34 UTC  DONE  all conditions hold
```
