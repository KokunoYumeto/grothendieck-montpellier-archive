# How the run worked: Q156x8_14_156-8_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_14_156-8_074

Page: cote 156-8, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:12:46 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=26
2026-12-03 12:14:04 UTC  CROP  P01 P01_c01.jpg scan_box=309,117,410,217 size=700x693
2026-12-03 12:14:04 UTC  CROP  P02 P02_c01.jpg scan_box=237,203,509,277 size=700x190
2026-12-03 12:14:04 UTC  CROP  P03 P03_c01.jpg scan_box=807,194,1089,282 size=700x218
2026-12-03 12:14:05 UTC  CROP  P04 P04_c01.jpg scan_box=1009,267,1098,357 size=692x700
2026-12-03 12:14:05 UTC  CROP  P06 P06_c01.jpg scan_box=1061,341,1315,437 size=700x265
2026-12-03 12:14:05 UTC  CROP  P07 P07_c01.jpg scan_box=474,449,701,553 size=700x321
2026-12-03 12:14:05 UTC  CROP  P08 P08_c01.jpg scan_box=761,444,991,539 size=700x289
2026-12-03 12:14:05 UTC  CROP  P09 P09_c01.jpg scan_box=569,534,1047,632 size=700x144
2026-12-03 12:14:05 UTC  CROP  P09 P09_c02.jpg scan_box=1116,485,1611,630 size=700x205
2026-12-03 12:14:05 UTC  CROP  P10 P10_c01.jpg scan_box=256,968,518,1033 size=700x174
2026-12-03 12:14:06 UTC  CROP  P11 P11_c01.jpg scan_box=429,931,773,994 size=700x128
2026-12-03 12:14:06 UTC  CROP  P12 P12_c01.jpg scan_box=275,1011,747,1078 size=700x99
2026-12-03 12:14:06 UTC  CROP  P13 P13_c01.jpg scan_box=656,1031,1105,1139 size=700x168
2026-12-03 12:14:06 UTC  CROP  P13 P13_c02.jpg scan_box=844,1127,1242,1236 size=700x192
2026-12-03 12:14:06 UTC  CROP  P14 P14_c01.jpg scan_box=439,1381,722,1480 size=700x245
2026-12-03 12:14:06 UTC  CROP  P14 P14_c02.jpg scan_box=896,1366,1433,1467 size=700x132
2026-12-03 12:14:07 UTC  CROP  P15 P15_c01.jpg scan_box=971,1449,1182,1569 size=700x398
2026-12-03 12:14:07 UTC  CROP  P17 P17_c01.jpg scan_box=1303,1641,1396,1712 size=700x534
2026-12-03 12:14:07 UTC  CROP  P20 P20_c01.jpg scan_box=278,1937,385,2022 size=700x556
2026-12-03 12:14:07 UTC  CROP  P21 P21_c01.jpg scan_box=857,1946,1087,2061 size=700x350
2026-12-03 12:14:07 UTC  CROP  P21 P21_c02.jpg scan_box=1233,1940,1368,2030 size=700x467
2026-12-03 12:14:07 UTC  CROP  P22 P22_c01.jpg scan_box=865,2057,1008,2134 size=700x377
2026-12-03 12:14:07 UTC  CROP  P23 P23_c01.jpg scan_box=1073,2116,1200,2187 size=700x391
2026-12-03 12:14:08 UTC  CROP  P25 P25_c01.jpg scan_box=927,2233,1045,2310 size=700x457
2026-12-03 12:14:08 UTC  CROP  P26 P26_c01.jpg scan_box=1050,2223,1570,2326 size=700x139
2026-12-03 12:14:08 UTC  CROP  P27 P27_c01.jpg scan_box=192,1343,447,1568 size=700x618
2026-12-03 12:14:08 UTC  CROP  P27 P27_c02.jpg scan_box=39,1344,771,1715 size=700x355 on=page.jpg
2026-12-03 12:15:31 UTC  CROP  P19 P19_c01.jpg scan_box=673,1764,1082,1861 size=700x166 on=G03
2026-12-03 12:15:32 UTC  READINGS  places=24 letters=44 seen_sha256=b8c2f93e6bda79ed71bea5078f107afa65e147958f3274686dea806e289e30c5
2026-12-03 12:18:22 UTC  CROP  X01 X01_c01.jpg scan_box=854,692,1058,819 size=700x436 on=page.jpg
2026-12-03 12:21:37 UTC  APPLY  places=24 changed=16 page_sha256=82b909c0afc448225cda25c16309d17de2d67504b36e4d0b3d68e690e2333a0b answers_sha256=a9077dabc2cfe2e9d80b5506cdb3b71a854a567ffb09e94d6b81bb1312412968 unknown_commands=0
2026-12-03 12:21:37 UTC  DONE  all conditions hold
2026-12-03 12:32:44 UTC  DONE  all conditions hold
```
