# How the run worked: Q156x6_04_156-6_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_04_156-6_050

Page: cote 156-6, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 09:05:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 41 place pictures, 9 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

41 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 8 |
| open | 13 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 10 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 26 |
| low | 8 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 21 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:55:43 UTC  PLACES  places=41 pictures=6 his=9 placed_by_map=48
2026-12-03 08:56:46 UTC  CROP  P03 P03_c01.jpg scan_box=1353,46,1446,144 size=664x700
2026-12-03 08:56:46 UTC  CROP  P04 P04_c01.jpg scan_box=1279,199,1559,283 size=700x210
2026-12-03 08:56:46 UTC  CROP  P06 P06_c01.jpg scan_box=722,396,902,480 size=700x327
2026-12-03 08:56:47 UTC  CROP  P07 P07_c01.jpg scan_box=1081,381,1319,468 size=700x256
2026-12-03 08:56:47 UTC  CROP  P08 P08_c01.jpg scan_box=362,561,495,609 size=700x253 on=G02
2026-12-03 08:56:47 UTC  CROP  P11 P11_c01.jpg scan_box=640,601,751,653 size=700x328
2026-12-03 08:56:47 UTC  CROP  P12 P12_c01.jpg scan_box=279,689,387,767 size=700x506
2026-12-03 08:56:47 UTC  CROP  P13 P13_c01.jpg scan_box=272,763,448,848 size=700x338
2026-12-03 08:56:47 UTC  CROP  P14 P14_c01.jpg scan_box=704,774,1276,915 size=700x173
2026-12-03 08:56:47 UTC  CROP  P15 P15_c01.jpg scan_box=365,905,583,989 size=700x270
2026-12-03 08:56:48 UTC  CROP  P16 P16_c01.jpg scan_box=1344,831,1619,973 size=700x361
2026-12-03 08:57:27 UTC  CROP  P17 P17_c01.jpg scan_box=629,1010,734,1080 size=700x467
2026-12-03 08:57:27 UTC  CROP  P19 P19_c01.jpg scan_box=1196,904,1529,992 size=700x185
2026-12-03 08:57:27 UTC  CROP  P20 P20_c01.jpg scan_box=1070,963,1576,1038 size=700x104
2026-12-03 08:57:27 UTC  CROP  P21 P21_c01.jpg scan_box=661,1053,1142,1152 size=700x144
2026-12-03 08:57:27 UTC  CROP  P22 P22_c01.jpg scan_box=1205,998,1581,1077 size=700x147
2026-12-03 08:57:27 UTC  CROP  P23 P23_c01.jpg scan_box=673,1131,993,1192 size=700x133
2026-12-03 08:57:27 UTC  CROP  P24 P24_c01.jpg scan_box=285,1156,968,1268 size=700x115
2026-12-03 08:57:28 UTC  CROP  P25 P25_c01.jpg scan_box=1099,1116,1252,1191 size=700x343
2026-12-03 08:57:28 UTC  CROP  P26 P26_c01.jpg scan_box=1354,1188,1633,1253 size=700x163
2026-12-03 08:57:28 UTC  CROP  P27 P27_c01.jpg scan_box=1351,1223,1634,1284 size=700x151
2026-12-03 08:57:28 UTC  CROP  P28 P28_c01.jpg scan_box=869,1274,968,1376 size=679x700
2026-12-03 08:57:28 UTC  CROP  P32 P32_c01.jpg scan_box=1052,1306,1307,1390 size=700x231
2026-12-03 08:58:17 UTC  CROP  P33 P33_c01.jpg scan_box=1238,1280,1362,1361 size=700x457
2026-12-03 08:58:17 UTC  CROP  P34 P34_c01.jpg scan_box=666,1412,1200,1534 size=700x160
2026-12-03 08:58:17 UTC  CROP  P35 P35_c01.jpg scan_box=397,1586,1167,1677 size=700x83
2026-12-03 08:58:17 UTC  CROP  P36 P36_c01.jpg scan_box=1364,1527,1504,1610 size=700x415
2026-12-03 08:58:18 UTC  CROP  P37 P37_c01.jpg scan_box=1516,1533,1634,1615 size=700x486
2026-12-03 08:58:18 UTC  CROP  P38 P38_c01.jpg scan_box=865,1673,1290,1740 size=700x110
2026-12-03 08:58:18 UTC  CROP  P43 P43_c01.jpg scan_box=789,2096,1092,2194 size=700x226
2026-12-03 08:58:18 UTC  CROP  P44 P44_c01.jpg scan_box=347,2175,841,2294 size=700x169
2026-12-03 08:58:18 UTC  CROP  P45 P45_c01.jpg scan_box=698,2251,760,2306 size=700x621
2026-12-03 08:58:18 UTC  CROP  P46 P46_c01.jpg scan_box=867,2219,1522,2331 size=700x120
2026-12-03 08:58:18 UTC  CROP  P47 P47_c01.jpg scan_box=904,2285,1017,2342 size=700x353
2026-12-03 08:58:19 UTC  CROP  P48 P48_c01.jpg scan_box=1123,2280,1642,2362 size=700x111
2026-12-03 08:58:19 UTC  CROP  P49 P49_c01.jpg scan_box=25,829,372,1129 size=700x605
2026-12-03 08:58:19 UTC  CROP  P50 P50_c01.jpg scan_box=24,1353,506,1762 size=700x594
2026-12-03 08:58:19 UTC  CROP  P50 P50_c02.jpg scan_box=15,1645,298,2123 size=414x700
2026-12-03 08:58:19 UTC  CROP  P30 P30_c01.jpg scan_box=1122,1258,1198,1330 size=700x663 on=G04
2026-12-03 08:58:19 UTC  CROP  P32 P32_c02.jpg scan_box=1276,1294,1394,1369 size=700x445
2026-12-03 08:59:39 UTC  CROP  P04 P04_c02.jpg scan_box=485,223,920,305 size=700x132
2026-12-03 08:59:39 UTC  CROP  P46 P46_c02.jpg scan_box=743,2281,894,2346 size=700x301
2026-12-03 08:59:39 UTC  CROP  P12 P12_c02.jpg scan_box=569,656,1067,740 size=700x118
2026-12-03 08:59:39 UTC  CROP  P33 P33_c02.jpg scan_box=318,1460,463,1526 size=700x319
2026-12-03 08:59:39 UTC  CROP  P43 P43_c02.jpg scan_box=1079,2094,1174,2185 size=700x671
2026-12-03 09:00:38 UTC  READINGS  places=41 letters=81 seen_sha256=15808ea5504dc4085eb67482148ddbf2e70ca6068364b6237d2ad30396107b56
2026-12-03 09:05:24 UTC  APPLY  places=41 changed=18 page_sha256=8776e5fafc7dcc487271f53cce6ef5f7a161d032cf672ebdadba58c99f26285a answers_sha256=9ee18ce0a9ac26497994828ffd5ec532035798d8a85315f7fd922d2f91673793 unknown_commands=0
2026-12-03 09:05:24 UTC  DONE  all conditions hold
```
