# How the run worked: Q28_01_28_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q28_01_28_004

Page: cote 28, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 14:22:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 23 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:13:34 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=31
2026-12-03 14:15:02 UTC  CROP  P01 P01_c01.jpg scan_box=213,82,591,212 size=700x241
2026-12-03 14:15:02 UTC  CROP  P02 P02_c01.jpg scan_box=255,141,569,299 size=700x352
2026-12-03 14:15:02 UTC  CROP  P03 P03_c01.jpg scan_box=461,308,684,408 size=700x314
2026-12-03 14:15:03 UTC  CROP  P04 P04_c01.jpg scan_box=793,317,948,383 size=700x298
2026-12-03 14:15:03 UTC  CROP  P05 P05_c01.jpg scan_box=999,317,1233,403 size=700x257
2026-12-03 14:15:03 UTC  CROP  P06 P06_c01.jpg scan_box=826,442,1045,539 size=700x310
2026-12-03 14:15:03 UTC  CROP  P09 P09_c01.jpg scan_box=394,646,547,742 size=700x439
2026-12-03 14:15:03 UTC  CROP  P10 P10_c01.jpg scan_box=767,654,907,756 size=700x510
2026-12-03 14:15:04 UTC  CROP  P12 P12_c01.jpg scan_box=603,843,826,955 size=700x352
2026-12-03 14:15:04 UTC  CROP  P13 P13_c01.jpg scan_box=1236,899,1372,954 size=700x283
2026-12-03 14:15:04 UTC  CROP  P15 P15_c01.jpg scan_box=499,1023,746,1127 size=700x295
2026-12-03 14:15:04 UTC  CROP  P16 P16_c01.jpg scan_box=1006,1171,1269,1253 size=700x218
2026-12-03 14:15:04 UTC  CROP  P17 P17_c01.jpg scan_box=65,1401,394,1506 size=700x223
2026-12-03 14:15:04 UTC  CROP  P18 P18_c01.jpg scan_box=390,1405,545,1501 size=700x434
2026-12-03 14:15:05 UTC  CROP  P19 P19_c01.jpg scan_box=1022,1410,1334,1487 size=700x173
2026-12-03 14:15:05 UTC  CROP  P20 P20_c01.jpg scan_box=941,1461,1192,1623 size=700x452
2026-12-03 14:15:05 UTC  CROP  P21 P21_c01.jpg scan_box=1426,1479,1664,1590 size=700x326
2026-12-03 14:15:05 UTC  CROP  P22 P22_c01.jpg scan_box=262,1670,479,1737 size=700x216
2026-12-03 14:15:05 UTC  CROP  P23 P23_c01.jpg scan_box=326,1752,455,1830 size=700x423
2026-12-03 14:15:05 UTC  CROP  P24 P24_c01.jpg scan_box=1329,1717,1667,1784 size=700x139
2026-12-03 14:15:06 UTC  CROP  P25 P25_c01.jpg scan_box=321,1824,455,1901 size=700x402
2026-12-03 14:15:06 UTC  CROP  P26 P26_c01.jpg scan_box=1001,1739,1195,1859 size=700x433
2026-12-03 14:15:06 UTC  CROP  P27 P27_c01.jpg scan_box=1202,1762,1616,1948 size=700x314
2026-12-03 14:15:06 UTC  CROP  P28 P28_c01.jpg scan_box=326,1946,436,2013 size=700x426
2026-12-03 14:15:06 UTC  CROP  P29 P29_c01.jpg scan_box=765,1881,920,1991 size=700x497
2026-12-03 14:15:06 UTC  CROP  P30 P30_c01.jpg scan_box=848,1946,954,2000 size=700x357
2026-12-03 14:15:06 UTC  CROP  P31 P31_c01.jpg scan_box=559,2028,896,2087 size=700x123
2026-12-03 14:15:07 UTC  CROP  P32 P32_c01.jpg scan_box=562,2079,906,2138 size=700x120
2026-12-03 14:16:57 UTC  CROP  X01 X01_c01.jpg scan_box=1497,890,1657,981 size=700x398 on=G03
2026-12-03 14:16:57 UTC  CROP  P32 P32_c02.jpg scan_box=725,2085,896,2133 size=700x196
2026-12-03 14:18:27 UTC  READINGS  places=28 letters=56 seen_sha256=0c3263c492d16df25b230d278356deb8d43954832dedc76d33aeff4d65ea294e
2026-12-03 14:19:43 UTC  CROP  P19 P19_c02.jpg scan_box=494,1810,689,1873 size=700x226 on=G05
2026-12-03 14:19:44 UTC  CROP  P32 P32_c03.jpg scan_box=653,2041,728,2132 size=577x700
2026-12-03 14:22:08 UTC  APPLY  places=28 changed=6 page_sha256=04ea8dd91078284ec2ee132edfb3577fbb4f66ee8f59dd9a7d5a073d2f98e0e0 answers_sha256=7c37e30c1fa6c42a39b99c15d339660c7d5fff2dc3f27490412fe9cb458b5ea2 unknown_commands=0
2026-12-03 14:22:08 UTC  DONE  all conditions hold
```
