# How the run worked: FIXA14_43_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA14_43_170

Page: cote 43, scan 170. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 10 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:58:59 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=23
2026-12-01 10:59:26 UTC  CROP  P01 P01_c01.jpg scan_box=263,63,560,125 size=700x146
2026-12-01 10:59:27 UTC  CROP  P01 P01_c02.jpg scan_box=546,50,853,135 size=700x194
2026-12-01 10:59:27 UTC  CROP  P01 P01_c03.jpg scan_box=810,66,1130,133 size=700x147
2026-12-01 10:59:28 UTC  CROP  P01 P01_c04.jpg scan_box=1097,66,1450,139 size=700x145
2026-12-01 10:59:28 UTC  CROP  P03 P03_c01.jpg scan_box=546,143,646,216 size=700x511
2026-12-01 10:59:28 UTC  CROP  P05 P05_c01.jpg scan_box=626,236,1016,307 size=700x127
2026-12-01 10:59:29 UTC  CROP  P05 P05_c02.jpg scan_box=992,230,1582,307 size=700x91
2026-12-01 10:59:29 UTC  CROP  P06 P06_c01.jpg scan_box=950,310,1263,422 size=700x250
2026-12-01 10:59:41 UTC  CROP  P07 P07_c01.jpg scan_box=1067,419,1176,493 size=700x475
2026-12-01 10:59:41 UTC  CROP  P08 P08_c01.jpg scan_box=1282,400,1392,489 size=700x566
2026-12-01 10:59:42 UTC  CROP  P10 P10_c01.jpg scan_box=842,510,927,585 size=700x618
2026-12-01 10:59:42 UTC  CROP  P11 P11_c01.jpg scan_box=370,778,556,857 size=700x297
2026-12-01 10:59:42 UTC  CROP  P12 P12_c01.jpg scan_box=789,770,1044,858 size=700x242
2026-12-01 10:59:43 UTC  CROP  P15 P15_c01.jpg scan_box=578,874,961,965 size=700x166
2026-12-01 10:59:43 UTC  CROP  P17 P17_c01.jpg scan_box=543,1090,744,1202 size=700x390
2026-12-01 10:59:44 UTC  CROP  P17 P17_c02.jpg scan_box=989,1076,1321,1200 size=700x261
2026-12-01 10:59:54 UTC  CROP  P17 P17_c03.jpg scan_box=497,1216,695,1320 size=700x368
2026-12-01 10:59:54 UTC  CROP  P17 P17_c04.jpg scan_box=700,1221,1033,1336 size=700x242
2026-12-01 10:59:54 UTC  CROP  P18 P18_c01.jpg scan_box=1117,1225,1279,1296 size=700x307
2026-12-01 10:59:55 UTC  CROP  P19 P19_c01.jpg scan_box=617,1337,844,1431 size=700x290
2026-12-01 10:59:55 UTC  CROP  P19 P19_c02.jpg scan_box=854,1336,1182,1432 size=700x205
2026-12-01 10:59:56 UTC  CROP  P20 P20_c01.jpg scan_box=348,1443,664,1559 size=700x257
2026-12-01 10:59:56 UTC  CROP  P21 P21_c01.jpg scan_box=789,1606,1042,1742 size=700x376
2026-12-01 10:59:56 UTC  CROP  P21 P21_c02.jpg scan_box=985,1612,1285,1733 size=700x282
2026-12-01 11:00:13 UTC  CROP  P22 P22_c01.jpg scan_box=693,1713,977,1829 size=700x286
2026-12-01 11:00:14 UTC  CROP  P22 P22_c02.jpg scan_box=891,1715,1250,1828 size=700x220
2026-12-01 11:00:14 UTC  CROP  P24 P24_c01.jpg scan_box=11,1030,416,1519 size=580x700 on=page.jpg
2026-12-01 11:00:15 UTC  CROP  P04 P04_c01.jpg scan_box=510,232,590,301 size=700x604
2026-12-01 11:00:15 UTC  CROP  P13 P13_c01.jpg scan_box=1053,785,1133,863 size=700x682
2026-12-01 11:00:15 UTC  CROP  P17 P17_c05.jpg scan_box=851,1099,999,1170 size=700x336
2026-12-01 11:00:16 UTC  CROP  P16 P16_c01.jpg scan_box=1378,876,1668,971 size=700x229
2026-12-01 11:00:47 UTC  READINGS  places=24 letters=43 seen_sha256=8a14c89ab31dc3166597cc819d3289903dfedadb45774df455a39a8719bf0134
2026-12-01 11:00:59 UTC  CROP  P15 P15_c02.jpg scan_box=966,867,1208,962 size=700x275
2026-12-01 11:01:00 UTC  CROP  P22 P22_c03.jpg scan_box=940,1745,1267,1815 size=700x150
2026-12-01 11:01:00 UTC  CROP  P21 P21_c03.jpg scan_box=990,1608,1081,1721 size=564x700
2026-12-01 11:01:00 UTC  CROP  P24 P24_c02.jpg scan_box=22,1068,336,1213 size=700x323 on=page.jpg
2026-12-01 11:02:06 UTC  APPLY-STOPPED  rows P17 and P24 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 11:02:13 UTC  APPLY-STOPPED  rows P17 and P24 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 11:02:39 UTC  APPLY-STOPPED  rows P17 and P24 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 11:02:39 UTC  APPLY  places=24 changed=14 page_sha256=5fca685c06a534f49284c68fc38509e8e6ada9966f82e3d172ad2e774790fdbb answers_sha256=5235f86d8089cfe3ccbcb0d47f93ddd6f1e9056c558e887ffb29b87abba89b7d unknown_commands=0
2026-12-01 11:03:06 UTC  APPLY  places=24 changed=14 page_sha256=2078f9cb8d35e0be507c8ab9ccd176f8e1bf8067b583f4bdec94fcd191cdc484 answers_sha256=835fb2778290712dd0845c30fa98d8f9f272a4755c5e3139946bde2447df8a7a unknown_commands=0
2026-12-01 11:03:07 UTC  DONE  all conditions hold
2026-12-01 11:19:21 UTC  DONE  all conditions hold
```
