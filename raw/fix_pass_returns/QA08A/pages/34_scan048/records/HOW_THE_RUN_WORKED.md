# How the run worked: QA08A_34_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA08A_34_048

Page: cote 34, scan 48. Written by tools/done.py from out/progress.log, 2026-12-01 13:02:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 13 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 12:37:47 UTC  PLACES  places=38 pictures=6 his=0 placed_by_map=0
2026-12-01 12:38:11 UTC  CROP  P03 P03_c01.jpg scan_box=472,98,668,163 size=700x232
2026-12-01 12:38:11 UTC  CROP  P04 P04_c01.jpg scan_box=1389,56,1616,148 size=700x284
2026-12-01 12:38:12 UTC  CROP  P06 P06_c01.jpg scan_box=829,164,948,240 size=700x447
2026-12-01 12:38:12 UTC  CROP  P07 P07_c01.jpg scan_box=1277,180,1472,241 size=700x219
2026-12-01 12:38:13 UTC  CROP  P08 P08_c01.jpg scan_box=549,299,672,379 size=700x455
2026-12-01 12:38:13 UTC  CROP  P10 P10_c01.jpg scan_box=1317,289,1504,365 size=700x284
2026-12-01 12:38:14 UTC  CROP  P11 P11_c01.jpg scan_box=244,395,322,459 size=700x574
2026-12-01 12:38:26 UTC  CROP  P14 P14_c01.jpg scan_box=1019,444,1098,508 size=700x567
2026-12-01 12:38:26 UTC  CROP  P15 P15_c01.jpg scan_box=1416,453,1505,515 size=700x488
2026-12-01 12:38:27 UTC  CROP  P17 P17_c01.jpg scan_box=923,526,1063,584 size=700x290
2026-12-01 12:38:27 UTC  CROP  P18 P18_c01.jpg scan_box=918,591,1053,665 size=700x384
2026-12-01 12:38:28 UTC  CROP  P19 P19_c01.jpg scan_box=1302,577,1403,653 size=700x527
2026-12-01 12:38:28 UTC  CROP  P22 P22_c01.jpg scan_box=804,819,942,913 size=700x477
2026-12-01 12:38:29 UTC  CROP  P24 P24_c01.jpg scan_box=1376,921,1505,1003 size=700x445
2026-12-01 12:38:40 UTC  CROP  P26 P26_c01.jpg scan_box=1274,1006,1572,1072 size=700x155
2026-12-01 12:38:40 UTC  CROP  P29 P29_c01.jpg scan_box=1055,1078,1163,1143 size=700x421
2026-12-01 12:38:41 UTC  CROP  P30 P30_c01.jpg scan_box=1208,1080,1302,1156 size=700x566
2026-12-01 12:38:41 UTC  CROP  P32 P32_c01.jpg scan_box=676,1223,996,1353 size=700x284 on=page.jpg
2026-12-01 12:38:42 UTC  CROP  P33 P33_c01.jpg scan_box=803,1463,1094,1533 size=700x168
2026-12-01 12:38:42 UTC  CROP  P35 P35_c01.jpg scan_box=1312,1466,1418,1540 size=700x489
2026-12-01 12:38:43 UTC  CROP  P38 P38_c01.jpg scan_box=989,1771,1289,1848 size=700x180
2026-12-01 12:38:56 UTC  CROP  P36 P36_c01.jpg scan_box=258,1527,917,1683 size=700x166 on=page.jpg
2026-12-01 12:38:56 UTC  CROP  P36 P36_c02.jpg scan_box=893,1531,1635,1706 size=700x165 on=page.jpg
2026-12-01 12:38:57 UTC  CROP  P36 P36_c03.jpg scan_box=258,1634,958,1794 size=700x160 on=page.jpg
2026-12-01 12:38:57 UTC  CROP  P36 P36_c04.jpg scan_box=950,1630,1651,1782 size=700x152 on=page.jpg
2026-12-01 12:38:58 UTC  CROP  P37 P37_c01.jpg scan_box=840,1774,998,1840 size=700x292
2026-12-01 12:38:58 UTC  CROP  P12 P12_c01.jpg scan_box=319,389,667,459 size=700x141
2026-12-01 12:38:59 UTC  CROP  P32 P32_c02.jpg scan_box=768,1257,821,1311 size=687x700 on=G04
2026-12-01 12:39:18 UTC  CROP  P38 P38_c02.jpg scan_box=1422,1781,1584,1846 size=700x281
2026-12-01 12:39:19 UTC  CROP  P01 P01_c01.jpg scan_box=224,39,489,97 size=700x153
2026-12-01 12:39:19 UTC  CROP  P05 P05_c01.jpg scan_box=581,177,656,233 size=700x523
2026-12-01 12:39:20 UTC  CROP  P16 P16_c01.jpg scan_box=1520,453,1603,536 size=700x700
2026-12-01 12:39:20 UTC  CROP  P28 P28_c01.jpg scan_box=797,1077,935,1153 size=700x386
2026-12-01 12:39:21 UTC  CROP  P31 P31_c01.jpg scan_box=587,1149,900,1214 size=700x145
2026-12-01 12:39:21 UTC  CROP  P25 P25_c01.jpg scan_box=775,997,907,1050 size=700x281 on=G03
2026-12-01 12:39:54 UTC  READINGS  places=38 letters=60 seen_sha256=ed3d20942d760efe7d3eee7ae70de4adbc18d8f9ef2df7f32a1bfdcd5ab40e33
2026-12-01 12:40:19 UTC  CROP  P17 P17_c02.jpg scan_box=685,517,842,583 size=700x294
2026-12-01 12:40:20 UTC  CROP  P34 P34_c01.jpg scan_box=1112,1436,1290,1531 size=700x374
2026-12-01 12:40:20 UTC  CROP  P13 P13_c01.jpg scan_box=856,382,1071,443 size=700x199
2026-12-01 12:40:21 UTC  CROP  P32 P32_c03.jpg scan_box=714,1254,829,1334 size=700x487 on=page.jpg
2026-12-01 12:40:21 UTC  CROP  P03 P03_c02.jpg scan_box=487,117,670,158 size=700x157
2026-12-01 12:40:22 UTC  CROP  P25 P25_c02.jpg scan_box=879,992,1028,1051 size=700x277 on=G03
2026-12-01 12:40:22 UTC  CROP  P36 P36_c05.jpg scan_box=262,1641,586,1718 size=700x166 on=page.jpg
2026-12-01 12:41:28 UTC  APPLY  places=38 changed=11 page_sha256=57b941538d2c549fc421e96bb0a86b4a28158da71031d1f2a619b0b19f1abca3 answers_sha256=98e12ff1169022a2ef58d6f2c8ff8b8beeb6d8919e37adda625fa9f4b08a1bd3 unknown_commands=0
2026-12-01 12:41:36 UTC  APPLY  places=38 changed=11 page_sha256=fb391dcceaefbcb694ed7d4351c73e6b321af8f5d19f3ba26af6a823bf175d26 answers_sha256=10ecc24e057ee5fd96a99ba00e218b221532f1f877ac9cc339fe314c77d0ae57 unknown_commands=0
2026-12-01 12:41:53 UTC  DONE  all conditions hold
2026-12-01 13:02:59 UTC  DONE  all conditions hold
```
