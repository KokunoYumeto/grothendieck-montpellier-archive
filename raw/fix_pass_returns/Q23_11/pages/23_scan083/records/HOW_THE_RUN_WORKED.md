# How the run worked: Q23_11_23_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_11_23_083

Page: cote 23, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:11 UTC  PLACES  places=29 pictures=7 his=0 placed_by_map=37
2026-12-02 09:12:43 UTC  CROP  P02 P02_c01.jpg scan_box=560,93,1022,167 size=700x112
2026-12-02 09:12:44 UTC  CROP  P03 P03_c01.jpg scan_box=880,154,1035,216 size=700x280
2026-12-02 09:12:44 UTC  CROP  P04 P04_c01.jpg scan_box=209,322,432,494 size=700x540
2026-12-02 09:12:44 UTC  CROP  P05 P05_c01.jpg scan_box=227,530,289,605 size=579x700
2026-12-02 09:12:45 UTC  CROP  P10 P10_c01.jpg scan_box=1433,669,1619,740 size=700x267
2026-12-02 09:12:45 UTC  CROP  P12 P12_c01.jpg scan_box=896,745,1062,830 size=700x358
2026-12-02 09:12:46 UTC  CROP  P13 P13_c01.jpg scan_box=349,1075,434,1175 size=595x700
2026-12-02 09:12:46 UTC  CROP  P14 P14_c01.jpg scan_box=443,1057,607,1152 size=700x405
2026-12-02 09:12:46 UTC  CROP  P15 P15_c01.jpg scan_box=945,1051,1033,1151 size=616x700
2026-12-02 09:12:47 UTC  CROP  P19 P19_c01.jpg scan_box=1347,1261,1472,1325 size=700x358
2026-12-02 09:12:47 UTC  CROP  P20 P20_c01.jpg scan_box=1343,1259,1480,1327 size=700x347
2026-12-02 09:12:48 UTC  CROP  P21 P21_c01.jpg scan_box=1578,1252,1670,1335 size=700x632
2026-12-02 09:12:48 UTC  CROP  P22 P22_c01.jpg scan_box=1370,1304,1639,1375 size=700x185
2026-12-02 09:12:49 UTC  CROP  P23 P23_c01.jpg scan_box=346,1453,489,1542 size=700x436
2026-12-02 09:12:49 UTC  CROP  P24 P24_c01.jpg scan_box=267,1444,870,1586 size=700x165
2026-12-02 09:12:49 UTC  CROP  P25 P25_c01.jpg scan_box=348,1576,494,1644 size=700x326
2026-12-02 09:12:50 UTC  CROP  P26 P26_c01.jpg scan_box=1080,1508,1176,1584 size=700x554
2026-12-02 09:12:50 UTC  CROP  P27 P27_c01.jpg scan_box=1283,1508,1399,1583 size=700x453
2026-12-02 09:12:51 UTC  CROP  P28 P28_c01.jpg scan_box=1339,1500,1595,1577 size=700x211
2026-12-02 09:12:51 UTC  CROP  P29 P29_c01.jpg scan_box=940,1571,1381,1638 size=700x106
2026-12-02 09:13:51 UTC  CROP  P30 P30_c01.jpg scan_box=742,1617,1014,1680 size=700x162
2026-12-02 09:13:52 UTC  CROP  P31 P31_c01.jpg scan_box=1367,1609,1665,1679 size=700x164
2026-12-02 09:13:52 UTC  CROP  P32 P32_c01.jpg scan_box=24,1722,160,1798 size=700x391
2026-12-02 09:13:53 UTC  CROP  P33 P33_c01.jpg scan_box=194,1694,282,1767 size=700x581
2026-12-02 09:13:53 UTC  CROP  P34 P34_c01.jpg scan_box=621,1675,1168,1752 size=700x99
2026-12-02 09:13:53 UTC  CROP  P35 P35_c01.jpg scan_box=948,1754,1152,1852 size=700x336
2026-12-02 09:13:54 UTC  CROP  P35 P35_c02.jpg scan_box=1297,1740,1661,1841 size=700x194
2026-12-02 09:13:54 UTC  CROP  P36 P36_c01.jpg scan_box=562,1937,895,2022 size=700x179
2026-12-02 09:13:55 UTC  CROP  P37 P37_c01.jpg scan_box=967,2016,1256,2079 size=700x153
2026-12-02 09:13:55 UTC  CROP  P38 P38_c01.jpg scan_box=1306,64,1672,282 size=700x417 on=G01
2026-12-02 09:13:55 UTC  CROP  P25 P25_c02.jpg scan_box=416,1577,528,1645 size=700x425
2026-12-02 09:13:56 UTC  CROP  P34 P34_c02.jpg scan_box=755,1672,968,1743 size=700x233
2026-12-02 09:13:56 UTC  CROP  P37 P37_c02.jpg scan_box=527,2030,806,2125 size=700x238
2026-12-02 09:15:07 UTC  READINGS  places=29 letters=58 seen_sha256=23dfef42a65fbb9a7ba40e62cf6abeaf1bead2d9eed8b314128cc175795fdc54
2026-12-02 09:17:44 UTC  CROP  P03 P03_c02.jpg scan_box=1010,146,1148,217 size=700x360
2026-12-02 09:17:44 UTC  CROP  P24 P24_c02.jpg scan_box=602,1463,779,1532 size=700x273 on=G05
2026-12-02 09:17:44 UTC  CROP  P25 P25_c03.jpg scan_box=416,1554,528,1640 size=700x538
2026-12-02 09:17:45 UTC  CROP  X01 X01_c01.jpg scan_box=710,1608,1008,1679 size=700x167 on=G06
2026-12-02 09:20:43 UTC  APPLY  places=29 changed=16 page_sha256=88a096355854eb6b44ba55260f62e6c85e4011485cb05b61185302b2729842d9 answers_sha256=a9a63d5f56f08f93649bbdef9652acb819ee0d638130bab5a5f6bdd684898bec unknown_commands=0
2026-12-02 09:20:43 UTC  DONE  all conditions hold
2026-12-02 09:32:25 UTC  DONE  all conditions hold
2026-12-02 09:33:58 UTC  DONE  all conditions hold
```
