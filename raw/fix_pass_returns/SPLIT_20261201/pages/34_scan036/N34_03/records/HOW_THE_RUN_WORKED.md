# How the run worked: N34_03_34_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_03_34_036

Page: cote 34, scan 36. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:48:22 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=14
2026-12-01 17:49:07 UTC  CROP  P01 P01_c01.jpg scan_box=1323,95,1408,156 size=700x502
2026-12-01 17:49:07 UTC  CROP  P02 P02_c01.jpg scan_box=968,155,1201,238 size=700x249
2026-12-01 17:49:07 UTC  CROP  P05 P05_c01.jpg scan_box=780,308,858,379 size=700x637
2026-12-01 17:49:08 UTC  CROP  P08 P08_c01.jpg scan_box=1158,418,1243,463 size=700x371
2026-12-01 17:49:08 UTC  CROP  P11 P11_c01.jpg scan_box=451,846,750,964 size=700x276
2026-12-01 17:49:09 UTC  CROP  P11 P11_c02.jpg scan_box=746,831,1126,950 size=700x219
2026-12-01 17:49:09 UTC  CROP  P12 P12_c01.jpg scan_box=1261,867,1581,1009 size=700x311
2026-12-01 17:49:09 UTC  CROP  P13 P13_c01.jpg scan_box=1285,935,1516,1027 size=700x279
2026-12-01 17:49:10 UTC  CROP  P14 P14_c01.jpg scan_box=376,1079,528,1165 size=700x396
2026-12-01 17:49:10 UTC  CROP  P18 P18_c01.jpg scan_box=1016,1127,1275,1236 size=700x295
2026-12-01 17:49:11 UTC  CROP  P20 P20_c01.jpg scan_box=743,1248,895,1340 size=700x424
2026-12-01 17:49:12 UTC  CROP  P22 P22_c01.jpg scan_box=1509,1323,1595,1404 size=700x659
2026-12-01 17:49:12 UTC  CROP  P24 P24_c01.jpg scan_box=670,1524,972,1586 size=700x144
2026-12-01 17:49:14 UTC  CROP  P25 P25_c01.jpg scan_box=0,520,319,877 size=625x700 on=page.jpg
2026-12-01 17:49:15 UTC  CROP  P25 P25_c02.jpg scan_box=0,763,258,1174 size=439x700 on=page.jpg
2026-12-01 17:49:15 UTC  CROP  P25 P25_c03.jpg scan_box=0,1109,243,1493 size=443x700 on=page.jpg
2026-12-01 17:49:55 UTC  CROP  P13 P13_c02.jpg scan_box=1400,937,1486,1002 size=700x529
2026-12-01 17:49:56 UTC  CROP  P25 P25_c04.jpg scan_box=7,869,228,1086 size=700x687 on=page.jpg
2026-12-01 17:49:56 UTC  CROP  P25 P25_c05.jpg scan_box=3,1116,205,1299 size=700x634 on=page.jpg
2026-12-01 17:50:34 UTC  READINGS  places=13 letters=24 seen_sha256=72b77c931e7ffcee2496dbd3b9139d11e02057cc43b57821088449eb015371d2
2026-12-01 17:52:33 UTC  APPLY  places=13 changed=5 page_sha256=6962e7eaac3debcb0dbf3aa927fc1a49fdcfb75d7c7c7047f4ff73c2e3c3b18e answers_sha256=70497aedc908e1a4813c59b8a13bd921cefbef4a6be91964bc547a850f05a95e unknown_commands=2
2026-12-01 17:52:33 UTC  DONE  all conditions hold
2026-12-01 17:52:52 UTC  APPLY  places=13 changed=5 page_sha256=fd61b84e7dbd9baed762e3fc4ab8fadb9b2f0e2d3a17dc8f5a4ba530b2513096 answers_sha256=67884871ee685252dea252fa7b81fa4d68d070262ffcb1e41e06fc4c168d27bb unknown_commands=0
2026-12-01 17:52:52 UTC  DONE  all conditions hold
2026-12-01 18:25:38 UTC  DONE  all conditions hold
```
