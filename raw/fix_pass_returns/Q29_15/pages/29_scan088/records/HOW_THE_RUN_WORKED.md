# How the run worked: Q29_15_29_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_15_29_088

Page: cote 29, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 14:54:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 17 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:44:47 UTC  PLACES  places=25 pictures=5 his=17 placed_by_map=29
2026-12-03 14:46:12 UTC  CROP  P03 P03_c01.jpg scan_box=1386,52,1608,135 size=700x262
2026-12-03 14:46:12 UTC  CROP  P04 P04_c01.jpg scan_box=227,125,732,173 size=700x67
2026-12-03 14:46:12 UTC  CROP  P06 P06_c01.jpg scan_box=1412,119,1613,182 size=700x219
2026-12-03 14:46:12 UTC  CROP  P08 P08_c01.jpg scan_box=1011,164,1114,223 size=700x401
2026-12-03 14:46:12 UTC  CROP  P10 P10_c01.jpg scan_box=669,231,944,319 size=700x224 on=G01
2026-12-03 14:46:12 UTC  CROP  P10 P10_c02.jpg scan_box=1174,239,1344,311 size=700x296 on=G01
2026-12-03 14:46:13 UTC  CROP  P11 P11_c01.jpg scan_box=1133,308,1548,437 size=700x218
2026-12-03 14:46:13 UTC  CROP  P12 P12_c01.jpg scan_box=614,455,1079,586 size=700x197
2026-12-03 14:46:13 UTC  CROP  P12 P12_c02.jpg scan_box=860,569,1034,705 size=700x547
2026-12-03 14:46:13 UTC  CROP  P13 P13_c01.jpg scan_box=471,666,705,811 size=700x434
2026-12-03 14:46:13 UTC  CROP  P14 P14_c01.jpg scan_box=508,813,679,917 size=700x426
2026-12-03 14:46:14 UTC  CROP  P18 P18_c01.jpg scan_box=555,1077,672,1173 size=700x574
2026-12-03 14:46:14 UTC  CROP  P19 P19_c01.jpg scan_box=686,1078,1019,1170 size=700x193
2026-12-03 14:46:31 UTC  CROP  P20 P20_c01.jpg scan_box=485,1203,615,1327 size=700x668
2026-12-03 14:46:31 UTC  CROP  P20 P20_c02.jpg scan_box=1272,1201,1444,1305 size=700x423
2026-12-03 14:46:32 UTC  CROP  P22 P22_c01.jpg scan_box=830,1361,926,1422 size=700x445
2026-12-03 14:46:32 UTC  CROP  P24 P24_c01.jpg scan_box=264,1462,623,1555 size=700x181
2026-12-03 14:46:32 UTC  CROP  P25 P25_c01.jpg scan_box=273,1567,430,1658 size=700x406
2026-12-03 14:46:32 UTC  CROP  P26 P26_c01.jpg scan_box=464,1560,661,1658 size=700x348
2026-12-03 14:46:33 UTC  CROP  P27 P27_c01.jpg scan_box=1046,1676,1274,1791 size=700x353
2026-12-03 14:46:33 UTC  CROP  P27 P27_c02.jpg scan_box=504,1674,641,1783 size=700x557
2026-12-03 14:46:33 UTC  CROP  P28 P28_c01.jpg scan_box=958,1815,1322,1928 size=700x217
2026-12-03 14:46:33 UTC  CROP  P29 P29_c01.jpg scan_box=1307,1960,1692,2075 size=700x209
2026-12-03 14:46:33 UTC  CROP  P33 P33_c01.jpg scan_box=17,532,301,734 size=700x498 on=G02
2026-12-03 14:46:34 UTC  CROP  P36 P36_c01.jpg scan_box=55,1204,321,1503 size=623x700 on=G03
2026-12-03 14:46:34 UTC  CROP  P37 P37_c01.jpg scan_box=53,1469,248,1702 size=586x700 on=G03
2026-12-03 14:46:34 UTC  CROP  P38 P38_c01.jpg scan_box=53,1907,344,2124 size=700x522 on=G04
2026-12-03 14:48:01 UTC  READINGS  places=25 letters=49 seen_sha256=339a3bc2548a6b7b2c057a09aeecc9fb92dda2d9ca91f8208c8ef640a80d921b
2026-12-03 14:50:03 UTC  CROP  P10 P10_c03.jpg scan_box=482,225,568,295 size=700x570 on=G01
2026-12-03 14:50:03 UTC  CROP  P28 P28_c02.jpg scan_box=1030,1787,1156,1885 size=700x544
2026-12-03 14:50:03 UTC  CROP  P29 P29_c02.jpg scan_box=1512,2005,1589,2079 size=700x673
2026-12-03 14:50:03 UTC  CROP  P30 P30_c01.jpg scan_box=466,664,705,811 size=700x431 on=G02
2026-12-03 14:50:04 UTC  CROP  P37 P37_c02.jpg scan_box=1115,1532,1409,1684 size=700x362 on=G04
2026-12-03 14:50:04 UTC  CROP  P38 P38_c02.jpg scan_box=53,1990,183,2103 size=700x608 on=G04
2026-12-03 14:50:04 UTC  CROP  X01 X01_c01.jpg scan_box=75,236,266,501 size=505x700 on=G02
2026-12-03 14:50:05 UTC  CROP  X02 X02_c01.jpg scan_box=252,1383,447,1470 size=700x312 on=G03
2026-12-03 14:50:27 UTC  CROP  P29 P29_c03.jpg scan_box=1568,1987,1642,2081 size=551x700
2026-12-03 14:51:33 UTC  CROP  X03 X03_c01.jpg scan_box=738,119,1189,176 size=700x88 on=G01
2026-12-03 14:54:08 UTC  APPLY  places=25 changed=14 page_sha256=96e89442b2dee5f5b218b8b235fa3daa35409c0103f0e3b7091ee5fcef4d2a05 answers_sha256=6d4a0793a37a6271ebc93f9dcee4bd8a327f296797c4601094eeed6a986ad55b unknown_commands=0
2026-12-03 14:54:08 UTC  DONE  all conditions hold
```
