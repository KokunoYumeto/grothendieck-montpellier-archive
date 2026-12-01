# How the run worked: FIXA12_43_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA12_43_090

Page: cote 43, scan 90. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 10:22:26 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=0
2026-12-01 10:22:50 UTC  CROP  P01 P01_c01.jpg scan_box=285,88,444,176 size=700x387
2026-12-01 10:22:51 UTC  CROP  P01 P01_c02.jpg scan_box=495,96,602,176 size=700x523
2026-12-01 10:22:51 UTC  CROP  P01 P01_c03.jpg scan_box=644,102,760,182 size=700x483
2026-12-01 10:22:52 UTC  CROP  P02 P02_c01.jpg scan_box=83,251,351,439 size=700x491 on=page.jpg
2026-12-01 10:22:53 UTC  CROP  P03 P03_c01.jpg scan_box=574,230,693,320 size=700x529
2026-12-01 10:22:53 UTC  CROP  P03 P03_c02.jpg scan_box=769,216,976,324 size=700x365
2026-12-01 10:22:54 UTC  CROP  P03 P03_c03.jpg scan_box=1163,236,1307,316 size=700x389
2026-12-01 10:22:54 UTC  CROP  P03 P03_c04.jpg scan_box=1408,236,1589,332 size=700x371
2026-12-01 10:22:55 UTC  CROP  P04 P04_c01.jpg scan_box=576,352,654,421 size=700x619 on=G01
2026-12-01 10:22:55 UTC  CROP  P04 P04_c02.jpg scan_box=381,564,519,675 size=700x563 on=page.jpg
2026-12-01 10:22:56 UTC  CROP  P05 P05_c01.jpg scan_box=266,930,383,1006 size=700x455
2026-12-01 10:22:56 UTC  CROP  P05 P05_c02.jpg scan_box=283,1023,365,1104 size=700x691 on=G03
2026-12-01 10:22:57 UTC  CROP  P06 P06_c01.jpg scan_box=563,800,707,900 size=700x486
2026-12-01 10:22:57 UTC  CROP  P06 P06_c02.jpg scan_box=901,784,1222,894 size=700x240
2026-12-01 10:22:58 UTC  CROP  P06 P06_c03.jpg scan_box=918,919,1065,991 size=700x343
2026-12-01 10:22:58 UTC  CROP  P06 P06_c04.jpg scan_box=1136,893,1277,1013 size=700x596
2026-12-01 10:22:59 UTC  CROP  P07 P07_c01.jpg scan_box=612,1120,718,1209 size=700x588
2026-12-01 10:22:59 UTC  CROP  P07 P07_c02.jpg scan_box=858,1120,1130,1206 size=700x221
2026-12-01 10:23:00 UTC  CROP  P07 P07_c03.jpg scan_box=631,1237,738,1317 size=700x523
2026-12-01 10:23:00 UTC  CROP  P07 P07_c04.jpg scan_box=739,1225,1010,1320 size=700x245
2026-12-01 10:23:01 UTC  CROP  P07 P07_c05.jpg scan_box=1079,1237,1219,1305 size=700x340
2026-12-01 10:23:01 UTC  CROP  P08 P08_c01.jpg scan_box=687,1348,787,1450 size=686x700
2026-12-01 10:23:02 UTC  CROP  P08 P08_c02.jpg scan_box=1158,1331,1250,1429 size=657x700
2026-12-01 10:25:39 UTC  CROP  P09 P09_c01.jpg scan_box=396,1510,912,1652 size=700x193 on=page.jpg
2026-12-01 10:25:40 UTC  CROP  P09 P09_c02.jpg scan_box=904,1506,1412,1636 size=700x179 on=page.jpg
2026-12-01 10:25:40 UTC  CROP  P09 P09_c03.jpg scan_box=1396,1483,1668,1613 size=700x335 on=page.jpg
2026-12-01 10:25:41 UTC  CROP  P09 P09_c04.jpg scan_box=412,1628,924,1774 size=700x200 on=page.jpg
2026-12-01 10:25:41 UTC  CROP  P09 P09_c05.jpg scan_box=915,1605,1408,1762 size=700x223 on=page.jpg
2026-12-01 10:25:42 UTC  CROP  P09 P09_c06.jpg scan_box=1404,1586,1679,1732 size=700x372 on=page.jpg
2026-12-01 10:25:55 UTC  CROP  P10 P10_c01.jpg scan_box=19,800,385,912 size=700x214 on=page.jpg
2026-12-01 10:25:55 UTC  CROP  P11 P11_c01.jpg scan_box=366,1163,500,1301 size=680x700 on=page.jpg
2026-12-01 10:26:21 UTC  READINGS  places=11 letters=19 seen_sha256=290676c3fbba508bad7697265a8993f4d6d8acaef899d5b1a62d12011b6ac223
2026-12-01 10:26:37 UTC  CROP  P07 P07_c06.jpg scan_box=1271,1230,1406,1314 size=700x436
2026-12-01 10:26:38 UTC  CROP  P08 P08_c03.jpg scan_box=1266,1327,1438,1414 size=700x354
2026-12-01 10:27:16 UTC  APPLY  places=11 changed=7 page_sha256=ea49003d80ed650fda93d1dc490fc64049913c3978d9bd508248f8bd423fb7f6 answers_sha256=df6672b9b6171f7699be1796ea645eca6a841d1886bfdebe7f215223d48e2cfe unknown_commands=0
2026-12-01 10:27:26 UTC  DONE  all conditions hold
2026-12-01 11:08:06 UTC  DONE  all conditions hold
```
