# How the run worked: Q23_14_23_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_14_23_004

Page: cote 23, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:58 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=24
2026-12-02 12:37:25 UTC  CROP  P01 P01_c01.jpg scan_box=311,311,571,384 size=700x197
2026-12-02 12:37:25 UTC  CROP  P01 P01_c02.jpg scan_box=578,303,983,381 size=700x135
2026-12-02 12:37:26 UTC  CROP  P02 P02_c01.jpg scan_box=722,479,894,589 size=700x448
2026-12-02 12:37:26 UTC  CROP  P02 P02_c02.jpg scan_box=891,487,1002,555 size=700x429
2026-12-02 12:37:27 UTC  CROP  P03 P03_c01.jpg scan_box=657,635,922,702 size=700x177
2026-12-02 12:37:27 UTC  CROP  P04 P04_c01.jpg scan_box=1105,626,1247,679 size=700x261
2026-12-02 12:37:28 UTC  CROP  P05 P05_c01.jpg scan_box=1568,605,1667,691 size=700x608
2026-12-02 12:37:28 UTC  CROP  P06 P06_c01.jpg scan_box=687,684,932,757 size=700x209
2026-12-02 12:37:29 UTC  CROP  P07 P07_c01.jpg scan_box=400,784,704,860 size=700x175
2026-12-02 12:37:29 UTC  CROP  P07 P07_c02.jpg scan_box=706,780,1126,870 size=700x150
2026-12-02 12:37:30 UTC  CROP  P08 P08_c01.jpg scan_box=801,927,956,1026 size=700x447
2026-12-02 12:37:30 UTC  CROP  P08 P08_c02.jpg scan_box=958,908,1209,1031 size=700x343
2026-12-02 12:37:31 UTC  CROP  P09 P09_c01.jpg scan_box=1317,1048,1520,1125 size=700x266
2026-12-02 12:38:07 UTC  CROP  P10 P10_c01.jpg scan_box=501,1198,670,1292 size=700x389
2026-12-02 12:38:08 UTC  CROP  P10 P10_c02.jpg scan_box=669,1187,824,1297 size=700x497
2026-12-02 12:38:08 UTC  CROP  P10 P10_c03.jpg scan_box=948,1184,1309,1298 size=700x221
2026-12-02 12:38:09 UTC  CROP  P11 P11_c01.jpg scan_box=762,1338,1047,1422 size=700x206
2026-12-02 12:38:10 UTC  CROP  P12 P12_c01.jpg scan_box=1385,1366,1614,1439 size=700x223
2026-12-02 12:38:10 UTC  CROP  P13 P13_c01.jpg scan_box=259,1468,638,1556 size=700x163
2026-12-02 12:38:11 UTC  CROP  P14 P14_c01.jpg scan_box=1222,1450,1448,1515 size=700x201
2026-12-02 12:38:11 UTC  CROP  P15 P15_c01.jpg scan_box=1461,1437,1644,1515 size=700x298
2026-12-02 12:38:12 UTC  CROP  P17 P17_c01.jpg scan_box=1049,1597,1280,1654 size=700x173
2026-12-02 12:38:13 UTC  CROP  P18 P18_c01.jpg scan_box=1377,1586,1537,1657 size=700x311
2026-12-02 12:38:13 UTC  CROP  P22 P22_c01.jpg scan_box=543,1860,808,1957 size=700x256
2026-12-02 12:39:36 UTC  READINGS  places=18 letters=34 seen_sha256=ff37b4fb6bfa2505427464c950eb0a21c17863b71bf947eca68752858b1f4f60
2026-12-02 12:42:11 UTC  CROP-REFUSED  P22 used=24 cap=24
2026-12-02 12:42:11 UTC  CROP  X01 X01_c01.jpg scan_box=209,118,340,202 size=700x449 on=page.jpg
2026-12-02 12:44:33 UTC  APPLY  places=18 changed=12 page_sha256=fa653f782b768853f72c249c7cb3178578381ca00a1f114af1551a61ac816ada answers_sha256=7aeadf6e22042fa2f70f5b157d4e18d2d4d85656eab2bedd3ffb54a78bf3d6e7 unknown_commands=0
2026-12-02 12:44:33 UTC  DONE  all conditions hold
2026-12-02 13:11:17 UTC  DONE  all conditions hold
```
