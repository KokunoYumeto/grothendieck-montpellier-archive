# How the run worked: FIXW01_34_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXW01_34_032

Page: cote 34, scan 32. Written by tools/done.py from out/progress.log, 2026-11-30 13:33:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 54 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

54 places listed.

| by choice | places |
|---|---|
| a letter | 36 |
| mine | 9 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PLAIN | 9 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 28 |

| confidence | places |
|---|---|
| high | 44 |
| low | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-11-30 12:56:39 UTC  PLACES  places=54 pictures=6 his=0 placed_by_map=54
2026-11-30 12:57:04 UTC  CROP  P04 P04_c01.jpg scan_box=570,259,1030,305 size=700x70
2026-11-30 12:57:04 UTC  CROP  P06 P06_c01.jpg scan_box=541,391,604,441 size=700x556
2026-11-30 12:57:04 UTC  CROP  P07 P07_c01.jpg scan_box=609,385,681,442 size=700x554
2026-11-30 12:57:04 UTC  CROP  P09 P09_c01.jpg scan_box=1066,372,1392,442 size=700x150
2026-11-30 12:57:04 UTC  CROP  P10 P10_c01.jpg scan_box=161,480,748,600 size=700x143
2026-11-30 12:57:04 UTC  CROP  P10 P10_c02.jpg scan_box=736,491,1430,579 size=700x89
2026-11-30 12:57:05 UTC  CROP  P10 P10_c03.jpg scan_box=187,597,380,674 size=700x279
2026-11-30 12:57:05 UTC  CROP  P12 P12_c01.jpg scan_box=918,535,1121,611 size=700x262
2026-11-30 12:57:05 UTC  CROP  P13 P13_c01.jpg scan_box=1148,558,1305,631 size=700x325
2026-11-30 12:57:05 UTC  CROP  P13 P13_c02.jpg scan_box=1549,569,1675,637 size=700x378
2026-11-30 12:57:05 UTC  CROP  P17 P17_c01.jpg scan_box=663,734,1145,811 size=700x112
2026-11-30 12:57:05 UTC  CROP  P20 P20_c01.jpg scan_box=1067,804,1245,857 size=700x208
2026-11-30 12:57:05 UTC  CROP  P20 P20_c02.jpg scan_box=187,892,649,967 size=700x114
2026-11-30 12:57:05 UTC  CROP  P20 P20_c03.jpg scan_box=622,882,1014,952 size=700x125
2026-11-30 12:57:05 UTC  CROP  P21 P21_c01.jpg scan_box=201,971,464,1042 size=700x189
2026-11-30 12:57:05 UTC  CROP  P22 P22_c01.jpg scan_box=861,951,1040,1017 size=700x258
2026-11-30 12:57:05 UTC  CROP  P24 P24_c01.jpg scan_box=1071,937,1336,1000 size=700x166
2026-11-30 12:57:05 UTC  CROP  P27 P27_c01.jpg scan_box=1015,1037,1094,1088 size=700x452
2026-11-30 12:57:06 UTC  CROP  P29 P29_c01.jpg scan_box=884,1087,990,1152 size=700x429
2026-11-30 12:59:34 UTC  CROP  P31 P31_c01.jpg scan_box=755,1157,885,1229 size=700x388
2026-11-30 12:59:34 UTC  CROP  P31 P31_c02.jpg scan_box=333,1263,437,1328 size=700x438
2026-11-30 12:59:34 UTC  CROP  P32 P32_c01.jpg scan_box=1009,1219,1115,1283 size=700x423
2026-11-30 12:59:34 UTC  CROP  P35 P35_c01.jpg scan_box=752,1343,951,1426 size=700x292
2026-11-30 12:59:34 UTC  CROP  P40 P40_c01.jpg scan_box=1303,1387,1508,1467 size=700x273
2026-11-30 12:59:35 UTC  CROP  P44 P44_c01.jpg scan_box=764,1652,947,1712 size=700x230
2026-11-30 12:59:35 UTC  CROP  P46 P46_c01.jpg scan_box=977,1803,1135,1872 size=700x306
2026-11-30 12:59:45 UTC  CROP  P47 P47_c01.jpg scan_box=512,1846,815,1922 size=700x176
2026-11-30 12:59:45 UTC  CROP  P48 P48_c01.jpg scan_box=985,1849,1078,1902 size=700x399
2026-11-30 12:59:45 UTC  CROP  P49 P49_c01.jpg scan_box=1293,1841,1437,1889 size=700x233
2026-11-30 12:59:45 UTC  CROP  P50 P50_c01.jpg scan_box=736,1887,834,1947 size=700x429
2026-11-30 12:59:45 UTC  CROP  P51 P51_c01.jpg scan_box=938,1918,1018,1986 size=700x595
2026-11-30 12:59:45 UTC  CROP  P53 P53_c01.jpg scan_box=409,2069,490,2133 size=700x553 on=G05
2026-11-30 13:00:33 UTC  READINGS  places=54 letters=100 seen_sha256=7381f1b01e07cb31b73cd5a5af487f88611069d39bfc150adfa68b4ca68e23ea
2026-11-30 13:00:46 UTC  CROP  P06 P06_c02.jpg scan_box=1358,315,1458,385 size=700x490
2026-11-30 13:00:46 UTC  CROP  P32 P32_c02.jpg scan_box=589,1212,735,1270 size=700x278
2026-11-30 13:00:46 UTC  CROP  P34 P34_c01.jpg scan_box=351,1294,829,1394 size=700x146
2026-11-30 13:00:47 UTC  CROP  P34 P34_c02.jpg scan_box=810,1276,1287,1368 size=700x135
2026-11-30 13:01:25 UTC  APPLY  places=54 changed=18 page_sha256=3d97f40af548044380d6b09e1576adde19f41cc8f47d6453ec53e554ea1da948 answers_sha256=ec249b6328f5db09d43639cada781483c86fb9dcce550d42c3db226190dea994 unknown_commands=0
2026-11-30 13:01:25 UTC  DONE  all conditions hold
2026-11-30 13:33:03 UTC  DONE  all conditions hold
```
