# How the run worked: P79_26_79_248

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_26_79_248

Page: cote 79, scan 248. Written by tools/done.py from out/progress.log, 2026-12-01 18:42:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:35:24 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=32
2026-12-01 18:36:47 UTC  CROP  P01 P01_c01.jpg scan_box=1076,74,1176,149 size=700x525
2026-12-01 18:36:48 UTC  CROP  P02 P02_c01.jpg scan_box=1123,187,1416,293 size=700x253
2026-12-01 18:36:50 UTC  CROP  P02 P02_c02.jpg scan_box=886,291,1117,366 size=700x227
2026-12-01 18:36:52 UTC  CROP  P03 P03_c01.jpg scan_box=568,477,905,573 size=700x199
2026-12-01 18:36:53 UTC  CROP  P03 P03_c02.jpg scan_box=974,472,1302,573 size=700x216
2026-12-01 18:36:55 UTC  CROP  P04 P04_c01.jpg scan_box=695,792,766,854 size=700x611
2026-12-01 18:36:57 UTC  CROP  P06 P06_c01.jpg scan_box=1065,771,1663,870 size=700x116
2026-12-01 18:37:00 UTC  CROP  P07 P07_c01.jpg scan_box=1220,838,1552,947 size=700x230
2026-12-01 18:37:02 UTC  CROP  P15 P15_c01.jpg scan_box=544,1248,675,1307 size=700x315
2026-12-01 18:37:04 UTC  CROP  P16 P16_c01.jpg scan_box=1170,1157,1395,1269 size=700x348
2026-12-01 18:37:06 UTC  CROP  P18 P18_c01.jpg scan_box=717,1305,1135,1453 size=700x248
2026-12-01 18:37:09 UTC  CROP  P19 P19_c01.jpg scan_box=1242,1272,1639,1353 size=700x143
2026-12-01 18:37:12 UTC  CROP  P20 P20_c01.jpg scan_box=1244,1319,1643,1396 size=700x135
2026-12-01 18:37:15 UTC  CROP  P22 P22_c01.jpg scan_box=722,1385,1052,1492 size=700x227
2026-12-01 18:37:16 UTC  CROP  P24 P24_c01.jpg scan_box=1021,1437,1318,1539 size=700x240
2026-12-01 18:37:18 UTC  CROP  P24 P24_c02.jpg scan_box=1386,1428,1660,1587 size=700x406
2026-12-01 18:37:19 UTC  CROP  P26 P26_c01.jpg scan_box=1371,1516,1550,1621 size=700x411
2026-12-01 18:37:21 UTC  CROP  P27 P27_c01.jpg scan_box=466,1784,647,1879 size=700x367
2026-12-01 18:37:22 UTC  CROP  P29 P29_c01.jpg scan_box=1107,1854,1499,1988 size=700x239
2026-12-01 18:37:23 UTC  CROP  P29 P29_c02.jpg scan_box=384,1926,515,2013 size=700x465
2026-12-01 18:37:24 UTC  CROP  P30 P30_c01.jpg scan_box=326,2110,449,2180 size=700x398
2026-12-01 18:37:25 UTC  CROP  P31 P31_c01.jpg scan_box=1521,2031,1621,2115 size=700x588
2026-12-01 18:37:26 UTC  CROP  P32 P32_c01.jpg scan_box=654,2247,1209,2327 size=700x101
2026-12-01 18:37:27 UTC  CROP  P33 P33_c01.jpg scan_box=11,878,427,1228 size=700x589
2026-12-01 18:37:28 UTC  CROP  P34 P34_c01.jpg scan_box=93,1208,389,1379 size=700x404
2026-12-01 18:37:29 UTC  CROP  P35 P35_c01.jpg scan_box=17,1362,387,1521 size=700x301
2026-12-01 18:38:39 UTC  CROP  P33 P33_c02.jpg scan_box=19,843,466,1178 size=700x525 on=page.jpg
2026-12-01 18:38:40 UTC  CROP  P16 P16_c02.jpg scan_box=1047,1173,1229,1268 size=700x365
2026-12-01 18:39:14 UTC  READINGS  places=22 letters=44 seen_sha256=5fc0a36f1d84452a55fe7cbd516a4255353a0273057c70ee286ae2439d53527e
2026-12-01 18:39:49 UTC  CROP  P26 P26_c02.jpg scan_box=1371,1521,1466,1631 size=605x700
2026-12-01 18:42:20 UTC  APPLY  places=22 changed=8 page_sha256=05c72a69f2db60b0d11f5539f73c9dc0673b1ce2b83190cf6cdf73fb2bc5f04e answers_sha256=0fc911f9ffaa15b4a4556139c19f74b58da90b164eadec33b68ba2540018f019 unknown_commands=0
2026-12-01 18:42:21 UTC  DONE  all conditions hold
```
