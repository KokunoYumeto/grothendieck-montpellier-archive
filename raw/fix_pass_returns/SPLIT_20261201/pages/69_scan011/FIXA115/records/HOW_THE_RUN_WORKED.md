# How the run worked: FIXA115_69_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA115_69_011

Page: cote 69, scan 11. Written by tools/done.py from out/progress.log, 2026-12-01 15:34:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:21:36 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=19
2026-12-01 15:22:00 UTC  CROP  P01 P01_c01.jpg scan_box=987,61,1070,121 size=700x506
2026-12-01 15:22:00 UTC  CROP  P02 P02_c01.jpg scan_box=1306,40,1388,128 size=652x700
2026-12-01 15:22:00 UTC  CROP  P03 P03_c01.jpg scan_box=1047,109,1119,196 size=579x700
2026-12-01 15:22:00 UTC  CROP  P04 P04_c01.jpg scan_box=1175,100,1371,190 size=700x321
2026-12-01 15:22:00 UTC  CROP  P06 P06_c01.jpg scan_box=1381,185,1604,273 size=700x276
2026-12-01 15:22:00 UTC  CROP  P07 P07_c01.jpg scan_box=555,258,620,324 size=689x700
2026-12-01 15:22:00 UTC  CROP  P08 P08_c01.jpg scan_box=685,257,769,323 size=700x550
2026-12-01 15:22:00 UTC  CROP  P09 P09_c01.jpg scan_box=222,144,436,389 size=611x700
2026-12-01 15:22:00 UTC  CROP  P11 P11_c01.jpg scan_box=185,490,512,699 size=700x447
2026-12-01 15:22:00 UTC  CROP  P11 P11_c02.jpg scan_box=504,471,945,692 size=700x351
2026-12-01 15:22:00 UTC  CROP  P11 P11_c03.jpg scan_box=1153,472,1494,694 size=700x456
2026-12-01 15:22:00 UTC  CROP  P12 P12_c01.jpg scan_box=198,696,685,837 size=700x203
2026-12-01 15:22:00 UTC  CROP  P12 P12_c02.jpg scan_box=728,703,1226,824 size=700x170
2026-12-01 15:22:00 UTC  CROP  P13 P13_c01.jpg scan_box=429,889,573,986 size=700x472
2026-12-01 15:22:00 UTC  CROP  P14 P14_c01.jpg scan_box=987,890,1079,976 size=700x654
2026-12-01 15:22:00 UTC  CROP  P15 P15_c01.jpg scan_box=1219,858,1406,990 size=700x494
2026-12-01 15:22:00 UTC  CROP  P16 P16_c01.jpg scan_box=1375,841,1572,941 size=700x355
2026-12-01 15:22:00 UTC  CROP  P17 P17_c01.jpg scan_box=316,994,686,1172 size=700x337
2026-12-01 15:22:00 UTC  CROP  P17 P17_c02.jpg scan_box=686,974,963,1170 size=700x495
2026-12-01 15:22:00 UTC  CROP  P19 P19_c01.jpg scan_box=1293,1182,1468,1261 size=700x316
2026-12-01 15:22:00 UTC  CROP  P20 P20_c01.jpg scan_box=1502,1179,1660,1268 size=700x394
2026-12-01 15:22:00 UTC  CROP  P21 P21_c01.jpg scan_box=1076,1252,1339,1339 size=700x232
2026-12-01 15:22:01 UTC  CROP  P22 P22_c01.jpg scan_box=373,1480,791,1588 size=700x181
2026-12-01 15:22:01 UTC  CROP  P22 P22_c02.jpg scan_box=781,1482,1058,1583 size=700x255
2026-12-01 15:22:34 UTC  READINGS  places=19 letters=30 seen_sha256=355581ad0adf08a77c91f86b72a1820821ae51967860e46eac432474668f20fb
2026-12-01 15:22:50 UTC  CROP  P11 P11_c04.jpg scan_box=648,476,740,625 size=432x700 on=G02
2026-12-01 15:22:50 UTC  CROP  P11 P11_c05.jpg scan_box=653,552,767,656 size=700x639 on=G02
2026-12-01 15:22:50 UTC  CROP  P11 P11_c06.jpg scan_box=708,474,943,668 size=700x578 on=G02
2026-12-01 15:22:50 UTC  CROP  P15 P15_c02.jpg scan_box=1303,865,1413,990 size=616x700 on=G03
2026-12-01 15:22:50 UTC  CROP  P19 P19_c02.jpg scan_box=1300,1187,1392,1248 size=700x464 on=G03
2026-12-01 15:22:50 UTC  CROP  P20 P20_c02.jpg scan_box=1502,1184,1590,1250 size=700x525 on=G03
2026-12-01 15:22:50 UTC  CROP  P21 P21_c02.jpg scan_box=1333,1222,1646,1345 size=700x275 on=G04
2026-12-01 15:22:50 UTC  CROP  P21 P21_c03.jpg scan_box=351,1370,452,1482 size=631x700 on=G04
2026-12-01 15:22:50 UTC  CROP  P21 P21_c04.jpg scan_box=458,1376,605,1462 size=700x410 on=G04
2026-12-01 15:24:19 UTC  APPLY  places=19 changed=6 page_sha256=a478fdeadbf4853d4ca56d45801b739fbda190f77ed6b176651827abd4a7621c answers_sha256=245c767ad417d9f032811c99f6f1cf5fe92da950c07b545abb8be1e3d549e371 unknown_commands=0
2026-12-01 15:24:20 UTC  DONE  all conditions hold
2026-12-01 15:34:31 UTC  DONE  all conditions hold
```
