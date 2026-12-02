# How the run worked: Q33_02_33_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_02_33_032

Page: cote 33, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P14 (none (G04 x1.00)).

## The log

```
2026-12-02 11:32:21 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-02 11:32:55 UTC  CROP  P01 P01_c01.jpg scan_box=307,223,865,326 size=700x129 on=page.jpg
2026-12-02 11:32:55 UTC  CROP  P02 P02_c01.jpg scan_box=314,618,412,691 size=700x521
2026-12-02 11:32:55 UTC  CROP  P03 P03_c01.jpg scan_box=683,590,851,686 size=700x400
2026-12-02 11:32:55 UTC  CROP  P05 P05_c01.jpg scan_box=524,726,717,817 size=700x330
2026-12-02 11:32:56 UTC  CROP  P06 P06_c01.jpg scan_box=834,769,1077,870 size=700x291
2026-12-02 11:32:56 UTC  CROP  P07 P07_c01.jpg scan_box=823,851,1005,963 size=700x431
2026-12-02 11:32:56 UTC  CROP  P08 P08_c01.jpg scan_box=1406,831,1563,942 size=700x495
2026-12-02 11:32:56 UTC  CROP  P09 P09_c01.jpg scan_box=311,1012,475,1112 size=700x427
2026-12-02 11:32:56 UTC  CROP  P10 P10_c01.jpg scan_box=974,987,1133,1087 size=700x440
2026-12-02 11:32:56 UTC  CROP  P12 P12_c01.jpg scan_box=242,1326,716,1475 size=700x220
2026-12-02 11:32:56 UTC  CROP  P15 P15_c01.jpg scan_box=735,1761,936,1861 size=700x348
2026-12-02 11:32:57 UTC  CROP  P16 P16_c01.jpg scan_box=319,1884,718,1979 size=700x167
2026-12-02 11:32:57 UTC  CROP  P17 P17_c01.jpg scan_box=912,2029,1130,2120 size=700x292
2026-12-02 11:33:29 UTC  CROP  P12 P12_c02.jpg scan_box=420,1329,509,1398 size=700x543
2026-12-02 11:33:29 UTC  CROP  X01 X01_c01.jpg scan_box=339,2048,569,2118 size=700x213 on=G05
2026-12-02 11:33:30 UTC  CROP  X02 X02_c01.jpg scan_box=856,384,1079,482 size=700x308 on=G02
2026-12-02 11:33:57 UTC  READINGS  places=14 letters=28 seen_sha256=22fed392ba446265bac9d2ba10edb978cb2a15796d0fafb6f52a83159447e9c5
2026-12-02 11:35:47 UTC  APPLY  places=14 changed=9 page_sha256=2527c895cb10eb11350c45cb2051232b70de193bbec2cd9d8fac80bb934d70b4 answers_sha256=5093913c9ca000c6577e4d6eeb91a43f5824a54db2a39bd9ec6ad6295b22e5aa unknown_commands=0
2026-12-02 11:35:47 UTC  DONE  all conditions hold
2026-12-02 12:08:45 UTC  DONE  all conditions hold
```
