# How the run worked: Q156x5s_01_156-5_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_01_156-5_008

Page: cote 156-5, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:24:24 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=19
2026-12-02 16:25:14 UTC  CROP  P01 P01_c01.jpg scan_box=1052,125,1134,177 size=700x444
2026-12-02 16:25:14 UTC  CROP  P02 P02_c01.jpg scan_box=969,266,1153,349 size=700x316
2026-12-02 16:25:15 UTC  CROP  P03 P03_c01.jpg scan_box=654,372,754,456 size=700x588
2026-12-02 16:25:15 UTC  CROP  P04 P04_c01.jpg scan_box=1165,364,1390,429 size=700x202
2026-12-02 16:25:15 UTC  CROP  P05 P05_c01.jpg scan_box=608,460,968,558 size=700x191
2026-12-02 16:25:15 UTC  CROP  P06 P06_c01.jpg scan_box=958,432,1162,508 size=700x261
2026-12-02 16:25:15 UTC  CROP  P07 P07_c01.jpg scan_box=1227,452,1475,528 size=700x215
2026-12-02 16:25:15 UTC  CROP  P08 P08_c01.jpg scan_box=361,571,472,651 size=700x505
2026-12-02 16:25:16 UTC  CROP  P09 P09_c01.jpg scan_box=1393,543,1564,635 size=700x377
2026-12-02 16:25:16 UTC  CROP  P10 P10_c01.jpg scan_box=1207,810,1629,864 size=700x90
2026-12-02 16:25:16 UTC  CROP  P11 P11_c01.jpg scan_box=737,951,888,1003 size=700x241
2026-12-02 16:25:16 UTC  CROP  P13 P13_c01.jpg scan_box=1169,973,1252,1063 size=646x700
2026-12-02 16:25:16 UTC  CROP  P14 P14_c01.jpg scan_box=606,1342,958,1419 size=700x153
2026-12-02 16:25:16 UTC  CROP  P15 P15_c01.jpg scan_box=1232,1336,1532,1441 size=700x245
2026-12-02 16:25:17 UTC  CROP  P16 P16_c01.jpg scan_box=1399,1557,1542,1657 size=700x490
2026-12-02 16:25:17 UTC  CROP  P17 P17_c01.jpg scan_box=946,1651,1440,1732 size=700x115
2026-12-02 16:25:17 UTC  CROP  P18 P18_c01.jpg scan_box=1006,1736,1414,1816 size=700x137
2026-12-02 16:25:17 UTC  CROP  P19 P19_c01.jpg scan_box=749,1832,1478,1971 size=700x133
2026-12-02 16:25:48 UTC  CROP  P01 P01_c02.jpg scan_box=1195,186,1284,253 size=700x527 on=G02
2026-12-02 16:25:49 UTC  CROP  P04 P04_c02.jpg scan_box=953,364,1138,453 size=700x337
2026-12-02 16:25:49 UTC  CROP  P21 P21_c01.jpg scan_box=7,1816,426,2219 size=700x673 on=page.jpg
2026-12-02 16:25:49 UTC  CROP  X01 X01_c01.jpg scan_box=280,1699,832,1804 size=700x133 on=G05
2026-12-02 16:26:45 UTC  READINGS  places=19 letters=26 seen_sha256=8533bd2d96a40c80b74da4ad1fa51feedc557e71b2808a3b6c344996be6655db
2026-12-02 16:29:06 UTC  CROP  X02 X02_c01.jpg scan_box=392,2067,492,2137 size=700x490 on=G05
2026-12-02 16:29:06 UTC  CROP  X03 X03_c01.jpg scan_box=278,2190,972,2326 size=700x137 on=page.jpg
2026-12-02 16:29:06 UTC  CROP  X04 X04_c01.jpg scan_box=1200,193,1276,244 size=700x470 on=G02
2026-12-02 16:33:40 UTC  APPLY  places=19 changed=11 page_sha256=1414fde8f4ea3dbfc05f93ca6f1eacf51ea13bbc34f2754d7c1de894221d2222 answers_sha256=df9085b63a37a2dfe303d92029a82ddd62cb6b61e0bc8adeb7668f064185a965 unknown_commands=0
2026-12-02 16:33:40 UTC  DONE  all conditions hold
2026-12-02 16:35:20 UTC  DONE  all conditions hold
```
