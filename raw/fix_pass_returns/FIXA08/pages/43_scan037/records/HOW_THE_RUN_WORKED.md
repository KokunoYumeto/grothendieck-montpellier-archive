# How the run worked: FIXA08_43_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA08_43_037

Page: cote 43, scan 37. Written by tools/done.py from out/progress.log, 2026-12-01 11:23:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:06:53 UTC  PLACES  places=21 pictures=8 his=0 placed_by_map=0
2026-12-01 11:07:26 UTC  CROP  P01 P01_c01.jpg scan_box=180,44,269,124 size=700x629
2026-12-01 11:07:27 UTC  CROP  P02 P02_c01.jpg scan_box=664,10,833,97 size=700x360
2026-12-01 11:07:27 UTC  CROP  P03 P03_c01.jpg scan_box=602,133,825,213 size=700x251
2026-12-01 11:07:28 UTC  CROP  P03 P03_c02.jpg scan_box=840,127,1109,212 size=700x221
2026-12-01 11:07:28 UTC  CROP  P04 P04_c01.jpg scan_box=946,353,1048,435 size=700x563
2026-12-01 11:07:29 UTC  CROP  P06 P06_c01.jpg scan_box=386,614,564,705 size=700x358
2026-12-01 11:07:29 UTC  CROP  P07 P07_c01.jpg scan_box=719,693,915,782 size=700x318
2026-12-01 11:07:43 UTC  CROP  P08 P08_c01.jpg scan_box=630,784,869,896 size=700x328 on=page.jpg
2026-12-01 11:07:43 UTC  CROP  P08 P08_c02.jpg scan_box=864,784,1095,919 size=700x409 on=page.jpg
2026-12-01 11:07:44 UTC  CROP  P09 P09_c01.jpg scan_box=630,919,869,1050 size=700x384 on=page.jpg
2026-12-01 11:07:44 UTC  CROP  P09 P09_c02.jpg scan_box=864,919,1289,1050 size=700x216 on=page.jpg
2026-12-01 11:07:45 UTC  CROP  P10 P10_c01.jpg scan_box=723,1134,1099,1228 size=700x175
2026-12-01 11:07:45 UTC  CROP  P12 P12_c01.jpg scan_box=349,1534,652,1634 size=700x231
2026-12-01 11:07:46 UTC  CROP  P13 P13_c01.jpg scan_box=609,1605,803,1706 size=700x364
2026-12-01 11:08:04 UTC  CROP  P13 P13_c02.jpg scan_box=889,1590,1152,1697 size=700x285
2026-12-01 11:08:05 UTC  CROP  P14 P14_c01.jpg scan_box=363,1694,743,1797 size=700x190
2026-12-01 11:08:06 UTC  CROP  P14 P14_c02.jpg scan_box=740,1689,1209,1782 size=700x139
2026-12-01 11:08:06 UTC  CROP  P15 P15_c01.jpg scan_box=1187,1629,1633,1750 size=700x190
2026-12-01 11:08:07 UTC  CROP  P15 P15_c02.jpg scan_box=288,1778,605,1878 size=700x221
2026-12-01 11:08:07 UTC  CROP  P15 P15_c03.jpg scan_box=603,1767,831,1853 size=700x264
2026-12-01 11:08:08 UTC  CROP  P16 P16_c01.jpg scan_box=595,1897,748,1965 size=700x311
2026-12-01 11:08:21 UTC  CROP  P17 P17_c01.jpg scan_box=617,1944,820,2064 size=700x414
2026-12-01 11:08:21 UTC  CROP  P17 P17_c02.jpg scan_box=932,1941,1079,2028 size=700x414
2026-12-01 11:08:22 UTC  CROP  P19 P19_c01.jpg scan_box=35,435,266,820 size=420x700 on=page.jpg
2026-12-01 11:08:22 UTC  CROP  P19 P19_c02.jpg scan_box=122,213,349,539 size=487x700 on=page.jpg
2026-12-01 11:08:23 UTC  CROP  P20 P20_c01.jpg scan_box=47,376,234,650 size=478x700 on=page.jpg
2026-12-01 11:08:23 UTC  CROP  P21 P21_c01.jpg scan_box=95,1981,198,2124 size=504x700 on=page.jpg
2026-12-01 11:08:39 UTC  CROP  P19 P19_c03.jpg scan_box=31,221,369,824 size=392x700 on=page.jpg
2026-12-01 11:08:40 UTC  CROP  P05 P05_c01.jpg scan_box=1092,358,1310,455 size=700x311
2026-12-01 11:08:40 UTC  CROP  P18 P18_c01.jpg scan_box=1132,2042,1249,2115 size=700x437
2026-12-01 11:09:37 UTC  READINGS  places=21 letters=31 seen_sha256=6642cf30aa0dba020bb07b9dc25ae1a2d76b51b86f2f67f62b89dee3a5844921
2026-12-01 11:10:05 UTC  CROP  P09 P09_c03.jpg scan_box=705,943,845,1026 size=700x415 on=page.jpg
2026-12-01 11:10:05 UTC  CROP  P12 P12_c02.jpg scan_box=246,1569,654,1636 size=700x115
2026-12-01 11:10:06 UTC  CROP  P14 P14_c03.jpg scan_box=348,1704,1202,1801 size=700x80
2026-12-01 11:10:06 UTC  CROP  P17 P17_c03.jpg scan_box=998,1939,1080,1994 size=700x470
2026-12-01 11:10:43 UTC  APPLY  places=21 changed=12 page_sha256=d81002489c6977d9413ba3286b20675f72736b4d429e4e67beaeb3af062ab3e8 answers_sha256=3c0e89c2523b2eb9c818e40063a8d92fd79eb07959fa0b7f1fa7959c7310d9eb unknown_commands=0
2026-12-01 11:11:02 UTC  DONE  all conditions hold
2026-12-01 11:23:22 UTC  DONE  all conditions hold
```
