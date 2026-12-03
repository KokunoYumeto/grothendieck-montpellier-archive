# How the run worked: Q64_14_64_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_14_64_021

Page: cote 64, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:55 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=24
2026-12-03 15:41:35 UTC  CROP  P01 P01_c01.jpg scan_box=1009,18,1212,116 size=700x338
2026-12-03 15:41:35 UTC  CROP  P02 P02_c01.jpg scan_box=1219,31,1291,104 size=690x700
2026-12-03 15:41:35 UTC  CROP  P03 P03_c01.jpg scan_box=1491,16,1609,106 size=700x534
2026-12-03 15:41:36 UTC  CROP  P04 P04_c01.jpg scan_box=295,263,919,390 size=700x142
2026-12-03 15:41:36 UTC  CROP  P07 P07_c01.jpg scan_box=1440,470,1578,532 size=700x314
2026-12-03 15:41:36 UTC  CROP  P08 P08_c01.jpg scan_box=1278,601,1444,672 size=700x299
2026-12-03 15:41:37 UTC  CROP  P11 P11_c01.jpg scan_box=1280,801,1489,898 size=700x325
2026-12-03 15:41:37 UTC  CROP  P12 P12_c01.jpg scan_box=732,961,932,1036 size=700x262
2026-12-03 15:41:37 UTC  CROP  P13 P13_c01.jpg scan_box=504,1079,721,1169 size=700x290
2026-12-03 15:41:37 UTC  CROP  P14 P14_c01.jpg scan_box=471,1179,1035,1286 size=700x133
2026-12-03 15:41:38 UTC  CROP  P15 P15_c01.jpg scan_box=1353,1177,1551,1260 size=700x293
2026-12-03 15:41:38 UTC  CROP  P17 P17_c01.jpg scan_box=1467,1343,1585,1445 size=700x605 on=G04
2026-12-03 15:41:38 UTC  CROP  P18 P18_c01.jpg scan_box=686,1515,835,1594 size=700x371 on=G04
2026-12-03 15:41:39 UTC  CROP  P19 P19_c01.jpg scan_box=1284,1525,1558,1608 size=700x212 on=G04
2026-12-03 15:41:39 UTC  CROP  P20 P20_c01.jpg scan_box=470,1653,1222,1800 size=700x137
2026-12-03 15:41:39 UTC  CROP  P23 P23_c01.jpg scan_box=494,1857,882,1983 size=700x227
2026-12-03 15:41:39 UTC  CROP  P24 P24_c01.jpg scan_box=1301,1836,1648,1976 size=700x282
2026-12-03 15:41:40 UTC  CROP  P27 P27_c01.jpg scan_box=115,761,490,989 size=700x426 on=page.jpg
2026-12-03 15:43:04 UTC  CROP  P14 P14_c02.jpg scan_box=990,1152,1406,1235 size=700x140 on=G04
2026-12-03 15:43:04 UTC  CROP  P20 P20_c02.jpg scan_box=1401,1568,1590,1674 size=700x393
2026-12-03 15:43:05 UTC  CROP  P08 P08_c02.jpg scan_box=1377,603,1495,664 size=700x362
2026-12-03 15:43:41 UTC  READINGS  places=18 letters=35 seen_sha256=4d9910015d1129628906688590a3c5438ddfc1bb8c735ea22c11c006071acd95
2026-12-03 15:48:43 UTC  APPLY  places=18 changed=12 page_sha256=56eea58c0521d6ff7ebcf75589628720b19fbb6e87e2e5ae8a59804c525e42bf answers_sha256=e4081c4012221efbe30bbfc99220b0622e0ba2ba08ce70281d540e2aaf9ab5ab unknown_commands=0
2026-12-03 15:48:43 UTC  DONE  all conditions hold
2026-12-03 15:49:52 UTC  DONE  all conditions hold
```
