# How the run worked: Q16s_03_16_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_03_16_043

Page: cote 16, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 11 |
| PLAIN | 12 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 22 |
| low | 10 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 30 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:58 UTC  PLACES  places=33 pictures=4 his=0 placed_by_map=42
2026-12-02 15:49:08 UTC  CROP  P04 P04_c01.jpg scan_box=1224,173,1426,243 size=700x243
2026-12-02 15:49:08 UTC  CROP  P05 P05_c01.jpg scan_box=349,248,460,310 size=700x391
2026-12-02 15:49:08 UTC  CROP  P06 P06_c01.jpg scan_box=621,247,729,308 size=700x395
2026-12-02 15:49:08 UTC  CROP  P07 P07_c01.jpg scan_box=911,220,1505,306 size=700x101
2026-12-02 15:49:08 UTC  CROP  P14 P14_c01.jpg scan_box=814,1023,914,1089 size=700x462
2026-12-02 15:49:09 UTC  CROP  P15 P15_c01.jpg scan_box=482,1084,991,1162 size=700x107
2026-12-02 15:49:09 UTC  CROP  P16 P16_c01.jpg scan_box=1008,1088,1416,1185 size=700x166
2026-12-02 15:49:09 UTC  CROP  P17 P17_c01.jpg scan_box=866,1170,1313,1267 size=700x152
2026-12-02 15:49:09 UTC  CROP  P18 P18_c01.jpg scan_box=734,1259,914,1339 size=700x311
2026-12-02 15:49:09 UTC  CROP  P19 P19_c01.jpg scan_box=290,1307,506,1373 size=700x214
2026-12-02 15:49:09 UTC  CROP  P20 P20_c01.jpg scan_box=601,1332,671,1379 size=700x470
2026-12-02 15:49:10 UTC  CROP  P21 P21_c01.jpg scan_box=1523,1338,1616,1419 size=700x610
2026-12-02 15:49:38 UTC  CROP  P22 P22_c01.jpg scan_box=219,1373,409,1455 size=700x302
2026-12-02 15:49:38 UTC  CROP  P23 P23_c01.jpg scan_box=799,1400,867,1480 size=595x700
2026-12-02 15:49:38 UTC  CROP  P24 P24_c01.jpg scan_box=917,1403,978,1460 size=700x654
2026-12-02 15:49:39 UTC  CROP  P25 P25_c01.jpg scan_box=975,1402,1067,1456 size=700x411
2026-12-02 15:49:39 UTC  CROP  P26 P26_c01.jpg scan_box=1300,1401,1375,1463 size=700x579
2026-12-02 15:49:39 UTC  CROP  P27 P27_c01.jpg scan_box=1369,1400,1433,1474 size=605x700
2026-12-02 15:49:39 UTC  CROP  P28 P28_c01.jpg scan_box=225,1471,608,1540 size=700x126
2026-12-02 15:49:39 UTC  CROP  P29 P29_c01.jpg scan_box=1342,1472,1408,1524 size=700x552
2026-12-02 15:49:39 UTC  CROP  P30 P30_c01.jpg scan_box=1470,1468,1536,1545 size=600x700
2026-12-02 15:49:40 UTC  CROP  P31 P31_c01.jpg scan_box=952,1543,1219,1601 size=700x152
2026-12-02 15:49:40 UTC  CROP  P32 P32_c01.jpg scan_box=1343,1541,1675,1611 size=700x148
2026-12-02 15:49:40 UTC  CROP  P33 P33_c01.jpg scan_box=905,1594,1448,1670 size=700x98
2026-12-02 15:49:59 UTC  CROP  P34 P34_c01.jpg scan_box=697,1678,760,1757 size=558x700
2026-12-02 15:49:59 UTC  CROP  P35 P35_c01.jpg scan_box=1265,1681,1330,1738 size=700x614
2026-12-02 15:49:59 UTC  CROP  P36 P36_c01.jpg scan_box=1360,1677,1617,1747 size=700x191
2026-12-02 15:49:59 UTC  CROP  P37 P37_c01.jpg scan_box=290,1751,613,1812 size=700x132
2026-12-02 15:50:00 UTC  CROP  P38 P38_c01.jpg scan_box=1028,1755,1238,1814 size=700x197
2026-12-02 15:50:00 UTC  CROP  P39 P39_c01.jpg scan_box=578,1819,953,1887 size=700x127
2026-12-02 15:50:00 UTC  CROP  P40 P40_c01.jpg scan_box=1034,1814,1665,1890 size=700x84
2026-12-02 15:50:00 UTC  CROP  P41 P41_c01.jpg scan_box=655,1899,720,1970 size=641x700
2026-12-02 15:50:00 UTC  CROP  P42 P42_c01.jpg scan_box=1247,1891,1407,1985 size=700x411
2026-12-02 15:51:48 UTC  READINGS  places=33 letters=60 seen_sha256=8b929487a8b10049c19c64ab4ffff222b245d3252b7381a67d9bf2106e8b76df
2026-12-02 15:52:36 UTC  CROP  X01 X01_c01.jpg scan_box=235,812,373,877 size=700x330 on=G02
2026-12-02 15:53:59 UTC  APPLY  places=33 changed=3 page_sha256=fb780cf78237c4458b0ac9536960745dd49162ff7c208b66703825d5b1c1c753 answers_sha256=2bd697e96a4f2f8376a974857c0d78f75533041ea80fcc22107e45eb35df977c unknown_commands=0
2026-12-02 15:53:59 UTC  DONE  all conditions hold
```
