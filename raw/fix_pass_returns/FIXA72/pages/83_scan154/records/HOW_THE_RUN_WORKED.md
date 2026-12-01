# How the run worked: FIXA72_83_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA72_83_154

Page: cote 83, scan 154. Written by tools/done.py from out/progress.log, 2026-12-01 10:55:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:53:36 UTC  PLACES  places=21 pictures=8 his=0 placed_by_map=0
2026-12-01 10:53:53 UTC  CROP  P01 P01_c01.jpg scan_box=367,99,698,185 size=700x182
2026-12-01 10:53:53 UTC  CROP  P01 P01_c02.jpg scan_box=898,94,1228,188 size=700x199
2026-12-01 10:53:53 UTC  CROP  P01 P01_c03.jpg scan_box=1347,101,1620,185 size=700x215
2026-12-01 10:53:53 UTC  CROP  P01 P01_c04.jpg scan_box=911,170,1464,238 size=700x86
2026-12-01 10:53:53 UTC  CROP  P02 P02_c01.jpg scan_box=447,273,648,372 size=700x345
2026-12-01 10:53:53 UTC  CROP  P03 P03_c01.jpg scan_box=1038,262,1291,366 size=700x288
2026-12-01 10:53:53 UTC  CROP  P04 P04_c01.jpg scan_box=598,389,775,496 size=700x423
2026-12-01 10:53:53 UTC  CROP  P06 P06_c01.jpg scan_box=566,530,764,683 size=700x541
2026-12-01 10:53:53 UTC  CROP  P06 P06_c02.jpg scan_box=823,534,1080,622 size=700x240
2026-12-01 10:53:53 UTC  CROP  P06 P06_c03.jpg scan_box=1241,530,1488,616 size=700x244
2026-12-01 10:53:53 UTC  CROP  P07 P07_c01.jpg scan_box=238,794,409,876 size=700x336
2026-12-01 10:53:53 UTC  CROP  P08 P08_c01.jpg scan_box=696,807,941,904 size=700x277
2026-12-01 10:53:53 UTC  CROP  P09 P09_c01.jpg scan_box=456,920,648,1014 size=700x343
2026-12-01 10:53:53 UTC  CROP  P10 P10_c01.jpg scan_box=739,1027,969,1132 size=700x320
2026-12-01 10:53:53 UTC  CROP  P11 P11_c01.jpg scan_box=1134,996,1366,1086 size=700x272
2026-12-01 10:53:53 UTC  CROP  P12 P12_c01.jpg scan_box=244,1158,451,1235 size=700x260
2026-12-01 10:53:54 UTC  CROP  P13 P13_c01.jpg scan_box=629,1278,861,1359 size=700x244 on=G04
2026-12-01 10:53:54 UTC  CROP  P13 P13_c02.jpg scan_box=1231,1260,1520,1336 size=700x184 on=G04
2026-12-01 10:53:54 UTC  CROP  P14 P14_c01.jpg scan_box=400,1553,585,1683 size=700x492 on=G05
2026-12-01 10:53:54 UTC  CROP  P14 P14_c02.jpg scan_box=817,1534,1039,1662 size=700x404 on=G05
2026-12-01 10:53:54 UTC  CROP  P15 P15_c01.jpg scan_box=491,1679,740,1761 size=700x231
2026-12-01 10:53:54 UTC  CROP  P16 P16_c01.jpg scan_box=1113,1671,1290,1738 size=700x265
2026-12-01 10:53:54 UTC  CROP  P17 P17_c01.jpg scan_box=598,1734,796,1834 size=700x354
2026-12-01 10:53:54 UTC  CROP  P18 P18_c01.jpg scan_box=554,1921,886,2035 size=700x240
2026-12-01 10:54:18 UTC  CROP  P02 P02_c02.jpg scan_box=207,247,650,395 size=700x234 on=page.jpg
2026-12-01 10:54:18 UTC  CROP  P05 P05_c01.jpg scan_box=919,390,1090,455 size=700x266
2026-12-01 10:54:18 UTC  CROP  P04 P04_c02.jpg scan_box=585,384,773,484 size=700x372
2026-12-01 10:54:18 UTC  CROP  P18 P18_c02.jpg scan_box=995,2016,1566,2113 size=700x119
2026-12-01 10:54:18 UTC  CROP  P19 P19_c01.jpg scan_box=530,2249,981,2345 size=700x149 on=page.jpg
2026-12-01 10:54:18 UTC  CROP  P19 P19_c02.jpg scan_box=977,2253,1368,2345 size=700x165 on=page.jpg
2026-12-01 10:54:18 UTC  CROP  P19 P19_c03.jpg scan_box=1363,2233,1651,2341 size=700x262 on=page.jpg
2026-12-01 10:54:18 UTC  CROP  P20 P20_c01.jpg scan_box=319,79,614,415 size=615x700 on=page.jpg
2026-12-01 10:54:18 UTC  CROP  P20 P20_c02.jpg scan_box=171,279,638,590 size=700x466 on=page.jpg
2026-12-01 10:54:18 UTC  CROP  P21 P21_c01.jpg scan_box=0,1794,379,2050 size=700x473 on=page.jpg
2026-12-01 10:54:19 UTC  CROP  P14 P14_c03.jpg scan_box=404,1499,645,1588 size=700x259 on=G04
2026-12-01 10:54:19 UTC  CROP  P13 P13_c03.jpg scan_box=1320,1260,1441,1318 size=700x336 on=G04
2026-12-01 10:54:58 UTC  READINGS  places=21 letters=31 seen_sha256=9ce43b203cc7df5fe250eac6dc334540f1f524c6631018e943bd021cba13f9f4
2026-12-01 10:55:50 UTC  CROP  P01 P01_c05.jpg scan_box=1430,100,1509,186 size=643x700
2026-12-01 10:55:50 UTC  CROP  P13 P13_c04.jpg scan_box=1400,1252,1516,1321 size=700x416
2026-12-01 10:55:50 UTC  CROP  P20 P20_c03.jpg scan_box=338,283,598,447 size=700x442 on=page.jpg
2026-12-01 10:55:50 UTC  CROP  P05 P05_c02.jpg scan_box=919,387,1082,456 size=700x296
2026-12-01 10:55:54 UTC  APPLY  places=21 changed=4 page_sha256=2cbe74632bf2b2efd650f5248105f4b5cb6038fc3dbb5d48739ff84dd87892d3 answers_sha256=ca6d225d2b8b6ccc685be82c985c49e6256dfc7dec79027becb494a3e9a9decb unknown_commands=0
2026-12-01 10:55:56 UTC  DONE  all conditions hold
```
