# How the run worked: Q137_17_137_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_17_137_083

Page: cote 137, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:17:26 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=20
2026-12-03 12:18:39 UTC  CROP  P02 P02_c01.jpg scan_box=226,124,585,211 size=700x170 on=page.jpg
2026-12-03 12:18:39 UTC  CROP  P03 P03_c01.jpg scan_box=434,210,531,311 size=672x700
2026-12-03 12:18:39 UTC  CROP  P03 P03_c02.jpg scan_box=710,195,1075,269 size=700x142
2026-12-03 12:18:39 UTC  CROP  P04 P04_c01.jpg scan_box=669,245,1186,365 size=700x162
2026-12-03 12:18:39 UTC  CROP  P05 P05_c01.jpg scan_box=456,394,812,485 size=700x179
2026-12-03 12:18:40 UTC  CROP  P05 P05_c02.jpg scan_box=1015,391,1215,470 size=700x276
2026-12-03 12:18:40 UTC  CROP  P06 P06_c01.jpg scan_box=707,697,915,793 size=700x323
2026-12-03 12:18:40 UTC  CROP  P06 P06_c02.jpg scan_box=692,762,1170,841 size=700x116
2026-12-03 12:18:40 UTC  CROP  P06 P06_c03.jpg scan_box=562,867,710,985 size=700x558
2026-12-03 12:18:40 UTC  CROP  P06 P06_c04.jpg scan_box=932,874,1400,999 size=700x187 on=page.jpg
2026-12-03 12:18:40 UTC  CROP  P07 P07_c01.jpg scan_box=900,1078,1010,1141 size=700x401 on=G03
2026-12-03 12:18:40 UTC  CROP  P08 P08_c01.jpg scan_box=1098,1385,1412,1457 size=700x161 on=G04
2026-12-03 12:18:41 UTC  CROP  P09 P09_c01.jpg scan_box=319,1246,792,1312 size=700x98
2026-12-03 12:18:41 UTC  CROP  P10 P10_c01.jpg scan_box=1024,1218,1397,1319 size=700x190 on=G04
2026-12-03 12:18:41 UTC  CROP  P11 P11_c01.jpg scan_box=674,1332,801,1391 size=700x325
2026-12-03 12:18:41 UTC  CROP  P13 P13_c01.jpg scan_box=342,1480,548,1568 size=700x299
2026-12-03 12:18:41 UTC  CROP  P14 P14_c01.jpg scan_box=698,1451,905,1534 size=700x281
2026-12-03 12:18:41 UTC  CROP  P15 P15_c01.jpg scan_box=326,1581,486,1655 size=700x324
2026-12-03 12:18:41 UTC  CROP  P16 P16_c01.jpg scan_box=975,1541,1204,1618 size=700x235
2026-12-03 12:18:42 UTC  CROP  P17 P17_c01.jpg scan_box=347,1766,437,1839 size=700x568
2026-12-03 12:18:42 UTC  CROP  P19 P19_c01.jpg scan_box=686,1897,849,1975 size=700x335
2026-12-03 12:18:42 UTC  CROP  P19 P19_c02.jpg scan_box=580,1863,700,1945 size=700x478
2026-12-03 12:18:42 UTC  CROP  P20 P20_c01.jpg scan_box=1071,2058,1476,2190 size=700x228 on=page.jpg
2026-12-03 12:18:42 UTC  CROP  P21 P21_c01.jpg scan_box=317,2141,1264,2224 size=700x61 on=page.jpg
2026-12-03 12:18:42 UTC  CROP  P22 P22_c01.jpg scan_box=98,1949,408,2138 size=700x427 on=page.jpg
2026-12-03 12:18:43 UTC  CROP  P23 P23_c01.jpg scan_box=308,1954,463,2058 size=700x470 on=G05
2026-12-03 12:18:43 UTC  CROP  P24 P24_c01.jpg scan_box=292,2005,372,2206 size=279x700 on=G06
2026-12-03 12:18:43 UTC  CROP  P25 P25_c01.jpg scan_box=211,2111,1453,2224 size=700x64 on=page.jpg
2026-12-03 12:20:47 UTC  READINGS  places=23 letters=42 seen_sha256=02d0c8461e39bc83a21d7ee84d7fd4a49f924aa88bf0b5086911bf3a1872544e
2026-12-03 12:22:14 UTC  CROP  X01 X01_c01.jpg scan_box=1074,1153,1387,1229 size=700x170 on=G04
2026-12-03 12:23:57 UTC  APPLY  places=23 changed=18 page_sha256=41971f3594328bb00de9f587627c1c36c7ce55e8940c4dc5d66b924120244b00 answers_sha256=64d4cecb1eb42cfd155477115c5c981b7d6504da9330f0aacce0387c8eb213d0 unknown_commands=0
2026-12-03 12:23:57 UTC  DONE  all conditions hold
2026-12-03 12:30:58 UTC  APPLY  places=23 changed=18 page_sha256=41971f3594328bb00de9f587627c1c36c7ce55e8940c4dc5d66b924120244b00 answers_sha256=37fb08ff54c8805891b31b89df29a9e8362d8d329ee71bfa2f27b5f6e4682546 unknown_commands=0
2026-12-03 12:30:58 UTC  DONE  all conditions hold
2026-12-03 12:32:00 UTC  DONE  all conditions hold
```
