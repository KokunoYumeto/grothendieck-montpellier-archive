# How the run worked: FIXA32_79_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA32_79_029

Page: cote 79, scan 29. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:18:37 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-01 15:18:54 UTC  CROP  P03 P03_c01.jpg scan_box=577,293,888,412 size=700x268
2026-12-01 15:18:54 UTC  CROP  P03 P03_c02.jpg scan_box=912,298,1268,437 size=700x273
2026-12-01 15:18:54 UTC  CROP  P03 P03_c03.jpg scan_box=1283,291,1499,428 size=700x444
2026-12-01 15:18:54 UTC  CROP  P05 P05_c01.jpg scan_box=1176,433,1498,524 size=700x198
2026-12-01 15:18:55 UTC  CROP  P06 P06_c01.jpg scan_box=663,671,1041,778 size=700x198
2026-12-01 15:18:55 UTC  CROP  P07 P07_c01.jpg scan_box=552,906,877,991 size=700x183
2026-12-01 15:18:55 UTC  CROP  P07 P07_c02.jpg scan_box=817,900,1265,996 size=700x150
2026-12-01 15:18:55 UTC  CROP  P07 P07_c03.jpg scan_box=574,1005,849,1102 size=700x247
2026-12-01 15:18:55 UTC  CROP  P07 P07_c04.jpg scan_box=963,985,1615,1080 size=700x102
2026-12-01 15:18:55 UTC  CROP  P08 P08_c01.jpg scan_box=1037,1056,1328,1153 size=700x233
2026-12-01 15:18:55 UTC  CROP  P09 P09_c01.jpg scan_box=1225,1154,1495,1246 size=700x239
2026-12-01 15:18:55 UTC  CROP  P10 P10_c01.jpg scan_box=1239,1386,1528,1518 size=700x320
2026-12-01 15:18:55 UTC  CROP  P11 P11_c01.jpg scan_box=479,1551,778,1695 size=700x337
2026-12-01 15:18:55 UTC  CROP  P12 P12_c01.jpg scan_box=1364,1474,1644,1573 size=700x248
2026-12-01 15:18:55 UTC  CROP  P14 P14_c01.jpg scan_box=404,2171,702,2274 size=700x242
2026-12-01 15:19:08 UTC  CROP  P03 P03_c04.jpg scan_box=1393,314,1499,440 size=589x700
2026-12-01 15:19:08 UTC  CROP  P06 P06_c02.jpg scan_box=784,691,914,757 size=700x355
2026-12-01 15:19:08 UTC  CROP  P07 P07_c05.jpg scan_box=1006,991,1210,1065 size=700x254
2026-12-01 15:19:08 UTC  CROP  P07 P07_c06.jpg scan_box=611,1013,752,1087 size=700x367
2026-12-01 15:19:08 UTC  CROP  P07 P07_c07.jpg scan_box=854,1011,1022,1075 size=700x267
2026-12-01 15:19:08 UTC  CROP  P10 P10_c02.jpg scan_box=1297,1415,1424,1485 size=700x386
2026-12-01 15:19:25 UTC  READINGS  places=10 letters=17 seen_sha256=4501d2450524b515cb525e4666a4b81ca328a4b187f6c1651f08d3c310e8281f
2026-12-01 15:20:02 UTC  APPLY  places=10 changed=7 page_sha256=d27ae1ad1e18e19c34bef043e5170241ff14c002362b0f5668f6487e7e38a309 answers_sha256=70af816f426cee5d27cf145913396d4a8c34c75a6ea0bf099a28f809b9824d03 unknown_commands=0
2026-12-01 15:20:17 UTC  DONE  all conditions hold
2026-12-01 15:33:18 UTC  DONE  all conditions hold
```
