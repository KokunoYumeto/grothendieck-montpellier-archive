# How the run worked: Q46_11_46_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_11_46_016

Page: cote 46, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:14 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=30
2026-12-03 15:19:08 UTC  CROP  P01 P01_c01.jpg scan_box=944,105,1036,204 size=651x700
2026-12-03 15:19:08 UTC  CROP  P03 P03_c01.jpg scan_box=774,207,1099,288 size=700x174
2026-12-03 15:19:08 UTC  CROP  P04 P04_c01.jpg scan_box=1116,210,1572,303 size=700x143
2026-12-03 15:19:09 UTC  CROP  P05 P05_c01.jpg scan_box=601,293,782,376 size=700x321
2026-12-03 15:19:09 UTC  CROP  P07 P07_c01.jpg scan_box=973,505,1295,611 size=700x230
2026-12-03 15:19:09 UTC  CROP  P08 P08_c01.jpg scan_box=1403,520,1631,614 size=700x289
2026-12-03 15:19:09 UTC  CROP  P09 P09_c01.jpg scan_box=1081,617,1206,687 size=700x392
2026-12-03 15:19:10 UTC  CROP  P10 P10_c01.jpg scan_box=1229,586,1426,705 size=700x423
2026-12-03 15:19:10 UTC  CROP  P11 P11_c01.jpg scan_box=1175,974,1261,1077 size=584x700
2026-12-03 15:19:10 UTC  CROP  P12 P12_c01.jpg scan_box=1330,1006,1431,1052 size=700x319
2026-12-03 15:19:10 UTC  CROP  P13 P13_c01.jpg scan_box=919,1107,1017,1181 size=700x529
2026-12-03 15:19:11 UTC  CROP  P14 P14_c01.jpg scan_box=1244,1090,1349,1182 size=700x613
2026-12-03 15:19:11 UTC  CROP  P15 P15_c01.jpg scan_box=330,1385,460,1470 size=700x458
2026-12-03 15:19:11 UTC  CROP  P16 P16_c01.jpg scan_box=852,1346,1063,1441 size=700x315
2026-12-03 15:19:11 UTC  CROP  P17 P17_c01.jpg scan_box=1145,1319,1219,1422 size=503x700
2026-12-03 15:19:12 UTC  CROP  P18 P18_c01.jpg scan_box=351,1487,467,1587 size=700x603
2026-12-03 15:19:12 UTC  CROP  P19 P19_c01.jpg scan_box=600,1465,788,1577 size=700x417
2026-12-03 15:19:12 UTC  CROP  P21 P21_c01.jpg scan_box=1318,1654,1476,1772 size=700x523
2026-12-03 15:19:12 UTC  CROP  P22 P22_c01.jpg scan_box=1351,1729,1651,1805 size=700x177
2026-12-03 15:19:13 UTC  CROP  P23 P23_c01.jpg scan_box=631,1782,807,1866 size=700x334
2026-12-03 15:19:13 UTC  CROP  P24 P24_c01.jpg scan_box=389,1878,741,1974 size=700x191
2026-12-03 15:19:13 UTC  CROP  P25 P25_c01.jpg scan_box=876,1851,1306,1932 size=700x132
2026-12-03 15:19:13 UTC  CROP  P26 P26_c01.jpg scan_box=381,1975,672,2064 size=700x214
2026-12-03 15:19:13 UTC  CROP  P28 P28_c01.jpg scan_box=1001,1956,1240,2036 size=700x234
2026-12-03 15:19:14 UTC  CROP  P29 P29_c01.jpg scan_box=939,2039,1170,2124 size=700x258
2026-12-03 15:19:14 UTC  CROP  P30 P30_c01.jpg scan_box=1172,2050,1534,2120 size=700x135
2026-12-03 15:20:05 UTC  CROP  P22 P22_c02.jpg scan_box=1492,1727,1651,1785 size=700x255
2026-12-03 15:20:05 UTC  CROP  P26 P26_c02.jpg scan_box=386,1994,523,2078 size=700x429
2026-12-03 15:20:36 UTC  READINGS  places=26 letters=52 seen_sha256=6039bfd6ac37feba39f9421c1fb6527192c8e298a8d62200fc43b2a89efeb3a3
2026-12-03 15:21:57 UTC  CROP  X02 X02_c01.jpg scan_box=1443,213,1660,299 size=700x277 on=G01
2026-12-03 15:21:57 UTC  CROP  X03 X03_c01.jpg scan_box=1410,860,1602,926 size=700x241 on=G02
2026-12-03 15:24:01 UTC  APPLY-STOPPED  out/extra.tsv, row 2: the text under `before` stands 3 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-03 15:24:37 UTC  APPLY  places=26 changed=10 page_sha256=6c28006959bd5f2eb6c777c19c437d43278030d7f91b15fd81e99f4c3276db12 answers_sha256=40c9e611d50d8fe113ec09f0b92f6d2a09d5cb16ebcac1f6efc76bbfe457b62e unknown_commands=0
2026-12-03 15:24:38 UTC  DONE  all conditions hold
```
