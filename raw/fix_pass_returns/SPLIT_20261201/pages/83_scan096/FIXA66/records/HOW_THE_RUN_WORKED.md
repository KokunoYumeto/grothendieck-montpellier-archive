# How the run worked: FIXA66_83_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA66_83_096

Page: cote 83, scan 96. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:24:08 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=15
2026-12-01 15:24:41 UTC  CROP  P01 P01_c01.jpg scan_box=563,212,766,297 size=700x293
2026-12-01 15:24:41 UTC  CROP  P01 P01_c02.jpg scan_box=1040,194,1230,278 size=700x309
2026-12-01 15:24:41 UTC  CROP  P01 P01_c03.jpg scan_box=1228,195,1478,278 size=700x232
2026-12-01 15:24:41 UTC  CROP  P02 P02_c01.jpg scan_box=183,335,320,430 size=700x485
2026-12-01 15:24:41 UTC  CROP  P03 P03_c01.jpg scan_box=853,299,1151,401 size=700x240
2026-12-01 15:24:41 UTC  CROP  P03 P03_c02.jpg scan_box=1135,270,1530,380 size=700x195
2026-12-01 15:24:41 UTC  CROP  P03 P03_c03.jpg scan_box=229,431,478,542 size=700x312
2026-12-01 15:24:41 UTC  CROP  P04 P04_c01.jpg scan_box=1071,444,1350,525 size=700x203
2026-12-01 15:24:41 UTC  CROP  P08 P08_c01.jpg scan_box=948,847,1545,973 size=700x148
2026-12-01 15:24:41 UTC  CROP  P09 P09_c01.jpg scan_box=1148,964,1324,1040 size=700x302
2026-12-01 15:24:41 UTC  CROP  P11 P11_c01.jpg scan_box=590,1070,774,1159 size=700x339
2026-12-01 15:24:41 UTC  CROP  P12 P12_c01.jpg scan_box=1149,1060,1267,1135 size=700x445
2026-12-01 15:24:41 UTC  CROP  P14 P14_c01.jpg scan_box=1420,1148,1593,1235 size=700x352
2026-12-01 15:24:41 UTC  CROP  P15 P15_c01.jpg scan_box=738,1274,950,1371 size=700x320
2026-12-01 15:24:41 UTC  CROP  P16 P16_c01.jpg scan_box=1390,1327,1536,1440 size=700x542
2026-12-01 15:24:41 UTC  CROP  P18 P18_c01.jpg scan_box=1263,1434,1377,1493 size=700x362
2026-12-01 15:24:41 UTC  CROP  P20 P20_c01.jpg scan_box=880,1553,1428,1662 size=700x139
2026-12-01 15:24:42 UTC  CROP  P20 P20_c02.jpg scan_box=417,1675,1156,1783 size=700x102
2026-12-01 15:24:42 UTC  CROP  P20 P20_c03.jpg scan_box=314,1733,971,1868 size=700x144
2026-12-01 15:24:42 UTC  CROP  P20 P20_c04.jpg scan_box=1031,1716,1660,1838 size=700x136
2026-12-01 15:24:42 UTC  CROP  P20 P20_c05.jpg scan_box=322,1853,1064,2003 size=700x142
2026-12-01 15:24:42 UTC  CROP  P20 P20_c06.jpg scan_box=876,1901,1654,2017 size=700x104
2026-12-01 15:24:42 UTC  CROP  P20 P20_c07.jpg scan_box=322,2018,917,2157 size=700x164
2026-12-01 15:24:42 UTC  CROP  P21 P21_c01.jpg scan_box=630,2141,1053,2200 size=700x98
2026-12-01 15:24:42 UTC  CROP  P23 P23_c01.jpg scan_box=931,2278,1104,2339 size=700x247
2026-12-01 15:24:42 UTC  CROP  P25 P25_c01.jpg scan_box=38,408,450,586 size=700x302 on=G01
2026-12-01 15:24:42 UTC  CROP  P25 P25_c02.jpg scan_box=31,539,289,775 size=700x640 on=G01
2026-12-01 15:24:42 UTC  CROP  P25 P25_c03.jpg scan_box=45,633,294,887 size=686x700 on=G02
2026-12-01 15:25:20 UTC  READINGS  places=16 letters=25 seen_sha256=fd68219bd4ec5a824171a9b0fb58b1a6dd6075355484429e44cb5ba9564b6d0b
2026-12-01 15:25:57 UTC  CROP  P02 P02_c02.jpg scan_box=143,331,278,433 size=700x529
2026-12-01 15:25:57 UTC  CROP  P03 P03_c04.jpg scan_box=846,331,1536,394 size=700x64
2026-12-01 15:25:57 UTC  CROP  P08 P08_c02.jpg scan_box=958,851,1165,974 size=700x416
2026-12-01 15:25:57 UTC  CROP  P15 P15_c02.jpg scan_box=784,1280,1070,1336 size=700x137
2026-12-01 15:25:57 UTC  CROP  P20 P20_c08.jpg scan_box=1418,1708,1667,1828 size=700x337
2026-12-01 15:25:57 UTC  CROP  P20 P20_c09.jpg scan_box=318,1904,715,1993 size=700x157
2026-12-01 15:25:57 UTC  CROP  P25 P25_c04.jpg scan_box=19,310,391,901 size=441x700 on=page.jpg
2026-12-01 15:30:01 UTC  APPLY  places=16 changed=6 page_sha256=f7c009baf5b89a8faaf8e86ebaeebde60ad6c2d163fac9e175b0ec12dc726cc6 answers_sha256=55df535421a4a13639df9749447558108fb70e99063e35d4ce1304eb9e626724 unknown_commands=0
2026-12-01 15:30:17 UTC  DONE  all conditions hold
2026-12-01 15:43:56 UTC  DONE  all conditions hold
```
