# How the run worked: FIXS11_34_086

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS11_34_086

Page: cote 34, scan 86. Written by tools/done.py from out/progress.log, 2026-12-01 10:50:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:46:47 UTC  PLACES  places=24 pictures=8 his=0 placed_by_map=0
2026-12-01 10:47:31 UTC  CROP  P01 P01_c01.jpg scan_box=618,85,709,161 size=700x585
2026-12-01 10:47:31 UTC  CROP  P02 P02_c01.jpg scan_box=1173,102,1443,187 size=700x220
2026-12-01 10:47:31 UTC  CROP  P04 P04_c01.jpg scan_box=1371,126,1669,252 size=700x296 on=G01
2026-12-01 10:47:32 UTC  CROP  P05 P05_c01.jpg scan_box=1173,347,1667,455 size=700x153 on=page.jpg
2026-12-01 10:47:32 UTC  CROP  P06 P06_c01.jpg scan_box=381,554,456,625 size=700x663
2026-12-01 10:47:32 UTC  CROP  P07 P07_c01.jpg scan_box=618,542,697,630 size=628x700
2026-12-01 10:47:33 UTC  CROP  P08 P08_c01.jpg scan_box=698,601,870,708 size=700x435
2026-12-01 10:47:33 UTC  CROP  P09 P09_c01.jpg scan_box=942,704,1044,779 size=700x515
2026-12-01 10:47:33 UTC  CROP  P10 P10_c01.jpg scan_box=1091,704,1519,762 size=700x95
2026-12-01 10:47:34 UTC  CROP  P11 P11_c01.jpg scan_box=210,789,390,855 size=700x257
2026-12-01 10:47:34 UTC  CROP  P11 P11_c02.jpg scan_box=577,786,714,859 size=700x373
2026-12-01 10:47:34 UTC  CROP  P11 P11_c03.jpg scan_box=719,791,922,861 size=700x241
2026-12-01 10:47:35 UTC  CROP  P11 P11_c04.jpg scan_box=984,788,1236,871 size=700x231
2026-12-01 10:47:35 UTC  CROP  P11 P11_c05.jpg scan_box=1292,792,1410,864 size=700x427
2026-12-01 10:47:35 UTC  CROP  P13 P13_c01.jpg scan_box=627,942,752,1020 size=700x437
2026-12-01 10:47:36 UTC  CROP  P13 P13_c02.jpg scan_box=764,946,1002,1051 size=700x309
2026-12-01 10:47:36 UTC  CROP  P13 P13_c03.jpg scan_box=1020,940,1281,1042 size=700x274
2026-12-01 10:47:37 UTC  CROP  P13 P13_c04.jpg scan_box=1294,941,1621,1077 size=700x291
2026-12-01 10:47:37 UTC  CROP  P14 P14_c01.jpg scan_box=209,1099,321,1159 size=700x375
2026-12-01 10:47:38 UTC  CROP  P15 P15_c01.jpg scan_box=1171,1160,1263,1239 size=700x601
2026-12-01 10:47:38 UTC  CROP  P16 P16_c01.jpg scan_box=1393,1146,1500,1226 size=700x523
2026-12-01 10:47:38 UTC  CROP  P17 P17_c01.jpg scan_box=228,1268,343,1336 size=700x414
2026-12-01 10:47:39 UTC  CROP  P18 P18_c01.jpg scan_box=429,1356,530,1437 size=700x561
2026-12-01 10:47:39 UTC  CROP  P19 P19_c01.jpg scan_box=383,1575,473,1679 size=606x700
2026-12-01 10:47:39 UTC  CROP  P21 P21_c01.jpg scan_box=1305,1571,1538,1645 size=700x222
2026-12-01 10:47:40 UTC  CROP  P22 P22_c01.jpg scan_box=351,1807,772,1968 size=700x268 on=page.jpg
2026-12-01 10:47:40 UTC  CROP  P22 P22_c02.jpg scan_box=737,1799,1074,1960 size=700x334 on=page.jpg
2026-12-01 10:47:40 UTC  CROP  P22 P22_c03.jpg scan_box=1043,1792,1411,1972 size=700x342 on=page.jpg
2026-12-01 10:47:41 UTC  CROP  P22 P22_c04.jpg scan_box=1361,1792,1671,1968 size=700x397 on=page.jpg
2026-12-01 10:47:41 UTC  CROP  P23 P23_c01.jpg scan_box=727,2063,977,2136 size=700x204
2026-12-01 10:47:42 UTC  CROP  P24 P24_c01.jpg scan_box=280,2100,554,2147 size=700x120
2026-12-01 10:48:15 UTC  CROP  P17 P17_c02.jpg scan_box=247,1281,439,1344 size=700x230 on=G07
2026-12-01 10:48:15 UTC  CROP  P03 P03_c01.jpg scan_box=1204,157,1386,250 size=700x358 on=G01
2026-12-01 10:48:15 UTC  CROP  P22 P22_c05.jpg scan_box=198,1826,405,1972 size=700x494 on=page.jpg
2026-12-01 10:48:48 UTC  READINGS  places=24 letters=37 seen_sha256=6874296f4a864f86b84f7d307fec96281eab3ecb5d7fd91c57453cfbff41ec70
2026-12-01 10:50:23 UTC  APPLY  places=24 changed=10 page_sha256=9b5969ccd0e088675649660f2c49db3a4959f106c2ccbaa865090f1c89ece6be answers_sha256=91af37bdbad5da3fb64c6be76066e467e183fb33163fb67974ff4199cca59a61 unknown_commands=0
2026-12-01 10:50:23 UTC  DONE  all conditions hold
2026-12-01 10:50:34 UTC  DONE  all conditions hold
```
