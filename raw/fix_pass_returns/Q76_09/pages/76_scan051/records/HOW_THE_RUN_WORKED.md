# How the run worked: Q76_09_76_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_09_76_051

Page: cote 76, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 10:02:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:36:49 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=21
2026-12-02 09:37:40 UTC  CROP  P01 P01_c01.jpg scan_box=665,234,1327,312 size=700x82
2026-12-02 09:37:40 UTC  CROP  P03 P03_c01.jpg scan_box=1264,391,1418,464 size=700x332
2026-12-02 09:37:40 UTC  CROP  P09 P09_c01.jpg scan_box=1026,725,1436,799 size=700x126
2026-12-02 09:37:41 UTC  CROP  P10 P10_c01.jpg scan_box=466,957,852,1235 size=700x504
2026-12-02 09:37:41 UTC  CROP  P10 P10_c02.jpg scan_box=961,875,1593,981 size=700x117
2026-12-02 09:37:41 UTC  CROP  P11 P11_c01.jpg scan_box=344,1380,712,1465 size=700x162
2026-12-02 09:37:41 UTC  CROP  P12 P12_c01.jpg scan_box=924,1368,1235,1458 size=700x203
2026-12-02 09:37:41 UTC  CROP  P13 P13_c01.jpg scan_box=1279,1370,1535,1442 size=700x197
2026-12-02 09:37:42 UTC  CROP  P14 P14_c01.jpg scan_box=967,1470,1213,1548 size=700x222
2026-12-02 09:37:42 UTC  CROP  P15 P15_c01.jpg scan_box=834,1661,1064,1749 size=700x268
2026-12-02 09:37:42 UTC  CROP  P16 P16_c01.jpg scan_box=375,1880,756,1977 size=700x178
2026-12-02 09:37:42 UTC  CROP  P18 P18_c01.jpg scan_box=1295,1983,1415,2060 size=700x449
2026-12-02 09:37:42 UTC  CROP  P19 P19_c01.jpg scan_box=1419,1972,1608,2054 size=700x304
2026-12-02 09:37:42 UTC  CROP  P22 P22_c01.jpg scan_box=180,2195,352,2301 size=700x431 on=G05
2026-12-02 09:37:43 UTC  CROP  P23 P23_c01.jpg scan_box=171,2149,375,2313 size=700x563 on=page.jpg
2026-12-02 09:38:45 UTC  CROP  P19 P19_c02.jpg scan_box=357,2090,568,2159 size=700x229
2026-12-02 09:38:45 UTC  CROP  P21 P21_c01.jpg scan_box=1010,2182,1122,2267 size=700x531
2026-12-02 09:38:45 UTC  CROP  P22 P22_c02.jpg scan_box=23,2241,171,2349 size=700x511 on=page.jpg
2026-12-02 09:38:46 UTC  READINGS  places=17 letters=32 seen_sha256=574b8e738a4170f1e506fa73df65e98d5945e2a1b354f95e1c886366ffe7c665
2026-12-02 09:40:04 UTC  CROP  P07 P07_c01.jpg scan_box=1416,481,1613,549 size=700x242 on=G02
2026-12-02 09:40:04 UTC  CROP  X01 X01_c01.jpg scan_box=986,1465,1106,1549 size=700x490 on=G04
2026-12-02 09:42:02 UTC  CROP  X02 X02_c01.jpg scan_box=370,1881,484,1955 size=700x454 on=G05
2026-12-02 09:42:03 UTC  APPLY  places=17 changed=9 page_sha256=13fa8452309d7419eae933a2dc93b1c0db1e57e9a287588e91860a03e7e44d96 answers_sha256=bdb835d5877bc5c22cb68682f6da1c4cf318f2ec1e3271fa1c63b6b7f06bb4a3 unknown_commands=0
2026-12-02 09:42:03 UTC  DONE  all conditions hold
2026-12-02 10:02:07 UTC  DONE  all conditions hold
```
