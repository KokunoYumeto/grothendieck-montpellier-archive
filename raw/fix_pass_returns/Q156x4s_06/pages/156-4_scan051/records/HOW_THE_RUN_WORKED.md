# How the run worked: Q156x4s_06_156-4_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_06_156-4_051

Page: cote 156-4, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:01 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=37
2026-12-02 15:49:32 UTC  CROP  P02 P02_c01.jpg scan_box=887,95,985,166 size=700x507
2026-12-02 15:49:32 UTC  CROP  P07 P07_c01.jpg scan_box=1349,525,1517,593 size=700x283
2026-12-02 15:49:32 UTC  CROP  P10 P10_c01.jpg scan_box=326,917,479,1006 size=700x407
2026-12-02 15:49:32 UTC  CROP  P11 P11_c01.jpg scan_box=810,884,912,977 size=700x638
2026-12-02 15:49:32 UTC  CROP  P12 P12_c01.jpg scan_box=1041,977,1164,1067 size=700x512
2026-12-02 15:49:33 UTC  CROP  P13 P13_c01.jpg scan_box=720,1054,1418,1182 size=700x128
2026-12-02 15:49:33 UTC  CROP  P14 P14_c01.jpg scan_box=1286,1152,1405,1251 size=700x582
2026-12-02 15:49:33 UTC  CROP  P15 P15_c01.jpg scan_box=1404,1082,1637,1228 size=700x439
2026-12-02 15:49:33 UTC  CROP  P16 P16_c01.jpg scan_box=1053,1206,1227,1301 size=700x382
2026-12-02 15:49:33 UTC  CROP  P17 P17_c01.jpg scan_box=1061,1320,1142,1411 size=623x700
2026-12-02 15:49:33 UTC  CROP  P18 P18_c01.jpg scan_box=1473,1278,1605,1371 size=700x493
2026-12-02 15:49:34 UTC  CROP  P20 P20_c01.jpg scan_box=554,1451,889,1540 size=700x186
2026-12-02 15:49:34 UTC  CROP  P21 P21_c01.jpg scan_box=1373,1480,1553,1567 size=700x338
2026-12-02 15:49:34 UTC  CROP  P22 P22_c01.jpg scan_box=1259,1591,1366,1661 size=700x458
2026-12-02 15:49:34 UTC  CROP  P23 P23_c01.jpg scan_box=1495,1560,1603,1629 size=700x447
2026-12-02 15:49:34 UTC  CROP  P24 P24_c01.jpg scan_box=1153,1646,1391,1772 size=700x371
2026-12-02 15:49:34 UTC  CROP  P25 P25_c01.jpg scan_box=1408,1636,1496,1723 size=700x692
2026-12-02 15:49:35 UTC  CROP  P26 P26_c01.jpg scan_box=764,1757,1092,1959 size=700x431
2026-12-02 15:49:35 UTC  CROP  P27 P27_c01.jpg scan_box=1432,1731,1514,1806 size=700x640
2026-12-02 15:49:35 UTC  CROP  P28 P28_c01.jpg scan_box=581,1981,669,2050 size=700x549
2026-12-02 15:49:35 UTC  CROP  P29 P29_c01.jpg scan_box=688,1895,861,2037 size=700x575
2026-12-02 15:49:35 UTC  CROP  P30 P30_c01.jpg scan_box=784,1959,870,2039 size=700x651
2026-12-02 15:49:36 UTC  CROP  P31 P31_c01.jpg scan_box=886,1969,1039,2043 size=700x339
2026-12-02 15:49:36 UTC  CROP  P32 P32_c01.jpg scan_box=1153,1928,1310,2007 size=700x352
2026-12-02 15:49:36 UTC  CROP  P33 P33_c01.jpg scan_box=323,2056,474,2137 size=700x375
2026-12-02 15:49:36 UTC  CROP  P34 P34_c01.jpg scan_box=557,2040,693,2111 size=700x365
2026-12-02 15:49:36 UTC  CROP  P35 P35_c01.jpg scan_box=330,2139,654,2214 size=700x162
2026-12-02 15:49:36 UTC  CROP  P36 P36_c01.jpg scan_box=895,2119,1054,2176 size=700x251
2026-12-02 15:49:36 UTC  CROP  P37 P37_c01.jpg scan_box=446,2210,547,2297 size=700x603
2026-12-02 15:49:37 UTC  CROP  P38 P38_c01.jpg scan_box=15,1001,431,1480 size=608x700 on=page.jpg
2026-12-02 15:51:47 UTC  READINGS  places=30 letters=57 seen_sha256=b7483122c362e5666fb00c71423f8df7185a5befb9977a9c584be0de030fec4d
2026-12-02 15:52:32 UTC  CROP  P38 P38_c02.jpg scan_box=219,1092,431,1296 size=700x674 on=page.jpg
2026-12-02 15:52:33 UTC  CROP  X01 X01_c01.jpg scan_box=1425,532,1518,575 size=700x324 on=G02
2026-12-02 15:52:50 UTC  CROP  P38 P38_c03.jpg scan_box=87,1152,291,1348 size=700x673 on=page.jpg
2026-12-02 15:56:48 UTC  APPLY  places=30 changed=9 page_sha256=555d3ef525d5309100ef9887d5a6ed6d8a17ab9592da78e834b9992095011745 answers_sha256=e57c1f4d736d55cfa6dc58e4f49ae8916503b609c762181567ff52bc8dcc8e3a unknown_commands=0
2026-12-02 15:56:48 UTC  DONE  all conditions hold
```
