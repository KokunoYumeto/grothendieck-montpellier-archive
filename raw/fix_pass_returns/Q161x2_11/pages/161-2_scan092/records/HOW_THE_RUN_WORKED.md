# How the run worked: Q161x2_11_161-2_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_11_161-2_092

Page: cote 161-2, scan 92. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 51 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 52 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

51 places listed.

| by choice | places |
|---|---|
| a letter | 30 |
| mine | 11 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 7 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 28 |

| confidence | places |
|---|---|
| high | 41 |
| low | 7 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 25 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:36 UTC  PLACES  places=51 pictures=3 his=0 placed_by_map=60
2026-12-02 08:12:11 UTC  CROP  P01 P01_c01.jpg scan_box=85,217,251,271 size=700x228
2026-12-02 08:12:12 UTC  CROP  P02 P02_c01.jpg scan_box=368,247,528,296 size=700x214
2026-12-02 08:12:12 UTC  CROP  P03 P03_c01.jpg scan_box=575,159,650,205 size=700x429
2026-12-02 08:12:12 UTC  CROP  P04 P04_c01.jpg scan_box=589,251,750,304 size=700x230
2026-12-02 08:12:12 UTC  CROP  P05 P05_c01.jpg scan_box=1022,149,1189,220 size=700x298
2026-12-02 08:12:12 UTC  CROP  P07 P07_c01.jpg scan_box=1076,218,1247,282 size=700x262
2026-12-02 08:12:12 UTC  CROP  P10 P10_c01.jpg scan_box=1360,184,1499,232 size=700x242
2026-12-02 08:12:12 UTC  CROP  P12 P12_c01.jpg scan_box=1343,313,1523,356 size=700x167
2026-12-02 08:12:13 UTC  CROP  P14 P14_c01.jpg scan_box=228,382,288,448 size=636x700
2026-12-02 08:12:13 UTC  CROP  P16 P16_c01.jpg scan_box=383,452,519,512 size=700x309
2026-12-02 08:12:13 UTC  CROP  P17 P17_c01.jpg scan_box=474,440,560,498 size=700x472
2026-12-02 08:12:13 UTC  CROP  P21 P21_c01.jpg scan_box=608,441,716,492 size=700x331
2026-12-02 08:12:13 UTC  CROP  P22 P22_c01.jpg scan_box=722,439,824,516 size=700x528
2026-12-02 08:12:13 UTC  CROP  P23 P23_c01.jpg scan_box=1167,326,1332,391 size=700x276
2026-12-02 08:12:13 UTC  CROP  P24 P24_c01.jpg scan_box=829,392,1332,469 size=700x107
2026-12-02 08:12:14 UTC  CROP  P25 P25_c01.jpg scan_box=947,421,1281,468 size=700x99
2026-12-02 08:12:14 UTC  CROP  P26 P26_c01.jpg scan_box=813,458,935,502 size=700x252
2026-12-02 08:12:14 UTC  CROP  P27 P27_c01.jpg scan_box=941,452,1052,509 size=700x359
2026-12-02 08:12:48 UTC  CROP  P17 P17_c02.jpg scan_box=420,478,494,528 size=700x473
2026-12-02 08:12:48 UTC  CROP  P28 P28_c01.jpg scan_box=1214,448,1306,501 size=700x403
2026-12-02 08:12:48 UTC  CROP  P29 P29_c01.jpg scan_box=1104,491,1345,551 size=700x174
2026-12-02 08:12:48 UTC  CROP  P30 P30_c01.jpg scan_box=1087,536,1209,594 size=700x333
2026-12-02 08:12:48 UTC  CROP  P31 P31_c01.jpg scan_box=852,597,938,629 size=700x260
2026-12-02 08:12:48 UTC  CROP  P32 P32_c01.jpg scan_box=956,582,1092,628 size=700x237
2026-12-02 08:12:48 UTC  CROP  P35 P35_c01.jpg scan_box=1360,432,1501,491 size=700x293
2026-12-02 08:12:49 UTC  CROP  P37 P37_c01.jpg scan_box=1369,655,1457,714 size=700x469
2026-12-02 08:12:49 UTC  CROP  P38 P38_c01.jpg scan_box=27,975,321,1087 size=700x267 on=page.jpg
2026-12-02 08:12:49 UTC  CROP  P39 P39_c01.jpg scan_box=30,1133,224,1223 size=700x325 on=page.jpg
2026-12-02 08:12:49 UTC  CROP  P40 P40_c01.jpg scan_box=321,1013,538,1099 size=700x277 on=page.jpg
2026-12-02 08:12:49 UTC  CROP  P41 P41_c01.jpg scan_box=321,1052,530,1153 size=700x338 on=page.jpg
2026-12-02 08:12:49 UTC  CROP  P42 P42_c01.jpg scan_box=574,1012,705,1066 size=700x289
2026-12-02 08:12:49 UTC  CROP  P44 P44_c01.jpg scan_box=810,997,1000,1063 size=700x243
2026-12-02 08:12:50 UTC  CROP  P45 P45_c01.jpg scan_box=1167,988,1329,1048 size=700x259
2026-12-02 08:12:50 UTC  CROP  P46 P46_c01.jpg scan_box=907,1053,1081,1109 size=700x225
2026-12-02 08:12:50 UTC  CROP  P47 P47_c01.jpg scan_box=967,1102,1094,1155 size=700x292
2026-12-02 08:12:50 UTC  CROP  P48 P48_c01.jpg scan_box=1079,1047,1337,1176 size=700x350
2026-12-02 08:12:50 UTC  CROP  P49 P49_c01.jpg scan_box=1351,939,1630,1073 size=700x336
2026-12-02 08:13:17 UTC  CROP  P50 P50_c01.jpg scan_box=27,1261,286,1358 size=700x262 on=page.jpg
2026-12-02 08:13:18 UTC  CROP  P51 P51_c01.jpg scan_box=73,1447,263,1540 size=700x343 on=page.jpg
2026-12-02 08:13:18 UTC  CROP  P52 P52_c01.jpg scan_box=301,1265,472,1374 size=700x446 on=page.jpg
2026-12-02 08:13:18 UTC  CROP  P53 P53_c01.jpg scan_box=305,1412,445,1521 size=700x545 on=page.jpg
2026-12-02 08:13:18 UTC  CROP  P54 P54_c01.jpg scan_box=536,1276,671,1371 size=700x493
2026-12-02 08:13:18 UTC  CROP  P57 P57_c01.jpg scan_box=1033,1260,1259,1337 size=700x238
2026-12-02 08:13:18 UTC  CROP  P58 P58_c01.jpg scan_box=1131,1323,1206,1377 size=700x504
2026-12-02 08:13:18 UTC  CROP  P59 P59_c01.jpg scan_box=874,1462,1219,1571 size=700x221 on=page.jpg
2026-12-02 08:13:19 UTC  CROP  P61 P61_c01.jpg scan_box=796,1516,1184,1633 size=700x211 on=page.jpg
2026-12-02 08:13:19 UTC  CROP  P62 P62_c01.jpg scan_box=1336,1277,1459,1393 size=700x660
2026-12-02 08:13:19 UTC  CROP  P24 P24_c02.jpg scan_box=829,427,967,467 size=700x203
2026-12-02 08:13:19 UTC  CROP  P41 P41_c02.jpg scan_box=460,1068,542,1126 size=700x495 on=page.jpg
2026-12-02 08:13:56 UTC  CROP  P59 P59_c02.jpg scan_box=789,1365,1269,1517 size=700x222 on=page.jpg
2026-12-02 08:13:56 UTC  CROP  P61 P61_c02.jpg scan_box=1071,1431,1273,1544 size=700x392 on=page.jpg
2026-12-02 08:13:56 UTC  CROP  P50 P50_c02.jpg scan_box=34,1319,162,1393 size=700x405 on=page.jpg
2026-12-02 08:15:01 UTC  READINGS  places=51 letters=102 seen_sha256=595d5be0e0fa6d8ebc284e40c3814adca21c2be01009503d9d742dff8a572fb2
2026-12-02 08:16:59 UTC  CROP  X01 X01_c01.jpg scan_box=793,1424,1211,1556 size=700x221 on=page.jpg
2026-12-02 08:20:06 UTC  APPLY  places=51 changed=22 page_sha256=53554e1251c32f4501b182e8a91741e0ecc8e66de8ceb8ae0983352f25b03c6b answers_sha256=039d2a827d62dfd048a1a96a227977cb7b9fe935b98deeece48c7d4457b32967 unknown_commands=0
2026-12-02 08:20:06 UTC  DONE  all conditions hold
2026-12-02 08:54:17 UTC  DONE  all conditions hold
2026-12-02 08:55:46 UTC  DONE  all conditions hold
```
