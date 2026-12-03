# How the run worked: Q93_07_93_173

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_07_93_173

Page: cote 93, scan 173. Written by tools/done.py from out/progress.log, 2026-12-03 08:31:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:22:08 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=22
2026-12-03 08:24:07 UTC  CROP  P01 P01_c01.jpg scan_box=515,54,614,110 size=700x396
2026-12-03 08:24:07 UTC  CROP  P02 P02_c01.jpg scan_box=466,532,612,662 size=700x623
2026-12-03 08:24:07 UTC  CROP  P04 P04_c01.jpg scan_box=1055,607,1312,690 size=700x226
2026-12-03 08:24:07 UTC  CROP  P05 P05_c01.jpg scan_box=385,821,1020,921 size=700x110
2026-12-03 08:24:08 UTC  CROP  P06 P06_c01.jpg scan_box=625,905,721,961 size=700x408
2026-12-03 08:24:08 UTC  CROP  P07 P07_c01.jpg scan_box=588,978,742,1070 size=700x418
2026-12-03 08:24:08 UTC  CROP  P07 P07_c02.jpg scan_box=918,931,1125,1030 size=700x335
2026-12-03 08:24:08 UTC  CROP  P08 P08_c01.jpg scan_box=714,1076,883,1141 size=700x269
2026-12-03 08:24:08 UTC  CROP  P09 P09_c01.jpg scan_box=965,1089,1169,1185 size=700x329
2026-12-03 08:24:08 UTC  CROP  P09 P09_c02.jpg scan_box=1264,1049,1601,1154 size=700x218
2026-12-03 08:24:08 UTC  CROP  P10 P10_c01.jpg scan_box=660,1219,1048,1306 size=700x157
2026-12-03 08:24:09 UTC  CROP  P11 P11_c01.jpg scan_box=649,1311,873,1414 size=700x322
2026-12-03 08:24:09 UTC  CROP  P12 P12_c01.jpg scan_box=465,1418,584,1509 size=700x535
2026-12-03 08:24:09 UTC  CROP  P13 P13_c01.jpg scan_box=1345,1335,1482,1407 size=700x368
2026-12-03 08:24:09 UTC  CROP  P14 P14_c01.jpg scan_box=500,1483,752,1577 size=700x261 on=G04
2026-12-03 08:24:09 UTC  CROP  P15 P15_c01.jpg scan_box=1068,1453,1225,1524 size=700x317
2026-12-03 08:24:09 UTC  CROP  P16 P16_c01.jpg scan_box=1008,1508,1369,1629 size=700x235
2026-12-03 08:24:09 UTC  CROP  P16 P16_c02.jpg scan_box=516,1547,778,1665 size=700x315
2026-12-03 08:24:10 UTC  CROP  P18 P18_c01.jpg scan_box=1266,1627,1386,1709 size=700x478
2026-12-03 08:24:10 UTC  CROP  P20 P20_c01.jpg scan_box=1167,1788,1312,1850 size=700x299
2026-12-03 08:24:10 UTC  CROP  P21 P21_c01.jpg scan_box=741,1917,1045,2013 size=700x221
2026-12-03 08:24:10 UTC  CROP  P22 P22_c01.jpg scan_box=1184,2004,1408,2113 size=700x341
2026-12-03 08:24:10 UTC  CROP  P23 P23_c01.jpg scan_box=40,1910,450,2103 size=700x330 on=G04
2026-12-03 08:25:44 UTC  READINGS  places=20 letters=40 seen_sha256=52ef38035e38b5b0282a5a95105da2d2bf1cf2359c5b4875ddc33f8793acf062
2026-12-03 08:26:55 UTC  CROP  P10 P10_c02.jpg scan_box=817,1211,1059,1296 size=700x246
2026-12-03 08:26:55 UTC  CROP  P14 P14_c02.jpg scan_box=485,1486,809,1570 size=700x181 on=G04
2026-12-03 08:26:55 UTC  CROP  P21 P21_c02.jpg scan_box=1352,1882,1556,2004 size=700x419
2026-12-03 08:26:56 UTC  CROP  P01 P01_c02.jpg scan_box=205,175,1272,400 size=700x148 on=page.jpg
2026-12-03 08:28:48 UTC  CROP  P15 P15_c02.jpg scan_box=961,1453,1111,1537 size=700x392 on=G04
2026-12-03 08:31:05 UTC  APPLY  places=20 changed=9 page_sha256=c7f64839e942c2ae4d16270031f099eee2b796bd942f555b3c704a74f693455d answers_sha256=c07c844a9c79af11b14d02e0568830eb5e891d5cccc33874f482ad4a828628d5 unknown_commands=0
2026-12-03 08:31:06 UTC  DONE  all conditions hold
```
