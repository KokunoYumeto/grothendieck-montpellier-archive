# How the run worked: Q21_04_21_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_04_21_025

Page: cote 21, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:29:34 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=30
2026-12-02 09:31:07 UTC  CROP  P01 P01_c01.jpg scan_box=859,68,1467,207 size=700x160 on=page.jpg
2026-12-02 09:31:07 UTC  CROP  P02 P02_c01.jpg scan_box=291,284,431,363 size=700x395
2026-12-02 09:31:07 UTC  CROP  P03 P03_c01.jpg scan_box=289,376,455,483 size=700x451
2026-12-02 09:31:07 UTC  CROP  P04 P04_c01.jpg scan_box=921,392,1226,472 size=700x184
2026-12-02 09:31:08 UTC  CROP  P06 P06_c01.jpg scan_box=1073,607,1216,680 size=700x357
2026-12-02 09:31:08 UTC  CROP  P07 P07_c01.jpg scan_box=787,709,899,784 size=700x469
2026-12-02 09:31:08 UTC  CROP  P10 P10_c01.jpg scan_box=1438,797,1524,876 size=700x643
2026-12-02 09:31:08 UTC  CROP  P11 P11_c01.jpg scan_box=1482,905,1559,991 size=627x700
2026-12-02 09:31:08 UTC  CROP  P13 P13_c01.jpg scan_box=500,1010,585,1069 size=700x486
2026-12-02 09:31:08 UTC  CROP  P15 P15_c01.jpg scan_box=858,1141,1177,1235 size=700x206
2026-12-02 09:31:09 UTC  CROP  P18 P18_c01.jpg scan_box=416,1324,677,1381 size=700x153
2026-12-02 09:31:09 UTC  CROP  P21 P21_c01.jpg scan_box=592,1457,1571,1580 size=700x88 on=page.jpg
2026-12-02 09:31:09 UTC  CROP  P22 P22_c01.jpg scan_box=937,1566,1187,1645 size=700x221
2026-12-02 09:31:09 UTC  CROP  P23 P23_c01.jpg scan_box=406,1675,617,1750 size=700x249
2026-12-02 09:31:09 UTC  CROP  P24 P24_c01.jpg scan_box=717,1656,922,1744 size=700x300
2026-12-02 09:31:09 UTC  CROP  P28 P28_c01.jpg scan_box=566,1829,701,1909 size=700x415
2026-12-02 09:31:09 UTC  CROP  P31 P31_c01.jpg scan_box=126,1166,287,1308 size=700x617
2026-12-02 09:31:10 UTC  CROP  P31 P31_c02.jpg scan_box=447,1935,680,2065 size=700x391
2026-12-02 09:32:56 UTC  CROP  P21 P21_c02.jpg scan_box=1277,1495,1461,1563 size=700x259
2026-12-02 09:32:56 UTC  CROP  P01 P01_c02.jpg scan_box=1322,84,1464,199 size=700x567 on=page.jpg
2026-12-02 09:32:57 UTC  READINGS  places=19 letters=37 seen_sha256=3529da9f33e6365788a871e6c774b995b56b586f0c51275baac51db1400be02f
2026-12-02 09:37:20 UTC  APPLY  places=19 changed=7 page_sha256=297f60c66dbdad49cac200e05d6112853d2c0253f4e3dc06aff4319541fce6b6 answers_sha256=d6904d35cd1c911ba3b29ca988297483aa8ff30316149a65574058d3e47bc46f unknown_commands=0
2026-12-02 09:37:20 UTC  DONE  all conditions hold
2026-12-02 09:45:30 UTC  DONE  all conditions hold
2026-12-02 09:46:15 UTC  DONE  all conditions hold
```
