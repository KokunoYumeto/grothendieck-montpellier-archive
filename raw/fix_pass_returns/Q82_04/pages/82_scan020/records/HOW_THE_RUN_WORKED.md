# How the run worked: Q82_04_82_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_04_82_020

Page: cote 82, scan 20. Written by tools/done.py from out/progress.log, 2026-12-01 19:05:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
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
| INK | 5 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 18:51:37 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=24
2026-12-01 18:51:56 UTC  CROP  P01 P01_c01.jpg scan_box=902,60,1200,143 size=700x195
2026-12-01 18:51:56 UTC  CROP  P01 P01_c02.jpg scan_box=1246,61,1524,148 size=700x219
2026-12-01 18:51:57 UTC  CROP  P02 P02_c01.jpg scan_box=784,146,1338,240 size=700x119
2026-12-01 18:51:57 UTC  CROP  P03 P03_c01.jpg scan_box=453,248,762,332 size=700x190
2026-12-01 18:51:58 UTC  CROP  P03 P03_c02.jpg scan_box=445,335,872,412 size=700x126
2026-12-01 18:51:58 UTC  CROP  P04 P04_c01.jpg scan_box=408,504,816,592 size=700x151
2026-12-01 18:51:59 UTC  CROP  P04 P04_c02.jpg scan_box=408,586,824,680 size=700x158
2026-12-01 18:52:00 UTC  CROP  P06 P06_c01.jpg scan_box=466,779,706,901 size=700x356
2026-12-01 18:52:11 UTC  CROP  P06 P06_c02.jpg scan_box=676,779,1133,887 size=700x165
2026-12-01 18:52:11 UTC  CROP  P08 P08_c01.jpg scan_box=469,1071,927,1154 size=700x127
2026-12-01 18:52:12 UTC  CROP  P09 P09_c01.jpg scan_box=308,1197,668,1304 size=700x208
2026-12-01 18:52:13 UTC  CROP  P10 P10_c01.jpg scan_box=685,1194,927,1285 size=700x263
2026-12-01 18:52:13 UTC  CROP  P11 P11_c01.jpg scan_box=707,1300,1333,1362 size=700x69
2026-12-01 18:52:14 UTC  CROP  P12 P12_c01.jpg scan_box=924,1367,1099,1468 size=700x404
2026-12-01 18:52:14 UTC  CROP  P14 P14_c01.jpg scan_box=1237,1471,1417,1544 size=700x284
2026-12-01 18:52:15 UTC  CROP  P15 P15_c01.jpg scan_box=1009,1580,1611,1665 size=700x99
2026-12-01 18:52:27 UTC  CROP  P16 P16_c01.jpg scan_box=331,1674,663,1785 size=700x234
2026-12-01 18:52:27 UTC  CROP  P17 P17_c01.jpg scan_box=798,1672,1108,1789 size=700x264
2026-12-01 18:52:28 UTC  CROP  P18 P18_c01.jpg scan_box=1125,1675,1401,1765 size=700x228
2026-12-01 18:52:28 UTC  CROP  P19 P19_c01.jpg scan_box=1390,1677,1506,1753 size=700x459
2026-12-01 18:52:29 UTC  CROP  P20 P20_c01.jpg scan_box=624,1755,812,1878 size=700x458
2026-12-01 18:52:29 UTC  CROP  P21 P21_c01.jpg scan_box=985,1766,1358,1886 size=700x225
2026-12-01 18:52:30 UTC  CROP  P22 P22_c01.jpg scan_box=1338,2091,1634,2195 size=700x246
2026-12-01 18:52:30 UTC  CROP  P23 P23_c01.jpg scan_box=644,2176,1400,2277 size=700x94
2026-12-01 18:52:31 UTC  CROP  P24 P24_c01.jpg scan_box=1002,2261,1157,2352 size=700x411
2026-12-01 18:53:09 UTC  READINGS  places=21 letters=42 seen_sha256=6ef198bef4fb2514bff4865a6282217093d33f01163bab9e1d3aac88a97ebbd6
2026-12-01 18:53:42 UTC  CROP  P04 P04_c03.jpg scan_box=858,413,957,488 size=700x530
2026-12-01 18:53:42 UTC  CROP  P15 P15_c02.jpg scan_box=1377,1583,1609,1662 size=700x238
2026-12-01 18:54:47 UTC  APPLY  places=21 changed=9 page_sha256=f7a0788674ac391c011600896f3a66de766405eeff2b9aece8ae6e655071bf22 answers_sha256=b0f1edb39b5d2c1156efe41dd549ad8e04869269af5d460c51ef7d81648c188b unknown_commands=0
2026-12-01 18:54:47 UTC  DONE  all conditions hold
2026-12-01 19:05:25 UTC  DONE  all conditions hold
```
