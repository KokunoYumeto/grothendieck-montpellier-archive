# How the run worked: Q46_05_46_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_05_46_079

Page: cote 46, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 14:46:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:36:39 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=34
2026-12-03 14:38:28 UTC  CROP  P01 P01_c01.jpg scan_box=20,21,398,93 size=700x133
2026-12-03 14:38:28 UTC  CROP  P02 P02_c01.jpg scan_box=1030,61,1615,139 size=700x93
2026-12-03 14:38:28 UTC  CROP  P03 P03_c01.jpg scan_box=286,136,631,216 size=700x162
2026-12-03 14:38:28 UTC  CROP  P03 P03_c02.jpg scan_box=620,135,965,215 size=700x162
2026-12-03 14:38:28 UTC  CROP  P03 P03_c03.jpg scan_box=1021,145,1459,218 size=700x117
2026-12-03 14:38:29 UTC  CROP  P11 P11_c01.jpg scan_box=1455,543,1586,610 size=700x358
2026-12-03 14:38:29 UTC  CROP  P13 P13_c01.jpg scan_box=595,687,744,744 size=700x268
2026-12-03 14:38:29 UTC  CROP  P14 P14_c01.jpg scan_box=489,730,608,821 size=700x535
2026-12-03 14:38:29 UTC  CROP  P14 P14_c02.jpg scan_box=810,723,1194,911 size=700x343
2026-12-03 14:38:29 UTC  CROP  P17 P17_c01.jpg scan_box=1074,1086,1183,1141 size=700x353
2026-12-03 14:38:29 UTC  CROP  P19 P19_c01.jpg scan_box=623,1275,1075,1366 size=700x141
2026-12-03 14:38:29 UTC  CROP  P20 P20_c01.jpg scan_box=1346,1261,1588,1335 size=700x214
2026-12-03 14:38:30 UTC  CROP  P21 P21_c01.jpg scan_box=641,1362,1021,1439 size=700x142
2026-12-03 14:38:30 UTC  CROP  P22 P22_c01.jpg scan_box=1236,1327,1597,1418 size=700x176
2026-12-03 14:39:22 UTC  CROP  P23 P23_c01.jpg scan_box=765,1514,1101,1589 size=700x156
2026-12-03 14:39:22 UTC  CROP  P23 P23_c02.jpg scan_box=1095,1508,1321,1588 size=700x248
2026-12-03 14:39:23 UTC  CROP  P24 P24_c01.jpg scan_box=1215,1573,1389,1643 size=700x282
2026-12-03 14:39:23 UTC  CROP  P26 P26_c01.jpg scan_box=789,1664,886,1725 size=700x440
2026-12-03 14:39:23 UTC  CROP  P27 P27_c01.jpg scan_box=1235,1614,1492,1719 size=700x286
2026-12-03 14:39:23 UTC  CROP  P28 P28_c01.jpg scan_box=1417,1654,1599,1716 size=700x238
2026-12-03 14:39:23 UTC  CROP  P28 P28_c02.jpg scan_box=329,1713,969,1810 size=700x106
2026-12-03 14:39:23 UTC  CROP  P28 P28_c03.jpg scan_box=963,1707,1478,1797 size=700x122
2026-12-03 14:39:24 UTC  CROP  P29 P29_c01.jpg scan_box=342,1803,679,1889 size=700x179
2026-12-03 14:39:24 UTC  CROP  P31 P31_c01.jpg scan_box=341,1871,867,1964 size=700x124
2026-12-03 14:39:24 UTC  CROP  P33 P33_c01.jpg scan_box=768,2041,921,2111 size=700x320
2026-12-03 14:40:42 UTC  READINGS  places=19 letters=35 seen_sha256=f28ffa9f475aa6110d55f691f6957266a5de38e3798ff720ca08052a7f7a0f4b
2026-12-03 14:42:49 UTC  CROP  P28 P28_c04.jpg scan_box=1448,1699,1640,1787 size=700x321
2026-12-03 14:46:44 UTC  APPLY  places=19 changed=13 page_sha256=262c0b5303bfa003c99e9cf38d231cb0d6bf4a0ba3ec1a2ce0fd8c39cc979b04 answers_sha256=7e2191a9b9a193b37641fd2db5475ac78396fdeb5d1cdce1876747760ef37c25 unknown_commands=0
2026-12-03 14:46:44 UTC  DONE  all conditions hold
```
