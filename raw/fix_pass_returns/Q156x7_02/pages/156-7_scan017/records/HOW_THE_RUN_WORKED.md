# How the run worked: Q156x7_02_156-7_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_02_156-7_017

Page: cote 156-7, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 09:04:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 10 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 16 |
| low | 8 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 16 |
| kept, without a close-up | 2 |

Changed without a close-up: P02 (none (G01 x0.90)).

## The log

```
2026-12-03 08:55:48 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=43
2026-12-03 08:57:33 UTC  CROP  P01 P01_c01.jpg scan_box=287,97,471,176 size=700x301
2026-12-03 08:57:33 UTC  CROP  P03 P03_c01.jpg scan_box=1045,179,1172,257 size=700x430
2026-12-03 08:57:33 UTC  CROP  P04 P04_c01.jpg scan_box=1015,265,1268,368 size=700x285
2026-12-03 08:57:33 UTC  CROP  P06 P06_c01.jpg scan_box=478,320,692,421 size=700x330
2026-12-03 08:57:33 UTC  CROP  P11 P11_c01.jpg scan_box=401,440,467,513 size=633x700
2026-12-03 08:57:34 UTC  CROP  P13 P13_c01.jpg scan_box=255,622,607,815 size=700x384
2026-12-03 08:57:34 UTC  CROP  P14 P14_c01.jpg scan_box=588,640,835,766 size=700x357
2026-12-03 08:57:34 UTC  CROP  P15 P15_c01.jpg scan_box=875,645,956,737 size=616x700
2026-12-03 08:57:34 UTC  CROP  P16 P16_c01.jpg scan_box=785,779,1101,875 size=700x213
2026-12-03 08:57:34 UTC  CROP  P19 P19_c01.jpg scan_box=791,866,1298,958 size=700x127
2026-12-03 08:57:35 UTC  CROP  P20 P20_c01.jpg scan_box=1325,856,1483,948 size=700x408
2026-12-03 08:57:35 UTC  CROP  P23 P23_c01.jpg scan_box=1107,1024,1352,1168 size=700x411
2026-12-03 08:57:35 UTC  CROP  P24 P24_c01.jpg scan_box=575,1142,1156,1230 size=700x106
2026-12-03 08:57:35 UTC  CROP  P25 P25_c01.jpg scan_box=625,1187,857,1244 size=700x172
2026-12-03 08:57:35 UTC  CROP  P27 P27_c01.jpg scan_box=803,1436,1074,1522 size=700x222
2026-12-03 08:57:35 UTC  CROP  P28 P28_c01.jpg scan_box=1411,1429,1520,1503 size=700x475
2026-12-03 08:57:35 UTC  CROP  P29 P29_c01.jpg scan_box=283,1616,463,1700 size=700x327
2026-12-03 08:57:36 UTC  CROP  P30 P30_c01.jpg scan_box=955,1599,1066,1671 size=700x454
2026-12-03 08:57:36 UTC  CROP  P31 P31_c01.jpg scan_box=440,1751,678,1845 size=700x276
2026-12-03 08:57:36 UTC  CROP  P32 P32_c01.jpg scan_box=701,1744,894,1841 size=700x352
2026-12-03 08:57:36 UTC  CROP  P33 P33_c01.jpg scan_box=940,1769,1117,1826 size=700x225
2026-12-03 08:57:36 UTC  CROP  P34 P34_c01.jpg scan_box=1334,1708,1499,1816 size=700x458
2026-12-03 08:57:36 UTC  CROP  P35 P35_c01.jpg scan_box=712,1827,949,1890 size=700x186
2026-12-03 08:57:37 UTC  CROP  P36 P36_c01.jpg scan_box=1173,1797,1599,1878 size=700x133
2026-12-03 08:57:37 UTC  CROP  P37 P37_c01.jpg scan_box=523,1973,650,2050 size=700x424
2026-12-03 08:57:37 UTC  CROP  P38 P38_c01.jpg scan_box=972,1963,1042,2024 size=700x610
2026-12-03 08:57:37 UTC  CROP  P39 P39_c01.jpg scan_box=1234,1945,1392,2015 size=700x310
2026-12-03 08:57:37 UTC  CROP  P40 P40_c01.jpg scan_box=1404,1934,1553,2018 size=700x395
2026-12-03 08:57:37 UTC  CROP  P41 P41_c01.jpg scan_box=255,2048,613,2139 size=700x178
2026-12-03 08:57:38 UTC  CROP  P42 P42_c01.jpg scan_box=655,2029,845,2120 size=700x335
2026-12-03 08:57:38 UTC  CROP  P43 P43_c01.jpg scan_box=1032,2020,1241,2092 size=700x241
2026-12-03 08:57:38 UTC  CROP  P44 P44_c01.jpg scan_box=17,295,239,607 size=498x700 on=G01
2026-12-03 08:57:38 UTC  CROP  P45 P45_c01.jpg scan_box=7,774,383,1317 size=485x700 on=page.jpg
2026-12-03 08:57:38 UTC  CROP  P45 P45_c02.jpg scan_box=0,1201,403,1609 size=691x700 on=page.jpg
2026-12-03 09:00:20 UTC  READINGS  places=36 letters=66 seen_sha256=b53f684dbeffd0676d9dc09fddaf094533df26cca57b6bfb9e4482d755273b4c
2026-12-03 09:01:55 UTC  CROP  P44 P44_c02.jpg scan_box=110,288,250,481 size=508x700 on=G01
2026-12-03 09:01:55 UTC  CROP  P45 P45_c03.jpg scan_box=0,902,363,1309 size=624x700 on=page.jpg
2026-12-03 09:01:55 UTC  CROP  X01 X01_c01.jpg scan_box=835,524,1137,592 size=700x158 on=G02
2026-12-03 09:04:57 UTC  APPLY  places=36 changed=19 page_sha256=f0d84ae78f2098cfca35db478c055eb3af771f47869bb8e40cda4f68aa542f5a answers_sha256=fd39015cba78c8dc45fbafe69c44e1b38f9f4982e12863b9098612c3f2535915 unknown_commands=0
2026-12-03 09:04:57 UTC  DONE  all conditions hold
```
