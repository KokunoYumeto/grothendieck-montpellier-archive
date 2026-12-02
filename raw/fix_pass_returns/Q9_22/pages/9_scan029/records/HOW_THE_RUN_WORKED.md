# How the run worked: Q9_22_9_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_22_9_029

Page: cote 9, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 13:20:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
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
| SKELETON | 7 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:03:36 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=13
2026-12-02 13:05:53 UTC  CROP  P01 P01_c01.jpg scan_box=251,92,344,154 size=700x467
2026-12-02 13:05:54 UTC  CROP  P02 P02_c01.jpg scan_box=496,82,736,161 size=700x230
2026-12-02 13:05:54 UTC  CROP  P03 P03_c01.jpg scan_box=993,94,1276,169 size=700x186
2026-12-02 13:05:55 UTC  CROP  P04 P04_c01.jpg scan_box=428,200,516,261 size=700x485
2026-12-02 13:05:55 UTC  CROP  P05 P05_c01.jpg scan_box=226,297,519,373 size=700x182
2026-12-02 13:05:55 UTC  CROP  P06 P06_c01.jpg scan_box=1335,584,1583,665 size=700x229
2026-12-02 13:05:56 UTC  CROP  P09 P09_c01.jpg scan_box=278,986,581,1082 size=700x222
2026-12-02 13:05:56 UTC  CROP  P10 P10_c01.jpg scan_box=215,1116,557,1213 size=700x199 on=G03
2026-12-02 13:05:56 UTC  CROP  P11 P11_c01.jpg scan_box=711,1097,943,1172 size=700x226
2026-12-02 13:05:57 UTC  CROP  P12 P12_c01.jpg scan_box=714,1212,1164,1343 size=700x204 on=G03
2026-12-02 13:05:57 UTC  CROP  P14 P14_c01.jpg scan_box=70,670,418,839 size=700x340
2026-12-02 13:08:21 UTC  READINGS  places=10 letters=20 seen_sha256=d7fe821ea82304bea4d2b7387a7c7dd1a617c4d9f769e06765284d29afe35040
2026-12-02 13:12:11 UTC  CROP  X03 X03_c01.jpg scan_box=663,1339,819,1408 size=700x310 on=G03
2026-12-02 13:12:11 UTC  CROP  X01 X01_c01.jpg scan_box=1111,296,1205,349 size=700x395 on=G01
2026-12-02 13:12:11 UTC  CROP  X02 X02_c01.jpg scan_box=1505,497,1587,548 size=700x435 on=G02
2026-12-02 13:18:24 UTC  APPLY  places=10 changed=4 page_sha256=bab6a2c37794174f6659e2ca3c3fedf15da46b2368c3002764aa3e2beea11305 answers_sha256=5ca9ca8e493be995946ae936077c0543d83235c8021d64b81da6f61739eeb8d4 unknown_commands=0
2026-12-02 13:18:24 UTC  DONE  all conditions hold
2026-12-02 13:20:29 UTC  DONE  all conditions hold
```
