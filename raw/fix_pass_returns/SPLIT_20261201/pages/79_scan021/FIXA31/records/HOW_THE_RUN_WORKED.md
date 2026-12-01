# How the run worked: FIXA31_79_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA31_79_021

Page: cote 79, scan 21. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:24:21 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-01 15:24:40 UTC  CROP  P02 P02_c01.jpg scan_box=1218,280,1300,356 size=700x649
2026-12-01 15:24:40 UTC  CROP  P04 P04_c01.jpg scan_box=728,392,880,457 size=700x299
2026-12-01 15:24:40 UTC  CROP  P05 P05_c01.jpg scan_box=885,365,1201,469 size=700x230
2026-12-01 15:24:41 UTC  CROP  P05 P05_c02.jpg scan_box=1106,365,1196,444 size=700x614
2026-12-01 15:24:41 UTC  CROP  P06 P06_c01.jpg scan_box=1273,362,1551,457 size=700x239
2026-12-01 15:24:41 UTC  CROP  P06 P06_c02.jpg scan_box=1452,364,1551,442 size=700x552
2026-12-01 15:24:41 UTC  CROP  P07 P07_c01.jpg scan_box=284,713,406,787 size=700x425
2026-12-01 15:24:41 UTC  CROP  P08 P08_c01.jpg scan_box=564,782,904,868 size=700x177
2026-12-01 15:24:41 UTC  CROP  P08 P08_c02.jpg scan_box=906,780,1217,868 size=700x198
2026-12-01 15:24:41 UTC  CROP  P08 P08_c03.jpg scan_box=1332,747,1593,844 size=700x260
2026-12-01 15:24:55 UTC  CROP  P09 P09_c01.jpg scan_box=1253,896,1385,972 size=700x403
2026-12-01 15:24:55 UTC  CROP  P11 P11_c01.jpg scan_box=592,1005,836,1078 size=700x209
2026-12-01 15:24:55 UTC  CROP  P11 P11_c02.jpg scan_box=885,981,1232,1096 size=700x232
2026-12-01 15:24:55 UTC  CROP  P12 P12_c01.jpg scan_box=290,1240,523,1319 size=700x237
2026-12-01 15:24:56 UTC  CROP  P13 P13_c01.jpg scan_box=1241,1208,1458,1282 size=700x239
2026-12-01 15:24:56 UTC  CROP  P13 P13_c02.jpg scan_box=1418,1210,1663,1313 size=700x294
2026-12-01 15:24:56 UTC  CROP  P14 P14_c01.jpg scan_box=516,1435,906,1513 size=700x140
2026-12-01 15:24:56 UTC  CROP  P14 P14_c02.jpg scan_box=885,1419,1267,1525 size=700x194
2026-12-01 15:24:56 UTC  CROP  P15 P15_c01.jpg scan_box=465,1673,610,1780 size=700x517
2026-12-01 15:24:56 UTC  CROP  P16 P16_c01.jpg scan_box=902,1652,1005,1755 size=700x700
2026-12-01 15:24:56 UTC  CROP  P17 P17_c01.jpg scan_box=1094,2007,1178,2088 size=700x675
2026-12-01 15:25:20 UTC  CROP  P07 P07_c02.jpg scan_box=295,381,396,459 size=700x541 on=G01
2026-12-01 15:25:20 UTC  CROP  P17 P17_c02.jpg scan_box=1094,2004,1276,2087 size=700x319
2026-12-01 15:25:20 UTC  CROP  P17 P17_c03.jpg scan_box=1314,1995,1497,2088 size=700x356
2026-12-01 15:25:20 UTC  CROP  P14 P14_c03.jpg scan_box=248,1456,379,1522 size=700x353
2026-12-01 15:25:22 UTC  READINGS  places=14 letters=22 seen_sha256=f7aa5e14c8ae09ff412ed09cc66f93d2203a87e476096942d8cbe0a24cf0a6ac
2026-12-01 15:27:05 UTC  APPLY  places=14 changed=5 page_sha256=e32802986b5875a296952c533f686bf225ec437b23c9a3fefdb2b05e7c331995 answers_sha256=323b833d623d774de7b8db4623d390ea38fee7062599ee721d0a688aa0e859c5 unknown_commands=0
2026-12-01 15:27:05 UTC  DONE  all conditions hold
2026-12-01 15:27:18 UTC  APPLY  places=14 changed=5 page_sha256=cdc1a564db608b1736bc7bc6726047dc2f9a0eb6c529fb5863f0cb084399b151 answers_sha256=e49445169a67eefe85bbe746e744af1f4d0d64aed24656adb5a28335b62931aa unknown_commands=0
2026-12-01 15:27:19 UTC  DONE  all conditions hold
2026-12-01 15:33:45 UTC  DONE  all conditions hold
```
