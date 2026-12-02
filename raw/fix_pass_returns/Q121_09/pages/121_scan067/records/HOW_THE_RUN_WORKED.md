# How the run worked: Q121_09_121_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_09_121_067

Page: cote 121, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 20 |
| low | 7 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:52 UTC  PLACES  places=31 pictures=4 his=0 placed_by_map=32
2026-12-02 08:42:44 UTC  CROP  P01 P01_c01.jpg scan_box=142,70,353,144 size=700x245 on=G01
2026-12-02 08:42:45 UTC  CROP  P02 P02_c01.jpg scan_box=176,152,364,204 size=700x194 on=G01
2026-12-02 08:42:45 UTC  CROP  P03 P03_c01.jpg scan_box=370,231,560,312 size=700x298 on=G01
2026-12-02 08:42:45 UTC  CROP  P04 P04_c01.jpg scan_box=248,325,481,499 size=700x523 on=G01
2026-12-02 08:42:45 UTC  CROP  P05 P05_c01.jpg scan_box=936,99,1054,205 size=700x629 on=G01
2026-12-02 08:42:45 UTC  CROP  P06 P06_c01.jpg scan_box=921,195,1186,279 size=700x222 on=G01
2026-12-02 08:42:45 UTC  CROP  P07 P07_c01.jpg scan_box=958,266,1092,330 size=700x334 on=G01
2026-12-02 08:42:46 UTC  CROP  P08 P08_c01.jpg scan_box=985,297,1128,359 size=700x303 on=G01
2026-12-02 08:42:46 UTC  CROP  P09 P09_c01.jpg scan_box=1066,298,1268,388 size=700x312 on=G01
2026-12-02 08:42:46 UTC  CROP  P10 P10_c01.jpg scan_box=765,345,1011,439 size=700x267 on=G01
2026-12-02 08:42:46 UTC  CROP  P10 P10_c02.jpg scan_box=692,471,1193,577 size=700x148 on=G01
2026-12-02 08:42:46 UTC  CROP  P11 P11_c01.jpg scan_box=296,617,455,676 size=700x260 on=G02
2026-12-02 08:42:46 UTC  CROP  P12 P12_c01.jpg scan_box=250,669,726,764 size=700x140 on=G02
2026-12-02 08:42:47 UTC  CROP  P13 P13_c01.jpg scan_box=354,763,846,861 size=700x139 on=G02
2026-12-02 08:42:47 UTC  CROP  P14 P14_c01.jpg scan_box=835,577,1137,679 size=700x236 on=G02
2026-12-02 08:42:47 UTC  CROP  P14 P14_c02.jpg scan_box=1013,658,1253,753 size=700x277 on=G02
2026-12-02 08:42:47 UTC  CROP  P15 P15_c01.jpg scan_box=285,884,597,1101 size=700x487 on=G03
2026-12-02 08:42:47 UTC  CROP  P16 P16_c01.jpg scan_box=747,1001,1183,1103 size=700x164 on=G03
2026-12-02 08:42:47 UTC  CROP  P17 P17_c01.jpg scan_box=672,1100,1161,1194 size=700x135 on=G03
2026-12-02 08:42:48 UTC  CROP  P18 P18_c01.jpg scan_box=428,1504,883,1615 size=700x171 on=G04
2026-12-02 08:42:48 UTC  CROP  P19 P19_c01.jpg scan_box=1330,19,1626,176 size=700x371 on=G01
2026-12-02 08:42:48 UTC  CROP  P20 P20_c01.jpg scan_box=1344,215,1701,427 size=700x416 on=G01
2026-12-02 08:42:48 UTC  CROP  P20 P20_c02.jpg scan_box=1685,215,2157,436 size=700x328 on=G01
2026-12-02 08:42:48 UTC  CROP  P21 P21_c01.jpg scan_box=1402,452,1760,620 size=700x328 on=G01
2026-12-02 08:42:48 UTC  CROP  P22 P22_c01.jpg scan_box=1368,605,2022,740 size=700x144 on=G02
2026-12-02 08:42:49 UTC  CROP  P24 P24_c01.jpg scan_box=1709,792,1850,897 size=700x521 on=G02
2026-12-02 08:42:49 UTC  CROP  P25 P25_c01.jpg scan_box=1806,887,2135,981 size=700x200 on=G02
2026-12-02 08:42:49 UTC  CROP  P26 P26_c01.jpg scan_box=1387,966,1720,1381 size=562x700 on=G03
2026-12-02 08:42:49 UTC  CROP  P27 P27_c01.jpg scan_box=1631,1263,1886,1499 size=700x648 on=G04
2026-12-02 08:42:49 UTC  CROP  P28 P28_c01.jpg scan_box=1850,1120,2268,1342 size=700x372 on=G04
2026-12-02 08:42:49 UTC  CROP  P29 P29_c01.jpg scan_box=1782,1432,2170,1569 size=700x247 on=G04
2026-12-02 08:42:50 UTC  CROP  P30 P30_c01.jpg scan_box=1926,1425,1992,1493 size=679x700 on=G04
2026-12-02 08:42:50 UTC  CROP  P31 P31_c01.jpg scan_box=1373,1441,1604,1511 size=700x212 on=G04
2026-12-02 08:42:50 UTC  CROP  P32 P32_c01.jpg scan_box=1387,1545,1655,1596 size=700x133 on=G04
2026-12-02 08:44:05 UTC  CROP  P03 P03_c02.jpg scan_box=182,232,383,291 size=700x205 on=G01
2026-12-02 08:44:05 UTC  CROP  P13 P13_c02.jpg scan_box=487,762,559,844 size=615x700 on=G02
2026-12-02 08:44:05 UTC  CROP  P13 P13_c03.jpg scan_box=703,779,860,859 size=700x357 on=G02
2026-12-02 08:44:05 UTC  CROP  P16 P16_c02.jpg scan_box=751,870,1157,1000 size=700x224 on=G03
2026-12-02 08:44:05 UTC  CROP  P22 P22_c02.jpg scan_box=1412,700,1550,839 size=695x700 on=G02
2026-12-02 08:44:06 UTC  CROP  P28 P28_c02.jpg scan_box=1850,1259,2141,1351 size=700x221 on=G04
2026-12-02 08:44:06 UTC  CROP  P30 P30_c02.jpg scan_box=1792,1477,2170,1565 size=700x163 on=G04
2026-12-02 08:45:53 UTC  READINGS  places=31 letters=61 seen_sha256=b5210100036b82aabc7987547557e5dfbe7da2979e65137032af11567b0eb241
2026-12-02 08:47:51 UTC  CROP  P10 P10_c03.jpg scan_box=707,540,800,582 size=700x316 on=G01
2026-12-02 08:47:51 UTC  CROP  P15 P15_c02.jpg scan_box=288,1028,376,1113 size=700x676 on=G03
2026-12-02 08:47:51 UTC  CROP  P16 P16_c03.jpg scan_box=746,1016,886,1106 size=700x450 on=G03
2026-12-02 08:47:51 UTC  CROP  P29 P29_c02.jpg scan_box=1870,1121,2076,1282 size=700x547 on=G04
2026-12-02 08:50:25 UTC  APPLY  places=31 changed=17 page_sha256=4be097250ba3578918e5c707b3c835015c390eed15a3c28197d49845ca65bf4e answers_sha256=8a0e60699bcf7e886b6de4afdfd9c20dc0665f6aac02ca1b66785d1c96bd1d12 unknown_commands=0
2026-12-02 08:50:25 UTC  DONE  all conditions hold
2026-12-02 09:12:46 UTC  DONE  all conditions hold
```
