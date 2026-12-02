# How the run worked: Q49_02_49_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q49_02_49_009

Page: cote 49, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 23 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:34 UTC  PLACES  places=35 pictures=6 his=0 placed_by_map=40
2026-12-02 09:12:58 UTC  CROP  P01 P01_c01.jpg scan_box=1083,30,1234,89 size=700x274
2026-12-02 09:12:58 UTC  CROP  P03 P03_c01.jpg scan_box=219,168,377,276 size=700x478
2026-12-02 09:12:58 UTC  CROP  P04 P04_c01.jpg scan_box=462,178,537,220 size=700x392
2026-12-02 09:12:58 UTC  CROP  P05 P05_c01.jpg scan_box=634,245,776,327 size=700x404
2026-12-02 09:12:58 UTC  CROP  P05 P05_c02.jpg scan_box=774,246,1106,328 size=700x173
2026-12-02 09:12:58 UTC  CROP  P06 P06_c01.jpg scan_box=498,441,1009,686 size=700x336
2026-12-02 09:12:59 UTC  CROP  P08 P08_c01.jpg scan_box=472,816,634,900 size=700x363
2026-12-02 09:12:59 UTC  CROP  P09 P09_c01.jpg scan_box=925,817,1179,875 size=700x160
2026-12-02 09:12:59 UTC  CROP  P10 P10_c01.jpg scan_box=1240,813,1493,875 size=700x172
2026-12-02 09:12:59 UTC  CROP  P11 P11_c01.jpg scan_box=483,928,627,985 size=700x277
2026-12-02 09:12:59 UTC  CROP  P13 P13_c01.jpg scan_box=490,986,991,1047 size=700x85
2026-12-02 09:12:59 UTC  CROP  P18 P18_c01.jpg scan_box=848,1076,1132,1161 size=700x210
2026-12-02 09:13:00 UTC  CROP  P20 P20_c01.jpg scan_box=1331,1072,1589,1160 size=700x239
2026-12-02 09:13:00 UTC  CROP  P21 P21_c01.jpg scan_box=96,908,458,1152 size=700x472
2026-12-02 09:13:00 UTC  CROP  P22 P22_c01.jpg scan_box=512,1174,1121,1252 size=700x90
2026-12-02 09:13:00 UTC  CROP  P23 P23_c01.jpg scan_box=285,1275,747,1375 size=700x152
2026-12-02 09:13:00 UTC  CROP  P24 P24_c01.jpg scan_box=677,1228,1238,1348 size=700x150
2026-12-02 09:13:00 UTC  CROP  P27 P27_c01.jpg scan_box=291,1383,436,1470 size=700x420
2026-12-02 09:13:00 UTC  CROP  P28 P28_c01.jpg scan_box=965,1339,1234,1448 size=700x284
2026-12-02 09:13:01 UTC  CROP  P28 P28_c02.jpg scan_box=1236,1324,1676,1441 size=700x186
2026-12-02 09:13:42 UTC  CROP  P28 P28_c03.jpg scan_box=304,1460,587,1544 size=700x208
2026-12-02 09:13:42 UTC  CROP  P29 P29_c01.jpg scan_box=1081,1464,1242,1529 size=700x283
2026-12-02 09:13:42 UTC  CROP  P30 P30_c01.jpg scan_box=297,1592,463,1674 size=700x346
2026-12-02 09:13:42 UTC  CROP  P31 P31_c01.jpg scan_box=593,1575,766,1662 size=700x352
2026-12-02 09:13:42 UTC  CROP  P32 P32_c01.jpg scan_box=1072,1567,1150,1632 size=700x583
2026-12-02 09:13:42 UTC  CROP  P33 P33_c01.jpg scan_box=1285,1565,1425,1623 size=700x290
2026-12-02 09:13:43 UTC  CROP  P34 P34_c01.jpg scan_box=314,1676,679,1775 size=700x190
2026-12-02 09:13:43 UTC  CROP  P35 P35_c01.jpg scan_box=322,1785,681,1900 size=700x224
2026-12-02 09:13:43 UTC  CROP  P35 P35_c02.jpg scan_box=656,1778,937,1887 size=700x272
2026-12-02 09:13:43 UTC  CROP  P36 P36_c01.jpg scan_box=1188,1776,1295,1838 size=700x406
2026-12-02 09:13:43 UTC  CROP  P37 P37_c01.jpg scan_box=1325,1765,1575,1849 size=700x235
2026-12-02 09:13:43 UTC  CROP  P38 P38_c01.jpg scan_box=485,1885,818,1962 size=700x162
2026-12-02 09:13:44 UTC  CROP  P39 P39_c01.jpg scan_box=329,2062,431,2122 size=700x412
2026-12-02 09:13:44 UTC  CROP  P40 P40_c01.jpg scan_box=742,2034,1225,2143 size=700x158
2026-12-02 09:13:44 UTC  CROP  P40 P40_c02.jpg scan_box=1221,2028,1447,2142 size=700x353
2026-12-02 09:13:44 UTC  CROP  P40 P40_c03.jpg scan_box=1449,2020,1668,2140 size=700x384
2026-12-02 09:13:44 UTC  CROP  P41 P41_c01.jpg scan_box=47,40,272,271 size=682x700 on=G01
2026-12-02 09:13:44 UTC  CROP  P42 P42_c01.jpg scan_box=91,1832,322,1961 size=700x391
2026-12-02 09:13:44 UTC  CROP  X01 X01_c01.jpg scan_box=1170,1570,1251,1622 size=700x449 on=G04
2026-12-02 09:15:53 UTC  READINGS  places=35 letters=69 seen_sha256=fed73da91f69b741ced188c02249eafa3ded9d7f3b8724e4fd7a7d6c7596ad49
2026-12-02 09:17:12 UTC  CROP  P21 P21_c02.jpg scan_box=270,911,452,987 size=700x292
2026-12-02 09:17:12 UTC  CROP  P12 P12_c01.jpg scan_box=704,897,923,966 size=700x221
2026-12-02 09:17:12 UTC  CROP  P19 P19_c01.jpg scan_box=1210,1088,1308,1158 size=700x500
2026-12-02 09:21:28 UTC  APPLY  places=35 changed=11 page_sha256=4843af4ccce255044972fdf98335bc5b0daa0169eca9fda1b0ef3d6dca4b6d9c answers_sha256=fc0e2ffafe5d71586d2e73d37c9e0b3420b52ef22abe2859d4bb7f5931c78b80 unknown_commands=0
2026-12-02 09:21:28 UTC  DONE  all conditions hold
2026-12-02 09:24:34 UTC  DONE  all conditions hold
```
