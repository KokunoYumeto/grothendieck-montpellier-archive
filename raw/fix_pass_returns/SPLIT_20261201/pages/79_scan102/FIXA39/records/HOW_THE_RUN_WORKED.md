# How the run worked: FIXA39_79_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA39_79_102

Page: cote 79, scan 102. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:37:26 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=16
2026-12-01 15:38:09 UTC  CROP  P01 P01_c01.jpg scan_box=802,11,909,70 size=700x386
2026-12-01 15:38:09 UTC  CROP  P02 P02_c01.jpg scan_box=324,62,637,155 size=700x208
2026-12-01 15:38:09 UTC  CROP  P03 P03_c01.jpg scan_box=629,198,768,309 size=700x559
2026-12-01 15:38:09 UTC  CROP  P03 P03_c02.jpg scan_box=834,186,1135,339 size=700x356
2026-12-01 15:38:09 UTC  CROP  P04 P04_c01.jpg scan_box=307,484,428,562 size=700x451
2026-12-01 15:38:09 UTC  CROP  P04 P04_c02.jpg scan_box=602,428,761,520 size=700x405
2026-12-01 15:38:09 UTC  CROP  P04 P04_c03.jpg scan_box=812,420,976,503 size=700x354
2026-12-01 15:38:09 UTC  CROP  P04 P04_c04.jpg scan_box=1213,416,1503,512 size=700x232
2026-12-01 15:38:09 UTC  CROP  P05 P05_c01.jpg scan_box=664,555,934,665 size=700x285
2026-12-01 15:38:09 UTC  CROP  P06 P06_c01.jpg scan_box=331,729,613,828 size=700x246
2026-12-01 15:38:09 UTC  CROP  P07 P07_c01.jpg scan_box=878,698,984,803 size=700x693
2026-12-01 15:38:09 UTC  CROP  P08 P08_c01.jpg scan_box=603,857,852,946 size=700x250
2026-12-01 15:38:09 UTC  CROP  P09 P09_c01.jpg scan_box=588,979,801,1077 size=700x322
2026-12-01 15:38:09 UTC  CROP  P09 P09_c02.jpg scan_box=1029,963,1438,1084 size=700x207
2026-12-01 15:38:09 UTC  CROP  P09 P09_c03.jpg scan_box=1453,962,1618,1083 size=700x513
2026-12-01 15:38:09 UTC  CROP  P10 P10_c01.jpg scan_box=929,1116,1014,1183 size=700x552
2026-12-01 15:38:09 UTC  CROP  P11 P11_c01.jpg scan_box=956,1448,1173,1543 size=700x306
2026-12-01 15:38:09 UTC  CROP  P12 P12_c01.jpg scan_box=273,1653,364,1737 size=700x646
2026-12-01 15:38:09 UTC  CROP  P13 P13_c01.jpg scan_box=549,1797,814,1951 size=700x407
2026-12-01 15:38:10 UTC  CROP  P13 P13_c02.jpg scan_box=689,1903,813,2007 size=700x587
2026-12-01 15:38:10 UTC  CROP  P13 P13_c03.jpg scan_box=820,1790,1107,1907 size=700x285
2026-12-01 15:38:10 UTC  CROP  P13 P13_c04.jpg scan_box=672,1971,963,2075 size=700x250
2026-12-01 15:38:10 UTC  CROP  P14 P14_c01.jpg scan_box=674,2081,976,2183 size=700x236
2026-12-01 15:38:10 UTC  CROP  P16 P16_c01.jpg scan_box=1112,2005,1317,2133 size=700x437
2026-12-01 15:38:10 UTC  CROP  P17 P17_c01.jpg scan_box=1303,2123,1651,2226 size=700x207
2026-12-01 15:38:44 UTC  CROP  P01 P01_c02.jpg scan_box=832,17,895,64 size=700x522
2026-12-01 15:38:44 UTC  CROP  P03 P03_c03.jpg scan_box=298,222,421,307 size=700x484
2026-12-01 15:38:44 UTC  CROP  P04 P04_c05.jpg scan_box=303,479,417,555 size=700x467 on=G02
2026-12-01 15:38:44 UTC  CROP  P09 P09_c04.jpg scan_box=305,1007,417,1090 size=700x519
2026-12-01 15:38:44 UTC  CROP  P11 P11_c02.jpg scan_box=956,1449,1064,1550 size=700x655
2026-12-01 15:38:44 UTC  CROP  P12 P12_c02.jpg scan_box=443,1505,735,1597 size=700x221
2026-12-01 15:38:44 UTC  CROP  P12 P12_c03.jpg scan_box=1042,1592,1130,1679 size=700x692
2026-12-01 15:38:44 UTC  CROP  P13 P13_c05.jpg scan_box=831,1827,881,1898 size=493x700
2026-12-01 15:38:44 UTC  CROP  P13 P13_c06.jpg scan_box=687,1906,807,1998 size=700x537
2026-12-01 15:38:44 UTC  CROP  P14 P14_c02.jpg scan_box=698,2060,1154,2178 size=700x181
2026-12-01 15:38:44 UTC  CROP  P16 P16_c02.jpg scan_box=981,2161,1091,2248 size=700x554
2026-12-01 15:38:44 UTC  CROP  P17 P17_c02.jpg scan_box=1393,2125,1455,2220 size=457x700
2026-12-01 15:39:43 UTC  READINGS  places=16 letters=26 seen_sha256=909ef8950d9b8676cad942100ba70370af2167e7465fab69c9bb58d552e455ce
2026-12-01 15:40:33 UTC  CROP  P04 P04_c06.jpg scan_box=643,459,683,513 size=519x700
2026-12-01 15:40:33 UTC  CROP  P04 P04_c07.jpg scan_box=711,457,763,508 size=700x687
2026-12-01 15:40:34 UTC  CROP  P05 P05_c02.jpg scan_box=824,593,876,648 size=662x700
2026-12-01 15:40:34 UTC  CROP  P09 P09_c05.jpg scan_box=1512,962,1618,1077 size=645x700
2026-12-01 15:40:34 UTC  CROP  P14 P14_c03.jpg scan_box=704,2079,815,2183 size=700x656
2026-12-01 15:40:34 UTC  CROP  P14 P14_c04.jpg scan_box=819,2076,966,2163 size=700x414
2026-12-01 15:40:34 UTC  CROP  P13 P13_c07.jpg scan_box=692,1939,796,2004 size=700x438
2026-12-01 15:40:34 UTC  CROP  P01 P01_c03.jpg scan_box=815,19,873,62 size=700x519
2026-12-01 15:40:34 UTC  CROP  P11 P11_c03.jpg scan_box=437,1504,747,1602 size=700x221
2026-12-01 15:40:35 UTC  CROP  P12 P12_c04.jpg scan_box=282,1597,1141,1718 size=700x99
2026-12-01 15:41:55 UTC  CROP  P04 P04_c08.jpg scan_box=1405,423,1481,472 size=700x451
2026-12-01 15:43:25 UTC  APPLY  places=16 changed=7 page_sha256=cf0301d55696f812efb0d2ec1423e50e7a4704d82330c60106b8f92338b24cba answers_sha256=c000dbef8184019931ec950375d0e4e5e7d1cd8034ceea95d5c121d0077afab0 unknown_commands=0
2026-12-01 15:43:26 UTC  DONE  all conditions hold
2026-12-01 15:43:52 UTC  DONE  all conditions hold
2026-12-01 15:45:48 UTC  READINGS  places=16 letters=26 seen_sha256=18e550b18a42c8ecfa627e152d3fddff9b8c59318c69008df0ed98d3459f39e1
2026-12-01 15:45:48 UTC  APPLY  places=16 changed=7 page_sha256=cf0301d55696f812efb0d2ec1423e50e7a4704d82330c60106b8f92338b24cba answers_sha256=c000dbef8184019931ec950375d0e4e5e7d1cd8034ceea95d5c121d0077afab0 unknown_commands=0
2026-12-01 15:45:48 UTC  DONE  all conditions hold
2026-12-01 15:45:51 UTC  DONE  all conditions hold
```
