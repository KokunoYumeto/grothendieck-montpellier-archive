# How the run worked: FIXA117_69_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA117_69_029

Page: cote 69, scan 29. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:22:30 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=16
2026-12-01 15:23:06 UTC  CROP  P02 P02_c01.jpg scan_box=549,283,760,373 size=700x299
2026-12-01 15:23:06 UTC  CROP  P03 P03_c01.jpg scan_box=766,273,1258,374 size=700x144
2026-12-01 15:23:06 UTC  CROP  P03 P03_c02.jpg scan_box=1205,275,1515,386 size=700x251
2026-12-01 15:23:06 UTC  CROP  P03 P03_c03.jpg scan_box=775,346,1256,443 size=700x141
2026-12-01 15:23:06 UTC  CROP  P03 P03_c04.jpg scan_box=1176,342,1507,446 size=700x220
2026-12-01 15:23:06 UTC  CROP  P05 P05_c01.jpg scan_box=902,725,1199,817 size=700x217
2026-12-01 15:23:06 UTC  CROP  P06 P06_c01.jpg scan_box=1201,738,1348,815 size=700x367
2026-12-01 15:23:06 UTC  CROP  P07 P07_c01.jpg scan_box=1341,738,1495,822 size=700x382
2026-12-01 15:23:06 UTC  CROP  P08 P08_c01.jpg scan_box=309,848,484,923 size=700x300
2026-12-01 15:23:06 UTC  CROP  P09 P09_c01.jpg scan_box=313,948,555,1026 size=700x226
2026-12-01 15:23:06 UTC  CROP  P10 P10_c01.jpg scan_box=1204,914,1508,1020 size=700x244
2026-12-01 15:23:07 UTC  CROP  P12 P12_c01.jpg scan_box=458,1281,842,1369 size=700x160
2026-12-01 15:23:07 UTC  CROP  P13 P13_c01.jpg scan_box=811,1460,923,1556 size=700x600
2026-12-01 15:23:07 UTC  CROP  P14 P14_c01.jpg scan_box=1087,1449,1238,1559 size=700x510
2026-12-01 15:23:07 UTC  CROP  P15 P15_c01.jpg scan_box=1201,1547,1284,1620 size=700x616
2026-12-01 15:23:07 UTC  CROP  P16 P16_c01.jpg scan_box=805,1643,1202,1720 size=700x136
2026-12-01 15:23:07 UTC  CROP  P17 P17_c01.jpg scan_box=1061,1732,1454,1808 size=700x135
2026-12-01 15:23:07 UTC  CROP  P17 P17_c02.jpg scan_box=336,1821,610,1913 size=700x235
2026-12-01 15:23:07 UTC  CROP  P18 P18_c01.jpg scan_box=819,2112,1208,2168 size=700x101
2026-12-01 15:23:07 UTC  CROP  P20 P20_c01.jpg scan_box=1170,2112,1498,2200 size=700x188
2026-12-01 15:23:07 UTC  CROP  P21 P21_c01.jpg scan_box=29,384,277,558 size=700x491 on=page.jpg
2026-12-01 15:23:07 UTC  CROP  P21 P21_c02.jpg scan_box=40,528,296,773 size=700x670 on=page.jpg
2026-12-01 15:23:07 UTC  CROP  P22 P22_c01.jpg scan_box=38,1236,245,1396 size=700x541
2026-12-01 15:23:07 UTC  CROP  P23 P23_c01.jpg scan_box=49,1386,164,1449 size=700x383
2026-12-01 15:23:07 UTC  CROP  P24 P24_c01.jpg scan_box=151,1342,251,1474 size=530x700
2026-12-01 15:23:40 UTC  CROP  P03 P03_c05.jpg scan_box=803,305,1031,354 size=700x150 on=G01
2026-12-01 15:23:40 UTC  CROP  P20 P20_c02.jpg scan_box=906,2150,1503,2208 size=700x68 on=G05
2026-12-01 15:23:40 UTC  CROP  P10 P10_c02.jpg scan_box=314,1150,515,1297 size=700x512 on=G02
2026-12-01 15:24:29 UTC  READINGS  places=20 letters=35 seen_sha256=a3e551eaaeb86b3c0fb158aa0e26ab99a9c1faa14e2c9ae573c841461947d7db
2026-12-01 15:25:28 UTC  CROP  P15 P15_c02.jpg scan_box=1201,1545,1495,1624 size=700x188
2026-12-01 15:25:28 UTC  CROP  P21 P21_c03.jpg scan_box=155,402,244,514 size=556x700 on=page.jpg
2026-12-01 15:25:28 UTC  CROP  P22 P22_c02.jpg scan_box=810,303,1034,354 size=700x159 on=G01
2026-12-01 15:25:28 UTC  CROP  P23 P23_c02.jpg scan_box=136,414,262,510 size=700x533 on=page.jpg
2026-12-01 15:25:28 UTC  CROP  P03 P03_c06.jpg scan_box=40,528,296,773 size=700x670 on=page.jpg
2026-12-01 15:26:07 UTC  CROP  P20 P20_c03.jpg scan_box=1266,2165,1436,2208 size=700x177 on=G05
2026-12-01 15:26:07 UTC  CROP  P20 P20_c04.jpg scan_box=1425,2142,1501,2195 size=700x488 on=G05
2026-12-01 15:26:07 UTC  CROP  P23 P23_c03.jpg scan_box=99,439,181,514 size=700x640 on=page.jpg
2026-12-01 15:27:14 UTC  APPLY  places=20 changed=5 page_sha256=8b64bd0c6056d57f06f3db9810d2bdce696fd23878571c8bd28f12ac55826b54 answers_sha256=e071781e3e37009dcba0b1c89db7a81d019ef3f30368075727848af39cc4850c unknown_commands=0
2026-12-01 15:27:37 UTC  DONE  all conditions hold
2026-12-01 15:44:45 UTC  DONE  all conditions hold
```
