# How the run worked: FIXA13_43_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA13_43_155

Page: cote 43, scan 155. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:55:39 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=28
2026-12-01 10:56:03 UTC  CROP  P01 P01_c01.jpg scan_box=929,97,1182,167 size=700x194
2026-12-01 10:56:03 UTC  CROP  P02 P02_c01.jpg scan_box=539,426,782,511 size=700x245
2026-12-01 10:56:04 UTC  CROP  P02 P02_c02.jpg scan_box=894,428,1194,524 size=700x224
2026-12-01 10:56:04 UTC  CROP  P02 P02_c03.jpg scan_box=1246,436,1445,524 size=700x310
2026-12-01 10:56:05 UTC  CROP  P03 P03_c01.jpg scan_box=845,503,1006,613 size=700x478
2026-12-01 10:56:05 UTC  CROP  P04 P04_c01.jpg scan_box=1505,515,1668,606 size=700x391
2026-12-01 10:56:05 UTC  CROP  P05 P05_c01.jpg scan_box=501,777,722,863 size=700x272
2026-12-01 10:56:06 UTC  CROP  P06 P06_c01.jpg scan_box=1041,768,1144,881 size=638x700
2026-12-01 10:56:06 UTC  CROP  P07 P07_c01.jpg scan_box=1315,768,1534,882 size=700x364
2026-12-01 10:56:18 UTC  CROP  P08 P08_c01.jpg scan_box=1091,905,1252,995 size=700x391
2026-12-01 10:56:18 UTC  CROP  P08 P08_c02.jpg scan_box=1245,911,1322,976 size=700x591
2026-12-01 10:56:18 UTC  CROP  P08 P08_c03.jpg scan_box=1336,900,1537,1000 size=700x348
2026-12-01 10:56:19 UTC  CROP  P09 P09_c01.jpg scan_box=373,1019,549,1101 size=700x326
2026-12-01 10:56:19 UTC  CROP  P10 P10_c01.jpg scan_box=733,1029,1081,1090 size=700x123
2026-12-01 10:56:19 UTC  CROP  P11 P11_c01.jpg scan_box=1457,1027,1598,1104 size=700x382
2026-12-01 10:56:20 UTC  CROP  P12 P12_c01.jpg scan_box=1147,1110,1454,1225 size=700x262
2026-12-01 10:56:20 UTC  CROP  P13 P13_c01.jpg scan_box=889,1265,967,1362 size=563x700
2026-12-01 10:56:21 UTC  CROP  P14 P14_c01.jpg scan_box=1175,1260,1449,1327 size=700x171
2026-12-01 10:56:21 UTC  CROP  P15 P15_c01.jpg scan_box=38,1265,1230,1379 size=700x67 on=page.jpg
2026-12-01 10:56:36 UTC  CROP  P15 P15_c02.jpg scan_box=1416,1261,1664,1357 size=700x271 on=page.jpg
2026-12-01 10:56:36 UTC  CROP  P16 P16_c01.jpg scan_box=391,1341,1293,1488 size=700x114
2026-12-01 10:56:37 UTC  CROP  P17 P17_c01.jpg scan_box=992,1509,1100,1622 size=669x700
2026-12-01 10:56:37 UTC  CROP  P18 P18_c01.jpg scan_box=1225,1513,1320,1622 size=610x700
2026-12-01 10:56:37 UTC  CROP  P19 P19_c01.jpg scan_box=801,1644,1019,1708 size=700x206
2026-12-01 10:56:38 UTC  CROP  P20 P20_c01.jpg scan_box=1048,1636,1248,1717 size=700x284
2026-12-01 10:56:38 UTC  CROP  P21 P21_c01.jpg scan_box=1265,1654,1567,1732 size=700x181
2026-12-01 10:56:38 UTC  CROP  P22 P22_c01.jpg scan_box=406,1702,808,1767 size=700x113
2026-12-01 10:56:39 UTC  CROP  P22 P22_c02.jpg scan_box=406,1750,560,1814 size=700x291
2026-12-01 10:56:39 UTC  CROP  P22 P22_c03.jpg scan_box=816,1696,1594,1769 size=700x66
2026-12-01 10:56:55 UTC  CROP  P23 P23_c01.jpg scan_box=1340,1859,1441,1928 size=700x478
2026-12-01 10:56:56 UTC  CROP  P24 P24_c01.jpg scan_box=400,1964,690,2042 size=700x188
2026-12-01 10:56:56 UTC  CROP  P25 P25_c01.jpg scan_box=932,1933,1569,2012 size=700x87
2026-12-01 10:56:56 UTC  CROP  P26 P26_c01.jpg scan_box=664,2030,743,2130 size=553x700
2026-12-01 10:56:57 UTC  CROP  P27 P27_c01.jpg scan_box=797,2032,918,2112 size=700x463
2026-12-01 10:56:57 UTC  CROP  P28 P28_c01.jpg scan_box=929,2031,1331,2114 size=700x145
2026-12-01 10:56:58 UTC  CROP  P29 P29_c01.jpg scan_box=83,1587,379,1733 size=700x345 on=G04
2026-12-01 10:56:58 UTC  CROP  P29 P29_c02.jpg scan_box=84,1708,380,1920 size=700x501 on=G04
2026-12-01 10:56:58 UTC  CROP  P19 P19_c02.jpg scan_box=968,1647,1092,1714 size=700x378
2026-12-01 10:56:59 UTC  CROP  P22 P22_c04.jpg scan_box=1044,1712,1310,1766 size=700x142
2026-12-01 10:57:52 UTC  READINGS  places=29 letters=47 seen_sha256=b03494cb869c35696845c0eabc6969ebb199f2c36fbb4d7871bb2eb39426da35
2026-12-01 10:58:09 UTC  CROP  P07 P07_c02.jpg scan_box=1306,776,1406,875 size=700x693
2026-12-01 10:58:10 UTC  CROP  P12 P12_c02.jpg scan_box=1218,1116,1333,1203 size=700x530
2026-12-01 10:58:10 UTC  CROP  P19 P19_c03.jpg scan_box=277,1630,1394,1715 size=700x53 on=page.jpg
2026-12-01 10:58:11 UTC  CROP  P22 P22_c05.jpg scan_box=687,1704,813,1764 size=700x333
2026-12-01 10:58:11 UTC  CROP  P25 P25_c02.jpg scan_box=1043,1937,1128,2007 size=700x576
2026-12-01 10:58:12 UTC  CROP  P28 P28_c02.jpg scan_box=936,2025,1026,2104 size=700x614
2026-12-01 10:58:12 UTC  CROP  P28 P28_c03.jpg scan_box=1028,2023,1275,2092 size=700x196
2026-12-01 10:58:12 UTC  CROP  P24 P24_c02.jpg scan_box=404,1965,678,2036 size=700x181
2026-12-01 10:58:59 UTC  APPLY  places=29 changed=9 page_sha256=3988e6b21a429c691e60642d74701233674bfdc6ce81b7dfea0b30475e015072 answers_sha256=a06c6d15211910dbbc2af9dfd88efb6dbc452b0722be28d6377ae6a217932c62 unknown_commands=0
2026-12-01 10:59:21 UTC  DONE  all conditions hold
2026-12-01 11:25:41 UTC  DONE  all conditions hold
```
