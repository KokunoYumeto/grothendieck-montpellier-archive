# How the run worked: FIXA99_78_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA99_78_095

Page: cote 78, scan 95. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:03:12 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=0
2026-12-01 11:06:04 UTC  CROP  P01 P01_c01.jpg scan_box=1226,87,1336,162 size=700x477
2026-12-01 11:06:08 UTC  CROP  P02 P02_c01.jpg scan_box=1343,79,1482,149 size=700x353
2026-12-01 11:06:10 UTC  CROP  P03 P03_c01.jpg scan_box=1142,160,1382,245 size=700x248
2026-12-01 11:06:11 UTC  CROP  P04 P04_c01.jpg scan_box=1161,228,1386,341 size=700x352
2026-12-01 11:06:12 UTC  CROP  P05 P05_c01.jpg scan_box=1031,340,1157,408 size=700x378
2026-12-01 11:06:14 UTC  CROP  P06 P06_c01.jpg scan_box=271,404,412,543 size=700x690
2026-12-01 11:06:15 UTC  CROP  P07 P07_c01.jpg scan_box=417,416,503,545 size=467x700
2026-12-01 11:06:16 UTC  CROP  P08 P08_c01.jpg scan_box=923,417,1021,496 size=700x564
2026-12-01 11:06:18 UTC  CROP  P09 P09_c01.jpg scan_box=1521,431,1619,515 size=700x600
2026-12-01 11:06:18 UTC  CROP  P10 P10_c01.jpg scan_box=297,529,614,605 size=700x168
2026-12-01 11:06:19 UTC  CROP  P11 P11_c01.jpg scan_box=208,592,840,736 size=700x159 on=page.jpg
2026-12-01 11:06:20 UTC  CROP  P12 P12_c01.jpg scan_box=140,720,632,852 size=700x188 on=page.jpg
2026-12-01 11:06:22 UTC  CROP  P12 P12_c02.jpg scan_box=192,832,968,1124 size=700x263 on=page.jpg
2026-12-01 11:06:25 UTC  CROP  P13 P13_c01.jpg scan_box=256,1104,604,1209 size=700x211 on=page.jpg
2026-12-01 11:06:27 UTC  CROP  P13 P13_c02.jpg scan_box=256,1448,368,1561 size=694x700 on=page.jpg
2026-12-01 11:06:29 UTC  CROP  P14 P14_c01.jpg scan_box=1103,1340,1183,1420 size=700x700
2026-12-01 11:06:32 UTC  CROP  P15 P15_c01.jpg scan_box=1345,1605,1534,1718 size=700x419
2026-12-01 11:06:36 UTC  CROP  P16 P16_c01.jpg scan_box=1522,1599,1624,1710 size=643x700
2026-12-01 11:06:37 UTC  CROP  P17 P17_c01.jpg scan_box=614,1787,824,1939 size=700x507 on=G07
2026-12-01 11:06:38 UTC  CROP  P18 P18_c01.jpg scan_box=460,1912,708,2057 size=700x409 on=page.jpg
2026-12-01 11:06:40 UTC  CROP  P19 P19_c01.jpg scan_box=1152,1972,1480,2181 size=700x446 on=page.jpg
2026-12-01 11:06:41 UTC  CROP  P19 P19_c02.jpg scan_box=180,2076,868,2281 size=700x209 on=page.jpg
2026-12-01 11:06:43 UTC  CROP  P19 P19_c03.jpg scan_box=232,2184,1508,2345 size=700x88 on=page.jpg
2026-12-01 11:07:19 UTC  CROP  P13 P13_c03.jpg scan_box=1052,1068,1472,1241 size=700x288 on=page.jpg
2026-12-01 11:07:20 UTC  CROP  P13 P13_c04.jpg scan_box=1072,1308,1300,1389 size=700x249 on=page.jpg
2026-12-01 11:07:21 UTC  CROP  P13 P13_c05.jpg scan_box=1072,1380,1288,1441 size=700x198 on=page.jpg
2026-12-01 11:07:23 UTC  CROP  P12 P12_c03.jpg scan_box=456,920,596,1032 size=700x560 on=page.jpg
2026-12-01 11:07:26 UTC  CROP  P19 P19_c04.jpg scan_box=308,2212,972,2289 size=700x81 on=page.jpg
2026-12-01 11:07:27 UTC  CROP  P19 P19_c05.jpg scan_box=828,2256,1348,2345 size=700x120 on=page.jpg
2026-12-01 11:07:28 UTC  CROP  P03 P03_c02.jpg scan_box=299,157,706,228 size=700x122
2026-12-01 11:07:30 UTC  CROP  P03 P03_c03.jpg scan_box=701,155,1150,244 size=700x139
2026-12-01 11:08:39 UTC  READINGS  places=19 letters=30 seen_sha256=66dfe22c5c86e918645aba8e2d959236ec2ad1a511bf0b23de30087580cc5c1b
2026-12-01 11:09:12 UTC  CROP  P11 P11_c02.jpg scan_box=324,728,616,808 size=700x192 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P12 P12_c04.jpg scan_box=384,968,556,1048 size=700x326 on=page.jpg
2026-12-01 11:09:15 UTC  CROP  P17 P17_c02.jpg scan_box=454,1720,626,1790 size=700x285 on=G06
2026-12-01 11:09:18 UTC  CROP  P19 P19_c06.jpg scan_box=692,1984,1144,2081 size=700x150 on=page.jpg
2026-12-01 11:09:20 UTC  CROP  P19 P19_c07.jpg scan_box=328,2084,660,2165 size=700x171 on=page.jpg
2026-12-01 11:09:22 UTC  CROP  P19 P19_c08.jpg scan_box=972,2196,1292,2281 size=700x186 on=page.jpg
2026-12-01 11:09:23 UTC  CROP  P19 P19_c09.jpg scan_box=760,2268,956,2345 size=700x275 on=page.jpg
2026-12-01 11:09:27 UTC  CROP  P10 P10_c02.jpg scan_box=292,517,677,599 size=700x149
2026-12-01 11:09:29 UTC  CROP  P13 P13_c06.jpg scan_box=1060,1096,1256,1193 size=700x346 on=page.jpg
2026-12-01 11:09:31 UTC  CROP  P05 P05_c02.jpg scan_box=1030,335,1209,410 size=700x293
2026-12-01 15:06:34 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=17
2026-12-01 15:06:59 UTC  READINGS  places=17 letters=26 seen_sha256=db8cd68b0d406696e884bd851a6b0f8a6f969c1be69d7e5a40d2c58757c4d8fb
2026-12-01 15:08:31 UTC  APPLY  places=17 changed=8 page_sha256=fd556e3c5043bbff6b1d5671ef05134a0e4dbd0704ccdabed766b84b2a9d18da answers_sha256=a30ba79a06e3d4eaa9cb7c4fc5b565f99712928d572a965c8fd9e5046bf352a4 unknown_commands=0
2026-12-01 15:08:31 UTC  DONE  all conditions hold
2026-12-01 15:39:07 UTC  DONE  all conditions hold
```
