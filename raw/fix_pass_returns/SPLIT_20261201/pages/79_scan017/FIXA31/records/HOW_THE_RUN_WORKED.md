# How the run worked: FIXA31_79_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA31_79_017

Page: cote 79, scan 17. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:12:53 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-01 15:13:20 UTC  CROP  P01 P01_c01.jpg scan_box=551,141,798,230 size=700x252
2026-12-01 15:13:20 UTC  CROP  P01 P01_c02.jpg scan_box=812,148,1127,275 size=700x282
2026-12-01 15:13:20 UTC  CROP  P03 P03_c01.jpg scan_box=529,581,797,666 size=700x222
2026-12-01 15:13:20 UTC  CROP  P03 P03_c02.jpg scan_box=909,549,1279,682 size=700x252
2026-12-01 15:13:20 UTC  CROP  P04 P04_c01.jpg scan_box=908,691,1057,799 size=700x507
2026-12-01 15:13:20 UTC  CROP  P05 P05_c01.jpg scan_box=482,774,851,886 size=700x212
2026-12-01 15:13:20 UTC  CROP  P06 P06_c01.jpg scan_box=870,806,996,900 size=700x522
2026-12-01 15:13:21 UTC  CROP  P08 P08_c01.jpg scan_box=503,1239,761,1350 size=700x301
2026-12-01 15:13:21 UTC  CROP  P09 P09_c01.jpg scan_box=1010,1199,1115,1282 size=700x553
2026-12-01 15:13:21 UTC  CROP  P10 P10_c01.jpg scan_box=1008,1347,1197,1461 size=700x422
2026-12-01 15:13:21 UTC  CROP  P10 P10_c02.jpg scan_box=490,1380,800,1502 size=700x275
2026-12-01 15:13:21 UTC  CROP  P10 P10_c03.jpg scan_box=1174,1337,1486,1456 size=700x267
2026-12-01 15:13:21 UTC  CROP  P11 P11_c01.jpg scan_box=1260,1462,1484,1548 size=700x269
2026-12-01 15:13:21 UTC  CROP  P13 P13_c01.jpg scan_box=1342,1672,1557,1764 size=700x300
2026-12-01 15:13:21 UTC  CROP  P14 P14_c01.jpg scan_box=253,1991,378,2098 size=700x599
2026-12-01 15:13:21 UTC  CROP  P15 P15_c01.jpg scan_box=823,1940,966,2031 size=700x445
2026-12-01 15:13:21 UTC  CROP  P16 P16_c01.jpg scan_box=472,2100,546,2169 size=700x653
2026-12-01 15:13:21 UTC  CROP  P16 P16_c02.jpg scan_box=253,2230,397,2306 size=700x369
2026-12-01 15:13:21 UTC  CROP  P17 P17_c01.jpg scan_box=587,2137,845,2245 size=700x293
2026-12-01 15:13:21 UTC  CROP  P17 P17_c02.jpg scan_box=810,2114,1166,2236 size=700x240
2026-12-01 15:13:21 UTC  CROP  P17 P17_c03.jpg scan_box=1157,2104,1645,2221 size=700x168
2026-12-01 15:13:51 UTC  READINGS  places=14 letters=24 seen_sha256=b0e71fade4f55e4e1df11eae62be5e76799a212a87825b38d6af834b6d4a5e78
2026-12-01 15:14:15 UTC  CROP  P05 P05_c02.jpg scan_box=544,795,607,856 size=700x678
2026-12-01 15:14:16 UTC  CROP  P05 P05_c03.jpg scan_box=1349,1697,1417,1750 size=700x546 on=G03
2026-12-01 15:14:16 UTC  CROP  P06 P06_c02.jpg scan_box=905,816,982,886 size=700x636
2026-12-01 15:14:16 UTC  CROP  P10 P10_c04.jpg scan_box=1027,1364,1103,1409 size=700x414
2026-12-01 15:14:16 UTC  CROP  P11 P11_c02.jpg scan_box=1415,1452,1492,1523 size=700x645
2026-12-01 15:14:17 UTC  CROP  P16 P16_c03.jpg scan_box=248,2137,399,2230 size=700x431
2026-12-01 15:14:17 UTC  CROP  P17 P17_c04.jpg scan_box=252,2248,894,2345 size=700x106
2026-12-01 15:14:17 UTC  CROP  P17 P17_c05.jpg scan_box=1107,2093,1442,2182 size=700x186
2026-12-01 15:14:17 UTC  CROP  P14 P14_c02.jpg scan_box=263,1997,331,2082 size=560x700
2026-12-01 15:15:47 UTC  APPLY  places=14 changed=6 page_sha256=a1cd4e2b04ce15908a9157025644c88652875f64025ce520d06237356d201da5 answers_sha256=b4ba294e78d76e6a41a77200d2f5f89b43187de22d9999ce8ab9f8f42ba41f97 unknown_commands=0
2026-12-01 15:15:49 UTC  DONE  all conditions hold
2026-12-01 15:33:42 UTC  DONE  all conditions hold
```
