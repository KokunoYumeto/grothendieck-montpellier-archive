# How the run worked: FIXA73_83_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA73_83_170

Page: cote 83, scan 170. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 11:17:23 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=0
2026-12-01 11:17:45 UTC  CROP  P01 P01_c01.jpg scan_box=334,171,539,250 size=700x270
2026-12-01 11:17:45 UTC  CROP  P01 P01_c02.jpg scan_box=864,140,994,233 size=700x501
2026-12-01 11:17:45 UTC  CROP  P01 P01_c03.jpg scan_box=1020,140,1133,218 size=700x483
2026-12-01 11:17:46 UTC  CROP  P01 P01_c04.jpg scan_box=1140,154,1331,218 size=700x235
2026-12-01 11:17:46 UTC  CROP  P02 P02_c01.jpg scan_box=961,260,1184,350 size=700x283
2026-12-01 11:17:46 UTC  CROP  P03 P03_c01.jpg scan_box=381,388,534,437 size=700x224
2026-12-01 11:17:46 UTC  CROP  P03 P03_c02.jpg scan_box=1017,354,1181,499 size=700x619 on=page
2026-12-01 11:17:46 UTC  CROP  P03 P03_c03.jpg scan_box=351,358,722,483 size=700x236 on=page
2026-12-01 11:17:46 UTC  CROP  P04 P04_c01.jpg scan_box=883,612,965,656 size=700x376
2026-12-01 11:17:46 UTC  CROP  P05 P05_c01.jpg scan_box=381,682,640,784 size=700x276
2026-12-01 11:17:46 UTC  CROP  P05 P05_c02.jpg scan_box=781,659,1188,748 size=700x153
2026-12-01 11:18:07 UTC  CROP  P03 P03_c04.jpg scan_box=1025,414,1221,526 size=700x400 on=page
2026-12-01 11:18:07 UTC  CROP  P06 P06_c01.jpg scan_box=635,836,1024,898 size=700x112 on=G04
2026-12-01 11:18:07 UTC  CROP  P06 P06_c02.jpg scan_box=634,883,1060,971 size=700x145 on=G04
2026-12-01 11:18:07 UTC  CROP  P08 P08_c01.jpg scan_box=600,1168,924,1326 size=700x341
2026-12-01 11:18:07 UTC  CROP  P08 P08_c02.jpg scan_box=606,1312,966,1444 size=700x257 on=page
2026-12-01 11:18:07 UTC  CROP  P08 P08_c03.jpg scan_box=1015,1164,1108,1272 size=603x700
2026-12-01 11:18:08 UTC  CROP  P08 P08_c04.jpg scan_box=1144,1162,1256,1271 size=700x681
2026-12-01 11:18:08 UTC  CROP  P09 P09_c01.jpg scan_box=438,1555,650,1763 size=700x687 on=page
2026-12-01 11:18:08 UTC  CROP  P09 P09_c02.jpg scan_box=794,1539,890,1627 size=700x642 on=page
2026-12-01 11:18:08 UTC  CROP  P09 P09_c03.jpg scan_box=997,1551,1313,1747 size=700x434 on=page
2026-12-01 11:18:08 UTC  CROP  P09 P09_c04.jpg scan_box=430,1738,650,1962 size=688x700 on=page
2026-12-01 11:18:08 UTC  CROP  P09 P09_c05.jpg scan_box=786,1722,898,1803 size=700x506 on=page
2026-12-01 11:18:08 UTC  CROP  P09 P09_c06.jpg scan_box=1005,1722,1337,1938 size=700x455 on=page
2026-12-01 11:18:26 UTC  CROP  P06 P06_c03.jpg scan_box=841,789,1018,877 size=700x348 on=page
2026-12-01 11:18:26 UTC  CROP  P06 P06_c04.jpg scan_box=897,877,1026,945 size=700x369 on=page
2026-12-01 11:18:26 UTC  CROP  P09 P09_c07.jpg scan_box=434,1938,662,2046 size=700x332 on=page
2026-12-01 11:18:27 UTC  CROP  P09 P09_c08.jpg scan_box=750,1906,930,2018 size=700x436 on=page
2026-12-01 11:18:27 UTC  CROP  P09 P09_c09.jpg scan_box=1009,1926,1245,2018 size=700x273 on=page
2026-12-01 11:18:27 UTC  CROP  P09 P09_c10.jpg scan_box=530,1838,678,1950 size=700x530 on=page
2026-12-01 11:18:27 UTC  CROP  P10 P10_c01.jpg scan_box=807,2076,912,2138 size=700x413
2026-12-01 11:18:27 UTC  CROP  P11 P11_c01.jpg scan_box=1253,2048,1345,2113 size=700x495
2026-12-01 11:18:27 UTC  CROP  P12 P12_c01.jpg scan_box=282,2179,354,2230 size=700x496
2026-12-01 11:18:27 UTC  CROP  P13 P13_c01.jpg scan_box=490,2155,567,2215 size=700x545
2026-12-01 11:18:27 UTC  CROP  P14 P14_c01.jpg scan_box=625,2161,696,2218 size=700x562
2026-12-01 11:18:27 UTC  CROP  P15 P15_c01.jpg scan_box=818,2139,918,2208 size=700x483
2026-12-01 11:18:47 UTC  CROP  P16 P16_c01.jpg scan_box=1007,2149,1138,2209 size=700x321
2026-12-01 11:18:47 UTC  CROP  P17 P17_c01.jpg scan_box=1254,2123,1504,2192 size=700x193
2026-12-01 11:18:47 UTC  CROP  P18 P18_c01.jpg scan_box=1078,2206,1390,2262 size=700x126
2026-12-01 11:18:47 UTC  CROP  P19 P19_c01.jpg scan_box=325,2293,510,2341 size=700x182
2026-12-01 11:18:47 UTC  CROP  P20 P20_c01.jpg scan_box=621,2293,780,2341 size=700x211
2026-12-01 11:18:47 UTC  CROP  P09 P09_c11.jpg scan_box=1041,1615,1149,1727 size=675x700 on=page
2026-12-01 11:18:47 UTC  CROP  P09 P09_c12.jpg scan_box=1041,1918,1177,2014 size=700x494 on=page
2026-12-01 11:18:47 UTC  CROP  P03 P03_c05.jpg scan_box=390,395,451,438 size=700x493
2026-12-01 11:18:48 UTC  CROP  P03 P03_c06.jpg scan_box=1029,366,1105,431 size=700x599 on=page
2026-12-01 11:19:23 UTC  READINGS  places=20 letters=29 seen_sha256=82aaca6a3b2a7291cb3bdb040c330eba1d15bf38eccc26aca7f6cfb63ae68c54
2026-12-01 11:19:51 UTC  CROP  P03 P03_c07.jpg scan_box=446,387,505,433 size=700x546 on=G02
2026-12-01 11:19:51 UTC  CROP  P06 P06_c05.jpg scan_box=941,817,1050,893 size=700x488 on=page
2026-12-01 11:19:51 UTC  CROP  P07 P07_c01.jpg scan_box=827,989,1073,1064 size=700x213
2026-12-01 11:19:51 UTC  CROP  P08 P08_c05.jpg scan_box=604,1230,860,1264 size=700x93
2026-12-01 11:19:51 UTC  CROP  P08 P08_c06.jpg scan_box=608,1253,869,1292 size=700x105
2026-12-01 11:19:52 UTC  CROP  P16 P16_c02.jpg scan_box=1013,2163,1053,2199 size=700x630
2026-12-01 11:19:52 UTC  CROP  P17 P17_c02.jpg scan_box=1389,2145,1429,2175 size=700x525
2026-12-01 11:19:52 UTC  CROP  P18 P18_c02.jpg scan_box=1295,2214,1327,2253 size=574x700
2026-12-01 11:20:46 UTC  APPLY  places=20 changed=9 page_sha256=b03844b5b488d691f408677528a2df8e606abf78e64034595358d265c23dc0bf answers_sha256=ef874a23beca88319b3d4a7decdd1ccc8a6f01a6c3352a408e5ed34a92587027 unknown_commands=0
2026-12-01 11:21:07 UTC  DONE  all conditions hold
2026-12-01 11:21:16 UTC  DONE  all conditions hold
2026-12-01 11:35:57 UTC  DONE  all conditions hold
```
