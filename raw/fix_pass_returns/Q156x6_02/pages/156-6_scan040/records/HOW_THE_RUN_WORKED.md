# How the run worked: Q156x6_02_156-6_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_02_156-6_040

Page: cote 156-6, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 11:59:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 22 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:54:50 UTC  PLACES  places=21 pictures=6 his=22 placed_by_map=37
2026-12-03 11:55:41 UTC  CROP  P01 P01_c01.jpg scan_box=1293,82,1606,218 size=700x304
2026-12-03 11:55:41 UTC  CROP  P01 P01_c02.jpg scan_box=1233,182,1410,246 size=700x253
2026-12-03 11:55:41 UTC  CROP  P02 P02_c01.jpg scan_box=270,593,504,685 size=700x275
2026-12-03 11:55:41 UTC  CROP  P03 P03_c01.jpg scan_box=1203,584,1540,659 size=700x156
2026-12-03 11:55:41 UTC  CROP  P04 P04_c01.jpg scan_box=1547,566,1667,664 size=700x572
2026-12-03 11:55:41 UTC  CROP  P05 P05_c01.jpg scan_box=465,683,555,769 size=700x669
2026-12-03 11:55:41 UTC  CROP  P06 P06_c01.jpg scan_box=1526,670,1633,745 size=700x491
2026-12-03 11:55:42 UTC  CROP  P07 P07_c01.jpg scan_box=296,782,416,857 size=700x438
2026-12-03 11:55:42 UTC  CROP  P08 P08_c01.jpg scan_box=791,773,907,849 size=700x459
2026-12-03 11:55:42 UTC  CROP  P13 P13_c01.jpg scan_box=1017,952,1092,1029 size=682x700
2026-12-03 11:55:42 UTC  CROP  P15 P15_c01.jpg scan_box=450,1121,719,1192 size=700x185
2026-12-03 11:55:42 UTC  CROP  P18 P18_c01.jpg scan_box=1132,1113,1661,1256 size=700x189
2026-12-03 11:55:42 UTC  CROP  P20 P20_c01.jpg scan_box=598,1374,693,1471 size=686x700
2026-12-03 11:55:42 UTC  CROP  P21 P21_c01.jpg scan_box=1331,1340,1471,1425 size=700x425
2026-12-03 11:55:43 UTC  CROP  P27 P27_c01.jpg scan_box=1468,1799,1617,1904 size=700x493
2026-12-03 11:55:43 UTC  CROP  P28 P28_c01.jpg scan_box=332,2086,437,2157 size=700x473
2026-12-03 11:55:43 UTC  CROP  P29 P29_c01.jpg scan_box=720,2047,849,2111 size=700x347
2026-12-03 11:55:43 UTC  CROP  P30 P30_c01.jpg scan_box=329,2149,521,2215 size=700x241
2026-12-03 11:55:43 UTC  CROP  P32 P32_c01.jpg scan_box=1011,2133,1143,2189 size=700x297
2026-12-03 11:55:43 UTC  CROP  P34 P34_c01.jpg scan_box=782,2200,905,2264 size=700x364
2026-12-03 11:55:43 UTC  CROP  P35 P35_c01.jpg scan_box=972,2192,1269,2265 size=700x172
2026-12-03 11:55:43 UTC  CROP  P37 P37_c01.jpg scan_box=956,2267,1062,2321 size=700x357
2026-12-03 11:56:22 UTC  READINGS  places=21 letters=40 seen_sha256=58d6ec1a224cbdf4988cfbf44a480a562d040e9af05d5e47e564cf5d22f41c7e
2026-12-03 11:57:57 UTC  CROP  P01 P01_c03.jpg scan_box=1362,232,1613,299 size=700x187
2026-12-03 11:59:44 UTC  APPLY  places=21 changed=9 page_sha256=5cc246cdc2dbf91564efeb2e9c8b446b44ee75648decda8370153db4439faba4 answers_sha256=325ea244f00e551763a9dcd967aa1f425f023671d8ae99b42ff0d53e7e88c26b unknown_commands=0
2026-12-03 11:59:44 UTC  DONE  all conditions hold
```
