# How the run worked: FIXS11_34_079

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS11_34_079

Page: cote 34, scan 79. Written by tools/done.py from out/progress.log, 2026-12-01 10:29:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:26:08 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=0
2026-12-01 10:26:52 UTC  CROP  P01 P01_c01.jpg scan_box=167,53,1090,144 size=700x69 on=page.jpg
2026-12-01 10:26:52 UTC  CROP  P03 P03_c01.jpg scan_box=1449,187,1531,249 size=700x529
2026-12-01 10:26:52 UTC  CROP  P05 P05_c01.jpg scan_box=561,333,782,435 size=700x323
2026-12-01 10:26:53 UTC  CROP  P07 P07_c01.jpg scan_box=1186,429,1269,487 size=700x489
2026-12-01 10:26:53 UTC  CROP  P08 P08_c01.jpg scan_box=254,759,494,842 size=700x242
2026-12-01 10:26:53 UTC  CROP  P09 P09_c01.jpg scan_box=637,852,1127,907 size=700x79 on=G02
2026-12-01 10:26:54 UTC  CROP  P10 P10_c01.jpg scan_box=1457,967,1642,1029 size=700x235
2026-12-01 10:26:54 UTC  CROP  P10 P10_c02.jpg scan_box=260,1064,473,1208 size=700x473
2026-12-01 10:26:54 UTC  CROP  P12 P12_c01.jpg scan_box=292,1145,586,1213 size=700x162
2026-12-01 10:26:54 UTC  CROP  P13 P13_c01.jpg scan_box=1148,1088,1240,1167 size=700x601
2026-12-01 10:26:55 UTC  CROP  P16 P16_c01.jpg scan_box=1315,1268,1415,1325 size=700x399
2026-12-01 10:26:55 UTC  CROP  P17 P17_c01.jpg scan_box=542,1432,888,1519 size=700x176
2026-12-01 10:26:55 UTC  CROP  P20 P20_c01.jpg scan_box=1403,1473,1471,1532 size=700x607
2026-12-01 10:26:55 UTC  CROP  P21 P21_c01.jpg scan_box=313,1599,478,1663 size=700x272
2026-12-01 10:26:56 UTC  CROP  P22 P22_c01.jpg scan_box=503,1776,737,1850 size=700x221 on=G06
2026-12-01 10:26:56 UTC  CROP  P22 P22_c02.jpg scan_box=1082,1764,1377,1838 size=700x176 on=G06
2026-12-01 10:26:56 UTC  CROP  P22 P22_c03.jpg scan_box=1418,1764,1641,1856 size=700x289 on=G06
2026-12-01 10:26:57 UTC  CROP  P23 P23_c01.jpg scan_box=953,1864,1268,1927 size=700x140
2026-12-01 10:26:57 UTC  CROP  P24 P24_c01.jpg scan_box=730,1921,1028,2014 size=700x218
2026-12-01 10:26:57 UTC  CROP  P25 P25_c01.jpg scan_box=1114,1932,1409,2004 size=700x171
2026-12-01 10:26:57 UTC  CROP  P27 P27_c01.jpg scan_box=1458,2023,1637,2093 size=700x274
2026-12-01 10:27:18 UTC  CROP  P01 P01_c02.jpg scan_box=167,53,676,144 size=700x125 on=page.jpg
2026-12-01 10:27:18 UTC  CROP  P01 P01_c03.jpg scan_box=653,53,1124,144 size=700x135 on=page.jpg
2026-12-01 10:27:18 UTC  CROP  P22 P22_c04.jpg scan_box=1238,1777,1300,1832 size=700x621 on=G06
2026-12-01 10:27:18 UTC  CROP  P22 P22_c05.jpg scan_box=1428,1737,1671,1901 size=700x472 on=page.jpg
2026-12-01 10:27:19 UTC  CROP  P24 P24_c02.jpg scan_box=870,1917,1013,1965 size=700x235
2026-12-01 10:27:46 UTC  READINGS  places=27 letters=43 seen_sha256=193c27d679431d469af414a5e783e777fbf17a152d4d5ede74b418299b6b2452
2026-12-01 10:28:24 UTC  CROP  P06 P06_c01.jpg scan_box=428,425,636,523 size=700x330
2026-12-01 10:28:24 UTC  CROP  P11 P11_c01.jpg scan_box=619,1044,959,1106 size=700x128
2026-12-01 10:28:25 UTC  CROP  P22 P22_c06.jpg scan_box=1575,1774,1642,1838 size=700x669 on=G06
2026-12-01 10:28:25 UTC  CROP  P27 P27_c02.jpg scan_box=290,2035,444,2131 size=700x436
2026-12-01 10:29:21 UTC  APPLY  places=27 changed=10 page_sha256=f6916ac5b01993a8258c1e88f4ddfb1e0c66e6378640c97afa5e2b1043916343 answers_sha256=71cf40cb00ccfcec6e0505b67c7a7518f10d8d0bdd7598219a7116c92d6c166c unknown_commands=0
2026-12-01 10:29:22 UTC  DONE  all conditions hold
```
