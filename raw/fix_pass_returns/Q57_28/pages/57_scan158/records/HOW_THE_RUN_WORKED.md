# How the run worked: Q57_28_57_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_28_57_158

Page: cote 57, scan 158. Written by tools/done.py from out/progress.log, 2026-12-03 15:05:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:58:22 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=28
2026-12-03 14:59:45 UTC  CROP  P01 P01_c01.jpg scan_box=482,119,668,211 size=700x346
2026-12-03 14:59:45 UTC  CROP  P02 P02_c01.jpg scan_box=109,252,177,330 size=610x700
2026-12-03 14:59:45 UTC  CROP  P05 P05_c01.jpg scan_box=1001,239,1179,350 size=700x437
2026-12-03 14:59:45 UTC  CROP  P06 P06_c01.jpg scan_box=1172,269,1269,338 size=700x498
2026-12-03 14:59:46 UTC  CROP  P07 P07_c01.jpg scan_box=1519,191,1794,383 size=700x489
2026-12-03 14:59:46 UTC  CROP  P10 P10_c01.jpg scan_box=1533,391,1782,479 size=700x247
2026-12-03 14:59:46 UTC  CROP  P11 P11_c01.jpg scan_box=1011,486,1404,570 size=700x150
2026-12-03 14:59:46 UTC  CROP  P13 P13_c01.jpg scan_box=957,658,1147,724 size=700x243
2026-12-03 14:59:46 UTC  CROP  P14 P14_c01.jpg scan_box=775,710,1103,797 size=700x186
2026-12-03 14:59:47 UTC  CROP  P15 P15_c01.jpg scan_box=528,799,610,881 size=700x700
2026-12-03 14:59:47 UTC  CROP  P16 P16_c01.jpg scan_box=1152,790,1531,875 size=700x157
2026-12-03 14:59:47 UTC  CROP  P17 P17_c01.jpg scan_box=657,956,1207,1051 size=700x121
2026-12-03 14:59:47 UTC  CROP  P18 P18_c01.jpg scan_box=420,1250,740,1329 size=700x173
2026-12-03 14:59:47 UTC  CROP  P19 P19_c01.jpg scan_box=942,1349,1200,1438 size=700x241
2026-12-03 14:59:48 UTC  CROP  P20 P20_c01.jpg scan_box=628,1453,881,1509 size=700x155
2026-12-03 14:59:48 UTC  CROP  P22 P22_c01.jpg scan_box=1274,1522,1349,1607 size=618x700
2026-12-03 14:59:48 UTC  CROP  P23 P23_c01.jpg scan_box=872,1597,1390,1704 size=700x145
2026-12-03 14:59:48 UTC  CROP  P24 P24_c01.jpg scan_box=814,1831,1129,1921 size=700x200
2026-12-03 14:59:49 UTC  CROP  P25 P25_c01.jpg scan_box=907,1931,996,1998 size=700x527
2026-12-03 14:59:49 UTC  CROP  P26 P26_c01.jpg scan_box=1019,1914,1347,2004 size=700x192
2026-12-03 14:59:49 UTC  CROP  P27 P27_c01.jpg scan_box=619,2025,721,2101 size=700x522
2026-12-03 14:59:49 UTC  CROP  P28 P28_c01.jpg scan_box=1037,1990,1618,2096 size=700x128
2026-12-03 14:59:49 UTC  CROP  P29 P29_c01.jpg scan_box=1361,67,1585,182 size=700x359 on=G01
2026-12-03 14:59:50 UTC  CROP  P30 P30_c01.jpg scan_box=27,802,510,1192 size=700x565 on=G03
2026-12-03 14:59:50 UTC  CROP  P32 P32_c01.jpg scan_box=19,1087,319,1433 size=607x700 on=G03
2026-12-03 14:59:50 UTC  CROP  P33 P33_c01.jpg scan_box=1303,1145,1792,1306 size=700x230 on=G04
2026-12-03 15:00:54 UTC  READINGS  places=26 letters=50 seen_sha256=840bfda12231f6bf4ea651ba0a69cdea40e393a3a17207659719a21f00291442
2026-12-03 15:02:14 UTC  CROP  P30 P30_c02.jpg scan_box=1525,335,1742,390 size=700x177 on=G01
2026-12-03 15:02:14 UTC  CROP  P32 P32_c02.jpg scan_box=37,803,508,1322 size=635x700 on=G03
2026-12-03 15:02:14 UTC  CROP  P17 P17_c02.jpg scan_box=647,960,770,1058 size=700x558 on=G03
2026-12-03 15:02:14 UTC  CROP  P33 P33_c02.jpg scan_box=1488,1207,1791,1278 size=700x164 on=G04
2026-12-03 15:03:39 UTC  CROP  X01 X01_c01.jpg scan_box=744,2013,1116,2119 size=700x199 on=G05
2026-12-03 15:05:26 UTC  APPLY  places=26 changed=12 page_sha256=f0e6f4a60d71d4806f5d76595a40d5cb8d128c13f42dbbcebb08fdc5ea0ec01a answers_sha256=043a087a9810f4ddfada8910782f0e87889e66726bcf4127f3269fb754f12544 unknown_commands=0
2026-12-03 15:05:26 UTC  DONE  all conditions hold
```
