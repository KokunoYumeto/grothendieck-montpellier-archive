# How the run worked: FIXA10_43_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA10_43_057

Page: cote 43, scan 57. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:08:25 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=0
2026-12-01 10:08:43 UTC  CROP  P01 P01_c01.jpg scan_box=330,152,587,214 size=700x169
2026-12-01 10:08:43 UTC  CROP  P01 P01_c02.jpg scan_box=577,287,649,349 size=700x603
2026-12-01 10:08:43 UTC  CROP  P01 P01_c03.jpg scan_box=708,204,809,317 size=626x700
2026-12-01 10:08:43 UTC  CROP  P01 P01_c04.jpg scan_box=1153,224,1230,285 size=700x555
2026-12-01 10:08:43 UTC  CROP  P01 P01_c05.jpg scan_box=1366,144,1672,282 size=700x316 on=page.jpg
2026-12-01 10:08:43 UTC  CROP  P01 P01_c06.jpg scan_box=1217,244,1546,381 size=700x291 on=page.jpg
2026-12-01 10:08:43 UTC  CROP  P02 P02_c01.jpg scan_box=629,377,988,610 size=700x454 on=page.jpg
2026-12-01 10:08:53 UTC  CROP  P02 P02_c02.jpg scan_box=683,522,904,599 size=700x244 on=page.jpg
2026-12-01 10:08:53 UTC  CROP  P03 P03_c01.jpg scan_box=562,732,793,816 size=700x255
2026-12-01 10:08:53 UTC  CROP  P03 P03_c02.jpg scan_box=915,754,1076,848 size=700x409
2026-12-01 10:08:53 UTC  CROP  P04 P04_c01.jpg scan_box=269,845,482,918 size=700x240
2026-12-01 10:08:53 UTC  CROP  P04 P04_c02.jpg scan_box=514,845,693,932 size=700x340
2026-12-01 10:08:54 UTC  CROP  P04 P04_c03.jpg scan_box=84,975,326,1062 size=700x252
2026-12-01 10:08:54 UTC  CROP  P04 P04_c04.jpg scan_box=427,960,737,1066 size=700x239
2026-12-01 10:08:54 UTC  CROP  P05 P05_c01.jpg scan_box=840,863,1102,970 size=700x286
2026-12-01 10:08:54 UTC  CROP  P06 P06_c01.jpg scan_box=883,961,1151,1039 size=700x204
2026-12-01 10:09:11 UTC  CROP  P07 P07_c01.jpg scan_box=525,1169,651,1249 size=700x444
2026-12-01 10:09:11 UTC  CROP  P08 P08_c01.jpg scan_box=523,1262,657,1382 size=700x627
2026-12-01 10:09:11 UTC  CROP  P09 P09_c01.jpg scan_box=959,1175,1184,1265 size=700x280
2026-12-01 10:09:11 UTC  CROP  P09 P09_c02.jpg scan_box=960,1284,1191,1405 size=700x367
2026-12-01 10:09:12 UTC  CROP  P10 P10_c01.jpg scan_box=697,1481,818,1559 size=700x451
2026-12-01 10:09:12 UTC  CROP  P10 P10_c02.jpg scan_box=711,1591,822,1675 size=700x530
2026-12-01 10:09:12 UTC  CROP  P11 P11_c01.jpg scan_box=658,1765,911,1840 size=700x208
2026-12-01 10:09:37 UTC  READINGS  places=11 letters=22 seen_sha256=2b50c5d526074c72a96cdf634930a864b98f13c84681e36423420817b2c5eb3b
2026-12-01 10:10:15 UTC  CROP  P01 P01_c07.jpg scan_box=1194,221,1416,305 size=700x265 on=page.jpg
2026-12-01 10:10:16 UTC  CROP  P09 P09_c03.jpg scan_box=1314,1197,1362,1240 size=700x627
2026-12-01 10:10:16 UTC  CROP  P09 P09_c04.jpg scan_box=1268,1285,1416,1376 size=700x430
2026-12-01 10:10:16 UTC  CROP  P10 P10_c03.jpg scan_box=895,1607,1020,1662 size=700x308
2026-12-01 10:10:58 UTC  APPLY  places=11 changed=7 page_sha256=94123fade95993471f1274015c6ee23c7f325d8726744dda40f80877090c5135 answers_sha256=73dfd63267cdf0fa177b17450c9745a8cde8e0d69da1ca2f9b72d7cee2e9a3aa unknown_commands=0
2026-12-01 10:11:11 UTC  DONE  all conditions hold
2026-12-01 10:52:38 UTC  DONE  all conditions hold
```
