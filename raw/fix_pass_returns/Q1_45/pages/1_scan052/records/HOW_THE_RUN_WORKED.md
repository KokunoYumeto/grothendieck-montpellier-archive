# How the run worked: Q1_45_1_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_45_1_052

Page: cote 1, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 19 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 24 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:24 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=38
2026-12-02 08:17:22 UTC  CROP  P01 P01_c01.jpg scan_box=263,61,622,129 size=700x133
2026-12-02 08:17:22 UTC  CROP  P03 P03_c01.jpg scan_box=1228,15,1544,103 size=700x195
2026-12-02 08:17:22 UTC  CROP  P05 P05_c01.jpg scan_box=271,121,712,244 size=700x195
2026-12-02 08:17:22 UTC  CROP  P06 P06_c01.jpg scan_box=1203,159,1494,241 size=700x197
2026-12-02 08:17:22 UTC  CROP  P07 P07_c01.jpg scan_box=311,243,725,303 size=700x101
2026-12-02 08:17:22 UTC  CROP  P08 P08_c01.jpg scan_box=301,318,918,386 size=700x77
2026-12-02 08:17:23 UTC  CROP  P10 P10_c01.jpg scan_box=685,446,980,537 size=700x216
2026-12-02 08:17:23 UTC  CROP  P11 P11_c01.jpg scan_box=899,477,1044,539 size=700x299
2026-12-02 08:17:23 UTC  CROP  P13 P13_c01.jpg scan_box=567,586,659,631 size=700x342
2026-12-02 08:17:23 UTC  CROP  P19 P19_c01.jpg scan_box=658,921,1002,1000 size=700x161
2026-12-02 08:17:23 UTC  CROP  P20 P20_c01.jpg scan_box=703,993,845,1067 size=700x365
2026-12-02 08:17:23 UTC  CROP  P21 P21_c01.jpg scan_box=1292,980,1492,1055 size=700x262
2026-12-02 08:17:24 UTC  CROP  P23 P23_c01.jpg scan_box=1181,1150,1636,1242 size=700x142
2026-12-02 08:17:24 UTC  CROP  P25 P25_c01.jpg scan_box=1066,1259,1223,1336 size=700x343
2026-12-02 08:17:24 UTC  CROP  P26 P26_c01.jpg scan_box=618,1348,892,1407 size=700x151
2026-12-02 08:17:24 UTC  CROP  P27 P27_c01.jpg scan_box=334,1418,660,1513 size=700x204
2026-12-02 08:17:24 UTC  CROP  P28 P28_c01.jpg scan_box=1406,1396,1581,1448 size=700x208
2026-12-02 08:17:24 UTC  CROP  P29 P29_c01.jpg scan_box=491,1504,729,1593 size=700x262
2026-12-02 08:17:24 UTC  CROP  P30 P30_c01.jpg scan_box=1158,1515,1216,1575 size=677x700
2026-12-02 08:17:25 UTC  CROP  P31 P31_c01.jpg scan_box=446,1589,560,1668 size=700x485
2026-12-02 08:17:25 UTC  CROP  P33 P33_c01.jpg scan_box=826,1761,1042,1827 size=700x214
2026-12-02 08:17:25 UTC  CROP  P34 P34_c01.jpg scan_box=1347,1921,1524,2000 size=700x312
2026-12-02 08:17:25 UTC  CROP  P36 P36_c01.jpg scan_box=516,2060,687,2126 size=700x270
2026-12-02 08:17:25 UTC  CROP  P37 P37_c01.jpg scan_box=720,2063,952,2127 size=700x193
2026-12-02 08:17:26 UTC  CROP  P38 P38_c01.jpg scan_box=1102,2077,1187,2124 size=700x387
2026-12-02 08:18:32 UTC  READINGS  places=28 letters=56 seen_sha256=b03a7cae7d8aaced007b584ccc8114c16a09163e6e11d5838a4f08e00b62caa3
2026-12-02 08:19:41 UTC  CROP  P06 P06_c02.jpg scan_box=1035,164,1205,238 size=700x305
2026-12-02 08:19:41 UTC  CROP  P08 P08_c02.jpg scan_box=1204,300,1307,353 size=700x360
2026-12-02 08:21:30 UTC  APPLY  places=28 changed=1 page_sha256=356cf4c0a48e987dc65a04e8f8fad5d1ab89d08f84f10d10ce6c4606cb65a532 answers_sha256=ef4e1b791a008ed3e70c59ead5246d5c86d8a51b483b108c7e7b3aa6c4018fe3 unknown_commands=0
2026-12-02 08:21:30 UTC  DONE  all conditions hold
2026-12-02 08:49:45 UTC  APPLY  places=28 changed=1 page_sha256=356cf4c0a48e987dc65a04e8f8fad5d1ab89d08f84f10d10ce6c4606cb65a532 answers_sha256=2fd8f80fcad46b2724ee24177ab2d0ff440b51a28f4adb29711ff067e722eb14 unknown_commands=0
2026-12-02 08:49:45 UTC  DONE  all conditions hold
2026-12-02 08:55:15 UTC  DONE  all conditions hold
```
