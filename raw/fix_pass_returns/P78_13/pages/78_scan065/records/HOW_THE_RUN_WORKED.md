# How the run worked: P78_13_78_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_13_78_065

Page: cote 78, scan 65. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:37:57 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=26
2026-12-01 18:39:15 UTC  CROP  P01 P01_c01.jpg scan_box=551,361,769,453 size=700x295
2026-12-01 18:39:16 UTC  CROP  P02 P02_c01.jpg scan_box=530,450,876,553 size=700x208
2026-12-01 18:39:16 UTC  CROP  P03 P03_c01.jpg scan_box=485,575,614,651 size=700x412
2026-12-01 18:39:17 UTC  CROP  P04 P04_c01.jpg scan_box=951,706,1097,808 size=700x489
2026-12-01 18:39:17 UTC  CROP  P05 P05_c01.jpg scan_box=249,820,508,969 size=700x403
2026-12-01 18:39:18 UTC  CROP  P06 P06_c01.jpg scan_box=512,798,597,879 size=700x667
2026-12-01 18:39:19 UTC  CROP  P07 P07_c01.jpg scan_box=795,773,1342,850 size=700x99
2026-12-01 18:39:19 UTC  CROP  P08 P08_c01.jpg scan_box=1469,813,1634,903 size=700x382
2026-12-01 18:39:20 UTC  CROP  P08 P08_c02.jpg scan_box=288,947,427,1041 size=700x473
2026-12-01 18:39:20 UTC  CROP  P10 P10_c01.jpg scan_box=1468,913,1623,983 size=700x316
2026-12-01 18:39:21 UTC  CROP  P11 P11_c01.jpg scan_box=1287,1112,1633,1211 size=700x200
2026-12-01 18:39:21 UTC  CROP  P13 P13_c01.jpg scan_box=928,1233,1110,1304 size=700x273
2026-12-01 18:39:21 UTC  CROP  P14 P14_c01.jpg scan_box=1363,1214,1658,1313 size=700x235
2026-12-01 18:39:22 UTC  CROP  P18 P18_c01.jpg scan_box=877,1462,1057,1564 size=700x397
2026-12-01 18:39:22 UTC  CROP  P19 P19_c01.jpg scan_box=1091,1618,1281,1715 size=700x357
2026-12-01 18:39:23 UTC  CROP  P20 P20_c01.jpg scan_box=650,1837,847,1957 size=700x426
2026-12-01 18:39:23 UTC  CROP  P23 P23_c01.jpg scan_box=1264,2011,1544,2082 size=700x178
2026-12-01 18:39:24 UTC  CROP  P23 P23_c02.jpg scan_box=289,2140,555,2240 size=700x263
2026-12-01 18:39:24 UTC  CROP  P24 P24_c01.jpg scan_box=957,2158,1389,2298 size=700x227
2026-12-01 18:39:24 UTC  CROP  P25 P25_c01.jpg scan_box=676,2283,810,2346 size=700x329
2026-12-01 18:39:25 UTC  CROP  P25 P25_c02.jpg scan_box=835,2286,1010,2345 size=700x236
2026-12-01 18:39:25 UTC  CROP  P26 P26_c01.jpg scan_box=1035,2288,1607,2348 size=700x73
2026-12-01 18:39:26 UTC  CROP  P27 P27_c01.jpg scan_box=17,1738,331,2135 size=554x700 on=G04
2026-12-01 18:40:26 UTC  CROP  P07 P07_c02.jpg scan_box=1234,774,1495,835 size=700x164
2026-12-01 18:40:26 UTC  CROP  P17 P17_c01.jpg scan_box=276,1485,629,1597 size=700x222
2026-12-01 18:41:02 UTC  READINGS  places=22 letters=44 seen_sha256=dfaf39f6d3dfa0ee45fd7a981ddbc972cefc3650ad3bc93c00c9d355127fe21b
2026-12-01 18:44:02 UTC  APPLY  places=22 changed=5 page_sha256=bd4b851ad293625e8fafe056e3485bf6267343d46cf72c3d0fe10bdd923fd173 answers_sha256=608a0abfe63904d858f6917633bc4e077d8ec864705abe665541d43e3231fa76 unknown_commands=0
2026-12-01 18:44:02 UTC  DONE  all conditions hold
```
