# How the run worked: FIXS15_34_122

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS15_34_122

Page: cote 34, scan 122. Written by tools/done.py from out/progress.log, 2026-12-01 15:20:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 4 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:46:49 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=26
2026-12-01 10:47:54 UTC  CROP  P01 P01_c01.jpg scan_box=412,75,796,178 size=700x188
2026-12-01 10:47:54 UTC  CROP  P03 P03_c01.jpg scan_box=837,250,965,319 size=700x377
2026-12-01 10:47:54 UTC  CROP  P04 P04_c01.jpg scan_box=918,410,1160,519 size=700x315
2026-12-01 10:47:55 UTC  CROP  P05 P05_c01.jpg scan_box=385,562,755,641 size=700x149
2026-12-01 10:47:55 UTC  CROP  P06 P06_c01.jpg scan_box=634,657,932,745 size=700x207
2026-12-01 10:47:55 UTC  CROP  P07 P07_c01.jpg scan_box=658,772,1338,905 size=700x137
2026-12-01 10:47:56 UTC  CROP  P08 P08_c01.jpg scan_box=1336,800,1430,854 size=700x402
2026-12-01 10:47:56 UTC  CROP  P09 P09_c01.jpg scan_box=243,901,313,960 size=700x590
2026-12-01 10:47:56 UTC  CROP  P11 P11_c01.jpg scan_box=248,959,561,1102 size=700x320
2026-12-01 10:47:57 UTC  CROP  P12 P12_c01.jpg scan_box=757,964,1087,1092 size=700x272
2026-12-01 10:47:57 UTC  CROP  P15 P15_c01.jpg scan_box=1192,1159,1303,1205 size=700x290
2026-12-01 10:47:57 UTC  CROP  P17 P17_c01.jpg scan_box=782,1237,1304,1289 size=700x70
2026-12-01 10:47:57 UTC  CROP  P20 P20_c01.jpg scan_box=1491,1303,1670,1382 size=700x309
2026-12-01 10:47:58 UTC  CROP  P21 P21_c01.jpg scan_box=269,1388,1394,1586 size=700x123
2026-12-01 10:47:58 UTC  CROP  P22 P22_c01.jpg scan_box=632,1651,710,1729 size=700x700
2026-12-01 10:47:58 UTC  CROP  P24 P24_c01.jpg scan_box=310,1856,426,1901 size=700x272
2026-12-01 10:47:59 UTC  CROP  P25 P25_c01.jpg scan_box=739,1947,1108,2012 size=700x123
2026-12-01 10:47:59 UTC  CROP  P26 P26_c01.jpg scan_box=305,2020,845,2132 size=700x145
2026-12-01 10:48:34 UTC  CROP  P03 P03_c02.jpg scan_box=836,283,974,346 size=700x320
2026-12-01 10:48:35 UTC  CROP  P09 P09_c02.jpg scan_box=1492,802,1638,879 size=700x369
2026-12-01 10:48:35 UTC  CROP  P09 P09_c03.jpg scan_box=235,918,322,994 size=700x611
2026-12-01 10:48:35 UTC  CROP  P10 P10_c01.jpg scan_box=364,906,434,971 size=700x650
2026-12-01 10:48:36 UTC  CROP  P13 P13_c01.jpg scan_box=1400,1011,1491,1070 size=700x454 on=G03
2026-12-01 10:48:36 UTC  CROP  P14 P14_c01.jpg scan_box=453,1142,694,1227 size=700x247
2026-12-01 10:48:36 UTC  CROP  P16 P16_c01.jpg scan_box=645,1249,763,1315 size=700x392
2026-12-01 10:48:37 UTC  CROP  P18 P18_c01.jpg scan_box=821,1316,887,1376 size=700x636
2026-12-01 10:48:37 UTC  CROP  P21 P21_c02.jpg scan_box=272,1396,938,1586 size=700x200
2026-12-01 10:48:37 UTC  CROP  P21 P21_c03.jpg scan_box=823,1392,1413,1514 size=700x145
2026-12-01 10:48:38 UTC  CROP  P23 P23_c01.jpg scan_box=1288,1661,1462,1783 size=700x491
2026-12-01 10:49:06 UTC  CROP  P02 P02_c01.jpg scan_box=493,185,781,278 size=700x226
2026-12-01 10:49:07 UTC  CROP  P13 P13_c02.jpg scan_box=1387,971,1483,1022 size=700x372 on=G03
2026-12-01 10:49:39 UTC  READINGS  places=26 letters=38 seen_sha256=9dee7be9cdf1ee12866f07f48c852f3930cfc83dc855f51068f7c867baa2bc9b
2026-12-01 10:50:26 UTC  CROP  P01 P01_c02.jpg scan_box=598,123,694,183 size=700x438
2026-12-01 10:50:27 UTC  CROP  P05 P05_c02.jpg scan_box=762,549,1032,608 size=700x153
2026-12-01 10:50:29 UTC  CROP  P11 P11_c02.jpg scan_box=416,966,471,1039 size=527x700
2026-12-01 10:50:32 UTC  CROP  P19 P19_c01.jpg scan_box=1023,1318,1448,1390 size=700x119
2026-12-01 10:50:34 UTC  CROP  P26 P26_c02.jpg scan_box=734,2024,855,2085 size=700x353
2026-12-01 10:52:23 UTC  APPLY  places=26 changed=11 page_sha256=66043d5fde23d7f684894e76d0477284833acce5eb0f942d7482ba003cd3946d answers_sha256=1c633278a9dc96449f6027a49f10232d15922033e134064fe8e158af9deeff51 unknown_commands=0
2026-12-01 10:52:24 UTC  DONE  all conditions hold
2026-12-01 15:20:38 UTC  DONE  all conditions hold
```
