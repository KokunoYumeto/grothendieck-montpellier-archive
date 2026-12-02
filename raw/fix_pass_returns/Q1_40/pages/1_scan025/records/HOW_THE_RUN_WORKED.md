# How the run worked: Q1_40_1_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_40_1_025

Page: cote 1, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 09:25:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:46 UTC  PLACES  places=23 pictures=5 his=7 placed_by_map=25
2026-12-02 08:50:47 UTC  CROP  P02 P02_c01.jpg scan_box=850,64,1106,207 size=700x391
2026-12-02 08:50:47 UTC  CROP  P02 P02_c02.jpg scan_box=1190,75,1374,208 size=700x506
2026-12-02 08:50:47 UTC  CROP  P03 P03_c01.jpg scan_box=1503,56,1702,197 size=700x496
2026-12-02 08:50:47 UTC  CROP  P04 P04_c01.jpg scan_box=450,159,877,253 size=700x154
2026-12-02 08:50:48 UTC  CROP  P07 P07_c01.jpg scan_box=428,257,528,351 size=700x658
2026-12-02 08:50:48 UTC  CROP  P09 P09_c01.jpg scan_box=1173,267,1420,363 size=700x272
2026-12-02 08:50:48 UTC  CROP  P10 P10_c01.jpg scan_box=644,544,1033,652 size=700x194
2026-12-02 08:50:48 UTC  CROP  P11 P11_c01.jpg scan_box=910,642,1224,732 size=700x201
2026-12-02 08:50:48 UTC  CROP  P12 P12_c01.jpg scan_box=1144,758,1247,848 size=700x612
2026-12-02 08:50:48 UTC  CROP  P13 P13_c01.jpg scan_box=1199,680,1667,786 size=700x159
2026-12-02 08:50:48 UTC  CROP  P14 P14_c01.jpg scan_box=769,848,1080,942 size=700x212
2026-12-02 08:50:49 UTC  CROP  P15 P15_c01.jpg scan_box=1367,858,1690,945 size=700x189
2026-12-02 08:50:49 UTC  CROP  P16 P16_c01.jpg scan_box=521,939,998,1053 size=700x167
2026-12-02 08:50:49 UTC  CROP  P16 P16_c02.jpg scan_box=1216,912,1453,998 size=700x254
2026-12-02 08:50:49 UTC  CROP  P17 P17_c01.jpg scan_box=925,1026,1381,1140 size=700x175
2026-12-02 08:50:49 UTC  CROP  P18 P18_c01.jpg scan_box=257,1178,684,1265 size=700x143
2026-12-02 08:50:50 UTC  CROP  P19 P19_c01.jpg scan_box=708,1384,809,1465 size=700x561
2026-12-02 08:50:50 UTC  CROP  P20 P20_c01.jpg scan_box=705,1486,780,1556 size=700x653
2026-12-02 08:50:50 UTC  CROP  P21 P21_c01.jpg scan_box=1280,1480,1403,1548 size=700x387
2026-12-02 08:50:50 UTC  CROP  P22 P22_c01.jpg scan_box=1448,1476,1542,1536 size=700x447
2026-12-02 08:50:50 UTC  CROP  P23 P23_c01.jpg scan_box=1271,1525,1642,1575 size=700x94
2026-12-02 08:50:50 UTC  CROP  P24 P24_c01.jpg scan_box=1131,1551,1645,1638 size=700x118
2026-12-02 08:50:50 UTC  CROP  P25 P25_c01.jpg scan_box=649,2315,1141,2474 size=700x226
2026-12-02 08:50:51 UTC  CROP  P25 P25_c02.jpg scan_box=967,2100,1232,2235 size=700x357
2026-12-02 08:59:13 UTC  READINGS  places=23 letters=46 seen_sha256=a570269fcd37d33f12d1025519f62fc2ed79497e8b731b489e466e811e1ac1c7
2026-12-02 09:00:55 UTC  CROP  P07 P07_c02.jpg scan_box=772,267,890,346 size=700x469
2026-12-02 09:00:55 UTC  CROP  P09 P09_c02.jpg scan_box=243,371,492,434 size=700x177
2026-12-02 09:02:23 UTC  APPLY  places=23 changed=8 page_sha256=569580b408d0c49b8b9cfcdf1db2d5e0203ebbd0000bad3426d566ae2c1c66c4 answers_sha256=d42363d679e200f75ccaf62f23ff87ccd31740032383eb6dee04f219eb99ee24 unknown_commands=0
2026-12-02 09:02:24 UTC  DONE  all conditions hold
2026-12-02 09:25:30 UTC  DONE  all conditions hold
```
