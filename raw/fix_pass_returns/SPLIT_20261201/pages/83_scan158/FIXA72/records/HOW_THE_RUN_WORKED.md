# How the run worked: FIXA72_83_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA72_83_158

Page: cote 83, scan 158. Written by tools/done.py from out/progress.log, 2026-12-01 15:17:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:13:02 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=15
2026-12-01 15:13:41 UTC  CROP  P01 P01_c01.jpg scan_box=584,170,717,244 size=700x389
2026-12-01 15:13:42 UTC  CROP  P02 P02_c01.jpg scan_box=729,475,1133,600 size=700x217
2026-12-01 15:13:42 UTC  CROP  P03 P03_c01.jpg scan_box=1227,601,1429,653 size=700x180
2026-12-01 15:13:42 UTC  CROP  P04 P04_c01.jpg scan_box=552,719,837,825 size=700x260
2026-12-01 15:13:42 UTC  CROP  P04 P04_c02.jpg scan_box=908,705,1263,785 size=700x158
2026-12-01 15:13:42 UTC  CROP  P05 P05_c01.jpg scan_box=851,823,1091,896 size=700x213
2026-12-01 15:13:42 UTC  CROP  P06 P06_c01.jpg scan_box=1364,836,1476,908 size=700x450
2026-12-01 15:13:42 UTC  CROP  P07 P07_c01.jpg scan_box=386,923,495,989 size=700x424
2026-12-01 15:13:42 UTC  CROP  P08 P08_c01.jpg scan_box=761,1002,975,1100 size=700x321
2026-12-01 15:13:42 UTC  CROP  P09 P09_c01.jpg scan_box=1257,1005,1473,1092 size=700x282
2026-12-01 15:13:42 UTC  CROP  P10 P10_c01.jpg scan_box=407,1142,486,1210 size=700x603
2026-12-01 15:13:42 UTC  CROP  P11 P11_c01.jpg scan_box=1292,1198,1441,1282 size=700x395
2026-12-01 15:14:02 UTC  CROP  P13 P13_c01.jpg scan_box=713,1397,1032,1489 size=700x202
2026-12-01 15:14:02 UTC  CROP  P13 P13_c02.jpg scan_box=1028,1398,1247,1480 size=700x262
2026-12-01 15:14:02 UTC  CROP  P15 P15_c01.jpg scan_box=794,1486,1076,1611 size=700x310
2026-12-01 15:14:02 UTC  CROP  P15 P15_c02.jpg scan_box=1115,1493,1432,1589 size=700x212
2026-12-01 15:14:02 UTC  CROP  P15 P15_c03.jpg scan_box=1470,1478,1660,1625 size=700x542
2026-12-01 15:14:02 UTC  CROP  P16 P16_c01.jpg scan_box=774,1697,1096,1763 size=700x143
2026-12-01 15:14:02 UTC  CROP  P17 P17_c01.jpg scan_box=594,1821,875,1926 size=700x262
2026-12-01 15:14:02 UTC  CROP  P17 P17_c02.jpg scan_box=1064,1784,1387,1913 size=700x280
2026-12-01 15:14:02 UTC  CROP  P17 P17_c03.jpg scan_box=1375,1780,1643,1891 size=700x290
2026-12-01 15:14:03 UTC  CROP  P18 P18_c01.jpg scan_box=1439,1465,1667,1657 size=700x589 on=page.jpg
2026-12-01 15:14:03 UTC  CROP  P06 P06_c02.jpg scan_box=720,477,1145,541 size=700x105 on=G02
2026-12-01 15:14:03 UTC  CROP  P06 P06_c03.jpg scan_box=1364,810,1520,937 size=700x570 on=G02
2026-12-01 15:14:26 UTC  CROP  P15 P15_c04.jpg scan_box=418,1502,848,1608 size=700x173
2026-12-01 15:14:26 UTC  CROP  P15 P15_c05.jpg scan_box=834,1496,908,1563 size=700x634
2026-12-01 15:14:26 UTC  CROP  P15 P15_c06.jpg scan_box=944,1498,1000,1560 size=632x700
2026-12-01 15:14:26 UTC  CROP  P15 P15_c07.jpg scan_box=1014,1514,1099,1588 size=700x609
2026-12-01 15:14:26 UTC  CROP  P15 P15_c08.jpg scan_box=1150,1510,1316,1578 size=700x287
2026-12-01 15:14:27 UTC  CROP  P17 P17_c04.jpg scan_box=1208,1825,1469,1896 size=700x190
2026-12-01 15:14:27 UTC  CROP  P13 P13_c03.jpg scan_box=728,1409,783,1478 size=558x700
2026-12-01 15:14:27 UTC  CROP  P16 P16_c02.jpg scan_box=254,1669,1612,1770 size=700x52
2026-12-01 15:15:21 UTC  READINGS  places=16 letters=21 seen_sha256=6664caece436d7431c7ddc030c6b6b51b30fdc7cf4a0578012f4b9166ce13b0b
2026-12-01 15:16:04 UTC  CROP  P17 P17_c05.jpg scan_box=1356,1829,1457,1890 size=700x423 on=G05
2026-12-01 15:16:04 UTC  CROP  P17 P17_c06.jpg scan_box=1318,1797,1474,1902 size=700x471
2026-12-01 15:16:04 UTC  CROP  P15 P15_c09.jpg scan_box=1210,1501,1417,1567 size=700x223
2026-12-01 15:16:04 UTC  CROP  P13 P13_c04.jpg scan_box=728,1415,857,1485 size=700x380
2026-12-01 15:16:04 UTC  CROP  P04 P04_c03.jpg scan_box=547,718,633,809 size=662x700 on=G02
2026-12-01 15:17:06 UTC  APPLY  places=16 changed=4 page_sha256=96cfb39ad1418ea959dba99a6b188ea28287b9014ac3cf087fe62eec413e55a0 answers_sha256=8f9accb38c51cbbb67f1c067e0beee4fea56c24e0d638069b7b19784d60ec05b unknown_commands=0
2026-12-01 15:17:31 UTC  DONE  all conditions hold
```
