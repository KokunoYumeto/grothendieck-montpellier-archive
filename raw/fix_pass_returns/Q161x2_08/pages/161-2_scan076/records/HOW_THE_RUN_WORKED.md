# How the run worked: Q161x2_08_161-2_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_08_161-2_076

Page: cote 161-2, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 09:00:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 20 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:05 UTC  PLACES  places=25 pictures=8 his=0 placed_by_map=41
2026-12-02 08:35:33 UTC  CROP  P01 P01_c01.jpg scan_box=786,132,1171,224 size=700x167
2026-12-02 08:35:33 UTC  CROP  P03 P03_c01.jpg scan_box=1045,279,1189,334 size=700x267
2026-12-02 08:35:34 UTC  CROP  P04 P04_c01.jpg scan_box=959,417,1242,551 size=700x331
2026-12-02 08:35:34 UTC  CROP  P05 P05_c01.jpg scan_box=1231,476,1672,560 size=700x133
2026-12-02 08:35:34 UTC  CROP  P05 P05_c02.jpg scan_box=204,561,584,630 size=700x127
2026-12-02 08:35:34 UTC  CROP  P07 P07_c01.jpg scan_box=457,815,972,877 size=700x84
2026-12-02 08:35:35 UTC  CROP  P08 P08_c01.jpg scan_box=1354,804,1464,875 size=700x452
2026-12-02 08:35:35 UTC  CROP  P09 P09_c01.jpg scan_box=260,867,458,951 size=700x297
2026-12-02 08:35:35 UTC  CROP  P11 P11_c01.jpg scan_box=352,950,465,1020 size=700x434
2026-12-02 08:35:36 UTC  CROP  P15 P15_c01.jpg scan_box=675,1004,1063,1061 size=700x103
2026-12-02 08:35:36 UTC  CROP  P15 P15_c02.jpg scan_box=1346,997,1511,1045 size=700x204
2026-12-02 08:35:36 UTC  CROP  P17 P17_c01.jpg scan_box=287,1228,592,1302 size=700x170
2026-12-02 08:35:37 UTC  CROP  P19 P19_c01.jpg scan_box=1421,1244,1622,1295 size=700x178
2026-12-02 08:35:37 UTC  CROP  P20 P20_c01.jpg scan_box=834,1310,1038,1360 size=700x172
2026-12-02 08:35:37 UTC  CROP  P22 P22_c01.jpg scan_box=999,1361,1267,1451 size=700x235
2026-12-02 08:35:37 UTC  CROP  P23 P23_c01.jpg scan_box=266,1456,378,1508 size=700x325
2026-12-02 08:35:38 UTC  CROP  P24 P24_c01.jpg scan_box=976,1511,1113,1582 size=700x363 on=G05
2026-12-02 08:35:38 UTC  CROP  P25 P25_c01.jpg scan_box=1158,1578,1704,1647 size=700x88
2026-12-02 08:35:38 UTC  CROP  P27 P27_c01.jpg scan_box=698,1648,900,1718 size=700x243
2026-12-02 08:35:38 UTC  CROP  P30 P30_c01.jpg scan_box=376,1785,689,1859 size=700x165
2026-12-02 08:35:39 UTC  CROP  P36 P36_c01.jpg scan_box=529,2467,590,2540 size=585x700
2026-12-02 08:35:39 UTC  CROP  P37 P37_c01.jpg scan_box=929,2477,1143,2538 size=700x200
2026-12-02 08:35:39 UTC  CROP  P40 P40_c01.jpg scan_box=638,2694,724,2747 size=700x431
2026-12-02 08:35:39 UTC  CROP  P42 P42_c01.jpg scan_box=13,1071,295,1460 size=507x700 on=page.jpg
2026-12-02 08:35:39 UTC  CROP  P42 P42_c02.jpg scan_box=8,1393,322,1826 size=508x700 on=page.jpg
2026-12-02 08:35:40 UTC  CROP  P42 P42_c03.jpg scan_box=8,1742,282,2250 size=378x700 on=page.jpg
2026-12-02 08:35:40 UTC  CROP  P43 P43_c01.jpg scan_box=13,2253,339,2611 size=637x700 on=page.jpg
2026-12-02 08:38:00 UTC  READINGS  places=25 letters=50 seen_sha256=5ed0b08a330849018930ef6e7b1d093d651a6f075e59adebb35106d45449bfbb
2026-12-02 08:39:21 UTC  CROP  P02 P02_c01.jpg scan_box=1285,214,1331,266 size=619x700
2026-12-02 08:39:21 UTC  CROP  P05 P05_c03.jpg scan_box=983,555,1054,609 size=700x532
2026-12-02 08:39:22 UTC  CROP  P43 P43_c02.jpg scan_box=185,2346,304,2444 size=700x576 on=page.jpg
2026-12-02 08:39:22 UTC  CROP  X01 X01_c01.jpg scan_box=278,1102,332,1161 size=641x700 on=G03
2026-12-02 08:42:14 UTC  APPLY  places=25 changed=5 page_sha256=e6c5cb42f8efca91d9dfad1a737edd7c3d42186e7b8602c080b33d14f7a82e8a answers_sha256=d236132875b854f3a0ba7186923731612d1f1fcf00528a6b4144070a407a79ec unknown_commands=0
2026-12-02 08:42:14 UTC  DONE  all conditions hold
2026-12-02 09:00:32 UTC  DONE  all conditions hold
```
