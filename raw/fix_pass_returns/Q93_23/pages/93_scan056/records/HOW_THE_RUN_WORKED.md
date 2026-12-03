# How the run worked: Q93_23_93_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_23_93_056

Page: cote 93, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 08:36:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |
| kept, without a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:25:33 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=33
2026-12-03 08:27:15 UTC  CROP  P01 P01_c01.jpg scan_box=146,54,243,197 size=475x700
2026-12-03 08:27:15 UTC  CROP  P01 P01_c02.jpg scan_box=643,14,913,137 size=700x319
2026-12-03 08:27:15 UTC  CROP  P01 P01_c03.jpg scan_box=905,59,1140,192 size=700x396
2026-12-03 08:27:16 UTC  CROP  P01 P01_c04.jpg scan_box=1135,11,1517,232 size=700x405
2026-12-03 08:27:16 UTC  CROP  P02 P02_c01.jpg scan_box=228,223,509,298 size=700x187
2026-12-03 08:27:16 UTC  CROP  P03 P03_c01.jpg scan_box=920,223,1430,332 size=700x150
2026-12-03 08:27:16 UTC  CROP  P06 P06_c01.jpg scan_box=158,356,234,431 size=700x691
2026-12-03 08:27:16 UTC  CROP  P08 P08_c01.jpg scan_box=541,450,626,532 size=700x675
2026-12-03 08:27:16 UTC  CROP  P12 P12_c01.jpg scan_box=1455,648,1673,734 size=700x276
2026-12-03 08:27:16 UTC  CROP  P13 P13_c01.jpg scan_box=350,722,547,804 size=700x291
2026-12-03 08:27:17 UTC  CROP  P14 P14_c01.jpg scan_box=705,808,883,873 size=700x256
2026-12-03 08:27:17 UTC  CROP  P19 P19_c01.jpg scan_box=170,1057,234,1141 size=533x700
2026-12-03 08:27:17 UTC  CROP  P20 P20_c01.jpg scan_box=492,1111,796,1202 size=700x210
2026-12-03 08:27:17 UTC  CROP  P20 P20_c02.jpg scan_box=826,1122,1103,1218 size=700x243
2026-12-03 08:27:17 UTC  CROP  P21 P21_c01.jpg scan_box=445,1181,849,1275 size=700x163
2026-12-03 08:27:17 UTC  CROP  P23 P23_c01.jpg scan_box=351,1267,526,1379 size=700x448
2026-12-03 08:27:17 UTC  CROP  P24 P24_c01.jpg scan_box=556,1287,714,1365 size=700x346
2026-12-03 08:27:18 UTC  CROP  P26 P26_c01.jpg scan_box=1446,1309,1613,1395 size=700x360
2026-12-03 08:27:18 UTC  CROP  P27 P27_c01.jpg scan_box=272,1372,668,1470 size=700x173
2026-12-03 08:27:18 UTC  CROP  P27 P27_c02.jpg scan_box=933,1383,1183,1472 size=700x249
2026-12-03 08:27:18 UTC  CROP  P30 P30_c01.jpg scan_box=300,1600,946,1676 size=700x82
2026-12-03 08:27:18 UTC  CROP  P33 P33_c01.jpg scan_box=1029,1829,1113,1894 size=700x542
2026-12-03 08:27:18 UTC  CROP  P34 P34_c01.jpg scan_box=1204,1839,1263,1909 size=590x700
2026-12-03 08:29:15 UTC  READINGS  places=27 letters=53 seen_sha256=bfdc52947d5e86ebbd9deb838020e9fe0b3ef23c921fd2de271f53a94f6cf28f
2026-12-03 08:31:17 UTC  CROP  P20 P20_c03.jpg scan_box=272,1110,424,1177 size=700x309
2026-12-03 08:31:17 UTC  CROP  P27 P27_c03.jpg scan_box=568,1385,666,1458 size=700x521
2026-12-03 08:31:17 UTC  CROP  P35 P35_c01.jpg scan_box=1112,11,1485,105 size=700x176 on=G01
2026-12-03 08:35:37 UTC  APPLY-STOPPED  rows P01 and P35 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:36:17 UTC  APPLY  places=27 changed=11 page_sha256=062246f5e36ae8e0bbed6fab2d9faf20c5691b0e5ccabdc1bc4c755bc21e35f7 answers_sha256=c6cb02cc6ed3f45a97ee28335aacf622913e446db3f306726fc05fc651a35483 unknown_commands=0
2026-12-03 08:36:18 UTC  DONE  all conditions hold
```
