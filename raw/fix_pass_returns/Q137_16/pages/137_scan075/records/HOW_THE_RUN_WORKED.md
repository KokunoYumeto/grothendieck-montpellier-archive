# How the run worked: Q137_16_137_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_16_137_075

Page: cote 137, scan 75. Written by tools/done.py from out/progress.log, 2026-12-03 12:41:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 19 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 26 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 26 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:43:50 UTC  PLACES  places=33 pictures=7 his=0 placed_by_map=35
2026-12-03 11:46:25 UTC  CROP  P01 P01_c01.jpg scan_box=383,51,753,132 size=700x153
2026-12-03 11:46:25 UTC  CROP  P02 P02_c01.jpg scan_box=1176,143,1263,212 size=700x555
2026-12-03 11:46:25 UTC  CROP  P03 P03_c01.jpg scan_box=881,203,988,268 size=700x425
2026-12-03 11:46:26 UTC  CROP  P04 P04_c01.jpg scan_box=190,261,259,328 size=700x680
2026-12-03 11:46:26 UTC  CROP  P05 P05_c01.jpg scan_box=247,345,306,404 size=700x700
2026-12-03 11:46:26 UTC  CROP  P06 P06_c01.jpg scan_box=924,346,1388,420 size=700x112
2026-12-03 11:46:26 UTC  CROP  P07 P07_c01.jpg scan_box=327,411,384,467 size=700x688
2026-12-03 11:46:27 UTC  CROP  P08 P08_c01.jpg scan_box=532,510,964,625 size=700x186
2026-12-03 11:46:27 UTC  CROP  P09 P09_c01.jpg scan_box=1169,623,1223,685 size=610x700
2026-12-03 11:46:27 UTC  CROP  P10 P10_c01.jpg scan_box=494,689,618,738 size=700x277
2026-12-03 11:46:27 UTC  CROP  P11 P11_c01.jpg scan_box=611,681,743,744 size=700x334
2026-12-03 11:46:28 UTC  CROP  P12 P12_c01.jpg scan_box=262,810,414,874 size=700x295
2026-12-03 11:46:29 UTC  CROP  P13 P13_c01.jpg scan_box=1335,813,1395,874 size=689x700
2026-12-03 11:46:29 UTC  CROP  P15 P15_c01.jpg scan_box=1290,888,1342,946 size=628x700
2026-12-03 11:46:29 UTC  CROP  P16 P16_c01.jpg scan_box=726,940,1029,1000 size=700x139
2026-12-03 11:46:29 UTC  CROP  P17 P17_c01.jpg scan_box=1059,1006,1197,1071 size=700x330
2026-12-03 11:46:29 UTC  CROP  P18 P18_c01.jpg scan_box=731,1051,924,1101 size=700x181
2026-12-03 11:46:30 UTC  CROP  P19 P19_c01.jpg scan_box=298,1094,368,1158 size=700x640
2026-12-03 11:46:30 UTC  CROP  P20 P20_c01.jpg scan_box=811,1091,1234,1164 size=700x121
2026-12-03 11:46:30 UTC  CROP  P21 P21_c01.jpg scan_box=562,1281,1032,1359 size=700x116
2026-12-03 11:46:30 UTC  CROP  P22 P22_c01.jpg scan_box=1245,1370,1462,1483 size=700x365
2026-12-03 11:46:30 UTC  CROP  P23 P23_c01.jpg scan_box=261,1499,370,1564 size=700x417
2026-12-03 11:46:32 UTC  CROP  P24 P24_c01.jpg scan_box=980,1490,1050,1547 size=700x570
2026-12-03 11:46:32 UTC  CROP  P25 P25_c01.jpg scan_box=741,1635,889,1702 size=700x317
2026-12-03 11:46:32 UTC  CROP  P26 P26_c01.jpg scan_box=444,1698,857,1773 size=700x127
2026-12-03 11:46:32 UTC  CROP  P28 P28_c01.jpg scan_box=1261,1862,1315,1925 size=600x700
2026-12-03 11:46:32 UTC  CROP  P29 P29_c01.jpg scan_box=596,1907,942,1976 size=700x140
2026-12-03 11:46:33 UTC  CROP  P30 P30_c01.jpg scan_box=705,1964,926,2030 size=700x209
2026-12-03 11:46:33 UTC  CROP  P31 P31_c01.jpg scan_box=849,2031,908,2097 size=626x700
2026-12-03 11:46:33 UTC  CROP  P33 P33_c01.jpg scan_box=871,2104,1001,2171 size=700x361
2026-12-03 11:46:33 UTC  CROP  P34 P34_c01.jpg scan_box=988,2105,1041,2170 size=571x700
2026-12-03 11:46:33 UTC  CROP  P36 P36_c01.jpg scan_box=1132,254,1494,424 size=700x329 on=page.jpg
2026-12-03 11:49:53 UTC  READINGS  places=33 letters=51 seen_sha256=46429b623350c63c323bbad83068e4a0459cac21255a8ac3ee0a83f48b5f1da6
2026-12-03 11:51:28 UTC  CROP  P16 P16_c02.jpg scan_box=525,935,1048,1004 size=700x92
2026-12-03 11:51:28 UTC  CROP  P18 P18_c02.jpg scan_box=821,1042,1131,1156 size=700x257
2026-12-03 11:51:28 UTC  CROP  P35 P35_c01.jpg scan_box=641,2153,858,2214 size=700x197 on=G07
2026-12-03 11:51:29 UTC  CROP  X01 X01_c01.jpg scan_box=484,140,729,214 size=700x211 on=G01
2026-12-03 11:55:56 UTC  APPLY  places=33 changed=26 page_sha256=185969b5e11bc3d3a6003394f9f7f7d3952eca0bd54b5331f9ed11e9aeeed1cb answers_sha256=fa45ca620d66bf8c2aaf7e5970b37294478b4b3f0d001620e6062d912b4fe993 unknown_commands=0
2026-12-03 11:55:57 UTC  DONE  all conditions hold
2026-12-03 12:32:48 UTC  APPLY  places=33 changed=26 page_sha256=e5134912782eebf6e4a4e30e9614395f95eee48789b0730df5d303e95774f69c answers_sha256=358147499b58771f3cc5ae6cc0db0928313ecdb81d1d06eef0128ced9c505b84 unknown_commands=0
2026-12-03 12:32:48 UTC  DONE  all conditions hold
2026-12-03 12:41:20 UTC  DONE  all conditions hold
```
