# How the run worked: FIXA70_83_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA70_83_135

Page: cote 83, scan 135. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:15:46 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=15
2026-12-01 15:16:16 UTC  CROP  P01 P01_c01.jpg scan_box=597,211,838,277 size=700x192
2026-12-01 15:16:16 UTC  CROP  P01 P01_c02.jpg scan_box=984,216,1221,284 size=700x201
2026-12-01 15:16:16 UTC  CROP  P02 P02_c01.jpg scan_box=536,410,846,506 size=700x217
2026-12-01 15:16:16 UTC  CROP  P02 P02_c02.jpg scan_box=850,420,1203,497 size=700x153
2026-12-01 15:16:16 UTC  CROP  P03 P03_c01.jpg scan_box=703,530,890,598 size=700x255
2026-12-01 15:16:17 UTC  CROP  P04 P04_c01.jpg scan_box=563,766,770,843 size=700x260
2026-12-01 15:16:17 UTC  CROP  P04 P04_c02.jpg scan_box=787,752,1108,842 size=700x196
2026-12-01 15:16:17 UTC  CROP  P04 P04_c03.jpg scan_box=1134,746,1458,838 size=700x199
2026-12-01 15:16:17 UTC  CROP  P06 P06_c01.jpg scan_box=1277,839,1379,905 size=700x453
2026-12-01 15:16:17 UTC  CROP  P07 P07_c01.jpg scan_box=1263,1012,1378,1095 size=700x505
2026-12-01 15:16:17 UTC  CROP  P08 P08_c01.jpg scan_box=1391,967,1472,1050 size=683x700
2026-12-01 15:16:17 UTC  CROP  P09 P09_c01.jpg scan_box=745,1091,825,1159 size=700x595
2026-12-01 15:16:18 UTC  CROP  P10 P10_c01.jpg scan_box=1054,1084,1326,1189 size=700x270
2026-12-01 15:16:18 UTC  CROP  P12 P12_c01.jpg scan_box=605,1358,738,1474 size=700x611
2026-12-01 15:16:18 UTC  CROP  P12 P12_c02.jpg scan_box=731,1357,1090,1468 size=700x216
2026-12-01 15:16:18 UTC  CROP  P12 P12_c03.jpg scan_box=618,1500,709,1592 size=692x700
2026-12-01 15:16:18 UTC  CROP  P12 P12_c04.jpg scan_box=1118,1466,1452,1566 size=700x210
2026-12-01 15:16:18 UTC  CROP  P13 P13_c01.jpg scan_box=502,1714,741,1812 size=700x287
2026-12-01 15:16:18 UTC  CROP  P14 P14_c01.jpg scan_box=779,1921,974,1992 size=700x255
2026-12-01 15:16:19 UTC  CROP  P15 P15_c01.jpg scan_box=969,1996,1240,2075 size=700x204
2026-12-01 15:16:19 UTC  CROP  P16 P16_c01.jpg scan_box=816,2148,938,2233 size=700x488
2026-12-01 15:16:19 UTC  CROP  P16 P16_c02.jpg scan_box=957,2180,1274,2274 size=700x208
2026-12-01 15:16:19 UTC  CROP  P17 P17_c01.jpg scan_box=890,2247,1342,2334 size=700x135
2026-12-01 15:16:19 UTC  CROP  P17 P17_c02.jpg scan_box=1394,2241,1665,2337 size=700x248
2026-12-01 15:16:19 UTC  CROP  P18 P18_c01.jpg scan_box=0,1075,311,1351 size=700x621 on=page
2026-12-01 15:16:20 UTC  CROP  P18 P18_c02.jpg scan_box=15,1275,315,1594 size=658x700 on=page
2026-12-01 15:16:20 UTC  CROP  P18 P18_c03.jpg scan_box=19,1082,236,1254 size=700x555
2026-12-01 15:17:03 UTC  CROP  P17 P17_c03.jpg scan_box=1502,2227,1682,2331 size=700x404 on=page
2026-12-01 15:17:03 UTC  CROP  P12 P12_c05.jpg scan_box=1294,1464,1434,1563 size=700x495
2026-12-01 15:17:03 UTC  CROP  P18 P18_c04.jpg scan_box=43,1442,227,1582 size=700x533 on=page
2026-12-01 15:17:03 UTC  CROP  P18 P18_c05.jpg scan_box=111,1354,263,1542 size=566x700 on=page
2026-12-01 15:17:12 UTC  READINGS  places=16 letters=24 seen_sha256=3e1cb9959ccb6d10597fbf72f8cd0403bda083f11c79ed587da3a07ed2e88fe6
2026-12-01 15:18:18 UTC  APPLY  places=16 changed=5 page_sha256=d9533bd06aea716594dd3cc8aafd1c9d60969f83e61b3237c5b3a76282c31944 answers_sha256=d49de38710b459180e3e82773ddcf2626f7cbb73fe14c16cd968e4be75b56b06 unknown_commands=0
2026-12-01 15:18:18 UTC  DONE  all conditions hold
2026-12-01 15:43:51 UTC  DONE  all conditions hold
```
