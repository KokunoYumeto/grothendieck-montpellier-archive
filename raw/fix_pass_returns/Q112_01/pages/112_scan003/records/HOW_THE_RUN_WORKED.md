# How the run worked: Q112_01_112_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q112_01_112_003

Page: cote 112, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:03 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=24
2026-12-02 12:26:48 UTC  CROP  P01 P01_c01.jpg scan_box=1280,35,1811,125 size=700x119
2026-12-02 12:26:49 UTC  CROP  P04 P04_c01.jpg scan_box=987,191,1214,271 size=700x247
2026-12-02 12:26:49 UTC  CROP  P05 P05_c01.jpg scan_box=1505,169,1931,432 size=700x432
2026-12-02 12:26:49 UTC  CROP  P05 P05_c02.jpg scan_box=1524,444,2012,579 size=700x194
2026-12-02 12:26:50 UTC  CROP  P06 P06_c01.jpg scan_box=1140,298,1225,393 size=626x700
2026-12-02 12:26:50 UTC  CROP  P07 P07_c01.jpg scan_box=756,425,1188,596 size=700x277
2026-12-02 12:26:50 UTC  CROP  P08 P08_c01.jpg scan_box=429,670,836,799 size=700x222
2026-12-02 12:26:50 UTC  CROP  P11 P11_c01.jpg scan_box=291,874,542,1055 size=700x505
2026-12-02 12:26:51 UTC  CROP  P11 P11_c02.jpg scan_box=934,895,1279,1017 size=700x248
2026-12-02 12:26:51 UTC  CROP  P12 P12_c01.jpg scan_box=1415,930,1885,1043 size=700x168
2026-12-02 12:26:51 UTC  CROP  P13 P13_c01.jpg scan_box=921,1018,1355,1456 size=694x700
2026-12-02 12:26:51 UTC  CROP  P14 P14_c01.jpg scan_box=878,1523,988,1600 size=700x490
2026-12-02 12:26:52 UTC  CROP  P15 P15_c01.jpg scan_box=1021,1502,1282,1615 size=700x303
2026-12-02 12:26:52 UTC  CROP  P16 P16_c01.jpg scan_box=1685,1495,2032,1645 size=700x303
2026-12-02 12:26:52 UTC  CROP  P16 P16_c02.jpg scan_box=2185,1480,2899,1640 size=700x157
2026-12-02 12:27:42 UTC  CROP  P17 P17_c01.jpg scan_box=1469,1713,2085,1797 size=700x95
2026-12-02 12:27:42 UTC  CROP  P18 P18_c01.jpg scan_box=1074,1751,1673,1898 size=700x172
2026-12-02 12:27:42 UTC  CROP  P19 P19_c01.jpg scan_box=331,1912,623,1997 size=700x204
2026-12-02 12:27:42 UTC  CROP  P20 P20_c01.jpg scan_box=1015,1886,1281,1973 size=700x229
2026-12-02 12:27:43 UTC  CROP  P21 P21_c01.jpg scan_box=1607,1875,1712,1955 size=700x533
2026-12-02 12:27:43 UTC  CROP  P22 P22_c01.jpg scan_box=1982,1854,2287,1929 size=700x172
2026-12-02 12:27:44 UTC  CROP  P23 P23_c01.jpg scan_box=2201,1873,2305,1958 size=700x572
2026-12-02 12:27:44 UTC  CROP  P24 P24_c01.jpg scan_box=2596,1883,2743,1984 size=700x481
2026-12-02 12:27:44 UTC  CROP  P25 P25_c01.jpg scan_box=2415,259,2992,447 size=700x228 on=page.jpg
2026-12-02 12:27:44 UTC  CROP  P26 P26_c01.jpg scan_box=2155,441,2867,743 size=700x297 on=page.jpg
2026-12-02 12:27:45 UTC  CROP  P28 P28_c01.jpg scan_box=15,1050,644,1684 size=694x700 on=page.jpg
2026-12-02 12:27:45 UTC  CROP  P31 P31_c01.jpg scan_box=2373,1590,3002,1783 size=700x215 on=page.jpg
2026-12-02 12:28:29 UTC  CROP  P26 P26_c02.jpg scan_box=46,467,317,707 size=700x620 on=page.jpg
2026-12-02 12:29:40 UTC  READINGS  places=24 letters=43 seen_sha256=b07746f53cd77063a4772d20003abcc519a9a7d71c70f7e4efd7d0a476fd80e7
2026-12-02 12:30:49 UTC  CROP  P28 P28_c02.jpg scan_box=1164,1018,1766,1202 size=700x214 on=G03
2026-12-02 12:30:50 UTC  CROP  P31 P31_c02.jpg scan_box=57,1231,556,1658 size=700x599 on=page.jpg
2026-12-02 12:30:50 UTC  CROP  P16 P16_c03.jpg scan_box=2624,1507,2901,1613 size=700x268
2026-12-02 12:30:50 UTC  CROP  X01 X01_c01.jpg scan_box=1018,1660,1316,1749 size=700x209 on=G04
2026-12-02 12:30:50 UTC  CROP  X02 X02_c01.jpg scan_box=2311,1897,2575,1973 size=700x202 on=G04
2026-12-02 12:33:26 UTC  APPLY  places=24 changed=17 page_sha256=83f1216b8a4ebe59e253aa5d88df26e4ec9ae40ae19b69b183fd10fe0648a2eb answers_sha256=263f64589ac0d429be6386b622ffccefdf7534cf7ed8e3e1ee0625ca45f62690 unknown_commands=0
2026-12-02 12:33:27 UTC  DONE  all conditions hold
2026-12-02 13:09:28 UTC  DONE  all conditions hold
```
