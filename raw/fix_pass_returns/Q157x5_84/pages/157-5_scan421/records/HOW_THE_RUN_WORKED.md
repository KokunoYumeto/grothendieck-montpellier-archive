# How the run worked: Q157x5_84_157-5_421

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_84_157-5_421

Page: cote 157-5, scan 421. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

23 places listed.

| by choice | places |
|---|---|
| mine | 15 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:07 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=30
2026-12-03 15:20:30 UTC  CROP  P01 P01_c01.jpg scan_box=550,72,853,215 size=700x330
2026-12-03 15:20:31 UTC  CROP  P03 P03_c01.jpg scan_box=900,354,1317,453 size=700x166
2026-12-03 15:20:31 UTC  CROP  P04 P04_c01.jpg scan_box=510,449,1079,547 size=700x121
2026-12-03 15:20:32 UTC  CROP  P07 P07_c01.jpg scan_box=1280,452,1400,507 size=700x321
2026-12-03 15:20:33 UTC  CROP  P09 P09_c01.jpg scan_box=716,543,1230,647 size=700x142
2026-12-03 15:20:33 UTC  CROP  P11 P11_c01.jpg scan_box=993,902,1486,998 size=700x136 on=G02
2026-12-03 15:20:34 UTC  CROP  P12 P12_c01.jpg scan_box=317,1194,463,1310 size=700x556
2026-12-03 15:20:35 UTC  CROP  P13 P13_c01.jpg scan_box=1496,1089,1611,1196 size=700x651
2026-12-03 15:20:36 UTC  CROP  P14 P14_c01.jpg scan_box=244,1401,369,1485 size=700x470
2026-12-03 15:20:37 UTC  CROP  P15 P15_c01.jpg scan_box=567,1436,918,1592 size=700x311
2026-12-03 15:20:37 UTC  CROP  P15 P15_c02.jpg scan_box=1084,1397,1663,1605 size=700x251
2026-12-03 15:20:38 UTC  CROP  P16 P16_c01.jpg scan_box=1162,1599,1263,1683 size=700x582
2026-12-03 15:20:39 UTC  CROP  P17 P17_c01.jpg scan_box=1379,1571,1624,1653 size=700x234
2026-12-03 15:20:40 UTC  CROP  P18 P18_c01.jpg scan_box=468,1711,685,1851 size=700x452
2026-12-03 15:21:10 UTC  CROP  P21 P21_c01.jpg scan_box=1263,1836,1445,1944 size=700x415
2026-12-03 15:21:11 UTC  CROP  P22 P22_c01.jpg scan_box=274,2014,675,2120 size=700x185
2026-12-03 15:21:12 UTC  CROP  P23 P23_c01.jpg scan_box=1121,1972,1238,2072 size=700x598
2026-12-03 15:21:12 UTC  CROP  P24 P24_c01.jpg scan_box=1039,2086,1183,2197 size=700x540
2026-12-03 15:21:13 UTC  CROP  P26 P26_c01.jpg scan_box=1187,2179,1349,2275 size=700x415
2026-12-03 15:21:14 UTC  CROP  P27 P27_c01.jpg scan_box=1340,2152,1609,2262 size=700x286
2026-12-03 15:21:14 UTC  CROP  P28 P28_c01.jpg scan_box=1405,2218,1598,2287 size=700x250
2026-12-03 15:21:15 UTC  CROP  P29 P29_c01.jpg scan_box=1142,2284,1349,2338 size=700x183
2026-12-03 15:21:16 UTC  CROP  P30 P30_c01.jpg scan_box=1369,2283,1597,2341 size=700x178
2026-12-03 15:21:16 UTC  CROP  P31 P31_c01.jpg scan_box=18,1447,336,1832 size=578x700 on=G03
2026-12-03 15:21:17 UTC  CROP  P15 P15_c03.jpg scan_box=1084,1336,1499,1457 size=700x204
2026-12-03 15:21:18 UTC  CROP  X01 X01_c01.jpg scan_box=1080,1679,1254,1808 size=700x519 on=G03
2026-12-03 15:21:18 UTC  CROP  P01 P01_c02.jpg scan_box=1019,81,1554,241 size=700x209
2026-12-03 15:21:19 UTC  CROP  P15 P15_c04.jpg scan_box=1088,1490,1657,1595 size=700x129
2026-12-03 15:22:19 UTC  READINGS  places=23 letters=23 seen_sha256=12c6a9c21e50b44fc17399fa0aee536644bfe834dc1c23f42df97b20918f665e
2026-12-03 15:24:57 UTC  CROP-REFUSED  P21 used=28 cap=28
2026-12-03 15:26:34 UTC  APPLY  places=23 changed=22 page_sha256=9901f43f673608fbc23f8d7b12ce8c6663cac96d75aee1d37803d91799feee24 answers_sha256=b38e1df9148486c6ef6bb2f5fb294b52300833aae04eaf45a745d96c30d5d6b3 unknown_commands=0
2026-12-03 15:26:35 UTC  DONE  all conditions hold
```
