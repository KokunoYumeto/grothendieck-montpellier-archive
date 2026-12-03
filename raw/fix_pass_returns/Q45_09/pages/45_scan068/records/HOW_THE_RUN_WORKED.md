# How the run worked: Q45_09_45_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_09_45_068

Page: cote 45, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:12 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=17
2026-12-03 15:37:45 UTC  CROP  P01 P01_c01.jpg scan_box=308,60,556,179 size=700x336 on=page.jpg
2026-12-03 15:37:46 UTC  CROP  P01 P01_c02.jpg scan_box=510,18,694,142 size=700x472
2026-12-03 15:37:46 UTC  CROP  P01 P01_c03.jpg scan_box=785,21,1005,156 size=700x430
2026-12-03 15:37:46 UTC  CROP  P01 P01_c04.jpg scan_box=1340,87,1568,179 size=700x282
2026-12-03 15:37:47 UTC  CROP  P03 P03_c01.jpg scan_box=854,537,1287,691 size=700x249
2026-12-03 15:37:47 UTC  CROP  P04 P04_c01.jpg scan_box=681,702,1096,782 size=700x135
2026-12-03 15:37:47 UTC  CROP  P05 P05_c01.jpg scan_box=578,914,857,990 size=700x191
2026-12-03 15:37:47 UTC  CROP  P05 P05_c02.jpg scan_box=1443,912,1760,995 size=700x183
2026-12-03 15:37:48 UTC  CROP  P06 P06_c01.jpg scan_box=984,1109,1106,1165 size=700x321
2026-12-03 15:37:48 UTC  CROP  P07 P07_c01.jpg scan_box=1244,1109,1361,1168 size=700x353
2026-12-03 15:37:48 UTC  CROP  P08 P08_c01.jpg scan_box=1395,1107,1648,1172 size=700x180
2026-12-03 15:39:15 UTC  CROP  P09 P09_c01.jpg scan_box=245,1163,341,1226 size=700x459
2026-12-03 15:39:15 UTC  CROP  P10 P10_c01.jpg scan_box=389,1275,759,1378 size=700x195
2026-12-03 15:39:15 UTC  CROP  P11 P11_c01.jpg scan_box=1269,1191,1404,1246 size=700x285
2026-12-03 15:39:16 UTC  CROP  P13 P13_c01.jpg scan_box=1101,1285,1609,1375 size=700x124
2026-12-03 15:39:16 UTC  CROP  P13 P13_c02.jpg scan_box=1720,1294,2023,1412 size=700x273
2026-12-03 15:39:16 UTC  CROP  P14 P14_c01.jpg scan_box=1496,1541,1702,1591 size=700x170
2026-12-03 15:39:16 UTC  CROP  P15 P15_c01.jpg scan_box=1717,1540,1982,1603 size=700x166
2026-12-03 15:39:17 UTC  CROP  P16 P16_c01.jpg scan_box=1519,1589,1698,1647 size=700x227
2026-12-03 15:39:17 UTC  CROP  P17 P17_c01.jpg scan_box=1666,1590,1757,1651 size=700x469
2026-12-03 15:39:17 UTC  CROP  P18 P18_c01.jpg scan_box=1788,192,2134,278 size=700x174 on=G01
2026-12-03 15:39:17 UTC  CROP  P18 P18_c02.jpg scan_box=1775,279,1938,411 size=700x567 on=G01
2026-12-03 15:40:05 UTC  CROP  P18 P18_c03.jpg scan_box=2048,215,2132,270 size=700x458 on=G01
2026-12-03 15:40:53 UTC  READINGS  places=16 letters=30 seen_sha256=5e5a604f9e66b2f3056b81716f450764482b16a0cfc1ce5771802a658a0bdc10
2026-12-03 15:44:35 UTC  APPLY  places=16 changed=10 page_sha256=ac741fd9567f61492f7582bdb248a49b90c319253c5ccac3afb87ebcb08a4226 answers_sha256=b5998a74f672acfebb09e08cc1169d28866cdd824b29901b65fd39849aa05c46 unknown_commands=0
2026-12-03 15:44:35 UTC  DONE  all conditions hold
2026-12-03 16:02:01 UTC  DONE  all conditions hold
```
