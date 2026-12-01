# How the run worked: FIXA31_79_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA31_79_013

Page: cote 79, scan 13. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:58:26 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=0
2026-12-01 10:59:48 UTC  CROP  P01 P01_c01.jpg scan_box=957,48,1202,154 size=700x303
2026-12-01 10:59:57 UTC  CROP  P02 P02_c01.jpg scan_box=1265,75,1368,142 size=700x455
2026-12-01 10:59:59 UTC  CROP  P03 P03_c01.jpg scan_box=341,161,553,256 size=700x314
2026-12-01 11:00:02 UTC  CROP  P04 P04_c01.jpg scan_box=771,145,939,269 size=700x517
2026-12-01 11:00:04 UTC  CROP  P05 P05_c01.jpg scan_box=1013,149,1245,268 size=700x359
2026-12-01 11:00:11 UTC  CROP  P06 P06_c01.jpg scan_box=293,289,619,424 size=700x290
2026-12-01 11:00:15 UTC  CROP  P06 P06_c02.jpg scan_box=620,288,858,380 size=700x271
2026-12-01 11:00:18 UTC  CROP  P07 P07_c01.jpg scan_box=557,565,887,667 size=700x216
2026-12-01 11:00:22 UTC  CROP  P07 P07_c02.jpg scan_box=622,641,950,748 size=700x228
2026-12-01 11:00:28 UTC  CROP  P07 P07_c03.jpg scan_box=1022,514,1100,595 size=674x700
2026-12-01 11:00:34 UTC  CROP  P07 P07_c04.jpg scan_box=1311,505,1473,598 size=700x402
2026-12-01 11:00:41 UTC  CROP  P08 P08_c01.jpg scan_box=1075,706,1160,841 size=441x700
2026-12-01 11:00:44 UTC  CROP  P09 P09_c01.jpg scan_box=51,907,1015,1047 size=700x102 on=page.jpg
2026-12-01 11:01:55 UTC  CROP  P09 P09_c02.jpg scan_box=554,867,840,997 size=700x318
2026-12-01 11:01:56 UTC  CROP  P09 P09_c03.jpg scan_box=953,854,1317,967 size=700x217
2026-12-01 11:01:56 UTC  CROP  P10 P10_c01.jpg scan_box=489,1147,943,1259 size=700x173 on=G03
2026-12-01 11:01:56 UTC  CROP  P10 P10_c02.jpg scan_box=1017,1118,1623,1244 size=700x146 on=G03
2026-12-01 11:01:56 UTC  CROP  P11 P11_c01.jpg scan_box=583,1374,834,1488 size=700x318 on=G04
2026-12-01 11:01:57 UTC  CROP  P11 P11_c02.jpg scan_box=993,1360,1271,1461 size=700x254 on=G04
2026-12-01 11:01:57 UTC  CROP  P11 P11_c03.jpg scan_box=1150,1333,1668,1500 size=700x226 on=page.jpg
2026-12-01 11:01:57 UTC  CROP  P12 P12_c01.jpg scan_box=629,1501,769,1592 size=700x455
2026-12-01 11:01:58 UTC  CROP  P13 P13_c01.jpg scan_box=1476,1462,1580,1537 size=700x505
2026-12-01 11:01:58 UTC  CROP  P14 P14_c01.jpg scan_box=533,1683,1063,1831 size=700x195 on=page.jpg
2026-12-01 11:01:59 UTC  CROP  P14 P14_c02.jpg scan_box=537,1806,1075,1938 size=700x172 on=page.jpg
2026-12-01 11:01:59 UTC  CROP  P14 P14_c03.jpg scan_box=979,1767,1306,1890 size=700x263 on=page.jpg
2026-12-01 11:01:59 UTC  CROP  P15 P15_c01.jpg scan_box=497,2061,963,2173 size=700x168 on=page.jpg
2026-12-01 11:01:59 UTC  CROP  P15 P15_c02.jpg scan_box=875,1989,1306,2129 size=700x227 on=page.jpg
2026-12-01 11:01:59 UTC  CROP  P16 P16_c01.jpg scan_box=529,2121,943,2348 size=700x384 on=page.jpg
2026-12-01 11:02:00 UTC  CROP  P16 P16_c02.jpg scan_box=875,2105,1298,2336 size=700x382 on=page.jpg
2026-12-01 11:05:27 UTC  READINGS  places=16 letters=24 seen_sha256=a64957fda48da5f21066167d4f2bf19142ff00bb0524795fe48c427f43fbb75b
2026-12-01 11:06:16 UTC  CROP  P14 P14_c04.jpg scan_box=740,1815,865,1902 size=700x487 on=G05
2026-12-01 11:06:16 UTC  CROP  P15 P15_c03.jpg scan_box=609,2081,784,2157 size=700x304 on=page.jpg
2026-12-01 11:06:16 UTC  CROP  P16 P16_c03.jpg scan_box=1393,2137,1481,2245 size=570x700 on=page.jpg
2026-12-01 11:06:16 UTC  CROP  P03 P03_c02.jpg scan_box=421,150,479,235 size=478x700
2026-12-01 11:07:40 UTC  APPLY  places=16 changed=5 page_sha256=4917a21db2a32fdd752deb6eef0d49fd4d4025aed76e30150c73596421050e43 answers_sha256=9d9ea6d563730cb6a5c3ea2582f0c020fa311754c66b1263c424f866bccd8e1c unknown_commands=0
2026-12-01 11:07:40 UTC  DONE  all conditions hold
2026-12-01 15:33:40 UTC  DONE  all conditions hold
```
