# How the run worked: Q156x9_08_156-9_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_08_156-9_039

Page: cote 156-9, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:43 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=30
2026-12-03 15:30:13 UTC  CROP  P01 P01_c01.jpg scan_box=372,111,525,192 size=700x371
2026-12-03 15:30:14 UTC  CROP  P02 P02_c01.jpg scan_box=670,88,1009,205 size=700x242
2026-12-03 15:30:14 UTC  CROP  P03 P03_c01.jpg scan_box=576,181,806,267 size=700x262
2026-12-03 15:30:14 UTC  CROP  P09 P09_c01.jpg scan_box=1141,607,1498,698 size=700x178
2026-12-03 15:30:14 UTC  CROP  P10 P10_c01.jpg scan_box=400,716,749,800 size=700x168
2026-12-03 15:30:15 UTC  CROP  P11 P11_c01.jpg scan_box=1246,722,1442,801 size=700x282
2026-12-03 15:30:15 UTC  CROP  P20 P20_c01.jpg scan_box=599,1543,1065,1636 size=700x140
2026-12-03 15:30:15 UTC  CROP  P21 P21_c01.jpg scan_box=1482,1549,1601,1622 size=700x429
2026-12-03 15:30:16 UTC  CROP  P21 P21_c02.jpg scan_box=297,1617,460,1697 size=700x344
2026-12-03 15:30:16 UTC  CROP  P22 P22_c01.jpg scan_box=863,1599,963,1655 size=700x392
2026-12-03 15:30:16 UTC  CROP  P23 P23_c01.jpg scan_box=605,1637,843,1762 size=700x368
2026-12-03 15:30:16 UTC  CROP  P24 P24_c01.jpg scan_box=1025,1742,1165,1826 size=700x420
2026-12-03 15:30:17 UTC  CROP  P25 P25_c01.jpg scan_box=307,1852,461,1938 size=700x391
2026-12-03 15:30:17 UTC  CROP  P26 P26_c01.jpg scan_box=1409,1804,1664,1912 size=700x296
2026-12-03 15:30:17 UTC  CROP  P27 P27_c01.jpg scan_box=637,1931,782,2007 size=700x367
2026-12-03 15:30:18 UTC  CROP  P28 P28_c01.jpg scan_box=699,1990,980,2090 size=700x249
2026-12-03 15:30:18 UTC  CROP  P29 P29_c01.jpg scan_box=319,2108,653,2190 size=700x172
2026-12-03 15:30:18 UTC  CROP  P30 P30_c01.jpg scan_box=305,2248,583,2336 size=700x222
2026-12-03 15:32:25 UTC  READINGS  places=17 letters=30 seen_sha256=05111673da21141f15f08dec95d10e3f31c548d5a71c4b31c8343a2fa42925c8
2026-12-03 15:34:43 UTC  CROP  P03 P03_c02.jpg scan_box=1110,356,1287,422 size=700x261
2026-12-03 15:34:43 UTC  CROP  P04 P04_c01.jpg scan_box=1333,279,1524,359 size=700x293
2026-12-03 15:36:18 UTC  APPLY  places=17 changed=9 page_sha256=2da8e6d24ecd3da9e113fb1766cca3c08538b1222496f8ea5d9832a143a0d510 answers_sha256=921ed4b4125c13b4f672cc6b242460a2c235345da648d7eff82791f7cde0ec2b unknown_commands=0
2026-12-03 15:36:19 UTC  DONE  all conditions hold
2026-12-03 16:01:07 UTC  DONE  all conditions hold
```
