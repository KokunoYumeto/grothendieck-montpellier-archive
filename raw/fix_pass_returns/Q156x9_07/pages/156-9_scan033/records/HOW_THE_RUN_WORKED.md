# How the run worked: Q156x9_07_156-9_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_07_156-9_033

Page: cote 156-9, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 12:26:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:21:55 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=28
2026-12-03 12:22:41 UTC  CROP  P01 P01_c01.jpg scan_box=798,114,1023,218 size=700x324
2026-12-03 12:22:41 UTC  CROP  P03 P03_c01.jpg scan_box=926,445,1014,497 size=700x414
2026-12-03 12:22:41 UTC  CROP  P04 P04_c01.jpg scan_box=1233,419,1663,509 size=700x147
2026-12-03 12:22:41 UTC  CROP  P05 P05_c01.jpg scan_box=794,524,981,608 size=700x314
2026-12-03 12:22:41 UTC  CROP  P06 P06_c01.jpg scan_box=1026,519,1556,624 size=700x139
2026-12-03 12:22:41 UTC  CROP  P07 P07_c01.jpg scan_box=1564,531,1651,600 size=700x555
2026-12-03 12:22:41 UTC  CROP  P08 P08_c01.jpg scan_box=704,722,978,850 size=700x327
2026-12-03 12:22:42 UTC  CROP  P09 P09_c01.jpg scan_box=1188,722,1394,786 size=700x217
2026-12-03 12:22:42 UTC  CROP  P10 P10_c01.jpg scan_box=1190,936,1666,1023 size=700x128
2026-12-03 12:22:42 UTC  CROP  P11 P11_c01.jpg scan_box=584,1025,1214,1104 size=700x88
2026-12-03 12:22:42 UTC  CROP  P12 P12_c01.jpg scan_box=1304,1029,1437,1106 size=700x405
2026-12-03 12:22:42 UTC  CROP  P13 P13_c01.jpg scan_box=278,1133,852,1242 size=700x133
2026-12-03 12:22:42 UTC  CROP  P14 P14_c01.jpg scan_box=271,1248,434,1347 size=700x425
2026-12-03 12:22:43 UTC  CROP  P15 P15_c01.jpg scan_box=843,1309,1344,1426 size=700x163
2026-12-03 12:22:43 UTC  CROP  P17 P17_c01.jpg scan_box=421,1539,639,1712 size=700x556
2026-12-03 12:22:43 UTC  CROP  P19 P19_c01.jpg scan_box=540,1700,730,1780 size=700x295
2026-12-03 12:22:43 UTC  CROP  P21 P21_c01.jpg scan_box=1282,1663,1483,1741 size=700x272
2026-12-03 12:22:43 UTC  CROP  P22 P22_c01.jpg scan_box=598,1802,719,1869 size=700x388
2026-12-03 12:22:43 UTC  CROP  P23 P23_c01.jpg scan_box=760,1771,944,1854 size=700x316
2026-12-03 12:22:43 UTC  CROP  P26 P26_c01.jpg scan_box=1336,1834,1569,1913 size=700x237
2026-12-03 12:22:44 UTC  CROP  P27 P27_c01.jpg scan_box=685,1944,901,2009 size=700x211
2026-12-03 12:22:44 UTC  CROP  P28 P28_c01.jpg scan_box=991,1918,1211,1997 size=700x251
2026-12-03 12:22:44 UTC  CROP  P30 P30_c01.jpg scan_box=38,1300,426,1584 size=700x512 on=G03
2026-12-03 12:22:44 UTC  CROP  P18 P18_c01.jpg scan_box=936,1532,1553,1606 size=700x84
2026-12-03 12:22:44 UTC  CROP  P15 P15_c02.jpg scan_box=411,1318,861,1443 size=700x194
2026-12-03 12:23:34 UTC  READINGS  places=23 letters=45 seen_sha256=9e267bd4ae163beb45263eae0b1eeddf2f8f296144af5e940d64a3286359da74
2026-12-03 12:25:16 UTC  CROP  P08 P08_c02.jpg scan_box=413,727,646,836 size=700x327
2026-12-03 12:25:16 UTC  CROP  X01 X01_c01.jpg scan_box=700,839,1065,956 size=700x224 on=G03
2026-12-03 12:25:16 UTC  CROP  P07 P07_c02.jpg scan_box=1548,517,1662,612 size=700x583
2026-12-03 12:26:39 UTC  APPLY  places=23 changed=5 page_sha256=4ec177d13d15e415264734824928163aa60155b9829c78c7670ff64c7355685d answers_sha256=435e74cfbd629a373fe90eca52cdef9b9e0fa152871ee8b04af8cb3ec78baba1 unknown_commands=0
2026-12-03 12:26:39 UTC  DONE  all conditions hold
```
