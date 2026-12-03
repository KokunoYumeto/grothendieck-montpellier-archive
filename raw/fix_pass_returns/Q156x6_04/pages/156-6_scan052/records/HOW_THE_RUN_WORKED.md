# How the run worked: Q156x6_04_156-6_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_04_156-6_052

Page: cote 156-6, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 09:33:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 17 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 15 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 29 |
| medium | 5 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:13:28 UTC  PLACES  places=34 pictures=6 his=17 placed_by_map=36
2026-12-03 09:14:57 UTC  CROP  P01 P01_c01.jpg scan_box=694,87,1085,194 size=700x192
2026-12-03 09:14:58 UTC  CROP  P02 P02_c01.jpg scan_box=432,220,635,320 size=700x345
2026-12-03 09:14:58 UTC  CROP  P03 P03_c01.jpg scan_box=1210,203,1615,285 size=700x142
2026-12-03 09:14:58 UTC  CROP  P06 P06_c01.jpg scan_box=1190,497,1319,609 size=700x608
2026-12-03 09:14:58 UTC  CROP  P07 P07_c01.jpg scan_box=855,605,1203,696 size=700x183
2026-12-03 09:14:58 UTC  CROP  P08 P08_c01.jpg scan_box=353,752,565,828 size=700x251
2026-12-03 09:14:58 UTC  CROP  P09 P09_c01.jpg scan_box=1003,700,1205,768 size=700x236
2026-12-03 09:14:58 UTC  CROP  P10 P10_c01.jpg scan_box=1256,684,1525,766 size=700x213
2026-12-03 09:14:58 UTC  CROP  P11 P11_c01.jpg scan_box=625,930,1061,1025 size=700x153
2026-12-03 09:14:59 UTC  CROP  P12 P12_c01.jpg scan_box=341,1049,654,1132 size=700x186
2026-12-03 09:14:59 UTC  CROP  P13 P13_c01.jpg scan_box=828,999,950,1117 size=700x677
2026-12-03 09:14:59 UTC  CROP  P14 P14_c01.jpg scan_box=494,1100,820,1173 size=700x157
2026-12-03 09:14:59 UTC  CROP  P16 P16_c01.jpg scan_box=350,1255,537,1347 size=700x344
2026-12-03 09:14:59 UTC  CROP  P17 P17_c01.jpg scan_box=654,1224,958,1350 size=700x290
2026-12-03 09:14:59 UTC  CROP  P18 P18_c01.jpg scan_box=1199,1204,1345,1272 size=700x326
2026-12-03 09:14:59 UTC  CROP  P20 P20_c01.jpg scan_box=844,1368,1247,1452 size=700x146
2026-12-03 09:15:56 UTC  CROP  P22 P22_c01.jpg scan_box=844,1463,1287,1551 size=700x139
2026-12-03 09:15:57 UTC  CROP  P23 P23_c01.jpg scan_box=395,1551,837,1653 size=700x162
2026-12-03 09:15:57 UTC  CROP  P24 P24_c01.jpg scan_box=394,1642,477,1715 size=700x616
2026-12-03 09:15:57 UTC  CROP  P26 P26_c01.jpg scan_box=1432,1496,1668,1656 size=700x475 on=page.jpg
2026-12-03 09:15:57 UTC  CROP  P27 P27_c01.jpg scan_box=1041,1658,1371,1735 size=700x163
2026-12-03 09:15:57 UTC  CROP  P28 P28_c01.jpg scan_box=297,1837,433,1893 size=700x288
2026-12-03 09:15:57 UTC  CROP  P29 P29_c01.jpg scan_box=911,1786,1031,1858 size=700x420
2026-12-03 09:15:58 UTC  CROP  P30 P30_c01.jpg scan_box=1337,1768,1578,1847 size=700x229
2026-12-03 09:15:58 UTC  CROP  P31 P31_c01.jpg scan_box=513,1923,744,1995 size=700x218
2026-12-03 09:15:58 UTC  CROP  P32 P32_c01.jpg scan_box=741,1868,1135,1950 size=700x146
2026-12-03 09:15:58 UTC  CROP  P33 P33_c01.jpg scan_box=437,1990,514,2054 size=700x582
2026-12-03 09:15:58 UTC  CROP  P33 P33_c02.jpg scan_box=1358,1927,1619,1995 size=700x182
2026-12-03 09:15:58 UTC  CROP  P34 P34_c01.jpg scan_box=600,2025,924,2084 size=700x127
2026-12-03 09:15:58 UTC  CROP  P35 P35_c01.jpg scan_box=1091,2074,1340,2135 size=700x171
2026-12-03 09:15:59 UTC  CROP  P35 P35_c02.jpg scan_box=603,2091,819,2165 size=700x240
2026-12-03 09:15:59 UTC  CROP  P36 P36_c01.jpg scan_box=518,2150,863,2237 size=700x177
2026-12-03 09:15:59 UTC  CROP  P38 P38_c01.jpg scan_box=1436,1492,1668,1664 size=700x519 on=page.jpg
2026-12-03 09:15:59 UTC  CROP  P40 P40_c01.jpg scan_box=22,2024,365,2323 size=700x610
2026-12-03 09:17:05 UTC  CROP  P05 P05_c01.jpg scan_box=973,409,1210,486 size=700x227
2026-12-03 09:17:05 UTC  CROP  P15 P15_c01.jpg scan_box=1229,1120,1332,1187 size=700x455
2026-12-03 09:17:05 UTC  CROP  P33 P33_c03.jpg scan_box=595,1950,1231,2043 size=700x102
2026-12-03 09:17:05 UTC  CROP  P35 P35_c03.jpg scan_box=277,2101,448,2184 size=700x340
2026-12-03 09:17:05 UTC  CROP  P36 P36_c02.jpg scan_box=600,2147,760,2228 size=700x354
2026-12-03 09:18:15 UTC  READINGS  places=34 letters=66 seen_sha256=93185b829ad15841fd969c4c690f828dc2aa258ff705e8b19db3d19dcb36cf1d
2026-12-03 09:18:47 UTC  CROP  P13 P13_c02.jpg scan_box=867,1003,1168,1115 size=700x260
2026-12-03 09:18:47 UTC  CROP  P38 P38_c02.jpg scan_box=3,1556,307,2000 size=479x700 on=page.jpg
2026-12-03 09:21:10 UTC  CROP  X01 X01_c01.jpg scan_box=842,1467,1076,1550 size=700x248 on=G04
2026-12-03 09:22:47 UTC  APPLY  places=34 changed=19 page_sha256=7dc4aac2dcab527b33b8cf8771c2ecb166d79728d6f704c0e79e5b6cae71f113 answers_sha256=1134a0e4a123bb3b2cc46512d7a03f194326d20f58735de2786d02fbd0daaabf unknown_commands=0
2026-12-03 09:22:47 UTC  DONE  all conditions hold
2026-12-03 09:33:10 UTC  DONE  all conditions hold
```
