# How the run worked: Q134x2_18_134-2_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_18_134-2_009

Page: cote 134-2, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:06:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:27 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=11
2026-12-02 12:34:13 UTC  CROP  P01 P01_c01.jpg scan_box=252,73,399,174 size=700x481
2026-12-02 12:34:13 UTC  CROP  P02 P02_c01.jpg scan_box=1225,112,1644,196 size=700x140
2026-12-02 12:34:13 UTC  CROP  P03 P03_c01.jpg scan_box=1464,243,1578,322 size=700x485
2026-12-02 12:34:14 UTC  CROP  P04 P04_c01.jpg scan_box=124,304,489,369 size=700x125 on=page.jpg
2026-12-02 12:34:14 UTC  CROP  P05 P05_c01.jpg scan_box=124,429,521,497 size=700x120 on=page.jpg
2026-12-02 12:34:14 UTC  CROP  P07 P07_c01.jpg scan_box=249,882,667,961 size=700x132
2026-12-02 12:34:14 UTC  CROP  P08 P08_c01.jpg scan_box=246,1112,413,1241 size=700x541
2026-12-02 12:34:14 UTC  CROP  P09 P09_c01.jpg scan_box=251,1254,403,1441 size=569x700
2026-12-02 12:34:14 UTC  CROP  P10 P10_c01.jpg scan_box=1088,1686,1364,1789 size=700x261
2026-12-02 12:34:14 UTC  CROP  P11 P11_c01.jpg scan_box=276,1911,452,2055 size=700x573
2026-12-02 12:34:54 UTC  READINGS  places=10 letters=19 seen_sha256=19bf19116a586f17e350026f25e9142784c4028b1c1dbf373ab5622d88900312
2026-12-02 12:35:35 UTC  CROP  P09 P09_c02.jpg scan_box=251,1440,460,1591 size=700x506
2026-12-02 12:35:36 UTC  CROP  X01 X01_c01.jpg scan_box=251,1258,395,1371 size=700x549 on=G03
2026-12-02 12:36:15 UTC  APPLY  places=10 changed=2 page_sha256=af46fbec6ab1046654f90b960fcec917d15b37a27f03c5442e80e8b7431aa125 answers_sha256=17948de954f9b5b6c8c533a90f95984230a823f1ce07e9ec080be8d6ef24c726 unknown_commands=0
2026-12-02 12:36:15 UTC  DONE  all conditions hold
2026-12-02 13:03:55 UTC  APPLY  places=10 changed=4 page_sha256=ea906dc2e0bf9553d7e3b32623b6107fbf1fb5487a006bc87edcc96a069bcb18 answers_sha256=a368a3440b8ed03de74a72df7a071cc9f0d0112bff0297e3fa3b283fc1ab0c9c unknown_commands=0
2026-12-02 13:03:55 UTC  DONE  all conditions hold
2026-12-02 13:06:39 UTC  DONE  all conditions hold
```
