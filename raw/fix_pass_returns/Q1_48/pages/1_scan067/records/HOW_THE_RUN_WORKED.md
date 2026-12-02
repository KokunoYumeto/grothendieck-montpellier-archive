# How the run worked: Q1_48_1_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_48_1_067

Page: cote 1, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 9 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 1 |
| open | 10 |

| decided by | places |
|---|---|
| HIS | 4 |
| INK | 14 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| low | 9 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 28 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:48 UTC  PLACES  places=35 pictures=6 his=9 placed_by_map=38
2026-12-02 08:24:44 UTC  CROP  P01 P01_c01.jpg scan_box=287,57,537,126 size=700x193
2026-12-02 08:24:44 UTC  CROP  P02 P02_c01.jpg scan_box=560,114,758,183 size=700x244
2026-12-02 08:24:44 UTC  CROP  P04 P04_c01.jpg scan_box=823,189,902,267 size=700x691
2026-12-02 08:24:45 UTC  CROP  P06 P06_c01.jpg scan_box=412,243,692,335 size=700x230
2026-12-02 08:24:45 UTC  CROP  P07 P07_c01.jpg scan_box=1142,253,1267,340 size=700x487
2026-12-02 08:24:45 UTC  CROP  P08 P08_c01.jpg scan_box=677,327,851,414 size=700x350
2026-12-02 08:24:45 UTC  CROP  P09 P09_c01.jpg scan_box=1072,318,1305,407 size=700x267
2026-12-02 08:24:45 UTC  CROP  P10 P10_c01.jpg scan_box=412,389,627,460 size=700x231
2026-12-02 08:24:45 UTC  CROP  P13 P13_c01.jpg scan_box=891,495,1144,577 size=700x227
2026-12-02 08:24:45 UTC  CROP  P14 P14_c01.jpg scan_box=1189,510,1432,579 size=700x199
2026-12-02 08:24:46 UTC  CROP  P16 P16_c01.jpg scan_box=592,558,721,638 size=700x434
2026-12-02 08:24:46 UTC  CROP  P17 P17_c01.jpg scan_box=1137,574,1640,634 size=700x83
2026-12-02 08:24:46 UTC  CROP  P18 P18_c01.jpg scan_box=302,706,819,778 size=700x97
2026-12-02 08:24:46 UTC  CROP  P19 P19_c01.jpg scan_box=853,826,1360,905 size=700x109
2026-12-02 08:24:46 UTC  CROP  P20 P20_c01.jpg scan_box=1373,831,1498,910 size=700x442
2026-12-02 08:24:46 UTC  CROP  P21 P21_c01.jpg scan_box=339,1204,837,1270 size=700x93
2026-12-02 08:24:46 UTC  CROP  P22 P22_c01.jpg scan_box=576,1269,655,1329 size=700x532
2026-12-02 08:24:47 UTC  CROP  P23 P23_c01.jpg scan_box=1430,1261,1562,1334 size=700x387
2026-12-02 08:24:47 UTC  CROP  P24 P24_c01.jpg scan_box=972,1330,1209,1407 size=700x227
2026-12-02 08:24:47 UTC  CROP  P27 P27_c01.jpg scan_box=885,1396,962,1473 size=700x700
2026-12-02 08:24:47 UTC  CROP  P29 P29_c01.jpg scan_box=621,1466,887,1547 size=700x213
2026-12-02 08:24:47 UTC  CROP  P30 P30_c01.jpg scan_box=997,1475,1139,1546 size=700x350
2026-12-02 08:24:47 UTC  CROP  P31 P31_c01.jpg scan_box=392,1537,486,1645 size=609x700
2026-12-02 08:24:48 UTC  CROP  P32 P32_c01.jpg scan_box=590,1542,947,1640 size=700x192
2026-12-02 08:24:48 UTC  CROP  P33 P33_c01.jpg scan_box=393,1645,585,1759 size=700x416
2026-12-02 08:24:48 UTC  CROP  P33 P33_c02.jpg scan_box=604,1634,796,1738 size=700x379
2026-12-02 08:24:48 UTC  CROP  P34 P34_c01.jpg scan_box=360,1767,492,1858 size=700x483
2026-12-02 08:24:48 UTC  CROP  P35 P35_c01.jpg scan_box=812,1836,940,1902 size=700x361
2026-12-02 08:24:48 UTC  CROP  P36 P36_c01.jpg scan_box=1007,1829,1125,1908 size=700x469
2026-12-02 08:24:48 UTC  CROP  P37 P37_c01.jpg scan_box=1291,1901,1600,1979 size=700x177
2026-12-02 08:24:49 UTC  CROP  P38 P38_c01.jpg scan_box=1280,2063,1514,2145 size=700x245
2026-12-02 08:24:49 UTC  CROP  P38 P38_c02.jpg scan_box=1515,2063,1638,2142 size=700x450
2026-12-02 08:24:49 UTC  CROP  P39 P39_c01.jpg scan_box=290,3,759,114 size=700x166
2026-12-02 08:24:49 UTC  CROP  P41 P41_c01.jpg scan_box=118,1544,324,2063 size=278x700
2026-12-02 08:24:49 UTC  CROP  P41 P41_c02.jpg scan_box=106,1010,343,1521 size=325x700
2026-12-02 08:26:41 UTC  READINGS  places=35 letters=70 seen_sha256=76cf3a1052d518e73ebe96b82706bde3dd26fb700599e401c45802023cfae7c8
2026-12-02 08:27:46 UTC  CROP  P39 P39_c02.jpg scan_box=644,15,1286,118 size=700x112
2026-12-02 08:27:47 UTC  CROP  P41 P41_c03.jpg scan_box=344,1217,413,1596 size=127x700 on=G05
2026-12-02 08:27:47 UTC  CROP  P41 P41_c04.jpg scan_box=336,1075,395,1329 size=163x700 on=G04
2026-12-02 08:30:22 UTC  APPLY  places=35 changed=4 page_sha256=b841c3bc370869cccd810ef69c6d4a03b6c002e4b7c9cd8095cd14f082f7c4b9 answers_sha256=834b86c90af844b393a77063a6e0fe76a42af26659d62a7543d145c63a85ff59 unknown_commands=0
2026-12-02 08:30:22 UTC  DONE  all conditions hold
2026-12-02 08:53:30 UTC  DONE  all conditions hold
2026-12-02 08:55:36 UTC  DONE  all conditions hold
```
