# How the run worked: Q156x7_06_156-7_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_06_156-7_038

Page: cote 156-7, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 19:40:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:31:18 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=25
2026-12-03 19:32:09 UTC  CROP  P01 P01_c01.jpg scan_box=1178,98,1412,189 size=700x272
2026-12-03 19:32:10 UTC  CROP  P02 P02_c01.jpg scan_box=360,180,657,256 size=700x179
2026-12-03 19:32:10 UTC  CROP  P03 P03_c01.jpg scan_box=368,402,450,486 size=683x700
2026-12-03 19:32:10 UTC  CROP  P04 P04_c01.jpg scan_box=484,625,563,706 size=683x700
2026-12-03 19:32:10 UTC  CROP  P05 P05_c01.jpg scan_box=783,614,1033,701 size=700x244 on=G02
2026-12-03 19:32:10 UTC  CROP  P06 P06_c01.jpg scan_box=880,725,1139,830 size=700x284
2026-12-03 19:32:10 UTC  CROP  P07 P07_c01.jpg scan_box=740,959,965,1037 size=700x243
2026-12-03 19:32:10 UTC  CROP  P08 P08_c01.jpg scan_box=879,865,1312,982 size=700x189
2026-12-03 19:32:11 UTC  CROP  P08 P08_c02.jpg scan_box=1252,865,1660,1000 size=700x232
2026-12-03 19:32:11 UTC  CROP  P09 P09_c01.jpg scan_box=785,1097,883,1145 size=700x343
2026-12-03 19:32:11 UTC  CROP  P10 P10_c01.jpg scan_box=475,1193,900,1294 size=700x166
2026-12-03 19:32:11 UTC  CROP  P11 P11_c01.jpg scan_box=1442,1175,1623,1261 size=700x333
2026-12-03 19:32:11 UTC  CROP  P12 P12_c01.jpg scan_box=350,1374,483,1469 size=700x500
2026-12-03 19:32:11 UTC  CROP  P13 P13_c01.jpg scan_box=751,1504,984,1600 size=700x288
2026-12-03 19:32:11 UTC  CROP  P15 P15_c01.jpg scan_box=1323,1497,1583,1581 size=700x226
2026-12-03 19:32:12 UTC  CROP  P16 P16_c01.jpg scan_box=1106,1606,1283,1691 size=700x336
2026-12-03 19:32:12 UTC  CROP  P17 P17_c01.jpg scan_box=1323,1599,1420,1669 size=700x505
2026-12-03 19:32:12 UTC  CROP  P18 P18_c01.jpg scan_box=376,1721,707,1831 size=700x233
2026-12-03 19:32:12 UTC  CROP  P19 P19_c01.jpg scan_box=893,1701,1076,1791 size=700x344
2026-12-03 19:32:12 UTC  CROP  P20 P20_c01.jpg scan_box=1313,1652,1575,1789 size=700x366
2026-12-03 19:32:12 UTC  CROP  P21 P21_c01.jpg scan_box=382,1895,579,1954 size=700x210
2026-12-03 19:32:12 UTC  CROP  P22 P22_c01.jpg scan_box=1342,1812,1559,1926 size=700x368
2026-12-03 19:32:13 UTC  CROP  P23 P23_c01.jpg scan_box=563,1957,778,2038 size=700x264
2026-12-03 19:32:13 UTC  CROP  P24 P24_c01.jpg scan_box=1311,1909,1564,1981 size=700x199
2026-12-03 19:32:13 UTC  CROP  P25 P25_c01.jpg scan_box=1351,2005,1449,2090 size=700x607
2026-12-03 19:33:24 UTC  READINGS  places=24 letters=43 seen_sha256=eefdf78359c883eb105b1ac532f6eb5700f62a0dfe2c4ddf88997aa86a1a437a
2026-12-03 19:34:13 UTC  CROP  P06 P06_c02.jpg scan_box=1319,722,1480,812 size=700x391
2026-12-03 19:34:14 UTC  CROP  P15 P15_c02.jpg scan_box=337,1600,527,1730 size=700x479 on=G04
2026-12-03 19:34:14 UTC  CROP  P22 P22_c02.jpg scan_box=358,1964,547,2039 size=700x278
2026-12-03 19:35:02 UTC  APPLY  places=24 changed=12 page_sha256=74e82d71ed4a996ba834a4364cdf40baf1e0653b631c447e7e5093e51ebcd66c answers_sha256=b73b7e99452dbe65bc230b61572eec3e4264ae8146925613dc766777fc2eb54b unknown_commands=0
2026-12-03 19:35:02 UTC  DONE  all conditions hold
2026-12-03 19:40:53 UTC  DONE  all conditions hold
```
