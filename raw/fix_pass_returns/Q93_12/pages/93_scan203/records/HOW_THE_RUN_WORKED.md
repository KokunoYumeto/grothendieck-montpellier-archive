# How the run worked: Q93_12_93_203

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_12_93_203

Page: cote 93, scan 203. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 20 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:50 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=35
2026-12-02 08:51:46 UTC  CROP  P01 P01_c01.jpg scan_box=1265,55,1356,133 size=700x600
2026-12-02 08:51:46 UTC  CROP  P02 P02_c01.jpg scan_box=1361,75,1462,130 size=700x381
2026-12-02 08:51:46 UTC  CROP  P03 P03_c01.jpg scan_box=1473,75,1544,127 size=700x513
2026-12-02 08:51:47 UTC  CROP  P04 P04_c01.jpg scan_box=1061,119,1227,188 size=700x291
2026-12-02 08:51:47 UTC  CROP  P06 P06_c01.jpg scan_box=873,262,984,340 size=700x492
2026-12-02 08:51:47 UTC  CROP  P08 P08_c01.jpg scan_box=996,383,1098,426 size=700x295
2026-12-02 08:51:47 UTC  CROP  P09 P09_c01.jpg scan_box=1152,347,1260,430 size=700x538
2026-12-02 08:51:47 UTC  CROP  P09 P09_c02.jpg scan_box=1321,343,1461,436 size=700x465
2026-12-02 08:51:48 UTC  CROP  P10 P10_c01.jpg scan_box=1487,344,1657,440 size=700x395
2026-12-02 08:51:48 UTC  CROP  P11 P11_c01.jpg scan_box=381,544,1041,624 size=700x85 on=G02
2026-12-02 08:51:48 UTC  CROP  P12 P12_c01.jpg scan_box=616,728,807,869 size=700x517
2026-12-02 08:51:48 UTC  CROP  P12 P12_c02.jpg scan_box=998,677,1344,776 size=700x200
2026-12-02 08:51:48 UTC  CROP  P13 P13_c01.jpg scan_box=711,922,827,985 size=700x380
2026-12-02 08:51:48 UTC  CROP  P15 P15_c01.jpg scan_box=1187,945,1302,1009 size=700x390
2026-12-02 08:51:48 UTC  CROP  P16 P16_c01.jpg scan_box=1441,1012,1638,1112 size=700x355
2026-12-02 08:51:49 UTC  CROP  P17 P17_c01.jpg scan_box=1358,1103,1661,1233 size=700x300
2026-12-02 08:51:49 UTC  CROP  P18 P18_c01.jpg scan_box=457,1289,535,1351 size=700x556
2026-12-02 08:51:49 UTC  CROP  P21 P21_c01.jpg scan_box=842,1316,1249,1463 size=700x253
2026-12-02 08:51:49 UTC  CROP  P22 P22_c01.jpg scan_box=1267,1335,1504,1407 size=700x213
2026-12-02 08:51:49 UTC  CROP  P23 P23_c01.jpg scan_box=359,1501,509,1585 size=700x392
2026-12-02 08:51:49 UTC  CROP  P25 P25_c01.jpg scan_box=362,1563,1209,1648 size=700x70
2026-12-02 08:51:50 UTC  CROP  P26 P26_c01.jpg scan_box=362,1638,563,1719 size=700x282
2026-12-02 08:51:50 UTC  CROP  P27 P27_c01.jpg scan_box=1462,1577,1535,1650 size=700x700
2026-12-02 08:51:50 UTC  CROP  P29 P29_c01.jpg scan_box=1148,1643,1575,1752 size=700x179
2026-12-02 08:51:50 UTC  CROP  P31 P31_c01.jpg scan_box=701,1762,1148,1876 size=700x179
2026-12-02 08:51:50 UTC  CROP  P32 P32_c01.jpg scan_box=1489,1713,1645,1827 size=700x512
2026-12-02 08:51:50 UTC  CROP  P33 P33_c01.jpg scan_box=1052,1873,1422,1927 size=700x102
2026-12-02 08:53:17 UTC  READINGS  places=26 letters=51 seen_sha256=e9497fcf6dc465c1270d1e5ef9646810c016ad16a03fab00095222cf74990e93
2026-12-02 08:54:09 UTC  CROP  X01 X01_c01.jpg scan_box=715,1080,790,1143 size=700x588 on=G02
2026-12-02 08:57:00 UTC  APPLY  places=26 changed=6 page_sha256=741552fc0266982b063d25412e741fdf27e3c55857ae159d7db64d4bf3bcb616 answers_sha256=035f2de2cafd06646efb0e8a71d30c3250b821be5a11fa8d06f5ee44e45aa015 unknown_commands=0
2026-12-02 08:57:00 UTC  DONE  all conditions hold
2026-12-02 09:31:22 UTC  DONE  all conditions hold
2026-12-02 09:34:19 UTC  DONE  all conditions hold
```
