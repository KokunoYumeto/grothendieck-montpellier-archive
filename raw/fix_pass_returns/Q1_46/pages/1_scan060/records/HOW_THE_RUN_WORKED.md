# How the run worked: Q1_46_1_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_46_1_060

Page: cote 1, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 08:47:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 16 |

| decided by | places |
|---|---|
| INK | 15 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 7 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 14 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:29:07 UTC  PLACES  places=35 pictures=6 his=7 placed_by_map=44
2026-12-02 08:30:10 UTC  CROP  P01 P01_c01.jpg scan_box=965,72,1198,134 size=700x186
2026-12-02 08:30:11 UTC  CROP  P04 P04_c01.jpg scan_box=246,190,754,276 size=700x119
2026-12-02 08:30:11 UTC  CROP  P06 P06_c01.jpg scan_box=1021,303,1521,415 size=700x157
2026-12-02 08:30:11 UTC  CROP  P07 P07_c01.jpg scan_box=651,488,1163,651 size=700x223
2026-12-02 08:30:11 UTC  CROP  P07 P07_c02.jpg scan_box=544,652,849,726 size=700x170
2026-12-02 08:30:11 UTC  CROP  P08 P08_c01.jpg scan_box=882,786,992,857 size=700x452
2026-12-02 08:30:11 UTC  CROP  P15 P15_c01.jpg scan_box=1285,872,1551,945 size=700x192
2026-12-02 08:30:12 UTC  CROP  P17 P17_c01.jpg scan_box=818,950,1021,1037 size=700x300
2026-12-02 08:30:12 UTC  CROP  P18 P18_c01.jpg scan_box=1091,945,1374,1042 size=700x240
2026-12-02 08:30:12 UTC  CROP  P19 P19_c01.jpg scan_box=1434,955,1635,1048 size=700x324
2026-12-02 08:30:12 UTC  CROP  P20 P20_c01.jpg scan_box=280,1035,579,1125 size=700x211
2026-12-02 08:30:12 UTC  CROP  P21 P21_c01.jpg scan_box=630,1057,1137,1114 size=700x79
2026-12-02 08:30:12 UTC  CROP  P22 P22_c01.jpg scan_box=874,1118,1205,1197 size=700x167
2026-12-02 08:30:13 UTC  CROP  P23 P23_c01.jpg scan_box=492,1206,1009,1292 size=700x116
2026-12-02 08:30:13 UTC  CROP  P25 P25_c01.jpg scan_box=317,1316,495,1368 size=700x204
2026-12-02 08:30:13 UTC  CROP  P26 P26_c01.jpg scan_box=698,1307,932,1366 size=700x176
2026-12-02 08:30:13 UTC  CROP  P27 P27_c01.jpg scan_box=1155,1364,1626,1436 size=700x107
2026-12-02 08:30:13 UTC  CROP  P28 P28_c01.jpg scan_box=816,1429,931,1518 size=700x542
2026-12-02 08:30:13 UTC  CROP  P29 P29_c01.jpg scan_box=924,1436,1154,1504 size=700x207
2026-12-02 08:30:13 UTC  CROP  P30 P30_c01.jpg scan_box=1286,1435,1460,1502 size=700x270
2026-12-02 08:30:14 UTC  CROP  P33 P33_c01.jpg scan_box=1266,1514,1443,1604 size=700x356
2026-12-02 08:30:14 UTC  CROP  P34 P34_c01.jpg scan_box=341,1594,503,1709 size=700x497
2026-12-02 08:30:14 UTC  CROP  P35 P35_c01.jpg scan_box=987,1590,1066,1658 size=700x603
2026-12-02 08:30:14 UTC  CROP  P36 P36_c01.jpg scan_box=1237,1599,1641,1680 size=700x140
2026-12-02 08:30:14 UTC  CROP  P37 P37_c01.jpg scan_box=483,1709,1048,1787 size=700x97
2026-12-02 08:30:14 UTC  CROP  P38 P38_c01.jpg scan_box=328,1744,460,1826 size=700x435
2026-12-02 08:30:14 UTC  CROP  P39 P39_c01.jpg scan_box=443,1756,726,1820 size=700x158
2026-12-02 08:30:15 UTC  CROP  P40 P40_c01.jpg scan_box=622,1825,940,1921 size=700x211
2026-12-02 08:30:15 UTC  CROP  P42 P42_c01.jpg scan_box=1214,1975,1358,2074 size=700x481
2026-12-02 08:30:15 UTC  CROP  P44 P44_c01.jpg scan_box=893,2062,1093,2128 size=700x231
2026-12-02 08:32:04 UTC  READINGS  places=35 letters=70 seen_sha256=2a79a9eddaf038d6e93737910f19ed1850dc55fcc53350ad21a1b62ec450e083
2026-12-02 08:34:07 UTC  CROP  P15 P15_c02.jpg scan_box=1469,868,1559,936 size=700x529
2026-12-02 08:34:07 UTC  CROP  P19 P19_c02.jpg scan_box=981,864,1111,943 size=700x425 on=G03
2026-12-02 08:34:07 UTC  CROP  P24 P24_c01.jpg scan_box=1159,1200,1419,1275 size=700x202
2026-12-02 08:34:07 UTC  CROP  P36 P36_c02.jpg scan_box=521,1660,817,1708 size=700x114
2026-12-02 08:34:07 UTC  CROP  P41 P41_c01.jpg scan_box=1207,1925,1424,1985 size=700x194
2026-12-02 08:34:08 UTC  CROP  X01 X01_c01.jpg scan_box=1220,1147,1338,1208 size=700x362 on=G04
2026-12-02 08:38:51 UTC  APPLY  places=35 changed=17 page_sha256=4ed938ff254f957624bf16a688d458bffc481cbf6f30a3c7a598d42c28eae88c answers_sha256=05c1828bbef6e01deb6edb5b31afc1f5129fdde95452d0ca893f9468e04e4bfb unknown_commands=0
2026-12-02 08:38:51 UTC  DONE  all conditions hold
2026-12-02 08:41:34 UTC  APPLY  places=35 changed=17 page_sha256=88d00e2a1e70db44b9505334f469f21f1cbb834e6eca3e91954ad14bf63ffc6c answers_sha256=29e16e1aba9babaeb8eb0dbec9bab3a4595f0ce73e7b23a3772191c218748150 unknown_commands=0
2026-12-02 08:41:34 UTC  DONE  all conditions hold
2026-12-02 08:47:21 UTC  DONE  all conditions hold
```
