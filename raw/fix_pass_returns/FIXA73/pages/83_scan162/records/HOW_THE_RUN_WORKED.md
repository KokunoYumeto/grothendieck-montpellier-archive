# How the run worked: FIXA73_83_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA73_83_162

Page: cote 83, scan 162. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:40:15 UTC  PLACES  places=30 pictures=4 his=0 placed_by_map=0
2026-12-01 10:47:49 UTC  CROP  P03 P03_c01.jpg scan_box=798,213,861,260 size=700x522
2026-12-01 10:47:49 UTC  CROP  P04 P04_c01.jpg scan_box=254,310,506,386 size=700x211
2026-12-01 10:47:49 UTC  CROP  P06 P06_c01.jpg scan_box=1361,332,1486,402 size=700x392
2026-12-01 10:47:49 UTC  CROP  P07 P07_c01.jpg scan_box=1488,288,1642,397 size=700x495
2026-12-01 10:47:49 UTC  CROP  P10 P10_c01.jpg scan_box=1317,536,1491,634 size=700x394
2026-12-01 10:47:50 UTC  CROP  P12 P12_c01.jpg scan_box=1327,673,1625,748 size=700x176
2026-12-01 10:47:50 UTC  CROP  P15 P15_c01.jpg scan_box=1327,756,1599,851 size=700x244
2026-12-01 10:47:50 UTC  CROP  P16 P16_c01.jpg scan_box=240,812,1059,925 size=700x97
2026-12-01 10:47:50 UTC  CROP  P17 P17_c01.jpg scan_box=1132,1041,1247,1138 size=700x590
2026-12-01 10:47:50 UTC  CROP  P18 P18_c01.jpg scan_box=453,1221,611,1303 size=700x363
2026-12-01 10:47:50 UTC  CROP  P22 P22_c01.jpg scan_box=1244,1707,1351,1776 size=700x451
2026-12-01 10:47:50 UTC  CROP  P24 P24_c01.jpg scan_box=1538,1880,1633,1975 size=700x700
2026-12-01 10:47:50 UTC  CROP  P25 P25_c01.jpg scan_box=563,2015,865,2102 size=700x202
2026-12-01 10:47:50 UTC  CROP  P26 P26_c01.jpg scan_box=1089,1978,1314,2067 size=700x277
2026-12-01 10:47:51 UTC  CROP  P29 P29_c01.jpg scan_box=606,2186,1066,2330 size=700x219 on=page
2026-12-01 10:47:51 UTC  CROP  P29 P29_c02.jpg scan_box=1026,2174,1509,2330 size=700x226 on=page
2026-12-01 10:47:51 UTC  CROP  P30 P30_c01.jpg scan_box=23,2246,551,2354 size=700x143 on=page
2026-12-01 10:48:14 UTC  CROP  P01 P01_c01.jpg scan_box=415,84,612,176 size=700x327
2026-12-01 10:48:15 UTC  CROP  P02 P02_c01.jpg scan_box=929,85,1324,181 size=700x170
2026-12-01 10:48:15 UTC  CROP  P05 P05_c01.jpg scan_box=252,378,566,455 size=700x172
2026-12-01 10:48:15 UTC  CROP  P08 P08_c01.jpg scan_box=313,472,742,555 size=700x135
2026-12-01 10:48:15 UTC  CROP  P09 P09_c01.jpg scan_box=1297,447,1519,528 size=700x255
2026-12-01 10:48:15 UTC  CROP  P11 P11_c01.jpg scan_box=1125,678,1268,764 size=700x421
2026-12-01 10:48:15 UTC  CROP  P13 P13_c01.jpg scan_box=833,821,1059,896 size=700x232 on=G02
2026-12-01 10:48:15 UTC  CROP  P14 P14_c01.jpg scan_box=911,873,1057,940 size=700x321
2026-12-01 10:48:15 UTC  CROP  P16 P16_c02.jpg scan_box=269,988,886,1073 size=700x96
2026-12-01 10:48:15 UTC  CROP  P17 P17_c02.jpg scan_box=1251,1034,1619,1150 size=700x221
2026-12-01 10:48:15 UTC  CROP  P20 P20_c01.jpg scan_box=1049,1287,1210,1372 size=700x370
2026-12-01 10:48:16 UTC  CROP  P21 P21_c01.jpg scan_box=280,1655,663,1739 size=700x154
2026-12-01 10:48:16 UTC  CROP  P23 P23_c01.jpg scan_box=267,1961,525,2032 size=700x193
2026-12-01 10:48:16 UTC  CROP  P27 P27_c01.jpg scan_box=872,2095,1122,2187 size=700x258
2026-12-01 10:48:16 UTC  CROP  P28 P28_c01.jpg scan_box=1147,2092,1383,2168 size=700x225
2026-12-01 10:48:16 UTC  CROP  P29 P29_c03.jpg scan_box=646,2226,1038,2354 size=700x229 on=page
2026-12-01 10:48:16 UTC  CROP  P29 P29_c04.jpg scan_box=982,2210,1322,2354 size=700x296 on=page
2026-12-01 10:49:01 UTC  READINGS  places=30 letters=48 seen_sha256=828d2b04932857d1cb62d292f1da9bf78173cf72108465a5b3c8eb8af0013135
2026-12-01 10:49:19 UTC  CROP  P13 P13_c02.jpg scan_box=587,805,1064,908 size=700x151 on=G02
2026-12-01 10:49:19 UTC  CROP  P14 P14_c02.jpg scan_box=909,880,1071,939 size=700x255
2026-12-01 10:49:19 UTC  CROP  P16 P16_c03.jpg scan_box=269,991,524,1060 size=700x189
2026-12-01 10:49:19 UTC  CROP  P20 P20_c02.jpg scan_box=1053,1288,1306,1367 size=700x219 on=G03
2026-12-01 10:49:19 UTC  CROP  P21 P21_c02.jpg scan_box=438,1659,658,1719 size=700x191
2026-12-01 10:49:19 UTC  CROP  P26 P26_c02.jpg scan_box=1209,1969,1314,2050 size=700x540
2026-12-01 10:49:19 UTC  CROP  P29 P29_c05.jpg scan_box=946,2202,1158,2322 size=700x396 on=page
2026-12-01 10:49:19 UTC  CROP  P29 P29_c06.jpg scan_box=1121,2190,1286,2306 size=700x492 on=page
2026-12-01 10:50:25 UTC  APPLY  places=30 changed=9 page_sha256=b227680b7041c390c0a351913fe1e675c5e57e0d4272a8072de48b330fc29d56 answers_sha256=574e35b31e60592c45d3fb3412b57dc0e88cf3620009bbb6176f793399eba8be unknown_commands=0
2026-12-01 10:50:52 UTC  DONE  all conditions hold
2026-12-01 11:35:56 UTC  DONE  all conditions hold
```
