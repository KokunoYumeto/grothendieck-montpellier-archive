# How the run worked: FIXA41_79_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA41_79_114

Page: cote 79, scan 114. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:10:56 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=17
2026-12-01 15:11:27 UTC  CROP  P01 P01_c01.jpg scan_box=1421,62,1578,156 size=700x419 on=G02
2026-12-01 15:11:27 UTC  CROP  P02 P02_c01.jpg scan_box=554,198,731,303 size=700x415
2026-12-01 15:11:27 UTC  CROP  P02 P02_c02.jpg scan_box=869,183,1047,296 size=700x444
2026-12-01 15:11:27 UTC  CROP  P02 P02_c03.jpg scan_box=1096,175,1522,293 size=700x194
2026-12-01 15:11:27 UTC  CROP  P02 P02_c04.jpg scan_box=1094,268,1602,372 size=700x143
2026-12-01 15:11:27 UTC  CROP  P02 P02_c05.jpg scan_box=815,342,1313,458 size=700x163
2026-12-01 15:11:27 UTC  CROP  P02 P02_c06.jpg scan_box=1410,342,1645,447 size=700x313
2026-12-01 15:11:27 UTC  CROP  P03 P03_c01.jpg scan_box=655,664,991,788 size=700x258
2026-12-01 15:11:27 UTC  CROP  P04 P04_c01.jpg scan_box=1297,688,1524,791 size=700x318
2026-12-01 15:11:27 UTC  CROP  P05 P05_c01.jpg scan_box=732,899,823,1005 size=601x700
2026-12-01 15:11:27 UTC  CROP  P06 P06_c01.jpg scan_box=782,984,1167,1098 size=700x207
2026-12-01 15:11:27 UTC  CROP  P07 P07_c01.jpg scan_box=1524,959,1657,1097 size=675x700
2026-12-01 15:11:27 UTC  CROP  P08 P08_c01.jpg scan_box=348,1149,845,1248 size=700x139
2026-12-01 15:11:27 UTC  CROP  P09 P09_c01.jpg scan_box=567,1365,818,1582 size=700x605
2026-12-01 15:11:27 UTC  CROP  P09 P09_c02.jpg scan_box=854,1339,1403,1571 size=700x296
2026-12-01 15:11:27 UTC  CROP  P10 P10_c01.jpg scan_box=1020,1601,1333,1706 size=700x235
2026-12-01 15:11:27 UTC  CROP  P11 P11_c01.jpg scan_box=1371,1605,1428,1683 size=512x700
2026-12-01 15:11:27 UTC  CROP  P12 P12_c01.jpg scan_box=538,1752,843,1907 size=700x356
2026-12-01 15:11:27 UTC  CROP  P12 P12_c02.jpg scan_box=1097,1718,1454,1899 size=700x355
2026-12-01 15:11:27 UTC  CROP  P13 P13_c01.jpg scan_box=463,2042,602,2132 size=700x453
2026-12-01 15:11:27 UTC  CROP  P14 P14_c01.jpg scan_box=579,2095,868,2293 size=700x480
2026-12-01 15:11:27 UTC  CROP  P16 P16_c01.jpg scan_box=1208,2047,1476,2159 size=700x293
2026-12-01 15:11:28 UTC  CROP  P17 P17_c01.jpg scan_box=1151,2146,1504,2242 size=700x190
2026-12-01 15:11:28 UTC  CROP  P18 P18_c01.jpg scan_box=721,2268,859,2331 size=700x320
2026-12-01 15:11:28 UTC  CROP  P19 P19_c01.jpg scan_box=1053,449,1670,642 size=700x219 on=G02
2026-12-01 15:12:06 UTC  READINGS  places=18 letters=30 seen_sha256=7bd8b420df6227863420a010870f250d7a4c34f482cf35bef944e8d0a0638ffa
2026-12-01 15:12:47 UTC  CROP  P10 P10_c02.jpg scan_box=1009,1611,1348,1705 size=700x194
2026-12-01 15:12:47 UTC  CROP  P16 P16_c02.jpg scan_box=1297,2061,1478,2151 size=700x348
2026-12-01 15:12:47 UTC  CROP  P17 P17_c02.jpg scan_box=1315,2153,1512,2250 size=700x345
2026-12-01 15:12:47 UTC  CROP  P11 P11_c02.jpg scan_box=1261,1601,1434,1711 size=700x445
2026-12-01 15:12:47 UTC  CROP  P03 P03_c02.jpg scan_box=854,716,966,778 size=700x388
2026-12-01 15:12:47 UTC  CROP  P18 P18_c02.jpg scan_box=691,2265,868,2344 size=700x312
2026-12-01 15:14:30 UTC  APPLY  places=18 changed=6 page_sha256=985e5972dfccb6227962ef7c11e23add65139c4c7408f10e2c5938f2641de747 answers_sha256=76cb6778a88e7fe6a1143f2ef4925d754ad3aa8f632cd52000915f7909a4d028 unknown_commands=0
2026-12-01 15:14:45 UTC  DONE  all conditions hold
2026-12-01 15:43:48 UTC  DONE  all conditions hold
```
