# How the run worked: Q22_05_22_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_05_22_029

Page: cote 22, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 08:45:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: X07 (none (G02 x0.96)).

## The log

```
2026-12-02 08:18:41 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=39
2026-12-02 08:22:35 UTC  CROP  P01 P01_c01.jpg scan_box=236,49,874,141 size=700x101 on=page.jpg
2026-12-02 08:22:35 UTC  CROP  P05 P05_c01.jpg scan_box=995,220,1149,317 size=700x441
2026-12-02 08:22:35 UTC  CROP  P07 P07_c01.jpg scan_box=476,347,607,414 size=700x358
2026-12-02 08:22:35 UTC  CROP  P08 P08_c01.jpg scan_box=1040,299,1236,365 size=700x236
2026-12-02 08:22:35 UTC  CROP  P08 P08_c02.jpg scan_box=843,350,1398,420 size=700x88
2026-12-02 08:22:35 UTC  CROP  P09 P09_c01.jpg scan_box=351,430,536,502 size=700x272
2026-12-02 08:22:36 UTC  CROP  P12 P12_c01.jpg scan_box=372,516,482,576 size=700x382
2026-12-02 08:22:36 UTC  CROP  P14 P14_c01.jpg scan_box=1287,517,1507,584 size=700x213
2026-12-02 08:22:36 UTC  CROP  P15 P15_c01.jpg scan_box=523,610,734,674 size=700x212
2026-12-02 08:22:36 UTC  CROP  P17 P17_c01.jpg scan_box=792,667,996,780 size=700x388
2026-12-02 08:22:36 UTC  CROP  P18 P18_c01.jpg scan_box=1216,676,1311,760 size=700x619
2026-12-02 08:22:36 UTC  CROP  P19 P19_c01.jpg scan_box=297,758,561,873 size=700x305 on=page.jpg
2026-12-02 08:22:36 UTC  CROP  P20 P20_c01.jpg scan_box=562,790,762,866 size=700x266
2026-12-02 08:22:37 UTC  CROP  P22 P22_c01.jpg scan_box=1075,1116,1354,1210 size=700x236
2026-12-02 08:22:37 UTC  CROP  P22 P22_c02.jpg scan_box=394,1211,776,1300 size=700x163
2026-12-02 08:22:37 UTC  CROP  P23 P23_c01.jpg scan_box=286,1293,650,1389 size=700x185
2026-12-02 08:22:37 UTC  CROP  P24 P24_c01.jpg scan_box=1168,1269,1587,1444 size=700x292
2026-12-02 08:22:37 UTC  CROP  P27 P27_c01.jpg scan_box=736,1451,823,1548 size=628x700
2026-12-02 08:22:37 UTC  CROP  P28 P28_c01.jpg scan_box=1138,1436,1225,1530 size=648x700
2026-12-02 08:22:37 UTC  CROP  P29 P29_c01.jpg scan_box=1211,1393,1566,1521 size=700x252
2026-12-02 08:22:38 UTC  CROP  P31 P31_c01.jpg scan_box=600,1565,713,1618 size=700x328
2026-12-02 08:22:38 UTC  CROP  P32 P32_c01.jpg scan_box=1327,1611,1669,1714 size=700x211
2026-12-02 08:22:38 UTC  CROP  P34 P34_c01.jpg scan_box=699,1807,897,1888 size=700x286
2026-12-02 08:22:38 UTC  CROP  P36 P36_c01.jpg scan_box=778,1852,1256,1953 size=700x148
2026-12-02 08:22:38 UTC  CROP  P37 P37_c01.jpg scan_box=974,1959,1122,2030 size=700x336
2026-12-02 08:22:38 UTC  CROP  P38 P38_c01.jpg scan_box=520,2023,726,2096 size=700x248
2026-12-02 08:22:39 UTC  CROP  P40 P40_c01.jpg scan_box=1258,22,1675,206 size=700x309 on=page.jpg
2026-12-02 08:27:15 UTC  READINGS  places=26 letters=50 seen_sha256=bfe741001d50a2a30f6330b29da41bcc45072a95b7117536a46c5465090d447c
2026-12-02 08:33:14 UTC  CROP  X01 X01_c01.jpg scan_box=839,255,959,320 size=700x379 on=G01
2026-12-02 08:33:14 UTC  CROP  X02 X02_c01.jpg scan_box=1460,249,1603,316 size=700x328 on=G01
2026-12-02 08:37:18 UTC  CROP  X03 X03_c01.jpg scan_box=1349,1526,1429,1603 size=700x674 on=G04
2026-12-02 08:37:18 UTC  CROP  X04 X04_c01.jpg scan_box=1579,1709,1651,1781 size=700x700 on=G04
2026-12-02 08:37:18 UTC  CROP  X05 X05_c01.jpg scan_box=1003,1781,1355,1865 size=700x167 on=G04
2026-12-02 08:38:04 UTC  CROP  X06 X06_c01.jpg scan_box=1292,1790,1352,1861 size=592x700 on=G04
2026-12-02 08:43:24 UTC  APPLY  places=26 changed=22 page_sha256=4ec981d94935f179159396c7cc73c3345c00a5e62a61beba5d8651b85875ac7b answers_sha256=4337a2bf31ba1143aabb84030f8d7395fceb183c4655be46d8bec2f58b08f85e unknown_commands=0
2026-12-02 08:43:24 UTC  DONE  all conditions hold
2026-12-02 08:45:15 UTC  DONE  all conditions hold
```
