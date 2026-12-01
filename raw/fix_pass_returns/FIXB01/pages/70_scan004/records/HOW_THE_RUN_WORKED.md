# How the run worked: FIXB01_70_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB01_70_004

Page: cote 70, scan 4. Written by tools/done.py from out/progress.log, 2026-12-01 11:36:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 10:55:28 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=0
2026-12-01 10:56:20 UTC  CROP  P03 P03_c01.jpg scan_box=583,147,656,219 size=700x690
2026-12-01 10:56:21 UTC  CROP  P05 P05_c01.jpg scan_box=223,244,422,342 size=700x345
2026-12-01 10:56:21 UTC  CROP  P06 P06_c01.jpg scan_box=1386,206,1589,312 size=700x366
2026-12-01 10:56:22 UTC  CROP  P07 P07_c01.jpg scan_box=670,446,916,536 size=700x256
2026-12-01 10:56:22 UTC  CROP  P07 P07_c02.jpg scan_box=928,443,1227,530 size=700x204
2026-12-01 10:56:22 UTC  CROP  P07 P07_c03.jpg scan_box=1047,521,1336,612 size=700x220
2026-12-01 10:56:23 UTC  CROP  P07 P07_c04.jpg scan_box=1420,487,1639,649 size=700x518
2026-12-01 10:56:23 UTC  CROP  P08 P08_c01.jpg scan_box=904,599,1066,687 size=700x380
2026-12-01 10:56:24 UTC  CROP  P09 P09_c01.jpg scan_box=225,723,499,819 size=700x245
2026-12-01 10:56:24 UTC  CROP  P10 P10_c01.jpg scan_box=737,721,870,800 size=700x416
2026-12-01 10:56:25 UTC  CROP  P11 P11_c01.jpg scan_box=1031,708,1367,790 size=700x171
2026-12-01 10:56:25 UTC  CROP  P13 P13_c01.jpg scan_box=454,781,844,887 size=700x190
2026-12-01 10:56:26 UTC  CROP  P14 P14_c01.jpg scan_box=197,944,284,1019 size=700x603
2026-12-01 10:56:26 UTC  CROP  P16 P16_c01.jpg scan_box=1254,986,1650,1108 size=700x216
2026-12-01 10:56:27 UTC  CROP  P17 P17_c01.jpg scan_box=763,1111,856,1196 size=700x640
2026-12-01 10:56:27 UTC  CROP  P18 P18_c01.jpg scan_box=1026,1107,1106,1189 size=683x700
2026-12-01 10:56:42 UTC  CROP  P19 P19_c01.jpg scan_box=368,1352,442,1428 size=682x700
2026-12-01 10:56:43 UTC  CROP  P19 P19_c02.jpg scan_box=652,1351,779,1414 size=700x347
2026-12-01 10:56:43 UTC  CROP  P19 P19_c03.jpg scan_box=372,1459,784,1549 size=700x153
2026-12-01 10:56:44 UTC  CROP  P20 P20_c01.jpg scan_box=622,1660,1014,1780 size=700x214 on=page.jpg
2026-12-01 10:56:44 UTC  CROP  P21 P21_c01.jpg scan_box=871,1933,961,2003 size=700x544 on=G07
2026-12-01 10:56:45 UTC  CROP  P22 P22_c01.jpg scan_box=1365,1995,1486,2089 size=700x544
2026-12-01 10:56:45 UTC  CROP  P23 P23_c01.jpg scan_box=679,2227,899,2297 size=700x223
2026-12-01 10:56:46 UTC  CROP  P23 P23_c02.jpg scan_box=889,2188,975,2273 size=700x692
2026-12-01 10:56:46 UTC  CROP  P24 P24_c01.jpg scan_box=7,910,196,1205 size=448x700 on=page.jpg
2026-12-01 10:56:47 UTC  CROP  P25 P25_c01.jpg scan_box=1109,1353,1620,1541 size=700x258 on=page.jpg
2026-12-01 10:56:47 UTC  CROP  P26 P26_c01.jpg scan_box=7,1724,84,1828 size=518x700 on=page.jpg
2026-12-01 10:56:48 UTC  CROP  P03 P03_c02.jpg scan_box=595,146,664,213 size=700x680
2026-12-01 10:56:48 UTC  CROP  P15 P15_c01.jpg scan_box=1131,1010,1227,1087 size=700x561
2026-12-01 10:56:49 UTC  CROP  P08 P08_c02.jpg scan_box=319,606,858,790 size=700x239 on=page.jpg
2026-12-01 10:57:24 UTC  READINGS  places=26 letters=39 seen_sha256=019d0d137e6c11062ce962920c0a0dc2480ec28580ea6dd09d4da05cb12c637c
2026-12-01 10:57:44 UTC  CROP  P08 P08_c03.jpg scan_box=213,595,1059,732 size=700x113
2026-12-01 10:57:44 UTC  CROP  P08 P08_c04.jpg scan_box=1110,599,1411,714 size=700x267
2026-12-01 10:57:45 UTC  CROP  P09 P09_c02.jpg scan_box=1367,635,1526,704 size=700x304
2026-12-01 10:57:45 UTC  CROP  P05 P05_c02.jpg scan_box=1100,137,1407,224 size=700x198
2026-12-01 10:57:46 UTC  CROP  P06 P06_c02.jpg scan_box=1356,191,1660,355 size=700x378 on=page.jpg
2026-12-01 10:57:46 UTC  CROP  P16 P16_c02.jpg scan_box=1264,1017,1349,1103 size=692x700
2026-12-01 10:57:47 UTC  CROP  P26 P26_c02.jpg scan_box=3,1744,88,1824 size=700x659 on=page.jpg
2026-12-01 10:58:55 UTC  APPLY  places=26 changed=6 page_sha256=2b11c78383e7699c294aebddf6988710ecd5503142d484f31ae521ec89df4d3e answers_sha256=7b2a71df6f0e4db7d1cc4cb297661204a958e1a9acc9aa1f373c0590fee27ecd unknown_commands=0
2026-12-01 10:59:14 UTC  DONE  all conditions hold
2026-12-01 11:36:38 UTC  DONE  all conditions hold
```
