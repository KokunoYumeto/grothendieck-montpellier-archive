# How the run worked: Q156x6_09_156-6_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_09_156-6_077

Page: cote 156-6, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 14:41:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:21:51 UTC  PLACES  places=24 pictures=6 his=4 placed_by_map=36
2026-12-03 14:22:40 UTC  CROP  P01 P01_c01.jpg scan_box=778,10,877,77 size=700x474
2026-12-03 14:22:40 UTC  CROP  P02 P02_c01.jpg scan_box=276,176,562,273 size=700x237
2026-12-03 14:22:40 UTC  CROP  P03 P03_c01.jpg scan_box=907,182,1096,258 size=700x281
2026-12-03 14:22:40 UTC  CROP  P05 P05_c01.jpg scan_box=281,394,560,514 size=700x301
2026-12-03 14:22:41 UTC  CROP  P13 P13_c01.jpg scan_box=895,730,1115,821 size=700x290
2026-12-03 14:22:41 UTC  CROP  P14 P14_c01.jpg scan_box=605,968,894,1073 size=700x254
2026-12-03 14:22:41 UTC  CROP  P15 P15_c01.jpg scan_box=259,1094,507,1167 size=700x206
2026-12-03 14:22:41 UTC  CROP  P16 P16_c01.jpg scan_box=866,1047,1098,1132 size=700x256
2026-12-03 14:22:41 UTC  CROP  P17 P17_c01.jpg scan_box=1454,1030,1518,1098 size=659x700
2026-12-03 14:22:41 UTC  CROP  P18 P18_c01.jpg scan_box=251,1231,594,1362 size=700x267
2026-12-03 14:22:42 UTC  CROP  P19 P19_c01.jpg scan_box=789,1227,1192,1360 size=700x231
2026-12-03 14:22:42 UTC  CROP  P19 P19_c02.jpg scan_box=925,1351,1087,1525 size=652x700
2026-12-03 14:22:42 UTC  CROP  P20 P20_c01.jpg scan_box=432,1511,699,1608 size=700x254
2026-12-03 14:22:42 UTC  CROP  P21 P21_c01.jpg scan_box=913,1509,1171,1583 size=700x201
2026-12-03 14:22:42 UTC  CROP  P22 P22_c01.jpg scan_box=850,1569,1296,1668 size=700x155
2026-12-03 14:22:42 UTC  CROP  P23 P23_c01.jpg scan_box=394,1860,480,1948 size=684x700
2026-12-03 14:22:42 UTC  CROP  P24 P24_c01.jpg scan_box=1116,1791,1211,1883 size=700x678
2026-12-03 14:22:43 UTC  CROP  P26 P26_c01.jpg scan_box=1138,2014,1571,2108 size=700x152
2026-12-03 14:22:43 UTC  CROP  P30 P30_c01.jpg scan_box=332,2266,534,2345 size=700x274
2026-12-03 14:22:43 UTC  CROP  P31 P31_c01.jpg scan_box=762,2225,1006,2298 size=700x209 on=G06
2026-12-03 14:22:43 UTC  CROP  P32 P32_c01.jpg scan_box=503,2287,711,2344 size=700x192
2026-12-03 14:22:43 UTC  CROP  P33 P33_c01.jpg scan_box=725,2284,884,2341 size=700x251
2026-12-03 14:22:43 UTC  CROP  P34 P34_c01.jpg scan_box=1075,2279,1254,2343 size=700x250
2026-12-03 14:22:43 UTC  CROP  P35 P35_c01.jpg scan_box=1274,2277,1444,2340 size=700x259
2026-12-03 14:22:44 UTC  CROP  P36 P36_c01.jpg scan_box=1480,2266,1615,2338 size=700x373
2026-12-03 14:24:30 UTC  CROP  P19 P19_c03.jpg scan_box=1078,1262,1178,1348 size=700x602
2026-12-03 14:24:30 UTC  CROP  P26 P26_c02.jpg scan_box=1148,1980,1572,2108 size=700x211
2026-12-03 14:25:15 UTC  READINGS  places=24 letters=46 seen_sha256=8f770e7570c28aecacd2d41abbb85cb738e84c544ad64ad41b6baffdf99f3901
2026-12-03 14:27:49 UTC  APPLY  places=24 changed=9 page_sha256=60b027f2191a432f810bce32f354bb6df564130596139dded63e30ba0b09625a answers_sha256=2f2a78a2584ec0ef06f325d02e67c75e9ecb5b8e509829e5b93ef3908319f75f unknown_commands=0
2026-12-03 14:27:49 UTC  DONE  all conditions hold
2026-12-03 14:41:12 UTC  DONE  all conditions hold
```
