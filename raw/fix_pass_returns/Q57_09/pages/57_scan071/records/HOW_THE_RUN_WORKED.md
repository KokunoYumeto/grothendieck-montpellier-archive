# How the run worked: Q57_09_57_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_09_57_071

Page: cote 57, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 14:57:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:36:15 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=22
2026-12-03 14:38:49 UTC  CROP  P01 P01_c01.jpg scan_box=204,215,464,310 size=700x256
2026-12-03 14:38:49 UTC  CROP  P02 P02_c01.jpg scan_box=558,417,740,493 size=700x292
2026-12-03 14:38:49 UTC  CROP  P04 P04_c01.jpg scan_box=633,752,793,828 size=700x332
2026-12-03 14:38:49 UTC  CROP  P05 P05_c01.jpg scan_box=583,933,835,1010 size=700x214
2026-12-03 14:38:49 UTC  CROP  P06 P06_c01.jpg scan_box=231,1104,461,1198 size=700x286
2026-12-03 14:38:50 UTC  CROP  P07 P07_c01.jpg scan_box=744,1113,852,1185 size=700x467
2026-12-03 14:38:50 UTC  CROP  P08 P08_c01.jpg scan_box=1095,1194,1322,1299 size=700x324
2026-12-03 14:38:50 UTC  CROP  P08 P08_c02.jpg scan_box=1310,1196,1542,1302 size=700x320
2026-12-03 14:38:50 UTC  CROP  P09 P09_c01.jpg scan_box=425,1293,990,1404 size=700x138
2026-12-03 14:38:50 UTC  CROP  P10 P10_c01.jpg scan_box=1220,1309,1618,1399 size=700x158
2026-12-03 14:38:50 UTC  CROP  P11 P11_c01.jpg scan_box=1066,1377,1444,1482 size=700x194 on=G04
2026-12-03 14:38:51 UTC  CROP  P12 P12_c01.jpg scan_box=1293,1402,1593,1476 size=700x173
2026-12-03 14:38:51 UTC  CROP  P13 P13_c01.jpg scan_box=235,1522,587,1615 size=700x185
2026-12-03 14:39:42 UTC  CROP  P14 P14_c01.jpg scan_box=444,1459,837,1520 size=700x109
2026-12-03 14:39:43 UTC  CROP  P14 P14_c02.jpg scan_box=812,1459,1295,1528 size=700x100
2026-12-03 14:39:43 UTC  CROP  P14 P14_c03.jpg scan_box=1283,1457,1672,1540 size=700x149
2026-12-03 14:39:43 UTC  CROP  P17 P17_c01.jpg scan_box=1463,1663,1649,1764 size=700x380
2026-12-03 14:39:43 UTC  CROP  P17 P17_c02.jpg scan_box=235,1786,688,1858 size=700x111
2026-12-03 14:39:43 UTC  CROP  P18 P18_c01.jpg scan_box=1460,1854,1563,1938 size=700x571
2026-12-03 14:39:43 UTC  CROP  P19 P19_c01.jpg scan_box=496,1930,742,2006 size=700x216
2026-12-03 14:39:44 UTC  CROP  P20 P20_c01.jpg scan_box=866,1927,1148,2007 size=700x199
2026-12-03 14:39:44 UTC  CROP  P21 P21_c01.jpg scan_box=259,2032,375,2088 size=700x338
2026-12-03 14:39:44 UTC  CROP  P23 P23_c01.jpg scan_box=952,67,1437,177 size=700x159 on=G01
2026-12-03 14:39:44 UTC  CROP  P24 P24_c01.jpg scan_box=148,738,225,909 size=315x700 on=page.jpg
2026-12-03 14:41:18 UTC  READINGS  places=21 letters=41 seen_sha256=5d5299b3df3993ec277ab304a44744686b8a63afe2421dfdead8b48dde9a86e3
2026-12-03 14:45:23 UTC  CROP  P14 P14_c04.jpg scan_box=1071,1453,1173,1532 size=700x542
2026-12-03 14:50:50 UTC  APPLY  places=21 changed=6 page_sha256=289faa6be3e865cfa5b2e6f864119724059d51d630757a9bf3e5cae9a70304ac answers_sha256=4a680d19cdcd676012571d29db4c0789e17b86f6ca5eb1b74a44022d05580f98 unknown_commands=0
2026-12-03 14:50:50 UTC  DONE  all conditions hold
2026-12-03 14:57:07 UTC  DONE  all conditions hold
```
