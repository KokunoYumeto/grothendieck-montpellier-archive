# How the run worked: Q161x3_06_161-3_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_06_161-3_036

Page: cote 161-3, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 7 |
| SENSE | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:26:47 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=29
2026-12-02 08:27:35 UTC  CROP  P02 P02_c01.jpg scan_box=660,491,766,587 size=700x634
2026-12-02 08:27:35 UTC  CROP  P03 P03_c01.jpg scan_box=284,530,524,623 size=700x271
2026-12-02 08:27:35 UTC  CROP  P05 P05_c01.jpg scan_box=701,740,898,806 size=700x235
2026-12-02 08:27:35 UTC  CROP  P07 P07_c01.jpg scan_box=603,1037,765,1146 size=700x471
2026-12-02 08:27:36 UTC  CROP  P07 P07_c02.jpg scan_box=915,1035,1083,1138 size=700x429
2026-12-02 08:27:36 UTC  CROP  P10 P10_c01.jpg scan_box=421,1207,521,1287 size=700x560
2026-12-02 08:27:36 UTC  CROP  P11 P11_c01.jpg scan_box=632,1224,1027,1293 size=700x122
2026-12-02 08:27:36 UTC  CROP  P12 P12_c01.jpg scan_box=1118,1209,1492,1320 size=700x208
2026-12-02 08:27:36 UTC  CROP  P13 P13_c01.jpg scan_box=492,1299,698,1364 size=700x221
2026-12-02 08:27:36 UTC  CROP  P14 P14_c01.jpg scan_box=739,1277,1076,1366 size=700x185
2026-12-02 08:27:36 UTC  CROP  P15 P15_c01.jpg scan_box=1051,1274,1170,1354 size=700x471
2026-12-02 08:27:37 UTC  CROP  P16 P16_c01.jpg scan_box=1133,1265,1233,1345 size=700x560
2026-12-02 08:27:37 UTC  CROP  P17 P17_c01.jpg scan_box=1408,1284,1537,1350 size=700x358
2026-12-02 08:27:37 UTC  CROP  P18 P18_c01.jpg scan_box=555,1341,1015,1438 size=700x148
2026-12-02 08:27:37 UTC  CROP  P19 P19_c01.jpg scan_box=1255,1331,1450,1418 size=700x312
2026-12-02 08:27:37 UTC  CROP  P20 P20_c01.jpg scan_box=1369,1356,1667,1433 size=700x181
2026-12-02 08:27:37 UTC  CROP  P21 P21_c01.jpg scan_box=636,1433,952,1502 size=700x153
2026-12-02 08:27:38 UTC  CROP  P22 P22_c01.jpg scan_box=235,1488,371,1556 size=700x350
2026-12-02 08:27:38 UTC  CROP  P24 P24_c01.jpg scan_box=1280,1435,1457,1515 size=700x316
2026-12-02 08:27:38 UTC  CROP  P25 P25_c01.jpg scan_box=640,1606,753,1659 size=700x328
2026-12-02 08:27:38 UTC  CROP  P25 P25_c02.jpg scan_box=970,1600,1223,1740 size=700x387
2026-12-02 08:27:38 UTC  CROP  P27 P27_c01.jpg scan_box=563,1772,874,1865 size=700x209
2026-12-02 08:27:38 UTC  CROP  P28 P28_c01.jpg scan_box=1128,1881,1431,2051 size=700x393
2026-12-02 08:27:38 UTC  CROP  P29 P29_c01.jpg scan_box=574,1998,926,2083 size=700x169
2026-12-02 08:28:22 UTC  CROP  P16 P16_c02.jpg scan_box=1221,1297,1317,1356 size=700x430
2026-12-02 08:28:22 UTC  CROP  P15 P15_c02.jpg scan_box=1052,1275,1211,1351 size=700x335
2026-12-02 08:28:23 UTC  CROP  P17 P17_c02.jpg scan_box=1322,1272,1482,1328 size=700x245
2026-12-02 08:28:23 UTC  CROP  P03 P03_c02.jpg scan_box=492,575,809,638 size=700x139
2026-12-02 08:28:23 UTC  CROP  P28 P28_c02.jpg scan_box=1124,1958,1326,2071 size=700x392
2026-12-02 08:29:39 UTC  READINGS  places=22 letters=44 seen_sha256=5e53511c5f020e5722984f6936d086be928ea2af87d6c1be72af5ab5e7c4c649
2026-12-02 08:33:48 UTC  APPLY  places=22 changed=11 page_sha256=a4764582a9106b2702ae4ee7e71ef96c699efe48c15e4a7908c7c964c3c586f0 answers_sha256=3f288ae54c46b59abf26536a23ba79aac34cad31aa4cccbd0bef1f78119d9eb1 unknown_commands=0
2026-12-02 08:33:48 UTC  DONE  all conditions hold
2026-12-02 08:57:19 UTC  CROP  X01 X01_c01.jpg scan_box=728,1306,1076,1370 size=700x129 on=G04
2026-12-02 08:58:00 UTC  APPLY  places=22 changed=12 page_sha256=0a93fc2e64452a98e76b06e4661cf9279221af5acf55ca839c7f50878a6db31f answers_sha256=adbe435560409579eb48e510b6c827e176ff00a1b76509de354a8038f8c7a68e unknown_commands=3
2026-12-02 08:58:00 UTC  DONE  all conditions hold
2026-12-02 09:01:41 UTC  DONE  all conditions hold
```
