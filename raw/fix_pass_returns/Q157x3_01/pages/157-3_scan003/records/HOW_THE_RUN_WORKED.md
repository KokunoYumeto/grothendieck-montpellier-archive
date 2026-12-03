# How the run worked: Q157x3_01_157-3_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_01_157-3_003

Page: cote 157-3, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:45 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=33
2026-12-03 15:19:21 UTC  CROP  P01 P01_c01.jpg scan_box=162,84,238,161 size=691x700
2026-12-03 15:19:22 UTC  CROP  P02 P02_c01.jpg scan_box=410,92,503,158 size=700x497
2026-12-03 15:19:22 UTC  CROP  P07 P07_c01.jpg scan_box=441,330,838,453 size=700x217
2026-12-03 15:19:23 UTC  CROP  P08 P08_c01.jpg scan_box=1016,336,1248,471 size=700x407
2026-12-03 15:19:24 UTC  CROP  P09 P09_c01.jpg scan_box=234,511,348,568 size=700x350
2026-12-03 15:19:24 UTC  CROP  P10 P10_c01.jpg scan_box=347,494,608,576 size=700x220
2026-12-03 15:19:25 UTC  CROP  P13 P13_c01.jpg scan_box=808,557,1438,743 size=700x207
2026-12-03 15:19:26 UTC  CROP  P14 P14_c01.jpg scan_box=1200,644,1308,693 size=700x318
2026-12-03 15:19:26 UTC  CROP  P15 P15_c01.jpg scan_box=499,735,1297,855 size=700x105
2026-12-03 15:20:04 UTC  CROP  P15 P15_c02.jpg scan_box=507,777,610,863 size=700x584
2026-12-03 15:20:05 UTC  CROP  P13 P13_c02.jpg scan_box=1020,609,1429,686 size=700x132
2026-12-03 15:20:05 UTC  CROP  P16 P16_c01.jpg scan_box=517,858,671,931 size=700x332
2026-12-03 15:20:06 UTC  CROP  P17 P17_c01.jpg scan_box=1286,842,1436,914 size=700x336
2026-12-03 15:20:07 UTC  CROP  P18 P18_c01.jpg scan_box=224,932,544,1049 size=700x256
2026-12-03 15:20:08 UTC  CROP  P19 P19_c01.jpg scan_box=232,976,806,1139 size=700x199
2026-12-03 15:20:08 UTC  CROP  P20 P20_c01.jpg scan_box=784,1005,931,1073 size=700x324
2026-12-03 15:20:09 UTC  CROP  P24 P24_c01.jpg scan_box=225,1291,483,1376 size=700x231
2026-12-03 15:20:10 UTC  CROP  P25 P25_c01.jpg scan_box=1516,1223,1662,1300 size=700x369 on=G04
2026-12-03 15:20:11 UTC  CROP  P27 P27_c01.jpg scan_box=533,1479,991,1723 size=700x373
2026-12-03 15:20:11 UTC  CROP  P27 P27_c02.jpg scan_box=1079,1564,1663,1748 size=700x221
2026-12-03 15:20:12 UTC  CROP  P28 P28_c01.jpg scan_box=347,1754,682,1887 size=700x278
2026-12-03 15:20:13 UTC  CROP  P30 P30_c01.jpg scan_box=1137,1866,1300,1938 size=700x309
2026-12-03 15:20:14 UTC  CROP  P31 P31_c01.jpg scan_box=739,1937,1459,2033 size=700x93
2026-12-03 15:20:14 UTC  CROP  P31 P31_c02.jpg scan_box=1510,1949,1655,2036 size=700x420
2026-12-03 15:20:15 UTC  CROP  P32 P32_c01.jpg scan_box=878,2003,1349,2071 size=700x101
2026-12-03 15:22:34 UTC  READINGS  places=21 letters=21 seen_sha256=afdcbec47cdaacc4327ab0ffb5ecf473d99a0c20b37e7419cf784da2cdc01161
2026-12-03 15:24:58 UTC  CROP  P27 P27_c03.jpg scan_box=1255,1458,1376,1525 size=700x388
2026-12-03 15:26:45 UTC  APPLY  places=21 changed=14 page_sha256=de9812cf96c06d3779af12c04133ac73321c54ded6e8a95a4073305ee0d88d8c answers_sha256=bc86224b2fde307963d6eff14d8750159a77aa79f3d3b5e57cb1af7cd2d5bc61 unknown_commands=0
2026-12-03 15:26:45 UTC  DONE  all conditions hold
```
