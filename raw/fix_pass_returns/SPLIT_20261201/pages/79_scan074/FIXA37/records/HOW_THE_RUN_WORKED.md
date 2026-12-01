# How the run worked: FIXA37_79_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA37_79_074

Page: cote 79, scan 74. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 13 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:08:44 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=18
2026-12-01 15:09:11 UTC  CROP  P02 P02_c01.jpg scan_box=994,50,1081,144 size=648x700
2026-12-01 15:09:12 UTC  CROP  P03 P03_c01.jpg scan_box=274,137,1154,226 size=700x71
2026-12-01 15:09:14 UTC  CROP  P04 P04_c01.jpg scan_box=804,204,914,293 size=700x566
2026-12-01 15:09:16 UTC  CROP  P04 P04_c02.jpg scan_box=945,208,1156,322 size=700x378
2026-12-01 15:09:18 UTC  CROP  P05 P05_c01.jpg scan_box=659,426,789,514 size=700x474
2026-12-01 15:09:20 UTC  CROP  P05 P05_c02.jpg scan_box=980,425,1392,527 size=700x173
2026-12-01 15:09:21 UTC  CROP  P05 P05_c03.jpg scan_box=949,563,1059,632 size=700x439
2026-12-01 15:09:22 UTC  CROP  P06 P06_c01.jpg scan_box=385,665,465,705 size=700x350
2026-12-01 15:09:23 UTC  CROP  P07 P07_c01.jpg scan_box=531,820,659,930 size=700x602
2026-12-01 15:09:25 UTC  CROP  P07 P07_c02.jpg scan_box=936,796,1076,908 size=700x560
2026-12-01 15:09:27 UTC  CROP  P07 P07_c03.jpg scan_box=1161,779,1457,922 size=700x338
2026-12-01 15:09:31 UTC  CROP  P07 P07_c04.jpg scan_box=884,1023,997,1120 size=700x601
2026-12-01 15:09:34 UTC  CROP  P07 P07_c05.jpg scan_box=1355,989,1671,1141 size=700x337 on=page.jpg
2026-12-01 15:09:37 UTC  CROP  P08 P08_c01.jpg scan_box=687,1153,838,1262 size=700x505
2026-12-01 15:09:38 UTC  CROP  P10 P10_c01.jpg scan_box=1089,1158,1287,1240 size=700x290
2026-12-01 15:09:40 UTC  CROP  P11 P11_c01.jpg scan_box=1108,1255,1229,1344 size=700x515
2026-12-01 15:09:42 UTC  CROP  P12 P12_c01.jpg scan_box=622,1385,731,1490 size=700x674
2026-12-01 15:09:44 UTC  CROP  P12 P12_c02.jpg scan_box=803,1381,1126,1517 size=700x295
2026-12-01 15:09:47 UTC  CROP  P13 P13_c01.jpg scan_box=416,1525,762,1652 size=700x257
2026-12-01 15:09:50 UTC  CROP  P13 P13_c02.jpg scan_box=879,1490,1326,1629 size=700x218
2026-12-01 15:09:51 UTC  CROP  P13 P13_c03.jpg scan_box=1325,1472,1658,1638 size=700x349
2026-12-01 15:09:53 UTC  CROP  P14 P14_c01.jpg scan_box=383,1605,542,1679 size=700x326
2026-12-01 15:09:54 UTC  CROP  P15 P15_c01.jpg scan_box=1308,1582,1653,1686 size=700x211
2026-12-01 15:09:56 UTC  CROP  P16 P16_c01.jpg scan_box=626,1830,706,1867 size=700x324
2026-12-01 15:09:59 UTC  CROP  P17 P17_c01.jpg scan_box=1312,1760,1426,1865 size=700x645
2026-12-01 15:10:02 UTC  CROP  P19 P19_c01.jpg scan_box=530,1940,644,2014 size=700x454
2026-12-01 15:10:05 UTC  CROP  P20 P20_c01.jpg scan_box=1126,2074,1298,2179 size=700x427
2026-12-01 15:10:06 UTC  CROP  P20 P20_c02.jpg scan_box=1329,2066,1537,2183 size=700x394
2026-12-01 15:10:07 UTC  CROP  P21 P21_c01.jpg scan_box=554,2228,680,2332 size=700x578
2026-12-01 15:10:09 UTC  CROP  P21 P21_c02.jpg scan_box=986,2220,1102,2308 size=700x531
2026-12-01 15:10:10 UTC  CROP  P22 P22_c01.jpg scan_box=20,992,454,1357 size=700x589
2026-12-01 15:10:12 UTC  CROP  P23 P23_c01.jpg scan_box=13,1661,286,2058 size=481x700 on=G04
2026-12-01 15:10:59 UTC  READINGS  places=20 letters=32 seen_sha256=8d5445e03448e8e0f73a42190f3c21fc47f2e534e1501fe283048b5ea7a8c778
2026-12-01 15:11:20 UTC  CROP  P20 P20_c03.jpg scan_box=292,2132,391,2209 size=700x544
2026-12-01 15:11:20 UTC  CROP  P21 P21_c03.jpg scan_box=293,2253,394,2332 size=700x548
2026-12-01 15:11:20 UTC  CROP  P11 P11_c02.jpg scan_box=1117,1252,1217,1346 size=700x658
2026-12-01 15:11:20 UTC  CROP  P22 P22_c02.jpg scan_box=1359,997,1667,1141 size=700x327 on=page.jpg
2026-12-01 15:11:20 UTC  CROP  P23 P23_c02.jpg scan_box=146,1023,268,1154 size=652x700
2026-12-01 15:11:20 UTC  CROP  P19 P19_c02.jpg scan_box=1352,2220,1540,2314 size=700x350 on=G04
2026-12-01 15:12:34 UTC  APPLY  places=20 changed=15 page_sha256=9338fbd59c33e217fd584bccfd2018f93a6e0a159a8622006b171a12d8bb931c answers_sha256=94529e269a6eee9a8d93046c6505e2b4fc1ee56b16b92caeee1d2d002089cc9e unknown_commands=0
2026-12-01 15:12:49 UTC  DONE  all conditions hold
2026-12-01 15:46:29 UTC  DONE  all conditions hold
```
