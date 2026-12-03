# How the run worked: Q156x1_02_156-1_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_02_156-1_007

Page: cote 156-1, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 19:26:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:19:56 UTC  PLACES  places=26 pictures=10 his=0 placed_by_map=33
2026-12-03 19:21:15 UTC  CROP  P02 P02_c01.jpg scan_box=1376,71,1449,134 size=700x604
2026-12-03 19:21:15 UTC  CROP  P04 P04_c01.jpg scan_box=479,263,586,318 size=700x360
2026-12-03 19:21:15 UTC  CROP  P06 P06_c01.jpg scan_box=1086,234,1179,306 size=700x542
2026-12-03 19:21:15 UTC  CROP  P09 P09_c01.jpg scan_box=1247,293,1389,397 size=700x513
2026-12-03 19:21:16 UTC  CROP  P13 P13_c01.jpg scan_box=479,600,716,669 size=700x204
2026-12-03 19:21:16 UTC  CROP  P15 P15_c01.jpg scan_box=796,668,1090,731 size=700x150
2026-12-03 19:21:16 UTC  CROP  P17 P17_c01.jpg scan_box=257,848,405,932 size=700x397
2026-12-03 19:21:16 UTC  CROP  P18 P18_c01.jpg scan_box=978,750,1150,896 size=700x594 on=G02
2026-12-03 19:21:16 UTC  CROP  P19 P19_c01.jpg scan_box=1368,775,1567,860 size=700x299 on=G03
2026-12-03 19:21:16 UTC  CROP  P20 P20_c01.jpg scan_box=832,918,1323,1022 size=700x148 on=G03
2026-12-03 19:21:16 UTC  CROP  P21 P21_c01.jpg scan_box=1335,1004,1513,1098 size=700x370 on=G04
2026-12-03 19:21:16 UTC  CROP  P22 P22_c01.jpg scan_box=1529,1008,1665,1084 size=700x391 on=G04
2026-12-03 19:21:17 UTC  CROP  P23 P23_c01.jpg scan_box=597,1178,790,1256 size=700x283
2026-12-03 19:21:17 UTC  CROP  P24 P24_c01.jpg scan_box=591,1381,919,1521 size=700x299
2026-12-03 19:21:17 UTC  CROP  P27 P27_c01.jpg scan_box=283,1653,982,1752 size=700x99
2026-12-03 19:21:17 UTC  CROP  P28 P28_c01.jpg scan_box=484,1746,781,1864 size=700x278
2026-12-03 19:21:17 UTC  CROP  P29 P29_c01.jpg scan_box=1297,1768,1423,1891 size=700x683
2026-12-03 19:21:17 UTC  CROP  P30 P30_c01.jpg scan_box=418,1932,607,2022 size=700x333
2026-12-03 19:21:18 UTC  CROP  P31 P31_c01.jpg scan_box=303,2051,488,2159 size=700x409
2026-12-03 19:21:18 UTC  CROP  P32 P32_c01.jpg scan_box=580,2127,992,2228 size=700x172
2026-12-03 19:21:18 UTC  CROP  P34 P34_c01.jpg scan_box=44,377,446,793 size=676x700 on=M01
2026-12-03 19:21:18 UTC  CROP  P36 P36_c01.jpg scan_box=1336,1082,1665,1268 size=700x396 on=G04
2026-12-03 19:21:18 UTC  CROP  P37 P37_c01.jpg scan_box=1444,1283,1628,1470 size=689x700 on=G05
2026-12-03 19:21:18 UTC  CROP  P38 P38_c01.jpg scan_box=29,1342,308,1710 size=531x700 on=G05
2026-12-03 19:21:18 UTC  CROP  P39 P39_c01.jpg scan_box=365,1925,768,2278 size=700x613 on=G06
2026-12-03 19:22:02 UTC  CROP  P26 P26_c01.jpg scan_box=1393,1500,1666,1615 size=700x295
2026-12-03 19:22:02 UTC  CROP  P28 P28_c02.jpg scan_box=1073,1732,1432,1868 size=700x265
2026-12-03 19:22:02 UTC  CROP  P24 P24_c02.jpg scan_box=1047,1257,1458,1364 size=700x182
2026-12-03 19:22:02 UTC  CROP  P34 P34_c02.jpg scan_box=67,127,460,371 size=700x435 on=page.jpg
2026-12-03 19:22:48 UTC  READINGS  places=26 letters=50 seen_sha256=78d19b30183d7090bb54bd55df76cd94b5420230a83ba502fea78ac792e864df
2026-12-03 19:23:55 UTC  CROP  P38 P38_c02.jpg scan_box=922,1157,1452,1471 size=700x415 on=G05
2026-12-03 19:26:04 UTC  APPLY  places=26 changed=17 page_sha256=3c72d68a10b7a6dc48ec82b6c1e2f6b0ae071a68b522e541520bc2f896ee237f answers_sha256=7d7eca9ed5c8f9ed752c2124a9b61225f3b0f7f260e1a9f57554fff14b33ae9e unknown_commands=0
2026-12-03 19:26:04 UTC  DONE  all conditions hold
```
