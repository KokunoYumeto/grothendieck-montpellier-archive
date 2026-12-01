# How the run worked: FIXA19_161-2_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA19_161-2_019

Page: cote 161-2, scan 19. Written by tools/done.py from out/progress.log, 2026-12-01 11:58:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 54 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

54 places listed.

| by choice | places |
|---|---|
| a letter | 41 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 15 |
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 29 |
| low | 3 |
| medium | 22 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 11:06:08 UTC  PLACES  places=54 pictures=7 his=0 placed_by_map=54
2026-12-01 11:06:27 UTC  CROP  P01 P01_c01.jpg scan_box=868,39,1006,111 size=700x365
2026-12-01 11:06:27 UTC  CROP  P03 P03_c01.jpg scan_box=356,101,630,166 size=700x166
2026-12-01 11:06:27 UTC  CROP  P04 P04_c01.jpg scan_box=1233,126,1318,229 size=578x700
2026-12-01 11:06:27 UTC  CROP  P07 P07_c01.jpg scan_box=538,313,829,389 size=700x183
2026-12-01 11:06:27 UTC  CROP  P08 P08_c01.jpg scan_box=1073,320,1126,385 size=571x700
2026-12-01 11:06:27 UTC  CROP  P09 P09_c01.jpg scan_box=262,398,456,465 size=700x242
2026-12-01 11:06:28 UTC  CROP  P10 P10_c01.jpg scan_box=951,400,1015,462 size=700x678
2026-12-01 11:06:37 UTC  CROP  P12 P12_c01.jpg scan_box=711,495,841,542 size=700x253
2026-12-01 11:06:37 UTC  CROP  P13 P13_c01.jpg scan_box=1193,454,1259,500 size=700x488
2026-12-01 11:06:37 UTC  CROP  P13 P13_c02.jpg scan_box=1438,450,1534,499 size=700x357
2026-12-01 11:06:37 UTC  CROP  P14 P14_c01.jpg scan_box=666,563,876,620 size=700x190
2026-12-01 11:06:37 UTC  CROP  P15 P15_c01.jpg scan_box=957,559,1057,613 size=700x378
2026-12-01 11:06:38 UTC  CROP  P16 P16_c01.jpg scan_box=1147,555,1282,614 size=700x306
2026-12-01 11:06:38 UTC  CROP  P17 P17_c01.jpg scan_box=336,628,490,695 size=700x305
2026-12-01 11:06:38 UTC  CROP  P18 P18_c01.jpg scan_box=542,635,682,691 size=700x280
2026-12-01 11:06:46 UTC  CROP  P22 P22_c01.jpg scan_box=1355,704,1434,792 size=628x700
2026-12-01 11:06:46 UTC  CROP  P24 P24_c01.jpg scan_box=424,787,655,856 size=700x209
2026-12-01 11:06:46 UTC  CROP  P26 P26_c01.jpg scan_box=548,868,649,934 size=700x457
2026-12-01 11:06:47 UTC  CROP  P28 P28_c01.jpg scan_box=1251,938,1428,1009 size=700x281
2026-12-01 11:06:47 UTC  CROP  P29 P29_c01.jpg scan_box=1485,939,1586,997 size=700x402
2026-12-01 11:06:47 UTC  CROP  P30 P30_c01.jpg scan_box=869,1013,1095,1096 size=700x257
2026-12-01 11:06:47 UTC  CROP  P32 P32_c01.jpg scan_box=786,1098,936,1169 size=700x331
2026-12-01 11:06:47 UTC  CROP  P33 P33_c01.jpg scan_box=937,1090,1284,1161 size=700x143
2026-12-01 11:06:54 UTC  CROP  P34 P34_c01.jpg scan_box=278,1166,391,1230 size=700x396
2026-12-01 11:06:55 UTC  CROP  P35 P35_c01.jpg scan_box=550,1174,851,1246 size=700x167
2026-12-01 11:06:55 UTC  CROP  P36 P36_c01.jpg scan_box=279,1249,438,1310 size=700x269
2026-12-01 11:06:55 UTC  CROP  P37 P37_c01.jpg scan_box=1257,1249,1431,1326 size=700x310
2026-12-01 11:06:55 UTC  CROP  P37 P37_c02.jpg scan_box=1499,1259,1705,1327 size=700x231
2026-12-01 11:06:55 UTC  CROP  P39 P39_c01.jpg scan_box=1517,1325,1644,1379 size=700x298
2026-12-01 11:06:55 UTC  CROP  P43 P43_c01.jpg scan_box=1351,1708,1518,1771 size=700x264
2026-12-01 11:06:55 UTC  CROP  P44 P44_c01.jpg scan_box=590,1773,631,1814 size=700x700
2026-12-01 11:07:03 UTC  CROP  P02 P02_c01.jpg scan_box=1003,47,1107,113 size=700x444
2026-12-01 11:07:03 UTC  CROP  P13 P13_c03.jpg scan_box=836,486,958,535 size=700x281
2026-12-01 11:07:03 UTC  CROP  P20 P20_c01.jpg scan_box=1038,635,1227,690 size=700x204
2026-12-01 11:07:03 UTC  CROP  P27 P27_c01.jpg scan_box=791,940,975,994 size=700x205
2026-12-01 11:07:04 UTC  CROP  P46 P46_c01.jpg scan_box=1123,1771,1331,1848 size=700x259
2026-12-01 11:07:04 UTC  CROP  P52 P52_c01.jpg scan_box=459,1928,911,2000 size=700x112
2026-12-01 11:07:04 UTC  CROP  P53 P53_c01.jpg scan_box=1078,1936,1196,1993 size=700x338
2026-12-01 11:07:43 UTC  READINGS  places=54 letters=95 seen_sha256=7fa6f712fb549cae12448928e9e74b52e82843ef459b754fbd214aaa51164f8b
2026-12-01 11:07:59 UTC  CROP  P20 P20_c02.jpg scan_box=1038,629,1263,704 size=700x233
2026-12-01 11:07:59 UTC  CROP  P26 P26_c02.jpg scan_box=578,897,635,937 size=700x491
2026-12-01 11:07:59 UTC  CROP  P33 P33_c02.jpg scan_box=1083,1108,1143,1147 size=700x455
2026-12-01 11:07:59 UTC  CROP  P42 P42_c01.jpg scan_box=892,1712,1143,1771 size=700x165
2026-12-01 11:07:59 UTC  CROP  P21 P21_c01.jpg scan_box=355,707,611,781 size=700x202 on=G03
2026-12-01 11:08:00 UTC  CROP  P40 P40_c01.jpg scan_box=344,1559,517,1629 size=700x283
2026-12-01 11:08:00 UTC  CROP  P27 P27_c02.jpg scan_box=882,956,965,994 size=700x320
2026-12-01 11:09:22 UTC  APPLY  places=54 changed=13 page_sha256=dc41ad73f16adf8c987ab8142adf21795b2b18d8289b4db5c10b69c7d8190c10 answers_sha256=77372dad9fb776b87677818c5f85c262e5bbfbf3c4cdd61d7a1cbb8fe59c0ee0 unknown_commands=0
2026-12-01 11:09:47 UTC  DONE  all conditions hold
2026-12-01 11:53:04 UTC  DONE  all conditions hold
2026-12-01 11:58:13 UTC  DONE  all conditions hold
```
