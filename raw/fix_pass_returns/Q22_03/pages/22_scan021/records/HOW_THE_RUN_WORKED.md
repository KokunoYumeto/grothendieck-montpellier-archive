# How the run worked: Q22_03_22_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_03_22_021

Page: cote 22, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:21:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 24 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:59:20 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=30
2026-12-02 09:01:50 UTC  CROP  P01 P01_c01.jpg scan_box=262,62,442,155 size=700x362
2026-12-02 09:01:50 UTC  CROP  P02 P02_c01.jpg scan_box=621,86,715,173 size=700x648
2026-12-02 09:01:51 UTC  CROP  P03 P03_c01.jpg scan_box=922,84,1085,177 size=700x399
2026-12-02 09:01:51 UTC  CROP  P05 P05_c01.jpg scan_box=819,169,1021,278 size=700x378
2026-12-02 09:01:51 UTC  CROP  P06 P06_c01.jpg scan_box=1061,358,1644,481 size=700x148
2026-12-02 09:01:51 UTC  CROP  P07 P07_c01.jpg scan_box=349,675,609,766 size=700x245
2026-12-02 09:01:52 UTC  CROP  P08 P08_c01.jpg scan_box=1496,786,1650,874 size=700x400
2026-12-02 09:01:52 UTC  CROP  P09 P09_c01.jpg scan_box=1005,1112,1177,1192 size=700x326
2026-12-02 09:01:52 UTC  CROP  P10 P10_c01.jpg scan_box=844,1323,1041,1393 size=700x249
2026-12-02 09:01:52 UTC  CROP  P11 P11_c01.jpg scan_box=858,1390,1045,1454 size=700x240
2026-12-02 09:01:52 UTC  CROP  P13 P13_c01.jpg scan_box=1386,1382,1479,1453 size=700x534
2026-12-02 09:01:53 UTC  CROP  P14 P14_c01.jpg scan_box=1465,1468,1667,1551 size=700x288
2026-12-02 09:01:53 UTC  CROP  P15 P15_c01.jpg scan_box=1262,1683,1333,1753 size=700x690
2026-12-02 09:01:53 UTC  CROP  P16 P16_c01.jpg scan_box=973,1754,1135,1842 size=700x380
2026-12-02 09:01:53 UTC  CROP  P18 P18_c01.jpg scan_box=1311,1826,1530,1889 size=700x201
2026-12-02 09:01:53 UTC  CROP  P19 P19_c01.jpg scan_box=1032,1897,1217,1976 size=700x299
2026-12-02 09:01:53 UTC  CROP  P20 P20_c01.jpg scan_box=1236,1903,1417,1988 size=700x329
2026-12-02 09:01:54 UTC  CROP  P21 P21_c01.jpg scan_box=853,1934,1164,2012 size=700x176
2026-12-02 09:01:54 UTC  CROP  P22 P22_c01.jpg scan_box=820,1983,953,2049 size=700x347
2026-12-02 09:01:54 UTC  CROP  P23 P23_c01.jpg scan_box=971,1974,1149,2061 size=700x342
2026-12-02 09:01:54 UTC  CROP  P24 P24_c01.jpg scan_box=1153,1983,1584,2055 size=700x117
2026-12-02 09:01:54 UTC  CROP  P26 P26_c01.jpg scan_box=905,2086,1169,2142 size=700x148 on=G05
2026-12-02 09:01:55 UTC  CROP  P29 P29_c01.jpg scan_box=1285,1864,1475,1902 size=700x140 on=G04
2026-12-02 09:01:55 UTC  CROP  P30 P30_c01.jpg scan_box=1247,1749,1511,1833 size=700x223 on=G04
2026-12-02 09:01:55 UTC  CROP  P31 P31_c01.jpg scan_box=15,518,457,987 size=660x700 on=page.jpg
2026-12-02 09:01:55 UTC  CROP  P32 P32_c01.jpg scan_box=296,278,857,724 size=700x557 on=page.jpg
2026-12-02 09:01:55 UTC  CROP  P32 P32_c02.jpg scan_box=19,541,586,1037 size=700x612 on=page.jpg
2026-12-02 09:01:56 UTC  CROP  P33 P33_c01.jpg scan_box=418,407,891,843 size=700x645 on=page.jpg
2026-12-02 09:01:56 UTC  CROP  P33 P33_c02.jpg scan_box=3,884,560,1373 size=700x615 on=page.jpg
2026-12-02 09:01:56 UTC  CROP  P35 P35_c01.jpg scan_box=0,1056,518,1624 size=638x700 on=page.jpg
2026-12-02 09:01:56 UTC  CROP  P35 P35_c02.jpg scan_box=140,1490,735,2101 size=682x700 on=page.jpg
2026-12-02 09:12:01 UTC  READINGS  places=31 letters=57 seen_sha256=7a89dbf29c75c18e4d8e727dd1befb856870cbec8439851afc264d6d8f20c814
2026-12-02 09:12:52 UTC  CROP  P32 P32_c03.jpg scan_box=1270,493,1545,553 size=700x153 on=G02
2026-12-02 09:12:52 UTC  CROP  P06 P06_c02.jpg scan_box=121,352,695,555 size=700x248 on=G01
2026-12-02 09:20:56 UTC  APPLY  places=31 changed=17 page_sha256=adf14c04cd92079a6b754aa5848636d9ce33e6af06ab9005cb2d78a0efe1f4f1 answers_sha256=8b85c238c5d14fd83a99d1785126c7f6fae00a98e7ac25d13dd0b9ddb9cc9297 unknown_commands=0
2026-12-02 09:20:56 UTC  DONE  all conditions hold
2026-12-02 09:21:39 UTC  DONE  all conditions hold
```
