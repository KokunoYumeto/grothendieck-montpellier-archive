# How the run worked: P70_01_70_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_01_70_053

Page: cote 70, scan 53. Written by tools/done.py from out/progress.log, 2026-12-01 18:40:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 18:35:14 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=28
2026-12-01 18:36:06 UTC  CROP  P01 P01_c01.jpg scan_box=456,95,641,149 size=700x204
2026-12-01 18:36:07 UTC  CROP  P02 P02_c01.jpg scan_box=633,24,871,86 size=700x182
2026-12-01 18:36:07 UTC  CROP  P06 P06_c01.jpg scan_box=923,193,1028,295 size=700x680
2026-12-01 18:36:08 UTC  CROP  P08 P08_c01.jpg scan_box=255,348,525,444 size=700x249
2026-12-01 18:36:09 UTC  CROP  P11 P11_c01.jpg scan_box=1034,493,1244,565 size=700x240
2026-12-01 18:36:09 UTC  CROP  P13 P13_c01.jpg scan_box=264,579,409,665 size=700x415
2026-12-01 18:36:10 UTC  CROP  P16 P16_c01.jpg scan_box=558,675,671,794 size=665x700
2026-12-01 18:36:11 UTC  CROP  P17 P17_c01.jpg scan_box=445,836,853,912 size=700x130
2026-12-01 18:36:11 UTC  CROP  P17 P17_c02.jpg scan_box=442,901,859,1000 size=700x166
2026-12-01 18:36:12 UTC  CROP  P17 P17_c03.jpg scan_box=907,832,1240,973 size=700x296
2026-12-01 18:36:12 UTC  CROP  P17 P17_c04.jpg scan_box=1229,874,1644,1032 size=700x267
2026-12-01 18:36:13 UTC  CROP  P18 P18_c01.jpg scan_box=268,1028,471,1101 size=700x252
2026-12-01 18:36:13 UTC  CROP  P19 P19_c01.jpg scan_box=465,1071,779,1169 size=700x218
2026-12-01 18:36:14 UTC  CROP  P19 P19_c02.jpg scan_box=465,1160,912,1259 size=700x155
2026-12-01 18:36:15 UTC  CROP  P19 P19_c03.jpg scan_box=1024,1082,1426,1259 size=700x308
2026-12-01 18:36:16 UTC  CROP  P22 P22_c01.jpg scan_box=246,1620,317,1679 size=700x582
2026-12-01 18:36:17 UTC  CROP  P23 P23_c01.jpg scan_box=535,1484,595,1540 size=700x653
2026-12-01 18:36:18 UTC  CROP  P24 P24_c01.jpg scan_box=510,1691,593,1756 size=700x548
2026-12-01 18:36:19 UTC  CROP  P25 P25_c01.jpg scan_box=315,1274,374,1337 size=656x700 on=G03
2026-12-01 18:36:19 UTC  CROP  P26 P26_c01.jpg scan_box=246,1850,312,1937 size=531x700
2026-12-01 18:36:20 UTC  CROP  P27 P27_c01.jpg scan_box=382,1519,449,1571 size=700x543
2026-12-01 18:36:21 UTC  CROP  P28 P28_c01.jpg scan_box=363,1656,429,1715 size=700x626
2026-12-01 18:36:22 UTC  CROP  P29 P29_c01.jpg scan_box=263,1434,335,1484 size=700x486 on=G03
2026-12-01 18:36:23 UTC  CROP  P30 P30_c01.jpg scan_box=587,1590,655,1650 size=700x618
2026-12-01 18:36:24 UTC  CROP  P31 P31_c01.jpg scan_box=464,1571,540,1655 size=633x700
2026-12-01 18:36:25 UTC  CROP  P32 P32_c01.jpg scan_box=315,1475,431,1547 size=700x434 on=page.jpg
2026-12-01 18:36:26 UTC  CROP  P33 P33_c01.jpg scan_box=321,1722,412,1811 size=700x685
2026-12-01 18:36:27 UTC  CROP  P34 P34_c01.jpg scan_box=665,1492,739,1584 size=563x700
2026-12-01 18:36:27 UTC  CROP  P35 P35_c01.jpg scan_box=789,1607,1185,1758 size=700x267
2026-12-01 18:36:28 UTC  CROP  P36 P36_c01.jpg scan_box=652,1931,938,2049 size=700x289
2026-12-01 18:36:29 UTC  CROP  P37 P37_c01.jpg scan_box=1307,1916,1416,2045 size=591x700
2026-12-01 18:36:30 UTC  CROP  P39 P39_c01.jpg scan_box=1214,2097,1321,2175 size=700x510
2026-12-01 18:36:31 UTC  CROP  P41 P41_c01.jpg scan_box=332,2207,919,2327 size=700x143
2026-12-01 18:36:32 UTC  CROP  P41 P41_c02.jpg scan_box=1146,2215,1590,2344 size=700x203
2026-12-01 18:37:49 UTC  READINGS  places=28 letters=55 seen_sha256=eaa234b51f57439104a8ce45e04f4f2f86099c3c496c1ec6a8ccfcecec3d009b
2026-12-01 18:40:36 UTC  APPLY-STOPPED  row P41: confidence is ''; write high, medium or low.
2026-12-01 18:40:44 UTC  APPLY  places=28 changed=10 page_sha256=a48c5e683abb3bec1adfbc60287d2af034ef87d84d2a1aa5523216364a040b15 answers_sha256=7d89748253db185bc34e630cd96efd6b007dfd874170a086b04b54fd06b82eef unknown_commands=0
2026-12-01 18:40:44 UTC  DONE  all conditions hold
```
