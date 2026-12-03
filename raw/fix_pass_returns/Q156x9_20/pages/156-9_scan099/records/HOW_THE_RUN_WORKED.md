# How the run worked: Q156x9_20_156-9_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_20_156-9_099

Page: cote 156-9, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 14:23:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:17:25 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=27
2026-12-03 14:18:44 UTC  CROP  P03 P03_c01.jpg scan_box=402,398,568,484 size=700x363
2026-12-03 14:18:44 UTC  CROP  P04 P04_c01.jpg scan_box=320,506,454,585 size=700x413
2026-12-03 14:18:44 UTC  CROP  P05 P05_c01.jpg scan_box=475,496,575,553 size=700x399
2026-12-03 14:18:44 UTC  CROP  P06 P06_c01.jpg scan_box=658,489,952,554 size=700x155
2026-12-03 14:18:44 UTC  CROP  P08 P08_c01.jpg scan_box=953,588,1353,788 size=700x350
2026-12-03 14:18:44 UTC  CROP  P09 P09_c01.jpg scan_box=917,845,1173,935 size=700x246
2026-12-03 14:18:45 UTC  CROP  P11 P11_c01.jpg scan_box=1227,994,1355,1051 size=700x312
2026-12-03 14:18:45 UTC  CROP  P12 P12_c01.jpg scan_box=519,1140,899,1227 size=700x160
2026-12-03 14:18:45 UTC  CROP  P12 P12_c02.jpg scan_box=1133,1134,1529,1211 size=700x136
2026-12-03 14:18:45 UTC  CROP  P13 P13_c01.jpg scan_box=587,1245,843,1329 size=700x230
2026-12-03 14:18:45 UTC  CROP  P14 P14_c01.jpg scan_box=1054,1205,1580,1300 size=700x126
2026-12-03 14:18:45 UTC  CROP  P15 P15_c01.jpg scan_box=527,1330,938,1476 size=700x249
2026-12-03 14:18:46 UTC  CROP  P15 P15_c02.jpg scan_box=1268,1303,1660,1423 size=700x214
2026-12-03 14:18:46 UTC  CROP  P16 P16_c01.jpg scan_box=457,1466,691,1548 size=700x245 on=G05
2026-12-03 14:18:46 UTC  CROP  P17 P17_c01.jpg scan_box=841,1443,1455,1617 size=700x198
2026-12-03 14:18:46 UTC  CROP  P18 P18_c01.jpg scan_box=262,1692,561,1767 size=700x176
2026-12-03 14:18:46 UTC  CROP  P19 P19_c01.jpg scan_box=589,1625,878,1713 size=700x213
2026-12-03 14:18:46 UTC  CROP  P20 P20_c01.jpg scan_box=603,1669,1191,1801 size=700x157
2026-12-03 14:18:47 UTC  CROP  P21 P21_c01.jpg scan_box=587,1755,1037,1817 size=700x96
2026-12-03 14:18:47 UTC  CROP  P22 P22_c01.jpg scan_box=905,1812,1183,1902 size=700x227
2026-12-03 14:18:47 UTC  CROP  P23 P23_c01.jpg scan_box=277,1931,688,2033 size=700x174
2026-12-03 14:18:47 UTC  CROP  P24 P24_c01.jpg scan_box=861,1976,1133,2076 size=700x257
2026-12-03 14:18:47 UTC  CROP  P25 P25_c01.jpg scan_box=292,2205,449,2261 size=700x250
2026-12-03 14:18:47 UTC  CROP  P27 P27_c01.jpg scan_box=612,2235,1209,2326 size=700x107
2026-12-03 14:18:47 UTC  CROP  P28 P28_c01.jpg scan_box=1324,2216,1502,2311 size=700x374
2026-12-03 14:18:48 UTC  CROP  P29 P29_c01.jpg scan_box=151,1836,276,1988 size=576x700 on=page.jpg
2026-12-03 14:20:01 UTC  CROP  P11 P11_c02.jpg scan_box=1226,955,1361,1015 size=700x311
2026-12-03 14:20:02 UTC  CROP  P17 P17_c02.jpg scan_box=430,1527,628,1621 size=700x332
2026-12-03 14:20:02 UTC  CROP  P27 P27_c02.jpg scan_box=942,2221,1072,2278 size=700x307
2026-12-03 14:20:52 UTC  READINGS  places=24 letters=45 seen_sha256=c47090f37636ba3674dc37f0b867344db1665fef75a30a87de4efa73670bdc3d
2026-12-03 14:23:42 UTC  APPLY  places=24 changed=19 page_sha256=3fa52b5fd2f9233e3a448194f0351dc2f554b1b9024e7abb1da643685ca5cefc answers_sha256=0ffd2852255605df833cd4e8f171ec7058cb368a89325d9bce23488e0ef41b12 unknown_commands=0
2026-12-03 14:23:42 UTC  DONE  all conditions hold
```
