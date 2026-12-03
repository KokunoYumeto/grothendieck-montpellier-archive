# How the run worked: Q45_03_45_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_03_45_018

Page: cote 45, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-03 15:07:49 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=25
2026-12-03 15:09:59 UTC  CROP  P03 P03_c01.jpg scan_box=826,87,908,165 size=700x666
2026-12-03 15:10:00 UTC  CROP  P04 P04_c01.jpg scan_box=928,96,1206,183 size=700x219
2026-12-03 15:10:00 UTC  CROP  P05 P05_c01.jpg scan_box=1498,91,1634,185 size=700x484
2026-12-03 15:10:00 UTC  CROP  P06 P06_c01.jpg scan_box=689,154,985,294 size=700x331
2026-12-03 15:10:00 UTC  CROP  P07 P07_c01.jpg scan_box=1116,310,1375,436 size=700x341
2026-12-03 15:10:01 UTC  CROP  P07 P07_c02.jpg scan_box=843,305,967,421 size=700x655
2026-12-03 15:10:01 UTC  CROP  P08 P08_c01.jpg scan_box=719,409,1076,477 size=700x133
2026-12-03 15:10:01 UTC  CROP  P09 P09_c01.jpg scan_box=949,462,1086,561 size=700x506
2026-12-03 15:10:01 UTC  CROP  P09 P09_c02.jpg scan_box=1166,450,1424,588 size=700x374
2026-12-03 15:10:01 UTC  CROP  P10 P10_c01.jpg scan_box=472,572,709,651 size=700x233
2026-12-03 15:10:02 UTC  CROP  P13 P13_c01.jpg scan_box=1462,576,1646,643 size=700x255
2026-12-03 15:10:02 UTC  CROP  P14 P14_c01.jpg scan_box=408,675,519,740 size=700x410
2026-12-03 15:10:02 UTC  CROP  P17 P17_c01.jpg scan_box=845,757,1192,847 size=700x182
2026-12-03 15:10:02 UTC  CROP  P18 P18_c01.jpg scan_box=1403,746,1541,821 size=700x380
2026-12-03 15:10:03 UTC  CROP  P19 P19_c01.jpg scan_box=424,856,773,931 size=700x150
2026-12-03 15:10:03 UTC  CROP  P20 P20_c01.jpg scan_box=1012,833,1222,922 size=700x297
2026-12-03 15:11:12 UTC  CROP  P21 P21_c01.jpg scan_box=471,951,820,1101 size=700x301
2026-12-03 15:11:12 UTC  CROP  P22 P22_c01.jpg scan_box=843,1209,992,1325 size=700x545
2026-12-03 15:11:12 UTC  CROP  P23 P23_c01.jpg scan_box=1272,1211,1572,1303 size=700x215
2026-12-03 15:11:13 UTC  CROP  P24 P24_c01.jpg scan_box=1125,1242,1303,1329 size=700x342
2026-12-03 15:11:13 UTC  CROP  P25 P25_c01.jpg scan_box=1185,1267,1546,1353 size=700x167
2026-12-03 15:11:13 UTC  CROP  P26 P26_c01.jpg scan_box=401,1334,824,1456 size=700x202 on=G04
2026-12-03 15:11:13 UTC  CROP  P27 P27_c01.jpg scan_box=839,1326,1159,1460 size=700x293
2026-12-03 15:11:14 UTC  CROP  P27 P27_c02.jpg scan_box=855,1451,1195,1583 size=700x272
2026-12-03 15:11:14 UTC  CROP  P28 P28_c01.jpg scan_box=1302,1831,1504,1916 size=700x295
2026-12-03 15:11:14 UTC  CROP  P29 P29_c01.jpg scan_box=15,1584,437,2020 size=678x700 on=page.jpg
2026-12-03 15:12:07 UTC  READINGS  places=24 letters=45 seen_sha256=08107372be9b26c2490f01229bc0961723988dbc3a9688a696ddc0e6512199e3
2026-12-03 15:13:49 UTC  CROP  P20 P20_c02.jpg scan_box=167,1011,445,1090 size=700x199 on=G03
2026-12-03 15:13:50 UTC  CROP  P25 P25_c02.jpg scan_box=1323,1211,1577,1291 size=700x220
2026-12-03 15:13:50 UTC  CROP  P27 P27_c03.jpg scan_box=837,1326,968,1456 size=700x695
2026-12-03 15:18:27 UTC  APPLY  places=24 changed=14 page_sha256=338a741519ada6112b7f7bed0d85f60fd45e21af40c319f2c079bc16a04a5af1 answers_sha256=d3072489a55c0ef5884be3661c7c7d402270ef6f30c2e91a79e67cdd5782cb39 unknown_commands=0
2026-12-03 15:18:27 UTC  DONE  all conditions hold
2026-12-03 15:26:38 UTC  APPLY  places=24 changed=14 page_sha256=fed432df5644757687fb7088cbde3cfc023d0f3e784d55ce647b44eb59a45cab answers_sha256=57c6aeac5597182fa7430babee968f4464ccec6ebdfbe46accc3ff34b39d3003 unknown_commands=0
2026-12-03 15:26:38 UTC  DONE  all conditions hold
```
