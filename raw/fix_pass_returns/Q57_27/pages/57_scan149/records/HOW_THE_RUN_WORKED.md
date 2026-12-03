# How the run worked: Q57_27_57_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_27_57_149

Page: cote 57, scan 149. Written by tools/done.py from out/progress.log, 2026-12-03 12:01:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:53:22 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=29
2026-12-03 11:54:36 UTC  CROP  P02 P02_c01.jpg scan_box=310,225,397,296 size=700x571
2026-12-03 11:54:36 UTC  CROP  P03 P03_c01.jpg scan_box=922,241,1106,300 size=700x224
2026-12-03 11:54:36 UTC  CROP  P06 P06_c01.jpg scan_box=766,402,892,469 size=700x372 on=G01
2026-12-03 11:54:36 UTC  CROP  P07 P07_c01.jpg scan_box=913,510,1424,606 size=700x132
2026-12-03 11:54:36 UTC  CROP  P09 P09_c01.jpg scan_box=995,631,1586,741 size=700x130
2026-12-03 11:54:36 UTC  CROP  P10 P10_c01.jpg scan_box=625,749,991,837 size=700x168
2026-12-03 11:54:37 UTC  CROP  P12 P12_c01.jpg scan_box=1366,753,1534,831 size=700x325
2026-12-03 11:54:37 UTC  CROP  P13 P13_c01.jpg scan_box=842,856,948,943 size=700x575
2026-12-03 11:54:37 UTC  CROP  P14 P14_c01.jpg scan_box=798,917,1360,1025 size=700x135
2026-12-03 11:54:37 UTC  CROP  P15 P15_c01.jpg scan_box=1389,1151,1616,1232 size=700x250
2026-12-03 11:54:37 UTC  CROP  P17 P17_c01.jpg scan_box=634,1255,761,1312 size=700x314
2026-12-03 11:54:37 UTC  CROP  P18 P18_c01.jpg scan_box=791,1245,968,1312 size=700x265
2026-12-03 11:54:37 UTC  CROP  P19 P19_c01.jpg scan_box=1468,1248,1595,1328 size=700x441
2026-12-03 11:54:38 UTC  CROP  P20 P20_c01.jpg scan_box=750,1316,931,1416 size=700x387
2026-12-03 11:54:38 UTC  CROP  P20 P20_c02.jpg scan_box=933,1308,1184,1414 size=700x296
2026-12-03 11:54:38 UTC  CROP  P21 P21_c01.jpg scan_box=1247,1335,1617,1441 size=700x201
2026-12-03 11:54:38 UTC  CROP  P22 P22_c01.jpg scan_box=287,1546,547,1652 size=700x285
2026-12-03 11:54:38 UTC  CROP  P22 P22_c02.jpg scan_box=613,1552,922,1657 size=700x238
2026-12-03 11:54:38 UTC  CROP  P23 P23_c01.jpg scan_box=970,1663,1204,1757 size=700x281 on=G04
2026-12-03 11:54:38 UTC  CROP  P25 P25_c01.jpg scan_box=1142,1855,1321,1922 size=700x262
2026-12-03 11:54:38 UTC  CROP  P26 P26_c01.jpg scan_box=491,2005,584,2085 size=700x602
2026-12-03 11:54:39 UTC  CROP  P27 P27_c01.jpg scan_box=803,2012,1095,2078 size=700x158
2026-12-03 11:54:39 UTC  CROP  P27 P27_c02.jpg scan_box=1015,1947,1679,2025 size=700x82
2026-12-03 11:54:39 UTC  CROP  P28 P28_c01.jpg scan_box=758,2068,1060,2154 size=700x199
2026-12-03 11:54:39 UTC  CROP  P29 P29_c01.jpg scan_box=1183,2083,1277,2144 size=700x454
2026-12-03 11:54:39 UTC  CROP  P30 P30_c01.jpg scan_box=50,517,345,925 size=506x700 on=page.jpg
2026-12-03 11:57:09 UTC  READINGS  places=23 letters=46 seen_sha256=b17091cd91812ca665ad4f8067586b835975625756e53a51428b9e7e82921452
2026-12-03 11:59:16 UTC  CROP  X01 X01_c01.jpg scan_box=1350,215,1608,335 size=700x326 on=G01
2026-12-03 12:01:30 UTC  APPLY  places=23 changed=13 page_sha256=f9dd468f474d9d1a0f46c5409e7fb79b2e802970ac50e05cbcb9601ef160cb73 answers_sha256=ca992bca7d32c0b540e09efaf19aca8cf4be0804b02ebba992e7260ce9b00953 unknown_commands=0
2026-12-03 12:01:30 UTC  DONE  all conditions hold
```
