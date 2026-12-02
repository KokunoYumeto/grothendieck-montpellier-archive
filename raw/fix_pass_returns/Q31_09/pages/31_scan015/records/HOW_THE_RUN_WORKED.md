# How the run worked: Q31_09_31_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_09_31_015

Page: cote 31, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 25 |
| low | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:00 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=36
2026-12-02 12:44:10 UTC  CROP  P03 P03_c01.jpg scan_box=711,223,785,279 size=700x530
2026-12-02 12:44:10 UTC  CROP  P04 P04_c01.jpg scan_box=257,267,648,340 size=700x131
2026-12-02 12:44:10 UTC  CROP  P06 P06_c01.jpg scan_box=274,382,505,456 size=700x224
2026-12-02 12:44:10 UTC  CROP  P11 P11_c01.jpg scan_box=1384,474,1527,563 size=700x436
2026-12-02 12:44:10 UTC  CROP  P11 P11_c02.jpg scan_box=1524,470,1656,562 size=700x488
2026-12-02 12:44:11 UTC  CROP  P12 P12_c01.jpg scan_box=499,594,1006,685 size=700x126
2026-12-02 12:44:11 UTC  CROP  P12 P12_c02.jpg scan_box=633,693,707,841 size=350x700
2026-12-02 12:44:11 UTC  CROP  P12 P12_c03.jpg scan_box=717,761,1168,852 size=700x141
2026-12-02 12:44:11 UTC  CROP  P13 P13_c01.jpg scan_box=523,860,666,932 size=700x352
2026-12-02 12:44:12 UTC  CROP  P14 P14_c01.jpg scan_box=683,904,826,1014 size=700x538
2026-12-02 12:44:12 UTC  CROP  P14 P14_c02.jpg scan_box=891,903,1095,1030 size=700x436
2026-12-02 12:44:12 UTC  CROP  P15 P15_c01.jpg scan_box=332,1054,557,1188 size=700x417
2026-12-02 12:44:12 UTC  CROP  P15 P15_c02.jpg scan_box=667,1058,853,1166 size=700x406
2026-12-02 12:44:13 UTC  CROP  P15 P15_c03.jpg scan_box=969,1037,1213,1255 size=700x625
2026-12-02 12:44:13 UTC  CROP  P16 P16_c01.jpg scan_box=628,1259,812,1342 size=700x316
2026-12-02 12:44:13 UTC  CROP  P17 P17_c01.jpg scan_box=1102,1188,1573,1337 size=700x221
2026-12-02 12:44:59 UTC  CROP  P12 P12_c04.jpg scan_box=1024,679,1154,827 size=615x700
2026-12-02 12:44:59 UTC  CROP  P19 P19_c01.jpg scan_box=462,1350,795,1444 size=700x198
2026-12-02 12:44:59 UTC  CROP  P20 P20_c01.jpg scan_box=301,1471,666,1542 size=700x136
2026-12-02 12:44:59 UTC  CROP  P21 P21_c01.jpg scan_box=894,1441,1060,1525 size=700x354
2026-12-02 12:45:00 UTC  CROP  P22 P22_c01.jpg scan_box=336,1545,455,1622 size=700x453
2026-12-02 12:45:00 UTC  CROP  P23 P23_c01.jpg scan_box=876,1543,1192,1627 size=700x186
2026-12-02 12:45:00 UTC  CROP  P24 P24_c01.jpg scan_box=377,1623,726,1742 size=700x239
2026-12-02 12:45:00 UTC  CROP  P26 P26_c01.jpg scan_box=1174,1742,1373,1831 size=700x313
2026-12-02 12:45:00 UTC  CROP  P26 P26_c02.jpg scan_box=1465,1725,1674,1821 size=700x322
2026-12-02 12:45:01 UTC  CROP  P27 P27_c01.jpg scan_box=510,1866,756,1924 size=700x165
2026-12-02 12:45:01 UTC  CROP  P28 P28_c01.jpg scan_box=782,1828,872,1932 size=606x700
2026-12-02 12:45:01 UTC  CROP  P28 P28_c02.jpg scan_box=923,1836,1204,1937 size=700x252
2026-12-02 12:45:01 UTC  CROP  P30 P30_c01.jpg scan_box=924,1935,1056,1997 size=700x329
2026-12-02 12:45:02 UTC  CROP  P31 P31_c01.jpg scan_box=1074,1925,1185,1987 size=700x391
2026-12-02 12:45:02 UTC  CROP  P32 P32_c01.jpg scan_box=1183,1925,1315,1984 size=700x313
2026-12-02 12:45:02 UTC  CROP  P36 P36_c01.jpg scan_box=1464,1991,1654,2080 size=700x328
2026-12-02 12:45:49 UTC  READINGS  places=29 letters=57 seen_sha256=062b5ff6ff9e524221e58a7abcbe735dfb6f43c21bc21286edaea73bbdad0ff2
2026-12-02 12:47:09 UTC  CROP  P25 P25_c01.jpg scan_box=1006,1746,1136,1816 size=700x377
2026-12-02 12:49:31 UTC  APPLY  places=29 changed=9 page_sha256=1a394879feb400a02e3f9eba114d81d4e61506cefefab9f6eef4314836b8cc30 answers_sha256=e64b4fc9717e4944dae58c5a0874b4df1b3809e1c603fe65d9b597138a5957a2 unknown_commands=0
2026-12-02 12:49:31 UTC  DONE  all conditions hold
2026-12-02 12:55:53 UTC  DONE  all conditions hold
```
