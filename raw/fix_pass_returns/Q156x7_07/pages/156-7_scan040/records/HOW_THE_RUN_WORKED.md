# How the run worked: Q156x7_07_156-7_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_07_156-7_040

Page: cote 156-7, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 11:52:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 18 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 3 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: P05 (none (G01 x1.00)), P18 (none (G03 x1.00)), P20 (none (G03 x1.00)).

## The log

```
2026-12-03 11:45:52 UTC  PLACES  places=28 pictures=7 his=0 placed_by_map=28
2026-12-03 11:47:17 UTC  CROP  P01 P01_c01.jpg scan_box=899,187,975,250 size=700x580
2026-12-03 11:47:17 UTC  CROP  P03 P03_c01.jpg scan_box=778,330,963,412 size=700x310
2026-12-03 11:47:17 UTC  CROP  P04 P04_c01.jpg scan_box=1367,332,1505,410 size=700x396
2026-12-03 11:47:17 UTC  CROP  P06 P06_c01.jpg scan_box=230,565,488,651 size=700x233
2026-12-03 11:47:17 UTC  CROP  P07 P07_c01.jpg scan_box=533,567,648,639 size=700x438
2026-12-03 11:47:17 UTC  CROP  P08 P08_c01.jpg scan_box=1439,533,1655,634 size=700x327
2026-12-03 11:47:18 UTC  CROP  P09 P09_c01.jpg scan_box=493,650,682,729 size=700x293
2026-12-03 11:47:18 UTC  CROP  P10 P10_c01.jpg scan_box=753,648,829,713 size=700x599
2026-12-03 11:47:18 UTC  CROP  P13 P13_c01.jpg scan_box=664,796,772,866 size=700x454
2026-12-03 11:47:18 UTC  CROP  P15 P15_c01.jpg scan_box=1116,848,1445,924 size=700x162
2026-12-03 11:47:18 UTC  CROP  P16 P16_c01.jpg scan_box=795,920,886,994 size=700x569
2026-12-03 11:47:19 UTC  CROP  P17 P17_c01.jpg scan_box=1175,930,1353,998 size=700x267
2026-12-03 11:47:19 UTC  CROP  P19 P19_c01.jpg scan_box=1254,1000,1341,1053 size=700x426
2026-12-03 11:47:19 UTC  CROP  P21 P21_c01.jpg scan_box=1483,1062,1626,1134 size=700x352
2026-12-03 11:47:19 UTC  CROP  P22 P22_c01.jpg scan_box=685,1275,931,1353 size=700x222
2026-12-03 11:47:19 UTC  CROP  P22 P22_c02.jpg scan_box=1075,1272,1330,1366 size=700x258
2026-12-03 11:47:19 UTC  CROP  P23 P23_c01.jpg scan_box=446,1451,654,1513 size=700x209
2026-12-03 11:47:20 UTC  CROP  P23 P23_c02.jpg scan_box=707,1434,1159,1523 size=700x138
2026-12-03 11:47:20 UTC  CROP  P24 P24_c01.jpg scan_box=697,1587,787,1671 size=700x653
2026-12-03 11:47:20 UTC  CROP  P25 P25_c01.jpg scan_box=515,1742,750,1819 size=700x229
2026-12-03 11:47:20 UTC  CROP  P26 P26_c01.jpg scan_box=337,1834,541,1909 size=700x257
2026-12-03 11:47:20 UTC  CROP  P27 P27_c01.jpg scan_box=564,2014,839,2108 size=700x239
2026-12-03 11:47:20 UTC  CROP  P27 P27_c02.jpg scan_box=1107,1992,1265,2088 size=700x425
2026-12-03 11:47:21 UTC  CROP  P31 P31_c01.jpg scan_box=35,1532,321,1741 size=700x512
2026-12-03 11:47:21 UTC  CROP  P32 P32_c01.jpg scan_box=15,1548,327,1814 size=700x597
2026-12-03 11:47:21 UTC  CROP  P34 P34_c01.jpg scan_box=183,1971,347,2120 size=700x636
2026-12-03 11:48:05 UTC  CROP  P31 P31_c02.jpg scan_box=1565,1241,1666,1518 size=255x700 on=G04
2026-12-03 11:48:05 UTC  CROP  P22 P22_c03.jpg scan_box=642,1342,942,1449 size=700x250
2026-12-03 11:48:05 UTC  CROP  P23 P23_c03.jpg scan_box=765,1515,1171,1596 size=700x140
2026-12-03 11:48:05 UTC  CROP  P34 P34_c02.jpg scan_box=13,1813,415,2237 size=664x700
2026-12-03 11:48:05 UTC  CROP  P25 P25_c02.jpg scan_box=1297,1655,1527,1744 size=700x271
2026-12-03 11:49:43 UTC  READINGS  places=28 letters=52 seen_sha256=38f210489d5d63e7127717e635cf669ae35b326b3b28c0f119bb201760e7a062
2026-12-03 11:52:47 UTC  APPLY  places=28 changed=14 page_sha256=f1e04b69396bcd97ea8aa6383c200a2b07c3a7b23023cedfacdf2db695976db7 answers_sha256=8c65c3c5e9c63789d9cb9d171c8f159f40e3af2d4cf6445d8a58256157384f9a unknown_commands=0
2026-12-03 11:52:47 UTC  DONE  all conditions hold
```
