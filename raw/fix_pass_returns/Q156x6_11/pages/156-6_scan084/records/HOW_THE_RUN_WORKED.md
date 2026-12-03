# How the run worked: Q156x6_11_156-6_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_11_156-6_084

Page: cote 156-6, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 14:18:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:08:57 UTC  PLACES  places=16 pictures=5 his=7 placed_by_map=24
2026-12-03 14:10:27 UTC  CROP  P01 P01_c01.jpg scan_box=423,235,868,423 size=700x296
2026-12-03 14:10:27 UTC  CROP  P03 P03_c01.jpg scan_box=894,558,1036,626 size=700x335
2026-12-03 14:10:27 UTC  CROP  P08 P08_c01.jpg scan_box=745,872,1412,961 size=700x93
2026-12-03 14:10:27 UTC  CROP  P10 P10_c01.jpg scan_box=1181,991,1300,1055 size=700x376
2026-12-03 14:10:27 UTC  CROP  P11 P11_c01.jpg scan_box=287,1089,513,1159 size=700x217
2026-12-03 14:10:28 UTC  CROP  P13 P13_c01.jpg scan_box=403,1182,785,1272 size=700x165
2026-12-03 14:10:28 UTC  CROP  P14 P14_c01.jpg scan_box=547,1408,757,1488 size=700x267
2026-12-03 14:10:28 UTC  CROP  P15 P15_c01.jpg scan_box=288,1555,395,1621 size=700x432
2026-12-03 14:10:28 UTC  CROP  P17 P17_c01.jpg scan_box=1313,1590,1477,1654 size=700x273
2026-12-03 14:10:28 UTC  CROP  P18 P18_c01.jpg scan_box=1282,1735,1457,1831 size=700x384
2026-12-03 14:10:28 UTC  CROP  P21 P21_c01.jpg scan_box=388,2184,508,2251 size=700x391
2026-12-03 14:10:29 UTC  CROP  P22 P22_c01.jpg scan_box=833,2154,1029,2238 size=700x300
2026-12-03 14:10:29 UTC  CROP  P24 P24_c01.jpg scan_box=1447,2176,1653,2264 size=700x299
2026-12-03 14:10:29 UTC  CROP  P25 P25_c01.jpg scan_box=19,1144,670,1667 size=700x562 on=page.jpg
2026-12-03 14:10:29 UTC  CROP  P26 P26_c01.jpg scan_box=15,1527,518,2317 size=446x700 on=page.jpg
2026-12-03 14:10:29 UTC  CROP  P27 P27_c01.jpg scan_box=1351,1016,1670,1424 size=547x700 on=page.jpg
2026-12-03 14:12:52 UTC  READINGS  places=16 letters=31 seen_sha256=48ba35839f2c9b78e9d840e86ce05a1d3e6360714770ac5c40fbd02a01c063e6
2026-12-03 14:14:08 UTC  CROP  P08 P08_c02.jpg scan_box=494,893,746,966 size=700x203
2026-12-03 14:14:08 UTC  CROP  P24 P24_c02.jpg scan_box=505,2230,1251,2317 size=700x82
2026-12-03 14:14:08 UTC  CROP  P25 P25_c02.jpg scan_box=1510,1012,1670,1208 size=571x700 on=page.jpg
2026-12-03 14:14:08 UTC  CROP  P26 P26_c02.jpg scan_box=187,1124,658,1468 size=700x511 on=page.jpg
2026-12-03 14:14:09 UTC  CROP  P27 P27_c02.jpg scan_box=183,1694,462,2034 size=574x700 on=page.jpg
2026-12-03 14:14:09 UTC  CROP  X01 X01_c01.jpg scan_box=1317,1364,1529,1458 size=700x310 on=G03
2026-12-03 14:14:09 UTC  CROP  X02 X02_c01.jpg scan_box=1259,1644,1478,1728 size=700x268 on=G03
2026-12-03 14:18:11 UTC  APPLY  places=16 changed=10 page_sha256=7aded97310315c4583c1d1f441539d617cdaeac697bb47f9f8aa244daa78267c answers_sha256=e013c7741d47ad15c2dcb18bb3e154f2555807bba9c6500972577dd9c8155f9f unknown_commands=0
2026-12-03 14:18:11 UTC  DONE  all conditions hold
```
