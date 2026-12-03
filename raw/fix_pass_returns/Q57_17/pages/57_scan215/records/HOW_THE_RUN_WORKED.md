# How the run worked: Q57_17_57_215

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_17_57_215

Page: cote 57, scan 215. Written by tools/done.py from out/progress.log, 2026-12-03 15:03:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 8 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:57:04 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=36
2026-12-03 14:58:51 UTC  CROP  P01 P01_c01.jpg scan_box=163,44,338,123 size=700x316
2026-12-03 14:58:51 UTC  CROP  P02 P02_c01.jpg scan_box=545,51,663,135 size=700x498
2026-12-03 14:58:52 UTC  CROP  P05 P05_c01.jpg scan_box=1369,152,1528,232 size=700x352
2026-12-03 14:58:52 UTC  CROP  P06 P06_c01.jpg scan_box=1286,253,1433,325 size=700x343
2026-12-03 14:58:52 UTC  CROP  P07 P07_c01.jpg scan_box=342,335,534,429 size=700x343
2026-12-03 14:58:52 UTC  CROP  P08 P08_c01.jpg scan_box=1012,334,1165,427 size=700x425
2026-12-03 14:58:52 UTC  CROP  P10 P10_c01.jpg scan_box=861,456,1165,536 size=700x184
2026-12-03 14:58:53 UTC  CROP  P11 P11_c01.jpg scan_box=335,555,643,642 size=700x198
2026-12-03 14:58:53 UTC  CROP  P11 P11_c02.jpg scan_box=845,542,1014,634 size=700x381
2026-12-03 14:58:53 UTC  CROP  P12 P12_c01.jpg scan_box=693,669,980,766 size=700x237
2026-12-03 14:58:53 UTC  CROP  P13 P13_c01.jpg scan_box=1319,651,1608,750 size=700x240
2026-12-03 14:58:53 UTC  CROP  P14 P14_c01.jpg scan_box=814,894,1098,994 size=700x246
2026-12-03 14:58:54 UTC  CROP  P17 P17_c01.jpg scan_box=1476,976,1625,1057 size=700x381
2026-12-03 14:58:54 UTC  CROP  P19 P19_c01.jpg scan_box=1580,983,1726,1044 size=700x292 on=G03
2026-12-03 14:58:54 UTC  CROP  P20 P20_c01.jpg scan_box=923,1047,1004,1088 size=700x354
2026-12-03 14:58:54 UTC  CROP  P21 P21_c01.jpg scan_box=1004,1041,1179,1084 size=700x172
2026-12-03 14:58:54 UTC  CROP  P22 P22_c01.jpg scan_box=1200,1042,1295,1084 size=700x309
2026-12-03 14:58:55 UTC  CROP  P23 P23_c01.jpg scan_box=1359,1028,1591,1082 size=700x163
2026-12-03 14:58:55 UTC  CROP  P24 P24_c01.jpg scan_box=1587,1024,1742,1122 size=700x443
2026-12-03 14:58:55 UTC  CROP  P25 P25_c01.jpg scan_box=373,1073,822,1149 size=700x118
2026-12-03 14:58:55 UTC  CROP  P26 P26_c01.jpg scan_box=761,1166,1014,1255 size=700x246
2026-12-03 14:58:56 UTC  CROP  P26 P26_c02.jpg scan_box=1099,1175,1288,1252 size=700x285
2026-12-03 14:58:56 UTC  CROP  P27 P27_c01.jpg scan_box=532,1289,766,1356 size=700x200
2026-12-03 14:58:56 UTC  CROP  P28 P28_c01.jpg scan_box=1053,1284,1404,1364 size=700x160
2026-12-03 14:58:56 UTC  CROP  P29 P29_c01.jpg scan_box=559,1525,643,1601 size=700x633
2026-12-03 14:58:57 UTC  CROP  P30 P30_c01.jpg scan_box=1064,1487,1257,1556 size=700x250
2026-12-03 14:58:57 UTC  CROP  P31 P31_c01.jpg scan_box=1358,1632,1418,1708 size=553x700
2026-12-03 14:58:57 UTC  CROP  P33 P33_c01.jpg scan_box=412,1767,518,1836 size=700x456
2026-12-03 14:58:57 UTC  CROP  P35 P35_c01.jpg scan_box=558,1831,907,1963 size=700x265
2026-12-03 14:58:58 UTC  CROP  P36 P36_c01.jpg scan_box=667,1976,937,2067 size=700x236
2026-12-03 14:59:42 UTC  CROP  P15 P15_c01.jpg scan_box=166,991,373,1072 size=700x274
2026-12-03 14:59:42 UTC  CROP  P25 P25_c02.jpg scan_box=811,1074,1405,1136 size=700x73
2026-12-03 14:59:42 UTC  CROP  P36 P36_c02.jpg scan_box=1034,1976,1288,2087 size=700x306
2026-12-03 15:00:40 UTC  READINGS  places=29 letters=58 seen_sha256=458307a21353f4285708028fe4b521e1d8aadd742a0370b1519a314dd7c327f9
2026-12-03 15:03:58 UTC  APPLY  places=29 changed=9 page_sha256=d6dae0b0d32ba791ed0cf37cb12daefd8c668460cc566f48c11fdf79ae2d4745 answers_sha256=c4110fb2d101dd9207297acf318e599b9d91dbe0f8c0a8db1bbaa86ff523791a unknown_commands=0
2026-12-03 15:03:58 UTC  DONE  all conditions hold
```
