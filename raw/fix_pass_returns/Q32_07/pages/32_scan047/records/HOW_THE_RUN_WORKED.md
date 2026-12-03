# How the run worked: Q32_07_32_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_07_32_047

Page: cote 32, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 1 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 4 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: P20 (none (page)).

## The log

```
2026-12-03 20:42:35 UTC  PLACES  places=11 pictures=6 his=1 placed_by_map=18
2026-12-03 20:42:49 UTC  CROP  P02 P02_c01.jpg scan_box=1204,178,1349,266 size=700x425
2026-12-03 20:42:49 UTC  CROP  P08 P08_c01.jpg scan_box=294,345,629,429 size=700x176
2026-12-03 20:42:49 UTC  CROP  P11 P11_c01.jpg scan_box=288,667,593,754 size=700x200
2026-12-03 20:42:50 UTC  CROP  P11 P11_c02.jpg scan_box=665,659,1096,751 size=700x149
2026-12-03 20:42:50 UTC  CROP  P11 P11_c03.jpg scan_box=1107,661,1437,755 size=700x199
2026-12-03 20:42:50 UTC  CROP  P11 P11_c04.jpg scan_box=474,748,819,815 size=700x136
2026-12-03 20:42:50 UTC  CROP  P11 P11_c05.jpg scan_box=530,819,890,911 size=700x179
2026-12-03 20:42:50 UTC  CROP  P11 P11_c06.jpg scan_box=1067,810,1443,909 size=700x184
2026-12-03 20:42:50 UTC  CROP  P12 P12_c01.jpg scan_box=446,976,888,1071 size=700x150
2026-12-03 20:42:50 UTC  CROP  P12 P12_c02.jpg scan_box=1040,972,1412,1069 size=700x183
2026-12-03 20:43:01 UTC  CROP  P14 P14_c01.jpg scan_box=681,1182,805,1300 size=700x666
2026-12-03 20:43:01 UTC  CROP  P15 P15_c01.jpg scan_box=1056,1292,1247,1378 size=700x315
2026-12-03 20:43:01 UTC  CROP  P16 P16_c01.jpg scan_box=1018,1368,1175,1457 size=700x397
2026-12-03 20:43:01 UTC  CROP  P18 P18_c01.jpg scan_box=412,1525,919,1642 size=700x162
2026-12-03 20:43:01 UTC  CROP  P18 P18_c02.jpg scan_box=1035,1526,1363,1620 size=700x201
2026-12-03 20:43:01 UTC  CROP  P23 P23_c01.jpg scan_box=21,1336,396,1540 size=700x381 on=page.jpg
2026-12-03 20:43:01 UTC  CROP  P24 P24_c01.jpg scan_box=14,1533,316,1784 size=700x582 on=page.jpg
2026-12-03 20:43:28 UTC  READINGS  places=11 letters=21 seen_sha256=7ac782cb41a8c14f54a438c41a3a10dc724f485f9ca8d8ea5857f07f182aa135
2026-12-03 20:43:37 UTC  CROP-REFUSED  P08 used=17 cap=16
2026-12-03 20:43:43 UTC  CROP  P03 P03_c01.jpg scan_box=170,264,361,349 size=700x312
2026-12-03 20:43:43 UTC  CROP  P06 P06_c01.jpg scan_box=948,263,1061,338 size=700x465
2026-12-03 20:43:43 UTC  CROP  P09 P09_c01.jpg scan_box=510,498,846,593 size=700x198
2026-12-03 20:43:43 UTC  CROP  P10 P10_c01.jpg scan_box=494,569,872,668 size=700x183
2026-12-03 20:43:43 UTC  CROP  P17 P17_c01.jpg scan_box=1194,1453,1656,1530 size=700x117
2026-12-03 20:44:26 UTC  APPLY  places=11 changed=4 page_sha256=ffc15b739f32dfcad18ec6607b81efaf91f447eda9cd44e994601dc62c941342 answers_sha256=2dd272a48846f36c9d48c3056b5c13227f8fd469c287df23ff6ab8d28ad18d83 unknown_commands=0
2026-12-03 20:44:26 UTC  DONE  all conditions hold
2026-12-03 20:44:34 UTC  APPLY  places=11 changed=3 page_sha256=90da5f4bbed64b2010822ccf7ab7c9082d99b4f227e83fbd9899ea83a3d4e285 answers_sha256=f4153b5747d5d787477af95060c5f0ced30b9a414c76a693282ba6f8ab7aef72 unknown_commands=0
2026-12-03 20:44:34 UTC  DONE  all conditions hold
2026-12-03 20:44:46 UTC  DONE  all conditions hold
```
