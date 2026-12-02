# How the run worked: Q161x2_08_161-2_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_08_161-2_075

Page: cote 161-2, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 09:00:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 26 |
| low | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 29 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:24 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=59
2026-12-02 08:25:29 UTC  CROP  P01 P01_c01.jpg scan_box=248,161,483,237 size=700x226
2026-12-02 08:25:29 UTC  CROP  P02 P02_c01.jpg scan_box=479,170,534,222 size=700x662
2026-12-02 08:25:29 UTC  CROP  P03 P03_c01.jpg scan_box=531,156,1034,237 size=700x113
2026-12-02 08:25:29 UTC  CROP  P04 P04_c01.jpg scan_box=1035,169,1141,237 size=700x449
2026-12-02 08:25:29 UTC  CROP  P05 P05_c01.jpg scan_box=1159,182,1469,238 size=700x126
2026-12-02 08:25:29 UTC  CROP  P06 P06_c01.jpg scan_box=247,249,725,318 size=700x101
2026-12-02 08:25:30 UTC  CROP  P10 P10_c01.jpg scan_box=1495,314,1696,373 size=700x205
2026-12-02 08:25:30 UTC  CROP  P10 P10_c02.jpg scan_box=254,396,361,442 size=700x301
2026-12-02 08:25:30 UTC  CROP  P13 P13_c01.jpg scan_box=1099,449,1377,521 size=700x181
2026-12-02 08:25:30 UTC  CROP  P14 P14_c01.jpg scan_box=1380,434,1526,508 size=700x355
2026-12-02 08:25:30 UTC  CROP  P15 P15_c01.jpg scan_box=1539,461,1607,505 size=700x453
2026-12-02 08:25:30 UTC  CROP  P16 P16_c01.jpg scan_box=251,536,310,581 size=700x534
2026-12-02 08:25:30 UTC  CROP  P18 P18_c01.jpg scan_box=906,529,1010,580 size=700x343
2026-12-02 08:25:31 UTC  CROP  P20 P20_c01.jpg scan_box=384,603,591,674 size=700x240
2026-12-02 08:25:31 UTC  CROP  P24 P24_c01.jpg scan_box=883,664,1225,721 size=700x117
2026-12-02 08:25:31 UTC  CROP  P25 P25_c01.jpg scan_box=1246,651,1303,707 size=700x688
2026-12-02 08:25:31 UTC  CROP  P26 P26_c01.jpg scan_box=250,728,324,786 size=700x549
2026-12-02 08:25:31 UTC  CROP  P28 P28_c01.jpg scan_box=1503,733,1589,784 size=700x415
2026-12-02 08:25:31 UTC  CROP  P29 P29_c01.jpg scan_box=847,778,969,856 size=700x448
2026-12-02 08:25:31 UTC  CROP  P31 P31_c01.jpg scan_box=240,868,402,928 size=700x259
2026-12-02 08:25:32 UTC  CROP  P36 P36_c01.jpg scan_box=282,1002,683,1106 size=700x182
2026-12-02 08:25:32 UTC  CROP  P37 P37_c01.jpg scan_box=1100,981,1521,1097 size=700x193
2026-12-02 08:25:32 UTC  CROP  P40 P40_c01.jpg scan_box=482,1285,634,1354 size=700x318
2026-12-02 08:25:32 UTC  CROP  P41 P41_c01.jpg scan_box=687,1278,950,1353 size=700x200
2026-12-02 08:25:32 UTC  CROP  P43 P43_c01.jpg scan_box=1222,1256,1628,1333 size=700x133
2026-12-02 08:25:32 UTC  CROP  P44 P44_c01.jpg scan_box=801,1330,1318,1397 size=700x91
2026-12-02 08:25:32 UTC  CROP  P45 P45_c01.jpg scan_box=1514,1327,1712,1409 size=700x290
2026-12-02 08:25:33 UTC  CROP  P46 P46_c01.jpg scan_box=273,1409,896,1481 size=700x81
2026-12-02 08:25:33 UTC  CROP  P47 P47_c01.jpg scan_box=277,1478,668,1548 size=700x125
2026-12-02 08:25:33 UTC  CROP  P49 P49_c01.jpg scan_box=719,1535,1323,1604 size=700x80
2026-12-02 08:25:33 UTC  CROP  P50 P50_c01.jpg scan_box=525,1596,818,1678 size=700x196
2026-12-02 08:25:33 UTC  CROP  P51 P51_c01.jpg scan_box=1088,1616,1236,1680 size=700x303
2026-12-02 08:25:34 UTC  CROP  P52 P52_c01.jpg scan_box=1352,1616,1523,1673 size=700x233
2026-12-02 08:25:34 UTC  CROP  P53 P53_c01.jpg scan_box=753,1691,832,1740 size=700x434
2026-12-02 08:25:34 UTC  CROP  P54 P54_c01.jpg scan_box=1056,1694,1116,1744 size=700x583
2026-12-02 08:25:34 UTC  CROP  P60 P60_c01.jpg scan_box=11,620,255,1139 size=329x700 on=page.jpg
2026-12-02 08:27:25 UTC  READINGS  places=36 letters=72 seen_sha256=350b337101b4b12a60af30cee437b91bfe564898c82bfb55ea601be3bd1f578b
2026-12-02 08:30:44 UTC  CROP  X01 X01_c01.jpg scan_box=1282,1458,1348,1533 size=616x700 on=G04
2026-12-02 08:34:04 UTC  APPLY  places=36 changed=6 page_sha256=dc9549c7038d2b935fdb2c5596a0b85024e7da34bfb7afd4b6bd20ea67e334d4 answers_sha256=395c2bf81a3e7ff3b0ba58eca05d6fa8c8d83d2053b7f9fa44ccaec0bfaa68bc unknown_commands=0
2026-12-02 08:34:04 UTC  DONE  all conditions hold
2026-12-02 09:00:32 UTC  DONE  all conditions hold
```
