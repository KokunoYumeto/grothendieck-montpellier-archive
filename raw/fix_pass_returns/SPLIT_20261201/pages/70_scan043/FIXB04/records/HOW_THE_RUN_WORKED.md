# How the run worked: FIXB04_70_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB04_70_043

Page: cote 70, scan 43. Written by tools/done.py from out/progress.log, 2026-12-01 15:49:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:24:36 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=15
2026-12-01 15:24:53 UTC  CROP  P01 P01_c01.jpg scan_box=486,178,725,295 size=700x343
2026-12-01 15:24:53 UTC  CROP  P03 P03_c01.jpg scan_box=1075,183,1278,285 size=700x352
2026-12-01 15:24:54 UTC  CROP  P05 P05_c01.jpg scan_box=463,275,820,372 size=700x190
2026-12-01 15:24:55 UTC  CROP  P05 P05_c02.jpg scan_box=830,271,1142,375 size=700x233
2026-12-01 15:24:55 UTC  CROP  P05 P05_c03.jpg scan_box=1206,268,1622,378 size=700x185
2026-12-01 15:24:56 UTC  CROP  P06 P06_c01.jpg scan_box=516,400,925,522 size=700x209
2026-12-01 15:24:57 UTC  CROP  P06 P06_c02.jpg scan_box=928,388,1313,499 size=700x202
2026-12-01 15:24:57 UTC  CROP  P08 P08_c01.jpg scan_box=514,525,804,644 size=700x287
2026-12-01 15:24:58 UTC  CROP  P10 P10_c01.jpg scan_box=1071,529,1286,639 size=700x358
2026-12-01 15:24:58 UTC  CROP  P12 P12_c01.jpg scan_box=613,683,969,733 size=700x98
2026-12-01 15:24:59 UTC  CROP  P14 P14_c01.jpg scan_box=369,901,796,1059 size=700x259
2026-12-01 15:24:59 UTC  CROP  P14 P14_c02.jpg scan_box=379,1162,903,1260 size=700x131
2026-12-01 15:24:59 UTC  CROP  P15 P15_c01.jpg scan_box=641,1322,806,1415 size=700x395
2026-12-01 15:25:00 UTC  CROP  P17 P17_c01.jpg scan_box=298,1429,562,1552 size=700x326 on=G03
2026-12-01 15:25:00 UTC  CROP  P18 P18_c01.jpg scan_box=1051,1440,1195,1502 size=700x301
2026-12-01 15:25:01 UTC  CROP  P19 P19_c01.jpg scan_box=296,1537,576,1733 size=700x490
2026-12-01 15:25:01 UTC  CROP  P19 P19_c02.jpg scan_box=526,1518,863,1643 size=700x260
2026-12-01 15:25:02 UTC  CROP  P20 P20_c01.jpg scan_box=639,1557,985,1690 size=700x269
2026-12-01 15:25:03 UTC  CROP  P20 P20_c02.jpg scan_box=958,1562,1444,1688 size=700x181
2026-12-01 15:25:04 UTC  CROP  P21 P21_c01.jpg scan_box=508,1723,1029,1837 size=700x153
2026-12-01 15:25:05 UTC  CROP  P21 P21_c02.jpg scan_box=1063,1713,1402,1820 size=700x221
2026-12-01 15:25:07 UTC  CROP  P22 P22_c01.jpg scan_box=336,1882,612,1975 size=700x236
2026-12-01 15:25:08 UTC  CROP  P22 P22_c02.jpg scan_box=569,1906,762,2075 size=700x613
2026-12-01 15:25:09 UTC  CROP  P22 P22_c03.jpg scan_box=816,1932,886,1999 size=700x670
2026-12-01 15:25:29 UTC  CROP  P17 P17_c02.jpg scan_box=433,1434,494,1474 size=700x459 on=G03
2026-12-01 15:25:31 UTC  CROP  P01 P01_c02.jpg scan_box=628,184,693,233 size=700x528
2026-12-01 15:25:32 UTC  CROP  P08 P08_c02.jpg scan_box=665,521,737,576 size=700x535
2026-12-01 15:25:33 UTC  CROP  P06 P06_c03.jpg scan_box=594,401,731,492 size=700x465
2026-12-01 15:25:34 UTC  CROP  P14 P14_c03.jpg scan_box=382,923,466,988 size=700x542
2026-12-01 15:25:35 UTC  CROP  P14 P14_c04.jpg scan_box=397,1000,486,1076 size=700x598
2026-12-01 15:25:38 UTC  CROP  P14 P14_c05.jpg scan_box=392,1183,514,1255 size=700x413
2026-12-01 15:25:40 UTC  CROP  P14 P14_c06.jpg scan_box=1054,941,1578,1121 size=700x240
2026-12-01 15:25:42 UTC  CROP  P14 P14_c07.jpg scan_box=1046,1111,1637,1331 size=700x261
2026-12-01 15:25:44 UTC  CROP  P19 P19_c03.jpg scan_box=667,1523,828,1605 size=700x357
2026-12-01 15:25:45 UTC  CROP  P20 P20_c03.jpg scan_box=833,1563,1142,1679 size=700x263
2026-12-01 15:25:46 UTC  CROP  P21 P21_c03.jpg scan_box=853,1740,961,1812 size=700x467
2026-12-01 15:26:18 UTC  READINGS  places=15 letters=25 seen_sha256=44eb049b77154bc3c9dd42c2315caf188e94577736baa56ad5e38fa4394f7555
2026-12-01 15:27:20 UTC  APPLY  places=15 changed=7 page_sha256=321357a3e0df6191db27fc09d01462956525594cd73b387fb4de2963cc65f7a4 answers_sha256=1c090b96e913a3f51894668a1944a5cca788d583e5e3ca9353e5895921fa6f9f unknown_commands=0
2026-12-01 15:27:37 UTC  DONE  all conditions hold
2026-12-01 15:49:20 UTC  DONE  all conditions hold
```
