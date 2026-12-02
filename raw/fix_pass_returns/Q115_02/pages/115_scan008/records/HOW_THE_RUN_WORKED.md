# How the run worked: Q115_02_115_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q115_02_115_008

Page: cote 115, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 41 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 12 |
| crops refused (the page's crops used up) | 0 |

## Places

41 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 9 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 27 |
| low | 6 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 20 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:49 UTC  PLACES  places=41 pictures=6 his=0 placed_by_map=47
2026-12-02 09:27:18 UTC  CROP  P01 P01_c01.jpg scan_box=203,141,556,267 size=700x250
2026-12-02 09:27:18 UTC  CROP  P01 P01_c02.jpg scan_box=807,148,1190,265 size=700x214
2026-12-02 09:27:18 UTC  CROP  P02 P02_c01.jpg scan_box=329,204,535,304 size=700x340
2026-12-02 09:27:18 UTC  CROP  P03 P03_c01.jpg scan_box=640,262,980,430 size=700x346
2026-12-02 09:27:18 UTC  CROP  P04 P04_c01.jpg scan_box=1143,263,1509,429 size=700x317
2026-12-02 09:27:18 UTC  CROP  P05 P05_c01.jpg scan_box=275,481,388,571 size=700x558
2026-12-02 09:27:19 UTC  CROP  P07 P07_c01.jpg scan_box=443,416,794,639 size=700x445
2026-12-02 09:27:19 UTC  CROP  P09 P09_c01.jpg scan_box=1284,470,1411,557 size=700x480
2026-12-02 09:27:19 UTC  CROP  P10 P10_c01.jpg scan_box=1421,556,1559,645 size=700x451
2026-12-02 09:27:19 UTC  CROP  P11 P11_c01.jpg scan_box=496,666,828,913 size=700x521
2026-12-02 09:27:19 UTC  CROP  P13 P13_c01.jpg scan_box=1798,672,1981,765 size=700x356
2026-12-02 09:27:19 UTC  CROP  P15 P15_c01.jpg scan_box=737,870,1117,1004 size=700x247
2026-12-02 09:27:20 UTC  CROP  P15 P15_c02.jpg scan_box=1554,872,1958,995 size=700x213
2026-12-02 09:27:20 UTC  CROP  P16 P16_c01.jpg scan_box=749,990,1117,1113 size=700x234
2026-12-02 09:27:20 UTC  CROP  P16 P16_c02.jpg scan_box=1549,974,2027,1107 size=700x195
2026-12-02 09:27:20 UTC  CROP  P17 P17_c01.jpg scan_box=784,1115,907,1225 size=700x626
2026-12-02 09:27:20 UTC  CROP  P19 P19_c01.jpg scan_box=374,1385,786,1529 size=700x245
2026-12-02 09:27:20 UTC  CROP  P22 P22_c01.jpg scan_box=1937,1303,2221,1409 size=700x261
2026-12-02 09:27:21 UTC  CROP  P24 P24_c01.jpg scan_box=93,1504,674,1660 size=700x188
2026-12-02 09:27:21 UTC  CROP  P24 P24_c02.jpg scan_box=518,1537,1046,1656 size=700x158
2026-12-02 09:27:21 UTC  CROP  P27 P27_c01.jpg scan_box=688,1699,854,1792 size=700x392
2026-12-02 09:27:21 UTC  CROP  P28 P28_c01.jpg scan_box=1548,1697,1939,1785 size=700x158
2026-12-02 09:27:21 UTC  CROP  P29 P29_c01.jpg scan_box=191,1814,422,1908 size=700x285
2026-12-02 09:27:21 UTC  CROP  P31 P31_c01.jpg scan_box=922,1894,1050,1979 size=700x465
2026-12-02 09:27:21 UTC  CROP  P33 P33_c01.jpg scan_box=408,2136,1214,2254 size=700x102 on=G05
2026-12-02 09:27:22 UTC  CROP  P33 P33_c02.jpg scan_box=1215,2120,1700,2254 size=700x193 on=G05
2026-12-02 09:27:22 UTC  CROP  P34 P34_c01.jpg scan_box=364,2263,1080,2410 size=700x144 on=G05
2026-12-02 09:27:22 UTC  CROP  P35 P35_c01.jpg scan_box=395,2334,751,2460 size=700x248 on=G05
2026-12-02 09:27:22 UTC  CROP  P36 P36_c01.jpg scan_box=1201,2301,1357,2402 size=700x453
2026-12-02 09:27:22 UTC  CROP  P37 P37_c01.jpg scan_box=1772,2282,1934,2383 size=700x436
2026-12-02 09:27:22 UTC  CROP  P38 P38_c01.jpg scan_box=1284,2474,1676,2595 size=700x216
2026-12-02 09:27:23 UTC  CROP  P38 P38_c02.jpg scan_box=1668,2458,2090,2633 size=700x290
2026-12-02 09:27:23 UTC  CROP  P39 P39_c01.jpg scan_box=548,2446,1217,2740 size=700x308
2026-12-02 09:27:23 UTC  CROP  P40 P40_c01.jpg scan_box=1157,2422,1324,2712 size=403x700
2026-12-02 09:27:23 UTC  CROP  P41 P41_c01.jpg scan_box=369,2708,509,2843 size=700x675 on=G06
2026-12-02 09:27:23 UTC  CROP  P42 P42_c01.jpg scan_box=684,2721,1333,2869 size=700x160 on=G06
2026-12-02 09:27:23 UTC  CROP  P42 P42_c02.jpg scan_box=1309,2711,1883,2869 size=700x193 on=G06
2026-12-02 09:27:24 UTC  CROP  P43 P43_c01.jpg scan_box=2066,136,2114,364 size=147x700 on=G01
2026-12-02 09:27:24 UTC  CROP  P44 P44_c01.jpg scan_box=2065,349,2114,765 size=82x700 on=G01
2026-12-02 09:27:24 UTC  CROP  P45 P45_c01.jpg scan_box=2071,655,2122,966 size=115x700 on=G02
2026-12-02 09:27:24 UTC  CROP  P46 P46_c01.jpg scan_box=2066,1562,2119,1763 size=185x700 on=G03
2026-12-02 09:27:24 UTC  CROP  P47 P47_c01.jpg scan_box=2037,140,2079,354 size=137x700 on=G01
2026-12-02 09:27:25 UTC  CROP  P48 P48_c01.jpg scan_box=1999,136,2039,347 size=133x700 on=G01
2026-12-02 09:27:25 UTC  CROP  P49 P49_c01.jpg scan_box=1963,137,2003,353 size=130x700 on=G01
2026-12-02 09:27:25 UTC  CROP  P51 P51_c01.jpg scan_box=20,804,530,1179 size=700x515 on=G02
2026-12-02 09:27:25 UTC  CROP  X01 X01_c01.jpg scan_box=1842,222,2188,316 size=700x190 on=G01
2026-12-02 09:30:18 UTC  READINGS  places=41 letters=80 seen_sha256=2129d6ded0d137dbde31c84002eca417724a9914c8d8841a52dcca425cb187e4
2026-12-02 09:32:46 UTC  CROP  P01 P01_c03.jpg scan_box=499,152,602,232 size=700x544
2026-12-02 09:32:47 UTC  CROP  P24 P24_c03.jpg scan_box=142,1511,269,1600 size=700x491
2026-12-02 09:32:47 UTC  CROP  P28 P28_c02.jpg scan_box=1370,1692,1618,1788 size=700x271
2026-12-02 09:32:47 UTC  CROP  P34 P34_c02.jpg scan_box=623,2265,846,2342 size=700x242 on=G05
2026-12-02 09:32:47 UTC  CROP  P36 P36_c02.jpg scan_box=1201,2249,1368,2399 size=700x629
2026-12-02 09:32:47 UTC  CROP  P51 P51_c02.jpg scan_box=178,1126,288,1237 size=694x700 on=G02
2026-12-02 09:32:48 UTC  CROP  P43 P43_c02.jpg scan_box=2073,147,2113,462 size=89x700 on=G01
2026-12-02 09:32:48 UTC  CROP  P44 P44_c02.jpg scan_box=2072,452,2122,848 size=88x700 on=G02
2026-12-02 09:32:48 UTC  CROP  P45 P45_c02.jpg scan_box=2071,826,2122,1283 size=78x700 on=G02
2026-12-02 09:35:06 UTC  CROP  X01 X01_c02.jpg scan_box=199,1999,390,2076 size=700x282 on=G04
2026-12-02 09:35:06 UTC  CROP  P49 P49_c02.jpg scan_box=1949,142,2010,444 size=141x700 on=G01
2026-12-02 09:38:13 UTC  CROP  X02 X02_c01.jpg scan_box=549,1316,673,1400 size=700x474 on=G03
2026-12-02 09:42:06 UTC  APPLY  places=41 changed=19 page_sha256=7159fb1383f9a8251500a763a4bda1bd5829de26ee40a73676f817600bf34c69 answers_sha256=aba990af2f5bd18cfbb23b0b8f251bfff0274edb1953d72bdbf05e311289d05b unknown_commands=0
2026-12-02 09:42:06 UTC  DONE  all conditions hold
2026-12-02 09:44:07 UTC  APPLY  places=41 changed=19 page_sha256=7159fb1383f9a8251500a763a4bda1bd5829de26ee40a73676f817600bf34c69 answers_sha256=12ef76c900cfd309677be715ca75b4a9b26711a5f54b6cff4731be0ccc606114 unknown_commands=0
2026-12-02 09:44:07 UTC  DONE  all conditions hold
2026-12-02 09:44:57 UTC  DONE  all conditions hold
```
