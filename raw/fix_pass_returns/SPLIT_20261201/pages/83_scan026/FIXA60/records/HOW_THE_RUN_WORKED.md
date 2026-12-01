# How the run worked: FIXA60_83_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA60_83_026

Page: cote 83, scan 26. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 11 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:24:30 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=14
2026-12-01 15:24:49 UTC  CROP  P01 P01_c01.jpg scan_box=1093,60,1231,166 size=700x538
2026-12-01 15:24:49 UTC  CROP  P02 P02_c01.jpg scan_box=441,195,663,277 size=700x259
2026-12-01 15:24:49 UTC  CROP  P03 P03_c01.jpg scan_box=668,319,1031,442 size=700x237
2026-12-01 15:24:49 UTC  CROP  P03 P03_c02.jpg scan_box=1016,331,1229,440 size=700x358
2026-12-01 15:24:49 UTC  CROP  P04 P04_c01.jpg scan_box=517,570,1146,693 size=700x137
2026-12-01 15:24:49 UTC  CROP  P05 P05_c01.jpg scan_box=100,665,644,977 size=700x401
2026-12-01 15:24:49 UTC  CROP  P05 P05_c02.jpg scan_box=620,662,1311,843 size=700x183
2026-12-01 15:24:49 UTC  CROP  P06 P06_c01.jpg scan_box=639,820,1341,935 size=700x115
2026-12-01 15:24:49 UTC  CROP  P06 P06_c02.jpg scan_box=1247,933,1661,1021 size=700x149
2026-12-01 15:24:49 UTC  CROP  P07 P07_c01.jpg scan_box=85,998,638,1224 size=700x286
2026-12-01 15:24:49 UTC  CROP  P07 P07_c02.jpg scan_box=659,1015,903,1179 size=700x470
2026-12-01 15:24:50 UTC  CROP  P08 P08_c01.jpg scan_box=1259,1061,1622,1250 size=700x364
2026-12-01 15:24:50 UTC  CROP  P09 P09_c01.jpg scan_box=1008,1254,1151,1309 size=700x269
2026-12-01 15:24:50 UTC  CROP  P10 P10_c01.jpg scan_box=314,1317,687,1395 size=700x146
2026-12-01 15:24:50 UTC  CROP  P10 P10_c02.jpg scan_box=665,1380,1108,1513 size=700x210
2026-12-01 15:24:50 UTC  CROP  P10 P10_c03.jpg scan_box=707,1607,1131,1782 size=700x289
2026-12-01 15:24:50 UTC  CROP  P11 P11_c01.jpg scan_box=373,1804,1092,1888 size=700x82
2026-12-01 15:24:50 UTC  CROP  P12 P12_c01.jpg scan_box=391,1901,821,1994 size=700x151
2026-12-01 15:24:50 UTC  CROP  P13 P13_c01.jpg scan_box=1179,1872,1547,1982 size=700x209
2026-12-01 15:24:50 UTC  CROP  P14 P14_c01.jpg scan_box=403,2027,1044,2126 size=700x108
2026-12-01 15:24:50 UTC  CROP  P15 P15_c01.jpg scan_box=1384,535,1664,947 size=476x700 on=page.jpg
2026-12-01 15:24:50 UTC  CROP  P16 P16_c01.jpg scan_box=1532,1326,1668,2357 size=92x700 on=page.jpg
2026-12-01 15:24:50 UTC  CROP  P17 P17_c01.jpg scan_box=444,2129,1516,2341 size=700x138 on=page.jpg
2026-12-01 15:25:42 UTC  READINGS  places=17 letters=28 seen_sha256=84cd0ff5cc511cdcda7429b0fbc80963b964e8d6462b5850ca4656c824bdad02
2026-12-01 15:26:02 UTC  CROP  P03 P03_c03.jpg scan_box=677,299,741,405 size=423x700
2026-12-01 15:26:02 UTC  CROP  P06 P06_c03.jpg scan_box=1025,885,1229,997 size=700x384
2026-12-01 15:26:02 UTC  CROP  P07 P07_c03.jpg scan_box=364,996,605,1178 size=700x529
2026-12-01 15:26:02 UTC  CROP  P08 P08_c02.jpg scan_box=1466,1121,1593,1216 size=700x524
2026-12-01 15:26:02 UTC  CROP  P11 P11_c02.jpg scan_box=951,1715,1154,1821 size=700x366 on=G04
2026-12-01 15:26:02 UTC  CROP  P15 P15_c02.jpg scan_box=1384,511,1676,967 size=448x700 on=page.jpg
2026-12-01 15:26:02 UTC  CROP  P16 P16_c02.jpg scan_box=1520,1330,1672,1822 size=216x700 on=page.jpg
2026-12-01 15:26:02 UTC  CROP  P16 P16_c03.jpg scan_box=1512,1789,1676,2341 size=208x700 on=page.jpg
2026-12-01 15:26:02 UTC  CROP  P17 P17_c02.jpg scan_box=28,2138,625,2328 size=700x223 on=G05
2026-12-01 15:27:09 UTC  APPLY  places=17 changed=6 page_sha256=8036f66d6dc037caa9ce7ab58af28da48065eddef66058b09c964e82f2041737 answers_sha256=0c90f25252e9941c25d5735c9f4d26e96cdd817158d06013d9c3ce12731b2b6f unknown_commands=1
2026-12-01 15:27:10 UTC  DONE  all conditions hold
2026-12-01 15:41:11 UTC  DONE  all conditions hold
2026-12-01 15:43:21 UTC  DONE  all conditions hold
```
