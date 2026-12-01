# How the run worked: FIXA64_83_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA64_83_066

Page: cote 83, scan 66. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:09:17 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=24
2026-12-01 15:09:36 UTC  CROP  P01 P01_c01.jpg scan_box=654,76,743,168 size=677x700
2026-12-01 15:09:37 UTC  CROP  P02 P02_c01.jpg scan_box=630,159,727,227 size=700x491
2026-12-01 15:09:37 UTC  CROP  P03 P03_c01.jpg scan_box=1053,158,1258,233 size=700x256
2026-12-01 15:09:37 UTC  CROP  P08 P08_c01.jpg scan_box=452,439,560,522 size=700x538
2026-12-01 15:09:37 UTC  CROP  P09 P09_c01.jpg scan_box=436,554,543,628 size=700x484
2026-12-01 15:09:37 UTC  CROP  P10 P10_c01.jpg scan_box=353,661,614,774 size=700x303
2026-12-01 15:09:37 UTC  CROP  P11 P11_c01.jpg scan_box=937,616,1126,711 size=700x352
2026-12-01 15:09:37 UTC  CROP  P12 P12_c01.jpg scan_box=234,786,438,874 size=700x302
2026-12-01 15:09:38 UTC  CROP  P13 P13_c01.jpg scan_box=877,728,1127,813 size=700x238
2026-12-01 15:09:38 UTC  CROP  P13 P13_c02.jpg scan_box=1190,719,1388,806 size=700x308
2026-12-01 15:09:38 UTC  CROP  P14 P14_c01.jpg scan_box=480,857,898,972 size=700x193
2026-12-01 15:09:38 UTC  CROP  P14 P14_c02.jpg scan_box=1115,835,1656,942 size=700x138
2026-12-01 15:09:38 UTC  CROP  P16 P16_c01.jpg scan_box=525,1040,981,1137 size=700x149
2026-12-01 15:09:38 UTC  CROP  P16 P16_c02.jpg scan_box=1437,984,1670,1066 size=700x246
2026-12-01 15:09:38 UTC  CROP  P16 P16_c03.jpg scan_box=1281,1044,1671,1139 size=700x171
2026-12-01 15:09:39 UTC  CROP  P17 P17_c01.jpg scan_box=818,1105,949,1198 size=700x497
2026-12-01 15:09:39 UTC  CROP  P18 P18_c01.jpg scan_box=1154,1183,1261,1274 size=700x595
2026-12-01 15:09:39 UTC  CROP  P19 P19_c01.jpg scan_box=1424,1160,1520,1252 size=700x671
2026-12-01 15:09:39 UTC  CROP  P20 P20_c01.jpg scan_box=533,1310,798,1403 size=700x246
2026-12-01 15:09:39 UTC  CROP  P20 P20_c02.jpg scan_box=930,1278,1164,1368 size=700x269
2026-12-01 15:09:39 UTC  CROP  P21 P21_c01.jpg scan_box=229,1442,358,1539 size=700x526
2026-12-01 15:09:40 UTC  CROP  P23 P23_c01.jpg scan_box=231,1586,853,1690 size=700x117
2026-12-01 15:09:40 UTC  CROP  P24 P24_c01.jpg scan_box=1466,1527,1566,1602 size=700x525
2026-12-01 15:09:40 UTC  CROP  P25 P25_c01.jpg scan_box=1434,1708,1549,1790 size=700x499
2026-12-01 15:09:40 UTC  CROP  P27 P27_c01.jpg scan_box=745,1929,864,2019 size=700x529
2026-12-01 15:09:40 UTC  CROP  P28 P28_c01.jpg scan_box=549,2002,1039,2148 size=700x209
2026-12-01 15:09:40 UTC  CROP  P29 P29_c01.jpg scan_box=577,2178,1062,2252 size=700x107
2026-12-01 15:09:40 UTC  CROP  P29 P29_c02.jpg scan_box=588,2246,998,2310 size=700x109
2026-12-01 15:09:40 UTC  CROP  P29 P29_c03.jpg scan_box=1210,2224,1449,2324 size=700x293
2026-12-01 15:09:55 UTC  CROP  P22 P22_c01.jpg scan_box=840,1440,1121,1564 size=700x309
2026-12-01 15:09:55 UTC  CROP  P26 P26_c01.jpg scan_box=231,1870,731,1947 size=700x108
2026-12-01 15:09:55 UTC  CROP  P29 P29_c04.jpg scan_box=857,2232,947,2301 size=700x537
2026-12-01 15:09:55 UTC  CROP  P16 P16_c04.jpg scan_box=1414,1088,1573,1137 size=700x216
2026-12-01 15:09:55 UTC  CROP  P17 P17_c02.jpg scan_box=1038,1104,1317,1169 size=700x163
2026-12-01 15:09:55 UTC  CROP  P21 P21_c02.jpg scan_box=246,1512,381,1586 size=700x384
2026-12-01 15:09:55 UTC  CROP  P01 P01_c02.jpg scan_box=322,79,614,211 size=700x316 on=page.jpg
2026-12-01 15:10:24 UTC  READINGS  places=24 letters=33 seen_sha256=2db7261e291ed5c44c8213f3c6da24610ffd145061f5a998e492fd5fd68c37fd
2026-12-01 15:10:38 UTC  CROP  P03 P03_c02.jpg scan_box=1278,150,1581,225 size=700x173
2026-12-01 15:10:38 UTC  CROP  P16 P16_c05.jpg scan_box=1410,1048,1494,1096 size=700x400
2026-12-01 15:10:38 UTC  CROP  P17 P17_c03.jpg scan_box=232,1148,835,1254 size=700x123
2026-12-01 15:10:38 UTC  CROP  P23 P23_c02.jpg scan_box=230,1624,423,1690 size=700x239
2026-12-01 15:10:38 UTC  CROP  P29 P29_c05.jpg scan_box=1327,2266,1460,2326 size=700x316
2026-12-01 15:11:42 UTC  APPLY  places=24 changed=4 page_sha256=4bebe5f4720474f053895b8cdb7c13c5c7202383c85298414eb0cc229879d6a3 answers_sha256=01fd575bb5d38b05b77aa7f2e883bbdb81bd35c5c068f8b305d2bdda43f018d4 unknown_commands=0
2026-12-01 15:11:45 UTC  DONE  all conditions hold
2026-12-01 15:43:12 UTC  DONE  all conditions hold
2026-12-01 15:45:31 UTC  DONE  all conditions hold
```
