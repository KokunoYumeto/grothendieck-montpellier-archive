# How the run worked: Q156x7_01_156-7_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_01_156-7_014

Page: cote 156-7, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 09:27:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 14 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 27 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:07:12 UTC  PLACES  places=39 pictures=6 his=5 placed_by_map=45
2026-12-03 09:10:19 UTC  CROP  P01 P01_c01.jpg scan_box=501,101,681,181 size=700x311
2026-12-03 09:10:19 UTC  CROP  P02 P02_c01.jpg scan_box=886,191,1464,323 size=700x160
2026-12-03 09:10:20 UTC  CROP  P03 P03_c01.jpg scan_box=701,294,1012,391 size=700x218
2026-12-03 09:10:20 UTC  CROP  P05 P05_c01.jpg scan_box=932,352,1250,441 size=700x196
2026-12-03 09:10:20 UTC  CROP  P06 P06_c01.jpg scan_box=1527,348,1672,430 size=700x396
2026-12-03 09:10:20 UTC  CROP  P07 P07_c01.jpg scan_box=225,423,568,479 size=700x114
2026-12-03 09:10:20 UTC  CROP  P08 P08_c01.jpg scan_box=516,445,624,518 size=700x473
2026-12-03 09:10:20 UTC  CROP  P09 P09_c01.jpg scan_box=951,422,1192,497 size=700x218
2026-12-03 09:10:20 UTC  CROP  P11 P11_c01.jpg scan_box=1404,405,1672,521 size=700x303 on=G01
2026-12-03 09:10:21 UTC  CROP  P12 P12_c01.jpg scan_box=328,565,1015,689 size=700x126
2026-12-03 09:10:21 UTC  CROP  P13 P13_c01.jpg scan_box=1371,731,1633,833 size=700x273
2026-12-03 09:10:21 UTC  CROP  P14 P14_c01.jpg scan_box=434,910,682,1000 size=700x254
2026-12-03 09:10:21 UTC  CROP  P15 P15_c01.jpg scan_box=1131,862,1522,978 size=700x208
2026-12-03 09:10:21 UTC  CROP  P17 P17_c01.jpg scan_box=431,972,631,1072 size=700x350
2026-12-03 09:10:21 UTC  CROP  P19 P19_c01.jpg scan_box=1141,936,1431,1050 size=700x275
2026-12-03 09:10:22 UTC  CROP  P20 P20_c01.jpg scan_box=721,1071,851,1158 size=700x468
2026-12-03 09:10:22 UTC  CROP  P22 P22_c01.jpg scan_box=1057,1098,1188,1197 size=700x529
2026-12-03 09:10:22 UTC  CROP  P23 P23_c01.jpg scan_box=393,1214,549,1295 size=700x363
2026-12-03 09:10:22 UTC  CROP  P24 P24_c01.jpg scan_box=571,1187,921,1293 size=700x212
2026-12-03 09:10:22 UTC  CROP  P25 P25_c01.jpg scan_box=1348,1152,1520,1245 size=700x378
2026-12-03 09:11:19 UTC  CROP  P20 P20_c02.jpg scan_box=733,1037,870,1152 size=700x588
2026-12-03 09:11:19 UTC  CROP  P26 P26_c01.jpg scan_box=1529,1145,1677,1248 size=700x487
2026-12-03 09:11:19 UTC  CROP  P27 P27_c01.jpg scan_box=219,1283,322,1403 size=601x700
2026-12-03 09:11:19 UTC  CROP  P28 P28_c01.jpg scan_box=504,1262,630,1348 size=700x478
2026-12-03 09:11:20 UTC  CROP  P30 P30_c01.jpg scan_box=1212,1226,1457,1329 size=700x294
2026-12-03 09:11:20 UTC  CROP  P31 P31_c01.jpg scan_box=728,1500,893,1605 size=700x445
2026-12-03 09:11:20 UTC  CROP  P32 P32_c01.jpg scan_box=1397,1450,1658,1557 size=700x287
2026-12-03 09:11:20 UTC  CROP  P33 P33_c01.jpg scan_box=738,1577,1273,1688 size=700x145
2026-12-03 09:11:20 UTC  CROP  P34 P34_c01.jpg scan_box=233,1688,445,1805 size=700x386
2026-12-03 09:11:20 UTC  CROP  P35 P35_c01.jpg scan_box=828,1675,974,1782 size=700x513
2026-12-03 09:11:20 UTC  CROP  P36 P36_c01.jpg scan_box=1080,1701,1189,1793 size=700x591
2026-12-03 09:11:21 UTC  CROP  P38 P38_c01.jpg scan_box=646,1805,800,1920 size=700x523
2026-12-03 09:11:21 UTC  CROP  P40 P40_c01.jpg scan_box=248,2075,374,2153 size=700x433 on=G05
2026-12-03 09:11:21 UTC  CROP  P41 P41_c01.jpg scan_box=807,1992,1014,2108 size=700x392 on=G05
2026-12-03 09:11:21 UTC  CROP  P42 P42_c01.jpg scan_box=960,1945,1661,2044 size=700x99 on=G05
2026-12-03 09:11:21 UTC  CROP  P43 P43_c01.jpg scan_box=1282,2061,1373,2125 size=700x492
2026-12-03 09:11:21 UTC  CROP  P44 P44_c01.jpg scan_box=1430,2081,1654,2189 size=700x338
2026-12-03 09:11:21 UTC  CROP  P45 P45_c01.jpg scan_box=953,2273,1399,2347 size=700x116
2026-12-03 09:11:22 UTC  CROP  P46 P46_c01.jpg scan_box=5,300,330,973 size=338x700 on=G02
2026-12-03 09:11:22 UTC  CROP  P47 P47_c01.jpg scan_box=12,1762,298,2053 size=688x700
2026-12-03 09:15:56 UTC  CROP  P13 P13_c02.jpg scan_box=717,805,1396,909 size=700x107 on=G02
2026-12-03 09:15:56 UTC  CROP  P44 P44_c02.jpg scan_box=589,2237,1311,2307 size=700x68 on=G05
2026-12-03 09:16:38 UTC  READINGS  places=39 letters=71 seen_sha256=0a84822bc26275cd0e7e729e9dbc13dd05568efa06d0ff15632e4f1948855893
2026-12-03 09:19:22 UTC  APPLY  places=39 changed=19 page_sha256=ea305fff82d2a5bb9a48b956f4149b6dc9d4758490c1381961e093be83134fe4 answers_sha256=2eb1a8423c6ff902e11904f3ced2675c645858b32a89e954be9d0d5b344644ae unknown_commands=0
2026-12-03 09:19:22 UTC  DONE  all conditions hold
2026-12-03 09:27:09 UTC  DONE  all conditions hold
```
