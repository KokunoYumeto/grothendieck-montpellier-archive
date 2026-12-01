# How the run worked: FIXA99_78_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA99_78_101

Page: cote 78, scan 101. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:23:09 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-01 15:23:27 UTC  CROP  P01 P01_c01.jpg scan_box=535,263,713,370 size=700x421
2026-12-01 15:23:27 UTC  CROP  P01 P01_c02.jpg scan_box=954,251,1132,368 size=700x460
2026-12-01 15:23:27 UTC  CROP  P02 P02_c01.jpg scan_box=583,398,778,552 size=700x553
2026-12-01 15:23:27 UTC  CROP  P02 P02_c02.jpg scan_box=1233,372,1440,472 size=700x338
2026-12-01 15:23:27 UTC  CROP  P02 P02_c03.jpg scan_box=1214,467,1477,569 size=700x271
2026-12-01 15:23:27 UTC  CROP  P03 P03_c01.jpg scan_box=559,694,877,771 size=700x169
2026-12-01 15:23:27 UTC  CROP  P04 P04_c01.jpg scan_box=635,991,724,1080 size=700x700
2026-12-01 15:23:27 UTC  CROP  P05 P05_c01.jpg scan_box=1097,1201,1289,1288 size=700x317
2026-12-01 15:23:27 UTC  CROP  P06 P06_c01.jpg scan_box=1475,1203,1637,1279 size=700x328
2026-12-01 15:23:27 UTC  CROP  P07 P07_c01.jpg scan_box=416,1355,621,1457 size=700x348
2026-12-01 15:23:27 UTC  CROP  P07 P07_c02.jpg scan_box=648,1349,856,1464 size=700x387
2026-12-01 15:23:27 UTC  CROP  P07 P07_c03.jpg scan_box=878,1346,1207,1448 size=700x217
2026-12-01 15:23:27 UTC  CROP  P08 P08_c01.jpg scan_box=666,1726,965,1811 size=700x199
2026-12-01 15:23:51 UTC  READINGS  places=8 letters=15 seen_sha256=ac5433c187f66ccd4a5e56686f7661326a1db21bdc7c449ed2b3df9ef18ed7ec
2026-12-01 15:24:14 UTC  CROP  P05 P05_c02.jpg scan_box=1102,1211,1336,1270 size=700x176
2026-12-01 15:24:14 UTC  CROP  P06 P06_c02.jpg scan_box=1483,1215,1626,1264 size=700x240
2026-12-01 15:24:14 UTC  CROP  P02 P02_c04.jpg scan_box=1269,383,1399,442 size=700x318
2026-12-01 15:24:14 UTC  CROP  P08 P08_c02.jpg scan_box=791,1748,852,1792 size=700x505
2026-12-01 15:24:59 UTC  APPLY  places=8 changed=5 page_sha256=fa6261f29a022f302f35dac9a20f2f30091a861e3487775d46acbb0d091a372a answers_sha256=e276c7290a12d03e3d1adf83d2eb6792cf227ee5aecd683ce7af0226e76479bb unknown_commands=0
2026-12-01 15:24:59 UTC  DONE  all conditions hold
2026-12-01 15:39:11 UTC  DONE  all conditions hold
```
