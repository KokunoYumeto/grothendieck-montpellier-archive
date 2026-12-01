# How the run worked: FIXA09_43_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA09_43_049

Page: cote 43, scan 49. Written by tools/done.py from out/progress.log, 2026-12-01 10:44:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:17:52 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=0
2026-12-01 10:18:24 UTC  CROP  P01 P01_c01.jpg scan_box=223,141,418,237 size=700x345
2026-12-01 10:18:24 UTC  CROP  P01 P01_c02.jpg scan_box=192,247,443,397 size=700x418
2026-12-01 10:18:25 UTC  CROP  P01 P01_c03.jpg scan_box=484,264,687,390 size=700x434
2026-12-01 10:18:25 UTC  CROP  P01 P01_c04.jpg scan_box=476,378,732,523 size=700x396 on=page
2026-12-01 10:18:25 UTC  CROP  P02 P02_c01.jpg scan_box=1086,141,1295,247 size=700x355
2026-12-01 10:18:25 UTC  CROP  P02 P02_c02.jpg scan_box=1040,244,1294,385 size=700x389
2026-12-01 10:18:25 UTC  CROP  P02 P02_c03.jpg scan_box=1288,232,1572,339 size=700x264
2026-12-01 10:18:36 UTC  CROP  P02 P02_c04.jpg scan_box=949,339,1316,508 size=700x322 on=page
2026-12-01 10:18:36 UTC  CROP  P02 P02_c05.jpg scan_box=1293,305,1663,474 size=700x320 on=page
2026-12-01 10:18:36 UTC  CROP  P03 P03_c01.jpg scan_box=1693,290,1976,443 size=700x378 on=page
2026-12-01 10:18:36 UTC  CROP  P03 P03_c02.jpg scan_box=1716,393,2006,619 size=700x546 on=page
2026-12-01 10:18:36 UTC  CROP  P03 P03_c03.jpg scan_box=1758,637,2010,920 size=623x700 on=page
2026-12-01 10:18:36 UTC  CROP  P04 P04_c01.jpg scan_box=1190,553,1445,669 size=700x318
2026-12-01 10:18:36 UTC  CROP  P04 P04_c02.jpg scan_box=1427,552,1676,668 size=700x326
2026-12-01 10:18:56 UTC  CROP  P05 P05_c01.jpg scan_box=1266,675,1675,802 size=700x217 on=page
2026-12-01 10:18:56 UTC  CROP  P05 P05_c02.jpg scan_box=1319,786,1659,939 size=700x315 on=page
2026-12-01 10:18:56 UTC  CROP  P06 P06_c01.jpg scan_box=1766,664,2014,916 size=689x700 on=page
2026-12-01 10:18:57 UTC  CROP  P07 P07_c01.jpg scan_box=211,597,499,691 size=700x228 on=G02
2026-12-01 10:18:57 UTC  CROP  P07 P07_c02.jpg scan_box=266,782,420,888 size=700x482
2026-12-01 10:18:57 UTC  CROP  P07 P07_c03.jpg scan_box=424,773,856,869 size=700x156
2026-12-01 10:18:57 UTC  CROP  P07 P07_c04.jpg scan_box=589,872,955,992 size=700x230
2026-12-01 10:19:07 UTC  CROP  P08 P08_c01.jpg scan_box=377,752,538,867 size=700x500 on=page
2026-12-01 10:19:07 UTC  CROP  P09 P09_c01.jpg scan_box=198,945,357,1033 size=700x387 on=G03
2026-12-01 10:19:07 UTC  CROP  P09 P09_c02.jpg scan_box=202,1043,555,1157 size=700x226 on=G03
2026-12-01 10:19:07 UTC  CROP  P10 P10_c01.jpg scan_box=1171,920,1549,1073 size=700x283 on=page
2026-12-01 10:19:07 UTC  CROP  P10 P10_c02.jpg scan_box=1441,1034,1629,1172 size=700x514 on=page
2026-12-01 10:19:07 UTC  CROP  P11 P11_c01.jpg scan_box=222,1194,366,1285 size=700x442
2026-12-01 10:19:07 UTC  CROP  P11 P11_c02.jpg scan_box=706,1178,823,1276 size=700x586
2026-12-01 10:19:07 UTC  CROP  P12 P12_c01.jpg scan_box=220,1340,694,1461 size=700x179
2026-12-01 10:19:21 UTC  CROP  P13 P13_c01.jpg scan_box=979,1185,1198,1283 size=700x313
2026-12-01 10:19:21 UTC  CROP  P13 P13_c02.jpg scan_box=1194,1213,1344,1298 size=700x397
2026-12-01 10:19:21 UTC  CROP  P13 P13_c03.jpg scan_box=1126,1297,1344,1447 size=700x482
2026-12-01 10:19:22 UTC  CROP  P13 P13_c04.jpg scan_box=981,1339,1079,1411 size=700x514
2026-12-01 10:19:22 UTC  CROP  P02 P02_c06.jpg scan_box=949,427,1205,550 size=700x336 on=page
2026-12-01 10:19:22 UTC  CROP  P07 P07_c05.jpg scan_box=293,683,545,798 size=700x319 on=page
2026-12-01 10:19:22 UTC  CROP  P10 P10_c03.jpg scan_box=1598,1115,1713,1222 size=700x651 on=page
2026-12-01 10:19:50 UTC  READINGS  places=13 letters=26 seen_sha256=a3232394283c6e8100d09f9580a5e279a84f60d06a88c01a5394cf9109454611
2026-12-01 10:20:56 UTC  APPLY  places=13 changed=11 page_sha256=6a0e45b1812cec29c57d5c2b4fe3a287a93d4dac6a63dab0c0537e358223652b answers_sha256=c865bafca04cbc9d1d79e49e716576470d77b087be62d541367b91a0be5dd443 unknown_commands=0
2026-12-01 10:21:19 UTC  DONE  all conditions hold
2026-12-01 10:44:09 UTC  DONE  all conditions hold
```
