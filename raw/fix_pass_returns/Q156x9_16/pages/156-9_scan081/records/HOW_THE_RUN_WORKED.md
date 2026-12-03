# How the run worked: Q156x9_16_156-9_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_16_156-9_081

Page: cote 156-9, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:16:03 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=25
2026-12-03 12:17:34 UTC  CROP  P02 P02_c01.jpg scan_box=1120,315,1544,419 size=700x172
2026-12-03 12:17:34 UTC  CROP  P03 P03_c01.jpg scan_box=738,400,837,508 size=642x700
2026-12-03 12:17:34 UTC  CROP  P04 P04_c01.jpg scan_box=490,498,696,644 size=700x496
2026-12-03 12:17:34 UTC  CROP  P07 P07_c01.jpg scan_box=547,725,996,853 size=700x200
2026-12-03 12:17:34 UTC  CROP  P08 P08_c01.jpg scan_box=732,827,1162,934 size=700x174
2026-12-03 12:17:34 UTC  CROP  P09 P09_c01.jpg scan_box=386,925,622,1037 size=700x332
2026-12-03 12:17:35 UTC  CROP  P10 P10_c01.jpg scan_box=644,936,1062,1037 size=700x169
2026-12-03 12:17:35 UTC  CROP  P11 P11_c01.jpg scan_box=1320,919,1675,1034 size=700x227
2026-12-03 12:17:35 UTC  CROP  P13 P13_c01.jpg scan_box=578,1283,765,1378 size=700x356
2026-12-03 12:17:35 UTC  CROP  P14 P14_c01.jpg scan_box=929,1292,991,1368 size=571x700
2026-12-03 12:17:35 UTC  CROP  P16 P16_c01.jpg scan_box=240,1424,533,1544 size=700x287
2026-12-03 12:17:35 UTC  CROP  P17 P17_c01.jpg scan_box=702,1802,973,1898 size=700x248
2026-12-03 12:17:35 UTC  CROP  P17 P17_c02.jpg scan_box=856,1874,980,1995 size=700x683
2026-12-03 12:17:36 UTC  CROP  P17 P17_c03.jpg scan_box=638,1931,980,2044 size=700x231
2026-12-03 12:17:36 UTC  CROP  P18 P18_c01.jpg scan_box=1140,2063,1241,2147 size=700x582
2026-12-03 12:17:36 UTC  CROP  P19 P19_c01.jpg scan_box=1383,2057,1476,2130 size=700x549
2026-12-03 12:17:36 UTC  CROP  P20 P20_c01.jpg scan_box=620,2128,768,2209 size=700x383
2026-12-03 12:17:36 UTC  CROP  P21 P21_c01.jpg scan_box=390,2252,608,2344 size=700x295
2026-12-03 12:17:36 UTC  CROP  P22 P22_c01.jpg scan_box=719,2242,860,2338 size=700x477
2026-12-03 12:17:36 UTC  CROP  P23 P23_c01.jpg scan_box=983,2246,1079,2317 size=700x518
2026-12-03 12:17:37 UTC  CROP  P24 P24_c01.jpg scan_box=1071,2242,1129,2319 size=527x700
2026-12-03 12:17:37 UTC  CROP  P25 P25_c01.jpg scan_box=1112,2237,1205,2338 size=645x700
2026-12-03 12:21:14 UTC  CROP  P01 P01_c01.jpg scan_box=725,216,1149,333 size=700x193
2026-12-03 12:21:14 UTC  CROP  P17 P17_c04.jpg scan_box=516,1568,574,1636 size=597x700
2026-12-03 12:21:14 UTC  CROP  P13 P13_c02.jpg scan_box=597,1303,751,1374 size=700x323
2026-12-03 12:21:49 UTC  READINGS  places=23 letters=44 seen_sha256=e4b2a0142a760490d30e8ff61c3a1e498c71d59169e5403d7d2af69145368a8f
2026-12-03 12:24:47 UTC  APPLY  places=23 changed=10 page_sha256=4d3a1dfe41d5a14472a3a67af586bb3af1536f0d1a56594c7ec958b737533892 answers_sha256=04deb0de922d53a26aef92c1d1a62104daebe2d17298489624b0412d5aed82b7 unknown_commands=0
2026-12-03 12:24:48 UTC  DONE  all conditions hold
2026-12-03 12:29:51 UTC  DONE  all conditions hold
```
