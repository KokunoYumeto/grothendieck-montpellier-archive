# How the run worked: FIXA14_43_168

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA14_43_168

Page: cote 43, scan 168. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| PLAIN | 2 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:52:37 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=24
2026-12-01 10:52:59 UTC  CROP  P01 P01_c01.jpg scan_box=284,68,366,175 size=536x700
2026-12-01 10:52:59 UTC  CROP  P02 P02_c01.jpg scan_box=490,262,874,353 size=700x166
2026-12-01 10:53:00 UTC  CROP  P03 P03_c01.jpg scan_box=1275,283,1525,372 size=700x249
2026-12-01 10:53:00 UTC  CROP  P03 P03_c02.jpg scan_box=1482,283,1631,368 size=700x399
2026-12-01 10:53:01 UTC  CROP  P04 P04_c01.jpg scan_box=1096,444,1206,540 size=700x611
2026-12-01 10:53:01 UTC  CROP  P05 P05_c01.jpg scan_box=1167,557,1291,657 size=700x565
2026-12-01 10:53:01 UTC  CROP  P06 P06_c01.jpg scan_box=1407,555,1554,644 size=700x424
2026-12-01 10:53:02 UTC  CROP  P07 P07_c01.jpg scan_box=488,372,748,535 size=700x439
2026-12-01 10:53:11 UTC  CROP  P09 P09_c01.jpg scan_box=739,868,925,1019 size=700x568
2026-12-01 10:53:11 UTC  CROP  P09 P09_c02.jpg scan_box=1123,868,1379,969 size=700x276
2026-12-01 10:53:12 UTC  CROP  P10 P10_c01.jpg scan_box=1453,877,1609,962 size=700x381
2026-12-01 10:53:12 UTC  CROP  P12 P12_c01.jpg scan_box=335,1159,483,1236 size=700x364
2026-12-01 10:53:12 UTC  CROP  P16 P16_c01.jpg scan_box=792,1289,1114,1390 size=700x220
2026-12-01 10:53:13 UTC  CROP  P16 P16_c02.jpg scan_box=1109,1286,1392,1389 size=700x255
2026-12-01 10:53:13 UTC  CROP  P17 P17_c01.jpg scan_box=1372,1314,1630,1415 size=700x274
2026-12-01 10:53:14 UTC  CROP  P18 P18_c01.jpg scan_box=1237,1438,1397,1513 size=700x328
2026-12-01 10:53:24 UTC  CROP  P19 P19_c01.jpg scan_box=1148,1530,1304,1604 size=700x332
2026-12-01 10:53:25 UTC  CROP  P20 P20_c01.jpg scan_box=348,1604,452,1697 size=700x626
2026-12-01 10:53:25 UTC  CROP  P21 P21_c01.jpg scan_box=1382,1694,1647,1761 size=700x177
2026-12-01 10:53:26 UTC  CROP  P22 P22_c01.jpg scan_box=839,1767,1144,1842 size=700x172
2026-12-01 10:53:26 UTC  CROP  P25 P25_c01.jpg scan_box=1128,1947,1368,2001 size=700x158 on=G06
2026-12-01 10:53:26 UTC  CROP  P26 P26_c01.jpg scan_box=797,2006,1022,2072 size=700x205
2026-12-01 10:53:27 UTC  CROP  P26 P26_c02.jpg scan_box=1008,2011,1259,2079 size=700x190
2026-12-01 10:53:27 UTC  CROP  P27 P27_c01.jpg scan_box=660,2082,1044,2147 size=700x118
2026-12-01 10:53:38 UTC  CROP  P27 P27_c02.jpg scan_box=859,2093,1163,2147 size=700x124
2026-12-01 10:53:38 UTC  CROP  P28 P28_c01.jpg scan_box=1351,2072,1483,2134 size=700x329
2026-12-01 10:53:39 UTC  CROP  P29 P29_c01.jpg scan_box=1545,2086,1625,2136 size=700x438
2026-12-01 10:53:39 UTC  CROP  P30 P30_c01.jpg scan_box=22,1682,397,2049 size=700x685 on=page.jpg
2026-12-01 10:53:39 UTC  CROP  P30 P30_c02.jpg scan_box=255,1553,531,1835 size=685x700 on=page.jpg
2026-12-01 10:53:40 UTC  CROP  P30 P30_c03.jpg scan_box=148,1839,523,2125 size=700x534 on=page.jpg
2026-12-01 10:53:40 UTC  CROP  P30 P30_c04.jpg scan_box=389,1724,649,2030 size=595x700 on=page.jpg
2026-12-01 10:53:55 UTC  CROP  P30 P30_c05.jpg scan_box=22,1553,634,2137 size=700x668 on=page.jpg
2026-12-01 10:53:55 UTC  CROP  P14 P14_c01.jpg scan_box=26,846,161,1057 size=448x700
2026-12-01 10:53:55 UTC  CROP  P23 P23_c01.jpg scan_box=1098,1844,1203,1961 size=628x700
2026-12-01 10:53:56 UTC  CROP  P24 P24_c01.jpg scan_box=1261,1835,1402,1956 size=700x601
2026-12-01 10:54:33 UTC  READINGS  places=30 letters=56 seen_sha256=4c43d60cfac4255c2d1fb103e69ff4cb59eb15f355a1c333e3e0db6756439d73
2026-12-01 10:54:51 UTC  CROP  P27 P27_c03.jpg scan_box=490,2089,759,2141 size=700x135
2026-12-01 10:54:51 UTC  CROP  P26 P26_c03.jpg scan_box=915,2025,1005,2060 size=700x272
2026-12-01 10:54:52 UTC  CROP  P30 P30_c06.jpg scan_box=202,2026,554,2133 size=700x213 on=page.jpg
2026-12-01 10:54:52 UTC  CROP  P07 P07_c02.jpg scan_box=394,485,494,620 size=519x700
2026-12-01 10:54:53 UTC  CROP  P09 P09_c03.jpg scan_box=1026,902,1109,956 size=700x455
2026-12-01 10:55:41 UTC  APPLY  places=30 changed=13 page_sha256=1b3376d245e8c8653636733a8072f98464e87bfab4e0c4d90f8d695f5e01e03b answers_sha256=75ef833d50e9b81f9fc260516fb6645490f596be27e11ff23f443f8b2c4fe186 unknown_commands=0
2026-12-01 10:55:58 UTC  DONE  all conditions hold
2026-12-01 11:19:21 UTC  DONE  all conditions hold
```
