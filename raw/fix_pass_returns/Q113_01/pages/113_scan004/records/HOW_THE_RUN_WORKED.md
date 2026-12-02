# How the run worked: Q113_01_113_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q113_01_113_004

Page: cote 113, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 19:41:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 13 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:21 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=30
2026-12-02 19:37:13 UTC  CROP  P01 P01_c01.jpg scan_box=146,214,361,336 size=700x397
2026-12-02 19:37:14 UTC  CROP  P01 P01_c02.jpg scan_box=544,252,1317,375 size=700x111
2026-12-02 19:37:15 UTC  CROP  P02 P02_c01.jpg scan_box=184,364,467,488 size=700x307
2026-12-02 19:37:15 UTC  CROP  P03 P03_c01.jpg scan_box=492,390,785,470 size=700x191
2026-12-02 19:37:16 UTC  CROP  P04 P04_c01.jpg scan_box=262,601,941,725 size=700x128
2026-12-02 19:37:17 UTC  CROP  P05 P05_c01.jpg scan_box=327,718,428,848 size=544x700 on=G02
2026-12-02 19:37:18 UTC  CROP  P07 P07_c01.jpg scan_box=1091,666,1279,788 size=700x454
2026-12-02 19:37:18 UTC  CROP  P08 P08_c01.jpg scan_box=1460,697,1582,797 size=700x574
2026-12-02 19:37:19 UTC  CROP  P09 P09_c01.jpg scan_box=1672,705,2083,798 size=700x158
2026-12-02 19:37:20 UTC  CROP  P10 P10_c01.jpg scan_box=181,1232,823,1362 size=700x142
2026-12-02 19:37:20 UTC  CROP  P11 P11_c01.jpg scan_box=823,833,954,928 size=700x508
2026-12-02 19:37:21 UTC  CROP  P14 P14_c01.jpg scan_box=1095,1211,1265,1336 size=700x515
2026-12-02 19:37:21 UTC  CROP  P15 P15_c01.jpg scan_box=1626,1218,1870,1343 size=700x359
2026-12-02 19:37:22 UTC  CROP  P16 P16_c01.jpg scan_box=260,1372,646,1456 size=700x152
2026-12-02 19:37:22 UTC  CROP  P17 P17_c01.jpg scan_box=411,1463,659,1626 size=700x460
2026-12-02 19:37:22 UTC  CROP  P17 P17_c02.jpg scan_box=191,1637,734,1865 size=700x294
2026-12-02 19:37:23 UTC  CROP  P18 P18_c01.jpg scan_box=1488,1626,1613,1736 size=700x616
2026-12-02 19:37:24 UTC  CROP  P21 P21_c01.jpg scan_box=1147,1841,1372,1910 size=700x215
2026-12-02 19:37:24 UTC  CROP  P22 P22_c01.jpg scan_box=1262,1796,1476,1886 size=700x294
2026-12-02 19:37:25 UTC  CROP  P23 P23_c01.jpg scan_box=1940,1804,2200,1902 size=700x264
2026-12-02 19:37:26 UTC  CROP  P25 P25_c01.jpg scan_box=505,2054,691,2183 size=700x485
2026-12-02 19:37:27 UTC  CROP  P26 P26_c01.jpg scan_box=1088,2077,1468,2229 size=700x280
2026-12-02 19:37:27 UTC  CROP  P27 P27_c01.jpg scan_box=456,2203,1267,2337 size=700x116
2026-12-02 19:37:28 UTC  CROP  P27 P27_c02.jpg scan_box=1029,2437,1289,2558 size=700x326
2026-12-02 19:37:29 UTC  CROP  P28 P28_c01.jpg scan_box=423,2614,637,2735 size=700x396
2026-12-02 19:37:29 UTC  CROP  P28 P28_c02.jpg scan_box=1922,2577,2096,2659 size=700x330
2026-12-02 19:37:30 UTC  CROP  P30 P30_c01.jpg scan_box=428,2772,637,2904 size=700x442
2026-12-02 19:37:31 UTC  CROP  P31 P31_c01.jpg scan_box=1166,43,1541,201 size=700x295 on=G01
2026-12-02 19:37:32 UTC  CROP  P33 P33_c01.jpg scan_box=1193,553,1764,690 size=700x168 on=G01
2026-12-02 19:37:32 UTC  CROP  P34 P34_c01.jpg scan_box=1451,2214,2044,2413 size=700x235 on=G06
2026-12-02 19:38:16 UTC  READINGS  places=26 letters=49 seen_sha256=c8c02dd8e9d22a41a9f5c17509a11db56e961bad32fa731cfe97473c38ca9d43
2026-12-02 19:38:53 UTC  CROP  P17 P17_c03.jpg scan_box=648,1530,986,1642 size=700x232
2026-12-02 19:40:52 UTC  APPLY-STOPPED  rows P10 and P11 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:41:23 UTC  APPLY  places=26 changed=17 page_sha256=1a8adc9ac2199568cc2ae5ac972a87a007c26f993f4e0daa7efd744b2b11ccd2 answers_sha256=68c41ad2ed11f7ecc03008e24e943c428ed2ae3fe5509612102b2d4aa30c2399 unknown_commands=0
2026-12-02 19:41:23 UTC  DONE  all conditions hold
```
