# How the run worked: Q156x9_19_156-9_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_19_156-9_095

Page: cote 156-9, scan 95. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:21:08 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=29
2026-12-03 14:22:29 UTC  CROP  P01 P01_c01.jpg scan_box=953,133,1377,235 size=700x168
2026-12-03 14:22:30 UTC  CROP  P02 P02_c01.jpg scan_box=835,220,1121,303 size=700x203
2026-12-03 14:22:30 UTC  CROP  P03 P03_c01.jpg scan_box=1103,292,1448,412 size=700x243
2026-12-03 14:22:30 UTC  CROP  P04 P04_c01.jpg scan_box=426,444,958,552 size=700x142
2026-12-03 14:22:31 UTC  CROP  P04 P04_c02.jpg scan_box=1043,434,1413,558 size=700x235
2026-12-03 14:22:31 UTC  CROP  P05 P05_c01.jpg scan_box=1238,537,1587,642 size=700x211
2026-12-03 14:22:32 UTC  CROP  P06 P06_c01.jpg scan_box=1295,617,1634,739 size=700x252
2026-12-03 14:22:32 UTC  CROP  P07 P07_c01.jpg scan_box=816,821,1247,952 size=700x213
2026-12-03 14:22:32 UTC  CROP  P08 P08_c01.jpg scan_box=552,929,1064,1058 size=700x176
2026-12-03 14:22:33 UTC  CROP  P09 P09_c01.jpg scan_box=986,1031,1098,1104 size=700x456
2026-12-03 14:22:33 UTC  CROP  P10 P10_c01.jpg scan_box=1067,1109,1610,1230 size=700x156
2026-12-03 14:22:34 UTC  CROP  P11 P11_c01.jpg scan_box=251,1322,388,1408 size=700x439
2026-12-03 14:22:34 UTC  CROP  P13 P13_c01.jpg scan_box=303,1359,617,1430 size=700x158
2026-12-03 14:22:35 UTC  CROP  P14 P14_c01.jpg scan_box=618,1332,1001,1432 size=700x183 on=G04
2026-12-03 14:22:35 UTC  CROP  P14 P14_c02.jpg scan_box=1076,1320,1392,1421 size=700x224 on=G04
2026-12-03 14:22:35 UTC  CROP  P15 P15_c01.jpg scan_box=251,1415,361,1492 size=700x490
2026-12-03 14:22:36 UTC  CROP  P16 P16_c01.jpg scan_box=596,1389,1011,1480 size=700x153
2026-12-03 14:22:36 UTC  CROP  P17 P17_c01.jpg scan_box=1076,1370,1597,1469 size=700x133 on=G04
2026-12-03 14:22:36 UTC  CROP  P18 P18_c01.jpg scan_box=559,1451,840,1583 size=700x329
2026-12-03 14:22:37 UTC  CROP  P19 P19_c01.jpg scan_box=439,1554,609,1629 size=700x309
2026-12-03 14:22:37 UTC  CROP  P20 P20_c01.jpg scan_box=710,1550,861,1623 size=700x338
2026-12-03 14:22:38 UTC  CROP  P21 P21_c01.jpg scan_box=942,1560,1023,1610 size=700x432
2026-12-03 14:22:38 UTC  CROP  P23 P23_c01.jpg scan_box=249,1621,366,1703 size=700x491
2026-12-03 14:22:38 UTC  CROP  P24 P24_c01.jpg scan_box=389,1607,753,1712 size=700x202
2026-12-03 14:22:39 UTC  CROP  P25 P25_c01.jpg scan_box=637,1732,787,1822 size=700x420
2026-12-03 14:22:39 UTC  CROP  P25 P25_c02.jpg scan_box=839,1717,1156,1817 size=700x221
2026-12-03 14:22:40 UTC  CROP  P26 P26_c01.jpg scan_box=874,1811,1038,1898 size=700x371
2026-12-03 14:22:40 UTC  CROP  P27 P27_c01.jpg scan_box=420,1905,729,1989 size=700x190
2026-12-03 14:22:40 UTC  CROP  P28 P28_c01.jpg scan_box=475,2001,637,2105 size=700x449
2026-12-03 14:22:41 UTC  CROP  P28 P28_c02.jpg scan_box=955,1974,1261,2094 size=700x275
2026-12-03 14:24:00 UTC  READINGS  places=26 letters=52 seen_sha256=cad17b220d3ba958481e986b3b300b1cf24410d63e9321f03dbf6147f3ce25ef
2026-12-03 14:26:22 UTC  CROP  P14 P14_c03.jpg scan_box=1416,1312,1666,1380 size=700x190 on=G04
2026-12-03 14:26:22 UTC  CROP  P06 P06_c02.jpg scan_box=942,614,1308,707 size=700x178
2026-12-03 14:26:44 UTC  CROP  P14 P14_c04.jpg scan_box=1552,1319,1612,1368 size=700x572 on=G04
2026-12-03 14:28:37 UTC  APPLY  places=26 changed=15 page_sha256=0dd484c9d8c5336073c913631c366f2203e8df125f83208df628b04cad885264 answers_sha256=416a732e7e205b1348b82cb81b811a0a41a9146ca1fd31ee4bf4658bbb7f8365 unknown_commands=0
2026-12-03 14:28:37 UTC  DONE  all conditions hold
2026-12-03 14:39:19 UTC  APPLY  places=26 changed=15 page_sha256=0dd484c9d8c5336073c913631c366f2203e8df125f83208df628b04cad885264 answers_sha256=88a9b36990da9c209b76a16a227afef6953e93111e3a522e6010c9dea5791991 unknown_commands=0
2026-12-03 14:39:19 UTC  DONE  all conditions hold
2026-12-03 14:49:37 UTC  DONE  all conditions hold
```
