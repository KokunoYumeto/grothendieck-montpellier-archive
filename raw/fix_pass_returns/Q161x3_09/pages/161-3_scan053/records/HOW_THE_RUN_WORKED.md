# How the run worked: Q161x3_09_161-3_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_09_161-3_053

Page: cote 161-3, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 9 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:18:46 UTC  PLACES  places=28 pictures=7 his=0 placed_by_map=31
2026-12-02 09:20:08 UTC  CROP  P01 P01_c01.jpg scan_box=167,61,313,152 size=700x436 on=G01
2026-12-02 09:20:08 UTC  CROP  P02 P02_c01.jpg scan_box=489,222,646,315 size=700x415 on=G02
2026-12-02 09:20:08 UTC  CROP  P03 P03_c01.jpg scan_box=1019,249,1480,345 size=700x146 on=G02
2026-12-02 09:20:08 UTC  CROP  P04 P04_c01.jpg scan_box=1268,405,1704,485 size=700x128 on=G02
2026-12-02 09:20:08 UTC  CROP  P05 P05_c01.jpg scan_box=680,581,878,653 size=700x255 on=G02
2026-12-02 09:20:08 UTC  CROP  P06 P06_c01.jpg scan_box=615,736,818,804 size=700x234 on=G03
2026-12-02 09:20:09 UTC  CROP  P07 P07_c01.jpg scan_box=1229,574,1322,635 size=700x459 on=G02
2026-12-02 09:20:09 UTC  CROP  P08 P08_c01.jpg scan_box=1323,575,1452,630 size=700x298 on=G02
2026-12-02 09:20:09 UTC  CROP  P09 P09_c01.jpg scan_box=1068,777,1342,828 size=700x130 on=G03
2026-12-02 09:20:09 UTC  CROP  P09 P09_c02.jpg scan_box=1576,724,1711,776 size=700x270 on=G03
2026-12-02 09:20:09 UTC  CROP  P10 P10_c01.jpg scan_box=413,788,729,858 size=700x155 on=G03
2026-12-02 09:20:09 UTC  CROP  P11 P11_c01.jpg scan_box=730,822,943,886 size=700x210 on=G03
2026-12-02 09:20:10 UTC  CROP  P12 P12_c01.jpg scan_box=220,938,408,1011 size=700x272 on=G03
2026-12-02 09:20:10 UTC  CROP  P13 P13_c01.jpg scan_box=1004,810,1482,894 size=700x123 on=G03
2026-12-02 09:20:10 UTC  CROP  P13 P13_c02.jpg scan_box=1245,887,1717,972 size=700x126 on=G03
2026-12-02 09:20:10 UTC  CROP  P14 P14_c01.jpg scan_box=1145,942,1426,1020 size=700x194 on=G04
2026-12-02 09:20:10 UTC  CROP  P15 P15_c01.jpg scan_box=1069,1024,1216,1100 size=700x362 on=G04
2026-12-02 09:20:10 UTC  CROP  P16 P16_c01.jpg scan_box=227,1182,404,1270 size=700x348 on=G04
2026-12-02 09:20:11 UTC  CROP  P17 P17_c01.jpg scan_box=758,1170,1040,1259 size=700x221 on=G04
2026-12-02 09:20:11 UTC  CROP  P18 P18_c01.jpg scan_box=430,1249,639,1305 size=700x188 on=G04
2026-12-02 09:20:11 UTC  CROP  P19 P19_c01.jpg scan_box=422,1301,557,1370 size=700x358 on=G04
2026-12-02 09:20:11 UTC  CROP  P20 P20_c01.jpg scan_box=906,1352,1490,1446 size=700x113 on=G05
2026-12-02 09:20:11 UTC  CROP  P20 P20_c02.jpg scan_box=1181,1474,1689,1559 size=700x117 on=G05
2026-12-02 09:20:11 UTC  CROP  P21 P21_c01.jpg scan_box=831,1509,1056,1632 size=700x383 on=G05
2026-12-02 09:20:11 UTC  CROP  P22 P22_c01.jpg scan_box=1416,1586,1524,1663 size=700x499 on=G05
2026-12-02 09:20:12 UTC  CROP  P26 P26_c01.jpg scan_box=590,1797,968,1869 size=700x133 on=G06
2026-12-02 09:20:12 UTC  CROP  P27 P27_c01.jpg scan_box=605,1872,707,1954 size=700x563 on=G06
2026-12-02 09:20:12 UTC  CROP  P28 P28_c01.jpg scan_box=1183,1835,1314,1921 size=700x460 on=G06
2026-12-02 09:20:12 UTC  CROP  P29 P29_c01.jpg scan_box=306,1977,446,2030 size=700x265 on=G06
2026-12-02 09:20:12 UTC  CROP  P30 P30_c01.jpg scan_box=1549,2059,1643,2115 size=700x417 on=G06
2026-12-02 09:22:19 UTC  CROP  P22 P22_c02.jpg scan_box=571,1709,735,1797 size=700x376 on=G05
2026-12-02 09:22:19 UTC  CROP  P30 P30_c02.jpg scan_box=1530,2019,1648,2071 size=700x308 on=G06
2026-12-02 09:23:40 UTC  READINGS  places=28 letters=56 seen_sha256=d726b6c3045d839c8410e6956368f7b826df5f6666f45c2751416c143d001a41
2026-12-02 09:25:28 UTC  CROP  P13 P13_c03.jpg scan_box=1267,851,1363,890 size=700x284 on=G03
2026-12-02 09:25:28 UTC  CROP  X01 X01_c01.jpg scan_box=707,2098,897,2146 size=700x177 on=G07
2026-12-02 09:25:28 UTC  CROP  X02 X02_c01.jpg scan_box=363,992,707,1061 size=700x140 on=G03
2026-12-02 09:29:35 UTC  APPLY  places=28 changed=12 page_sha256=250759bc93ecacbdc1fe371a3b641a57a1d22a0ae23943a767980b269e735436 answers_sha256=e7090014fa47634543a56734a013a43bb2d22d440442e269fb2fe71f4151a4d2 unknown_commands=0
2026-12-02 09:29:35 UTC  DONE  all conditions hold
2026-12-02 09:40:04 UTC  DONE  all conditions hold
```
