# How the run worked: P78_01_78_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_01_78_003

Page: cote 78, scan 3. Written by tools/done.py from out/progress.log, 2026-12-01 18:39:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 21 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:33:13 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=34
2026-12-01 18:34:07 UTC  CROP  P02 P02_c01.jpg scan_box=238,75,742,179 size=700x144
2026-12-01 18:34:08 UTC  CROP  P03 P03_c01.jpg scan_box=225,156,877,238 size=700x88
2026-12-01 18:34:09 UTC  CROP  P05 P05_c01.jpg scan_box=1398,238,1631,325 size=700x261
2026-12-01 18:34:10 UTC  CROP  P06 P06_c01.jpg scan_box=1225,278,1353,378 size=700x547
2026-12-01 18:34:12 UTC  CROP  P09 P09_c01.jpg scan_box=1273,574,1445,658 size=700x342
2026-12-01 18:34:13 UTC  CROP  P08 P08_c01.jpg scan_box=1051,581,1164,650 size=700x427
2026-12-01 18:34:15 UTC  CROP  P11 P11_c01.jpg scan_box=230,883,650,994 size=700x185
2026-12-01 18:34:17 UTC  CROP  P13 P13_c01.jpg scan_box=518,935,680,996 size=700x264
2026-12-01 18:34:18 UTC  CROP  P14 P14_c01.jpg scan_box=662,898,800,964 size=700x335
2026-12-01 18:34:19 UTC  CROP  P15 P15_c01.jpg scan_box=1468,1003,1668,1070 size=700x234
2026-12-01 18:34:19 UTC  CROP  P16 P16_c01.jpg scan_box=1568,1008,1658,1068 size=700x467
2026-12-01 18:34:21 UTC  CROP  P17 P17_c01.jpg scan_box=868,1096,1242,1186 size=700x168
2026-12-01 18:34:35 UTC  CROP  P20 P20_c01.jpg scan_box=232,1522,342,1582 size=700x382
2026-12-01 18:34:36 UTC  CROP  P21 P21_c01.jpg scan_box=974,1460,1186,1532 size=700x238
2026-12-01 18:34:38 UTC  CROP  P22 P22_c01.jpg scan_box=1142,1468,1382,1560 size=700x268
2026-12-01 18:34:39 UTC  CROP  P25 P25_c01.jpg scan_box=576,1658,777,1730 size=700x251
2026-12-01 18:34:40 UTC  CROP  P26 P26_c01.jpg scan_box=713,1726,875,1814 size=700x380
2026-12-01 18:34:42 UTC  CROP  P29 P29_c01.jpg scan_box=231,2066,351,2136 size=700x408
2026-12-01 18:34:43 UTC  CROP  P30 P30_c01.jpg scan_box=998,2072,1081,2135 size=700x531 on=G06
2026-12-01 18:34:44 UTC  CROP  P31 P31_c01.jpg scan_box=377,2118,612,2168 size=700x149
2026-12-01 18:34:45 UTC  CROP  P32 P32_c01.jpg scan_box=524,2145,637,2213 size=700x421
2026-12-01 18:34:46 UTC  CROP  P33 P33_c01.jpg scan_box=672,2148,934,2247 size=700x265
2026-12-01 18:34:47 UTC  CROP  P34 P34_c01.jpg scan_box=890,2247,1024,2328 size=700x423
2026-12-01 18:34:48 UTC  CROP  P36 P36_c01.jpg scan_box=8,1102,204,1194 size=700x329
2026-12-01 18:34:48 UTC  CROP  P37 P37_c01.jpg scan_box=12,2265,92,2345 size=700x700
2026-12-01 18:35:54 UTC  READINGS  places=28 letters=54 seen_sha256=c109085e59b1183858c982814ab53245842e2067bbf45b795f235fa134677763
2026-12-01 18:37:16 UTC  CROP  P04 P04_c01.jpg scan_box=693,198,939,287 size=700x253
2026-12-01 18:37:18 UTC  CROP  P03 P03_c02.jpg scan_box=535,159,642,221 size=700x406
2026-12-01 18:37:22 UTC  CROP  P15 P15_c02.jpg scan_box=1410,980,1602,1060 size=700x292
2026-12-01 18:37:24 UTC  CROP  P36 P36_c02.jpg scan_box=8,1078,212,1198 size=700x412
2026-12-01 18:37:25 UTC  CROP  P34 P34_c02.jpg scan_box=590,2256,751,2314 size=700x252
2026-12-01 18:39:53 UTC  APPLY  places=28 changed=9 page_sha256=31c6cafb5d6eb2dcffe5713cf8292319ae00a891d90b43e97e54a8fdd7100e17 answers_sha256=f10ec7543f81c13a44fe9fc5a534bd8c67100ce1c8dac493372db07538eb8d12 unknown_commands=0
2026-12-01 18:39:54 UTC  DONE  all conditions hold
```
