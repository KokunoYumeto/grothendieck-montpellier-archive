# How the run worked: Q134x2_12_134-2_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_12_134-2_043

Page: cote 134-2, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 16 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| changed, without a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: P11 (none (G03 x1.00)), P12 (none (G03 x1.00)), P13 (none (G03 x1.00)).

## The log

```
2026-12-02 08:30:44 UTC  PLACES  places=30 pictures=7 his=3 placed_by_map=33
2026-12-02 08:31:28 UTC  CROP  P01 P01_c01.jpg scan_box=368,197,553,263 size=700x250
2026-12-02 08:31:28 UTC  CROP  P03 P03_c01.jpg scan_box=1385,257,1488,313 size=700x381
2026-12-02 08:31:28 UTC  CROP  P04 P04_c01.jpg scan_box=1468,243,1583,306 size=700x383
2026-12-02 08:31:28 UTC  CROP  P05 P05_c01.jpg scan_box=1424,317,1494,372 size=700x550
2026-12-02 08:31:28 UTC  CROP  P06 P06_c01.jpg scan_box=1539,315,1642,368 size=700x360
2026-12-02 08:31:28 UTC  CROP  P08 P08_c01.jpg scan_box=1539,373,1648,418 size=700x289
2026-12-02 08:31:29 UTC  CROP  P09 P09_c01.jpg scan_box=1506,424,1666,471 size=700x206
2026-12-02 08:31:29 UTC  CROP  P10 P10_c01.jpg scan_box=1370,580,1617,633 size=700x150
2026-12-02 08:31:29 UTC  CROP  P14 P14_c01.jpg scan_box=958,1131,1035,1194 size=700x573
2026-12-02 08:31:29 UTC  CROP  P15 P15_c01.jpg scan_box=1448,1205,1510,1294 size=488x700
2026-12-02 08:31:29 UTC  CROP  P17 P17_c01.jpg scan_box=634,1400,760,1449 size=700x272
2026-12-02 08:31:29 UTC  CROP  P18 P18_c01.jpg scan_box=158,1502,252,1554 size=700x387
2026-12-02 08:31:30 UTC  CROP  P19 P19_c01.jpg scan_box=163,1761,333,1837 size=700x313
2026-12-02 08:31:30 UTC  CROP  P20 P20_c01.jpg scan_box=1560,1765,1653,1825 size=700x452
2026-12-02 08:31:30 UTC  CROP  P21 P21_c01.jpg scan_box=241,1847,510,1918 size=700x185
2026-12-02 08:31:30 UTC  CROP  P22 P22_c01.jpg scan_box=597,1845,881,1934 size=700x219
2026-12-02 08:31:30 UTC  CROP  P23 P23_c01.jpg scan_box=1037,1839,1213,1945 size=700x422
2026-12-02 08:31:30 UTC  CROP  P24 P24_c01.jpg scan_box=1534,1925,1664,1986 size=700x328
2026-12-02 08:31:30 UTC  CROP  P25 P25_c01.jpg scan_box=320,1978,377,2046 size=587x700
2026-12-02 08:31:31 UTC  CROP  P26 P26_c01.jpg scan_box=481,1983,609,2043 size=700x328
2026-12-02 08:31:31 UTC  CROP  P28 P28_c01.jpg scan_box=1490,1983,1650,2040 size=700x249
2026-12-02 08:31:31 UTC  CROP  P29 P29_c01.jpg scan_box=555,2042,658,2098 size=700x381
2026-12-02 08:31:31 UTC  CROP  P30 P30_c01.jpg scan_box=239,2096,304,2150 size=700x582
2026-12-02 08:31:31 UTC  CROP  P31 P31_c01.jpg scan_box=887,2137,948,2198 size=700x700
2026-12-02 08:31:31 UTC  CROP  P32 P32_c01.jpg scan_box=950,2138,1006,2208 size=560x700
2026-12-02 08:31:32 UTC  CROP  P33 P33_c01.jpg scan_box=1001,2137,1076,2194 size=700x532
2026-12-02 08:31:32 UTC  CROP  P37 P37_c01.jpg scan_box=21,1744,162,1839 size=700x472 on=G06
2026-12-02 08:33:29 UTC  READINGS  places=30 letters=60 seen_sha256=89938aa1690c21fccb11b81703ff3591e746b4bda6ea90692cccf6f2a31ba52c
2026-12-02 08:35:33 UTC  CROP  P37 P37_c02.jpg scan_box=49,1217,151,1316 size=700x679 on=G04
2026-12-02 08:35:33 UTC  CROP  X01 X01_c01.jpg scan_box=300,154,557,232 size=700x212 on=G01
2026-12-02 08:35:34 UTC  CROP  X02 X02_c01.jpg scan_box=1070,694,1172,790 size=700x659 on=G03
2026-12-02 08:36:44 UTC  CROP  X01 X01_c02.jpg scan_box=349,253,437,302 size=700x390 on=G01
2026-12-02 08:39:13 UTC  APPLY  places=30 changed=12 page_sha256=79359b36a175969f4913726be91d5c17939535ec265dcf0886d39bf5d17b091c answers_sha256=5de75bc299e77fdf820d1c6e8205dfe6c97780c5c6bacfac97c1edd50985c9b8 unknown_commands=0
2026-12-02 08:39:13 UTC  DONE  all conditions hold
2026-12-02 08:50:31 UTC  APPLY  places=30 changed=22 page_sha256=d05c2c7f1dbd300b054452289480657079893a637c4e755472e7c9da9afcfab6 answers_sha256=8e9dbd395fe6929492d7ea81e6fa29e7422f7485df0d8a7dfdfe687ea21dfe45 unknown_commands=0
2026-12-02 08:50:31 UTC  DONE  all conditions hold
2026-12-02 08:53:17 UTC  DONE  all conditions hold
```
