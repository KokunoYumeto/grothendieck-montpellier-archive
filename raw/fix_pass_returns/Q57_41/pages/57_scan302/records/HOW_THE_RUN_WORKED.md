# How the run worked: Q57_41_57_302

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_41_57_302

Page: cote 57, scan 302. Written by tools/done.py from out/progress.log, 2026-12-03 11:51:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:45:16 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=27
2026-12-03 11:46:22 UTC  CROP  P01 P01_c01.jpg scan_box=651,142,1061,237 size=700x162
2026-12-03 11:46:23 UTC  CROP  P04 P04_c01.jpg scan_box=951,262,1167,339 size=700x250
2026-12-03 11:46:23 UTC  CROP  P05 P05_c01.jpg scan_box=242,370,672,458 size=700x143
2026-12-03 11:46:23 UTC  CROP  P06 P06_c01.jpg scan_box=930,354,1253,431 size=700x167
2026-12-03 11:46:23 UTC  CROP  P07 P07_c01.jpg scan_box=1472,346,1557,420 size=700x609
2026-12-03 11:46:23 UTC  CROP  P09 P09_c01.jpg scan_box=809,456,1118,550 size=700x213
2026-12-03 11:46:23 UTC  CROP  P10 P10_c01.jpg scan_box=282,568,648,665 size=700x186
2026-12-03 11:46:24 UTC  CROP  P11 P11_c01.jpg scan_box=954,773,1259,876 size=700x236
2026-12-03 11:46:24 UTC  CROP  P14 P14_c01.jpg scan_box=579,1071,690,1191 size=648x700
2026-12-03 11:46:24 UTC  CROP  P16 P16_c01.jpg scan_box=1165,1112,1424,1189 size=700x208
2026-12-03 11:46:24 UTC  CROP  P17 P17_c01.jpg scan_box=737,1201,924,1264 size=700x236
2026-12-03 11:46:24 UTC  CROP  P18 P18_c01.jpg scan_box=483,1412,618,1487 size=700x389
2026-12-03 11:46:25 UTC  CROP  P18 P18_c02.jpg scan_box=785,1404,904,1483 size=700x465
2026-12-03 11:46:25 UTC  CROP  P19 P19_c01.jpg scan_box=1268,1407,1371,1468 size=700x415
2026-12-03 11:46:25 UTC  CROP  P21 P21_c01.jpg scan_box=350,1640,670,1736 size=700x210
2026-12-03 11:46:25 UTC  CROP  P22 P22_c01.jpg scan_box=1239,1640,1532,1724 size=700x201
2026-12-03 11:46:25 UTC  CROP  P22 P22_c02.jpg scan_box=365,1743,680,1825 size=700x182
2026-12-03 11:46:26 UTC  CROP  P23 P23_c01.jpg scan_box=740,1764,988,1848 size=700x237
2026-12-03 11:46:26 UTC  CROP  P23 P23_c02.jpg scan_box=1016,1696,1203,1836 size=700x524
2026-12-03 11:46:26 UTC  CROP  P24 P24_c01.jpg scan_box=1179,1739,1333,1827 size=700x400
2026-12-03 11:46:26 UTC  CROP  P25 P25_c01.jpg scan_box=1005,1840,1614,1953 size=700x130
2026-12-03 11:46:27 UTC  CROP  P27 P27_c01.jpg scan_box=905,2032,1148,2113 size=700x233
2026-12-03 11:47:47 UTC  READINGS  places=20 letters=40 seen_sha256=909dd450818b742f34cac0b91f83295aa14d6c47bde4c06c7f57e34991144fad
2026-12-03 11:48:53 UTC  CROP  P18 P18_c03.jpg scan_box=631,1402,712,1471 size=700x596
2026-12-03 11:49:46 UTC  CROP  X01 X01_c01.jpg scan_box=929,1114,1406,1192 size=700x114 on=G02
2026-12-03 11:49:46 UTC  CROP  X02 X02_c01.jpg scan_box=41,1787,454,2115 size=700x556 on=page.jpg
2026-12-03 11:51:26 UTC  APPLY  places=20 changed=14 page_sha256=e10e813d6a15bd6093c1e08c76eea9ff774e316bb7a1a6e9456aaea09c57580f answers_sha256=3ea2e72f07af30774ffcdc95f9852a61a41962284c16c359ca94b81961e919ec unknown_commands=0
2026-12-03 11:51:26 UTC  DONE  all conditions hold
```
