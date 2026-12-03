# How the run worked: Q57_15_57_206

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_15_57_206

Page: cote 57, scan 206. Written by tools/done.py from out/progress.log, 2026-12-03 12:13:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:05:11 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=40
2026-12-03 12:07:12 UTC  CROP  P01 P01_c01.jpg scan_box=274,83,416,217 size=700x661 on=page.jpg
2026-12-03 12:07:12 UTC  CROP  P05 P05_c01.jpg scan_box=1289,637,1477,676 size=700x145
2026-12-03 12:07:12 UTC  CROP  P07 P07_c01.jpg scan_box=1480,659,1552,705 size=700x447
2026-12-03 12:07:12 UTC  CROP  P08 P08_c01.jpg scan_box=1543,646,1665,708 size=700x356
2026-12-03 12:07:13 UTC  CROP  P09 P09_c01.jpg scan_box=794,696,994,745 size=700x172
2026-12-03 12:07:13 UTC  CROP  P10 P10_c01.jpg scan_box=1426,721,1602,793 size=700x286
2026-12-03 12:07:13 UTC  CROP  P12 P12_c01.jpg scan_box=257,1185,345,1243 size=700x461
2026-12-03 12:07:13 UTC  CROP  P13 P13_c01.jpg scan_box=946,1161,1116,1251 size=700x371
2026-12-03 12:07:13 UTC  CROP  P14 P14_c01.jpg scan_box=1332,1160,1607,1271 size=700x283
2026-12-03 12:07:13 UTC  CROP  P16 P16_c01.jpg scan_box=252,1291,834,1416 size=700x150
2026-12-03 12:07:14 UTC  CROP  P17 P17_c01.jpg scan_box=741,1353,910,1412 size=700x244
2026-12-03 12:07:14 UTC  CROP  P18 P18_c01.jpg scan_box=928,1346,1053,1415 size=700x386
2026-12-03 12:07:14 UTC  CROP  P23 P23_c01.jpg scan_box=1031,1490,1194,1559 size=700x296
2026-12-03 12:07:14 UTC  CROP  P25 P25_c01.jpg scan_box=512,1628,659,1706 size=700x371
2026-12-03 12:07:14 UTC  CROP  P26 P26_c01.jpg scan_box=974,1639,1126,1704 size=700x299
2026-12-03 12:07:14 UTC  CROP  P27 P27_c01.jpg scan_box=1145,1628,1413,1704 size=700x199
2026-12-03 12:07:14 UTC  CROP  P28 P28_c01.jpg scan_box=1454,1625,1614,1708 size=700x363
2026-12-03 12:07:15 UTC  CROP  P30 P30_c01.jpg scan_box=573,1775,716,1853 size=700x382
2026-12-03 12:07:15 UTC  CROP  P32 P32_c01.jpg scan_box=270,1855,370,1955 size=700x700
2026-12-03 12:07:15 UTC  CROP  P35 P35_c01.jpg scan_box=1397,1848,1628,1949 size=700x306
2026-12-03 12:07:15 UTC  CROP  P36 P36_c01.jpg scan_box=1058,1931,1254,2001 size=700x250
2026-12-03 12:07:15 UTC  CROP  P37 P37_c01.jpg scan_box=588,1996,777,2062 size=700x244
2026-12-03 12:07:15 UTC  CROP  P37 P37_c02.jpg scan_box=1027,1991,1258,2060 size=700x209
2026-12-03 12:07:15 UTC  CROP  P38 P38_c01.jpg scan_box=1454,2050,1644,2103 size=700x195
2026-12-03 12:07:16 UTC  CROP  P39 P39_c01.jpg scan_box=753,2089,1016,2137 size=700x128
2026-12-03 12:07:16 UTC  CROP  P40 P40_c01.jpg scan_box=1578,2097,1662,2136 size=700x325
2026-12-03 12:08:56 UTC  READINGS  places=26 letters=51 seen_sha256=93429433425bdebc8aa4a975ea4b59c8431b51397b8a639ef3db5964d73a0389
2026-12-03 12:09:58 UTC  CROP  X01 X01_c01.jpg scan_box=557,1493,807,1558 size=700x182 on=G03
2026-12-03 12:09:58 UTC  CROP  P38 P38_c02.jpg scan_box=1148,2052,1577,2101 size=700x80 on=G05
2026-12-03 12:11:30 UTC  CROP  X01 X01_c02.jpg scan_box=1408,604,1557,646 size=700x197 on=G02
2026-12-03 12:13:23 UTC  APPLY  places=26 changed=9 page_sha256=55d9aca5bcc036deee0bfa238cac5f0281810a8d54fa3d6da122599efb7ea499 answers_sha256=c769fdccdfe9dcf80b58419547677395952599d96011df206edfa5bf95d1e0f1 unknown_commands=0
2026-12-03 12:13:23 UTC  DONE  all conditions hold
```
