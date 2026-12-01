# How the run worked: FIXA84_77_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA84_77_109

Page: cote 77, scan 109. Written by tools/done.py from out/progress.log, 2026-12-01 15:32:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:09:22 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=15
2026-12-01 15:09:51 UTC  CROP  P01 P01_c01.jpg scan_box=590,92,1016,166 size=700x122
2026-12-01 15:09:51 UTC  CROP  P02 P02_c01.jpg scan_box=1245,100,1513,198 size=700x256
2026-12-01 15:09:51 UTC  CROP  P02 P02_c02.jpg scan_box=1492,97,1668,190 size=700x370
2026-12-01 15:09:51 UTC  CROP  P03 P03_c01.jpg scan_box=517,149,797,243 size=700x235
2026-12-01 15:09:51 UTC  CROP  P03 P03_c02.jpg scan_box=814,133,1186,250 size=700x220
2026-12-01 15:09:51 UTC  CROP  P04 P04_c01.jpg scan_box=545,230,1004,307 size=700x117
2026-12-01 15:09:51 UTC  CROP  P06 P06_c01.jpg scan_box=508,415,732,517 size=700x319
2026-12-01 15:09:51 UTC  CROP  P06 P06_c02.jpg scan_box=732,413,880,518 size=700x497
2026-12-01 15:09:51 UTC  CROP  P06 P06_c03.jpg scan_box=922,410,1094,489 size=700x322
2026-12-01 15:09:51 UTC  CROP  P08 P08_c01.jpg scan_box=980,607,1465,716 size=700x157
2026-12-01 15:09:51 UTC  CROP  P09 P09_c01.jpg scan_box=606,797,1003,913 size=700x205
2026-12-01 15:09:51 UTC  CROP  P10 P10_c01.jpg scan_box=743,936,935,1038 size=700x372
2026-12-01 15:09:51 UTC  CROP  P11 P11_c01.jpg scan_box=1008,915,1181,1022 size=700x433
2026-12-01 15:09:51 UTC  CROP  P11 P11_c02.jpg scan_box=1176,898,1494,1003 size=700x231
2026-12-01 15:09:51 UTC  CROP  P12 P12_c01.jpg scan_box=653,1044,792,1143 size=700x499
2026-12-01 15:09:51 UTC  CROP  P13 P13_c01.jpg scan_box=621,1095,1092,1215 size=700x178
2026-12-01 15:09:52 UTC  CROP  P13 P13_c02.jpg scan_box=1079,1089,1666,1194 size=700x125
2026-12-01 15:09:52 UTC  CROP  P15 P15_c01.jpg scan_box=356,1331,492,1410 size=700x407
2026-12-01 15:09:52 UTC  CROP  P16 P16_c01.jpg scan_box=782,1351,889,1429 size=700x510
2026-12-01 15:09:52 UTC  CROP  P17 P17_c01.jpg scan_box=338,1993,449,2078 size=700x536
2026-12-01 15:09:52 UTC  CROP  P18 P18_c01.jpg scan_box=1170,1948,1285,2070 size=660x700
2026-12-01 15:09:52 UTC  CROP  P20 P20_c01.jpg scan_box=1184,99,1665,236 size=700x199 on=page.jpg
2026-12-01 15:09:52 UTC  CROP  P20 P20_c02.jpg scan_box=1216,195,1665,340 size=700x226 on=page.jpg
2026-12-01 15:09:52 UTC  CROP  P20 P20_c03.jpg scan_box=1180,307,1453,428 size=700x310 on=page.jpg
2026-12-01 15:09:52 UTC  CROP  P20 P20_c04.jpg scan_box=1412,307,1677,436 size=700x341 on=page.jpg
2026-12-01 15:09:52 UTC  CROP  P20 P20_c05.jpg scan_box=32,927,232,1072 size=700x508 on=page.jpg
2026-12-01 15:10:09 UTC  CROP  P01 P01_c02.jpg scan_box=575,105,894,164 size=700x129
2026-12-01 15:10:09 UTC  CROP  P01 P01_c03.jpg scan_box=866,103,1066,172 size=700x242
2026-12-01 15:10:09 UTC  CROP  P03 P03_c03.jpg scan_box=633,154,759,231 size=700x428
2026-12-01 15:10:09 UTC  CROP  P03 P03_c04.jpg scan_box=1002,149,1174,244 size=700x387
2026-12-01 15:10:09 UTC  CROP  P15 P15_c02.jpg scan_box=364,1334,470,1414 size=700x528
2026-12-01 15:10:09 UTC  CROP  P08 P08_c02.jpg scan_box=701,617,1214,729 size=700x153
2026-12-01 15:10:09 UTC  CROP  P20 P20_c06.jpg scan_box=0,911,272,1108 size=700x507 on=page.jpg
2026-12-01 15:10:09 UTC  CROP  P09 P09_c02.jpg scan_box=721,800,950,897 size=700x297
2026-12-01 15:10:09 UTC  CROP  P13 P13_c03.jpg scan_box=1125,1103,1681,1185 size=700x103
2026-12-01 15:10:30 UTC  READINGS  places=16 letters=25 seen_sha256=a7fd1aaea9646f8b3d908473bbd5052bc753de82630e09e03eaad9bbbfbdc40d
2026-12-01 15:10:58 UTC  CROP  P01 P01_c04.jpg scan_box=841,116,1062,159 size=700x136
2026-12-01 15:10:58 UTC  CROP  P11 P11_c03.jpg scan_box=985,927,1112,1023 size=700x529
2026-12-01 15:10:58 UTC  CROP  P20 P20_c07.jpg scan_box=1588,303,1681,432 size=505x700 on=page.jpg
2026-12-01 15:10:58 UTC  CROP  P06 P06_c04.jpg scan_box=1488,399,1689,520 size=700x421 on=page.jpg
2026-12-01 15:10:58 UTC  CROP  P13 P13_c04.jpg scan_box=628,1128,766,1176 size=700x243
2026-12-01 15:11:55 UTC  APPLY  places=16 changed=6 page_sha256=262d8414b8004c1827151d229435b0e2cc32c07d141a0bd6bcdded56cf03ebb3 answers_sha256=5b16918b235f7fa966ccfa132c38e4238bb03bd9672f469918efe6ed62ade8eb unknown_commands=0
2026-12-01 15:12:24 UTC  APPLY  places=16 changed=6 page_sha256=262d8414b8004c1827151d229435b0e2cc32c07d141a0bd6bcdded56cf03ebb3 answers_sha256=1602fde15d23a66e82bb2b9fa8dbe82b4770e39901c68255455995063d20da31 unknown_commands=0
2026-12-01 15:12:26 UTC  DONE  all conditions hold
2026-12-01 15:32:29 UTC  DONE  all conditions hold
```
