# How the run worked: Q156x6_03_156-6_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_03_156-6_046

Page: cote 156-6, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 12:03:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:56:40 UTC  PLACES  places=21 pictures=6 his=7 placed_by_map=23
2026-12-03 11:58:28 UTC  CROP  P02 P02_c01.jpg scan_box=713,418,925,495 size=700x254 on=page.jpg
2026-12-03 11:58:28 UTC  CROP  P04 P04_c01.jpg scan_box=1212,780,1487,879 size=700x252
2026-12-03 11:58:28 UTC  CROP  P04 P04_c02.jpg scan_box=1323,866,1470,971 size=700x500
2026-12-03 11:58:28 UTC  CROP  P05 P05_c01.jpg scan_box=669,944,800,1025 size=700x433
2026-12-03 11:58:28 UTC  CROP  P06 P06_c01.jpg scan_box=1126,947,1265,1024 size=700x388
2026-12-03 11:58:28 UTC  CROP  P07 P07_c01.jpg scan_box=1312,964,1408,1023 size=700x430
2026-12-03 11:58:29 UTC  CROP  P08 P08_c01.jpg scan_box=1427,946,1625,1054 size=700x382
2026-12-03 11:58:29 UTC  CROP  P09 P09_c01.jpg scan_box=1574,965,1682,1081 size=652x700 on=page.jpg
2026-12-03 11:58:29 UTC  CROP  P10 P10_c01.jpg scan_box=477,1027,596,1093 size=700x388
2026-12-03 11:58:29 UTC  CROP  P11 P11_c01.jpg scan_box=303,1053,770,1147 size=700x141
2026-12-03 11:58:29 UTC  CROP  P12 P12_c01.jpg scan_box=1289,1125,1361,1196 size=700x690
2026-12-03 11:58:29 UTC  CROP  P13 P13_c01.jpg scan_box=714,1212,816,1279 size=700x460
2026-12-03 11:58:30 UTC  CROP  P13 P13_c02.jpg scan_box=1077,1203,1411,1274 size=700x149
2026-12-03 11:58:30 UTC  CROP  P13 P13_c03.jpg scan_box=1084,1275,1268,1432 size=700x597
2026-12-03 11:58:30 UTC  CROP  P14 P14_c01.jpg scan_box=750,1499,971,1617 size=700x374
2026-12-03 11:59:05 UTC  CROP  P13 P13_c04.jpg scan_box=1294,1209,1375,1270 size=700x527
2026-12-03 11:59:05 UTC  CROP  P15 P15_c01.jpg scan_box=1311,1651,1410,1711 size=700x424
2026-12-03 11:59:05 UTC  CROP  P16 P16_c01.jpg scan_box=267,1855,656,1914 size=700x106
2026-12-03 11:59:05 UTC  CROP  P17 P17_c01.jpg scan_box=1138,1856,1318,1974 size=700x459
2026-12-03 11:59:06 UTC  CROP  P17 P17_c02.jpg scan_box=1351,1852,1654,1964 size=700x259
2026-12-03 11:59:06 UTC  CROP  P18 P18_c01.jpg scan_box=1413,1956,1648,2020 size=700x191
2026-12-03 11:59:06 UTC  CROP  P20 P20_c01.jpg scan_box=1238,1994,1656,2092 size=700x164
2026-12-03 11:59:06 UTC  CROP  P21 P21_c01.jpg scan_box=675,2126,894,2203 size=700x246
2026-12-03 11:59:06 UTC  CROP  P23 P23_c01.jpg scan_box=385,2281,587,2345 size=700x222
2026-12-03 11:59:06 UTC  CROP  P23 P23_c02.jpg scan_box=752,2257,1075,2342 size=700x184
2026-12-03 12:00:20 UTC  READINGS  places=21 letters=40 seen_sha256=04832d26eae84d950619d703f6e509f5e1c63776a2d974551dc09bef0abe01a2
2026-12-03 12:01:37 UTC  CROP  P13 P13_c05.jpg scan_box=1506,1284,1662,1400 size=700x521 on=page.jpg
2026-12-03 12:03:42 UTC  APPLY  places=21 changed=10 page_sha256=9c15c25020d1f1e8d0710783b5b2a086bb74f7a96503430068508008fb393615 answers_sha256=cc1b9ef94d39189807d4e9b39022234f8a17a146c0284517d4b3f45fe670f350 unknown_commands=0
2026-12-03 12:03:42 UTC  DONE  all conditions hold
```
