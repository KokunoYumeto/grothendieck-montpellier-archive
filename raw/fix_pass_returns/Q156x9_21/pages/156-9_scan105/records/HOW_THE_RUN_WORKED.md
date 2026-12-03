# How the run worked: Q156x9_21_156-9_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_21_156-9_105

Page: cote 156-9, scan 105. Written by tools/done.py from out/progress.log, 2026-12-03 12:12:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 10 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 32 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:58:31 UTC  PLACES  places=36 pictures=4 his=0 placed_by_map=38
2026-12-03 12:00:20 UTC  CROP  P01 P01_c01.jpg scan_box=688,72,788,139 size=700x469
2026-12-03 12:00:20 UTC  CROP  P02 P02_c01.jpg scan_box=846,165,1171,261 size=700x207
2026-12-03 12:00:20 UTC  CROP  P03 P03_c01.jpg scan_box=1368,151,1470,226 size=700x515
2026-12-03 12:00:20 UTC  CROP  P04 P04_c01.jpg scan_box=1387,250,1625,335 size=700x250
2026-12-03 12:00:20 UTC  CROP  P05 P05_c01.jpg scan_box=525,340,928,475 size=700x234
2026-12-03 12:00:20 UTC  CROP  P08 P08_c01.jpg scan_box=501,883,601,971 size=700x616
2026-12-03 12:00:20 UTC  CROP  P08 P08_c02.jpg scan_box=610,851,1091,976 size=700x182
2026-12-03 12:00:21 UTC  CROP  P09 P09_c01.jpg scan_box=434,1084,514,1153 size=700x604
2026-12-03 12:00:21 UTC  CROP  P10 P10_c01.jpg scan_box=515,1060,883,1141 size=700x154
2026-12-03 12:00:21 UTC  CROP  P11 P11_c01.jpg scan_box=1295,1030,1482,1154 size=700x464
2026-12-03 12:00:21 UTC  CROP  P12 P12_c01.jpg scan_box=716,1120,862,1181 size=700x292
2026-12-03 12:00:21 UTC  CROP  P13 P13_c01.jpg scan_box=897,1087,1164,1204 size=700x307
2026-12-03 12:00:21 UTC  CROP  P14 P14_c01.jpg scan_box=1165,1097,1283,1145 size=700x285
2026-12-03 12:00:22 UTC  CROP  P15 P15_c01.jpg scan_box=1345,1063,1670,1171 size=700x233
2026-12-03 12:00:22 UTC  CROP  P16 P16_c01.jpg scan_box=364,1296,448,1370 size=700x617
2026-12-03 12:00:22 UTC  CROP  P17 P17_c01.jpg scan_box=804,1258,877,1338 size=639x700
2026-12-03 12:00:22 UTC  CROP  P18 P18_c01.jpg scan_box=375,1365,455,1436 size=700x621
2026-12-03 12:00:22 UTC  CROP  P19 P19_c01.jpg scan_box=286,1407,516,1465 size=700x177
2026-12-03 12:00:22 UTC  CROP  P19 P19_c02.jpg scan_box=817,1322,1164,1424 size=700x206
2026-12-03 12:00:22 UTC  CROP  P20 P20_c01.jpg scan_box=1207,1330,1339,1402 size=700x382
2026-12-03 12:00:23 UTC  CROP  P21 P21_c01.jpg scan_box=1346,1296,1499,1405 size=700x499
2026-12-03 12:00:23 UTC  CROP  P22 P22_c01.jpg scan_box=389,1438,462,1511 size=700x700
2026-12-03 12:00:23 UTC  CROP  P23 P23_c01.jpg scan_box=418,1505,496,1574 size=700x619
2026-12-03 12:00:23 UTC  CROP  P24 P24_c01.jpg scan_box=868,1476,1025,1549 size=700x325
2026-12-03 12:00:23 UTC  CROP  P25 P25_c01.jpg scan_box=427,1575,516,1673 size=636x700
2026-12-03 12:00:23 UTC  CROP  P26 P26_c01.jpg scan_box=502,1572,762,1683 size=700x299
2026-12-03 12:00:23 UTC  CROP  P27 P27_c01.jpg scan_box=993,1549,1075,1620 size=700x606
2026-12-03 12:00:24 UTC  CROP  P28 P28_c01.jpg scan_box=1069,1532,1354,1615 size=700x204
2026-12-03 12:00:24 UTC  CROP  P29 P29_c01.jpg scan_box=1072,1696,1360,1807 size=700x270
2026-12-03 12:00:24 UTC  CROP  P30 P30_c01.jpg scan_box=298,1923,396,2032 size=629x700
2026-12-03 12:00:24 UTC  CROP  P31 P31_c01.jpg scan_box=723,1865,1133,1972 size=700x183
2026-12-03 12:00:24 UTC  CROP  P31 P31_c02.jpg scan_box=421,1915,677,2001 size=700x235
2026-12-03 12:00:24 UTC  CROP  P33 P33_c01.jpg scan_box=394,2128,485,2205 size=700x592
2026-12-03 12:00:24 UTC  CROP  P34 P34_c01.jpg scan_box=1017,2084,1184,2167 size=700x348
2026-12-03 12:00:25 UTC  CROP  P35 P35_c01.jpg scan_box=404,2179,485,2256 size=700x665
2026-12-03 12:00:25 UTC  CROP  P36 P36_c01.jpg scan_box=1045,2163,1225,2237 size=700x288
2026-12-03 12:00:25 UTC  CROP  P37 P37_c01.jpg scan_box=295,2249,421,2333 size=700x467
2026-12-03 12:00:25 UTC  CROP  P38 P38_c01.jpg scan_box=413,2262,534,2333 size=700x411
2026-12-03 12:00:25 UTC  CROP  P38 P38_c02.jpg scan_box=764,2238,1218,2347 size=700x168
2026-12-03 12:00:25 UTC  CROP  P39 P39_c01.jpg scan_box=49,2093,272,2345 size=619x700 on=G04
2026-12-03 12:00:25 UTC  CROP  X01 X01_c01.jpg scan_box=301,2033,607,2135 size=700x233 on=G04
2026-12-03 12:03:04 UTC  READINGS  places=36 letters=65 seen_sha256=5c6852c1db2346c02b8c77187415311a8eef95aec092e3b04436fe94daecf8c0
2026-12-03 12:04:42 UTC  CROP  P21 P21_c02.jpg scan_box=282,1387,813,1466 size=700x104 on=G03
2026-12-03 12:04:43 UTC  CROP  P39 P39_c02.jpg scan_box=45,2096,297,2342 size=700x683 on=G04
2026-12-03 12:04:43 UTC  CROP  X02 X02_c01.jpg scan_box=861,1388,1035,1473 size=700x342 on=G03
2026-12-03 12:10:15 UTC  CROP  X03 X03_c01.jpg scan_box=280,1446,389,1508 size=700x398 on=G03
2026-12-03 12:12:26 UTC  APPLY  places=36 changed=24 page_sha256=8556f40752d62c702447cfc950f18915d29d8fe3472d58a8cd3bcd508ed34a53 answers_sha256=8f7c7b5f90650016a7fbdf6fb90888a4e2a9476f04cbb2b5bf072e8738b4118f unknown_commands=0
2026-12-03 12:12:26 UTC  DONE  all conditions hold
```
