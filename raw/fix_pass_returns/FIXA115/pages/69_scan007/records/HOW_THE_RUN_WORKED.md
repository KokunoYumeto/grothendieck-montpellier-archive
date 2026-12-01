# How the run worked: FIXA115_69_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA115_69_007

Page: cote 69, scan 7. Written by tools/done.py from out/progress.log, 2026-12-01 15:34:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 51 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 68 |
| steps 3 and 4, cut with crop.py | 15 |
| crops refused (the page's crops used up) | 0 |

## Places

51 places listed.

| by choice | places |
|---|---|
| a letter | 44 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 38 |

| confidence | places |
|---|---|
| high | 39 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:04:34 UTC  PLACES  places=51 pictures=6 his=0 placed_by_map=0
2026-12-01 11:06:22 UTC  CROP  P01 P01_c01.jpg scan_box=1093,56,1479,123 size=700x122
2026-12-01 11:06:22 UTC  CROP  P02 P02_c01.jpg scan_box=1128,234,1446,325 size=700x200
2026-12-01 11:06:22 UTC  CROP  P03 P03_c01.jpg scan_box=1291,498,1398,600 size=700x667
2026-12-01 11:06:22 UTC  CROP  P04 P04_c01.jpg scan_box=41,298,103,369 size=611x700
2026-12-01 11:06:22 UTC  CROP  P05 P05_c01.jpg scan_box=32,358,92,439 size=519x700
2026-12-01 11:06:22 UTC  CROP  P06 P06_c01.jpg scan_box=85,298,129,367 size=446x700
2026-12-01 11:06:23 UTC  CROP  P07 P07_c01.jpg scan_box=83,357,137,439 size=461x700
2026-12-01 11:06:23 UTC  CROP  P08 P08_c01.jpg scan_box=122,353,187,439 size=529x700
2026-12-01 11:06:23 UTC  CROP  P09 P09_c01.jpg scan_box=176,293,233,362 size=578x700
2026-12-01 11:06:23 UTC  CROP  P10 P10_c01.jpg scan_box=175,353,235,441 size=477x700
2026-12-01 11:06:23 UTC  CROP  P11 P11_c01.jpg scan_box=248,350,309,438 size=485x700
2026-12-01 11:06:23 UTC  CROP  P12 P12_c01.jpg scan_box=292,283,339,349 size=498x700
2026-12-01 11:06:23 UTC  CROP  P13 P13_c01.jpg scan_box=301,347,344,438 size=331x700
2026-12-01 11:06:23 UTC  CROP  P14 P14_c01.jpg scan_box=341,282,382,348 size=435x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P15 P15_c01.jpg scan_box=334,345,384,431 size=407x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P16 P16_c01.jpg scan_box=370,280,410,344 size=438x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P17 P17_c01.jpg scan_box=367,346,408,433 size=330x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P18 P18_c01.jpg scan_box=399,318,449,382 size=547x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P19 P19_c01.jpg scan_box=389,372,449,453 size=519x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P20 P20_c01.jpg scan_box=455,317,509,386 size=548x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P21 P21_c01.jpg scan_box=452,372,501,447 size=457x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P23 P23_c01.jpg scan_box=498,371,551,448 size=482x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P24 P24_c01.jpg scan_box=538,311,597,383 size=574x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P26 P26_c01.jpg scan_box=548,369,613,453 size=542x700 on=G01
2026-12-01 11:06:23 UTC  CROP  P28 P28_c01.jpg scan_box=637,626,957,694 size=700x149
2026-12-01 11:06:23 UTC  CROP  P29 P29_c01.jpg scan_box=1373,636,1465,692 size=700x426
2026-12-01 11:06:23 UTC  CROP  P30 P30_c01.jpg scan_box=952,760,1610,836 size=700x81
2026-12-01 11:06:23 UTC  CROP  P31 P31_c01.jpg scan_box=780,834,1104,932 size=700x212
2026-12-01 11:06:23 UTC  CROP  P31 P31_c02.jpg scan_box=1365,849,1619,1008 size=700x438
2026-12-01 11:06:23 UTC  CROP  P34 P34_c01.jpg scan_box=662,1186,977,1273 size=700x193
2026-12-01 11:06:24 UTC  CROP  P34 P34_c02.jpg scan_box=1026,1178,1227,1285 size=700x373
2026-12-01 11:06:24 UTC  CROP  P35 P35_c01.jpg scan_box=701,1289,1108,1377 size=700x151 on=G03
2026-12-01 11:06:24 UTC  CROP  P37 P37_c01.jpg scan_box=160,1653,242,1760 size=536x700
2026-12-01 11:06:24 UTC  CROP  P38 P38_c01.jpg scan_box=142,1611,278,1762 size=630x700
2026-12-01 11:06:24 UTC  CROP  P41 P41_c01.jpg scan_box=129,1778,341,1939 size=700x532
2026-12-01 11:06:24 UTC  CROP  P42 P42_c01.jpg scan_box=134,1785,246,1941 size=503x700
2026-12-01 11:06:24 UTC  CROP  P43 P43_c01.jpg scan_box=232,1882,401,1997 size=700x476
2026-12-01 11:06:24 UTC  CROP  P45 P45_c01.jpg scan_box=547,1798,873,1881 size=700x178
2026-12-01 11:06:24 UTC  CROP  P45 P45_c02.jpg scan_box=917,1794,1215,1877 size=700x195
2026-12-01 11:06:24 UTC  CROP  P45 P45_c03.jpg scan_box=557,1883,880,1947 size=700x139
2026-12-01 11:06:24 UTC  CROP  P45 P45_c04.jpg scan_box=915,1881,1212,1951 size=700x165
2026-12-01 11:06:24 UTC  CROP  P48 P48_c01.jpg scan_box=1433,2004,1539,2100 size=700x634
2026-12-01 11:06:24 UTC  CROP  P49 P49_c01.jpg scan_box=369,2157,866,2278 size=700x170
2026-12-01 11:06:24 UTC  CROP  P49 P49_c02.jpg scan_box=935,2144,1440,2248 size=700x144
2026-12-01 11:06:24 UTC  CROP  P51 P51_c01.jpg scan_box=406,2283,931,2344 size=700x81
2026-12-01 11:06:24 UTC  CROP  P51 P51_c02.jpg scan_box=995,2279,1629,2344 size=700x72
2026-12-01 11:06:53 UTC  CROP  P04 P04_c02.jpg scan_box=63,279,243,451 size=700x669 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P11 P11_c02.jpg scan_box=251,275,407,443 size=650x700 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P18 P18_c02.jpg scan_box=395,223,607,455 size=640x700 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P24 P24_c02.jpg scan_box=614,223,954,463 size=700x494 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P27 P27_c01.jpg scan_box=319,593,563,694 size=700x290
2026-12-01 11:06:53 UTC  CROP  P31 P31_c03.jpg scan_box=1197,805,1632,890 size=700x137 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P32 P32_c01.jpg scan_box=55,750,471,1109 size=700x604 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P33 P33_c01.jpg scan_box=598,1049,1065,1177 size=700x192 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P35 P35_c02.jpg scan_box=570,1408,978,1640 size=700x398 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P35 P35_c03.jpg scan_box=989,1388,1576,1636 size=700x296 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P36 P36_c01.jpg scan_box=63,1452,331,1795 size=547x700 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P37 P37_c02.jpg scan_box=107,1456,283,1564 size=700x430 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P38 P38_c02.jpg scan_box=151,1651,255,1779 size=569x700 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P39 P39_c01.jpg scan_box=51,1456,335,1795 size=586x700 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P40 P40_c01.jpg scan_box=135,1643,483,2015 size=655x700 on=page.jpg
2026-12-01 11:06:54 UTC  CROP  P41 P41_c02.jpg scan_box=191,1647,447,1823 size=700x481 on=page.jpg
2026-12-01 11:06:54 UTC  CROP  P42 P42_c02.jpg scan_box=275,1691,411,1875 size=517x700 on=page.jpg
2026-12-01 11:06:54 UTC  CROP  P43 P43_c02.jpg scan_box=283,1863,403,1983 size=700x700 on=page.jpg
2026-12-01 11:06:54 UTC  CROP  P44 P44_c01.jpg scan_box=1308,1627,1596,1760 size=700x323 on=page.jpg
2026-12-01 11:06:54 UTC  CROP  P46 P46_c01.jpg scan_box=694,1950,766,2027 size=655x700
2026-12-01 11:06:54 UTC  CROP  P47 P47_c01.jpg scan_box=1329,1937,1497,2024 size=700x362
2026-12-01 11:06:54 UTC  CROP  P50 P50_c01.jpg scan_box=836,2250,918,2307 size=700x487
2026-12-01 11:07:57 UTC  READINGS  places=51 letters=93 seen_sha256=1899c29f601a3b2ee27a829694578c1447b69239ffeebfd929a1b1b424d80f10
2026-12-01 11:08:23 UTC  CROP  P18 P18_c03.jpg scan_box=623,304,669,385 size=398x700 on=G01
2026-12-01 11:08:23 UTC  CROP  P19 P19_c02.jpg scan_box=627,374,702,457 size=633x700 on=G01
2026-12-01 11:08:23 UTC  CROP  P20 P20_c02.jpg scan_box=684,301,787,385 size=700x571 on=G01
2026-12-01 11:08:23 UTC  CROP  P21 P21_c02.jpg scan_box=694,369,795,453 size=700x582 on=G01
2026-12-01 11:08:23 UTC  CROP  P23 P23_c02.jpg scan_box=791,365,866,448 size=633x700 on=G01
2026-12-01 11:08:23 UTC  CROP  P24 P24_c03.jpg scan_box=888,309,942,387 size=485x700 on=G01
2026-12-01 11:08:23 UTC  CROP  P26 P26_c02.jpg scan_box=874,367,957,456 size=653x700 on=G01
2026-12-01 11:08:23 UTC  CROP  P02 P02_c02.jpg scan_box=1022,251,1174,316 size=700x299
2026-12-01 11:08:23 UTC  CROP  P02 P02_c03.jpg scan_box=1437,253,1604,342 size=700x373
2026-12-01 11:08:24 UTC  CROP  P29 P29_c02.jpg scan_box=1375,633,1525,691 size=700x271
2026-12-01 11:08:24 UTC  CROP  P33 P33_c02.jpg scan_box=614,1065,1241,1169 size=700x116 on=page.jpg
2026-12-01 11:08:24 UTC  CROP  P35 P35_c04.jpg scan_box=566,1536,962,1644 size=700x191 on=page.jpg
2026-12-01 11:08:24 UTC  CROP  P49 P49_c03.jpg scan_box=937,2159,1150,2254 size=700x312
2026-12-01 11:08:24 UTC  CROP  P51 P51_c03.jpg scan_box=995,2291,1155,2344 size=700x232 on=G06
2026-12-01 11:08:24 UTC  CROP  P51 P51_c04.jpg scan_box=941,2218,1616,2334 size=700x120 on=page.jpg
2026-12-01 11:09:37 UTC  APPLY  places=51 changed=7 page_sha256=a6a4e7c0eacf17c4ad2980ae9c9b5fd1921cb00c7c4092523249fc1fcba223a4 answers_sha256=0e4d2e5292f46a7bb53d1fa4c07b46bbfe7340c76787ec8b7462b27c4b9af36c unknown_commands=0
2026-12-01 15:04:40 UTC  DONE  all conditions hold
2026-12-01 15:34:28 UTC  DONE  all conditions hold
```
