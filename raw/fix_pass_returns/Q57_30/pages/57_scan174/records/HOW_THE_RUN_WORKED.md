# How the run worked: Q57_30_57_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_30_57_174

Page: cote 57, scan 174. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:26 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-03 15:13:44 UTC  CROP  P02 P02_c01.jpg scan_box=405,409,721,482 size=700x162
2026-12-03 15:13:44 UTC  CROP  P02 P02_c02.jpg scan_box=1067,401,1497,497 size=700x156
2026-12-03 15:13:45 UTC  CROP  P03 P03_c01.jpg scan_box=275,496,548,603 size=700x274
2026-12-03 15:13:45 UTC  CROP  P09 P09_c01.jpg scan_box=502,1142,813,1230 size=700x198
2026-12-03 15:13:45 UTC  CROP  P09 P09_c02.jpg scan_box=852,1138,1058,1226 size=700x299
2026-12-03 15:13:45 UTC  CROP  P09 P09_c03.jpg scan_box=1110,1143,1397,1231 size=700x215
2026-12-03 15:13:46 UTC  CROP  P09 P09_c04.jpg scan_box=1443,1144,1666,1245 size=700x317
2026-12-03 15:13:46 UTC  CROP  P09 P09_c05.jpg scan_box=1485,1290,1664,1369 size=700x309
2026-12-03 15:13:46 UTC  CROP  P13 P13_c01.jpg scan_box=828,1401,1028,1484 size=700x290
2026-12-03 15:13:46 UTC  CROP  P14 P14_c01.jpg scan_box=385,1516,993,1584 size=700x78
2026-12-03 15:13:47 UTC  CROP  P15 P15_c01.jpg scan_box=704,1679,846,1794 size=700x567
2026-12-03 15:13:47 UTC  CROP  P17 P17_c01.jpg scan_box=672,1781,792,1849 size=700x397
2026-12-03 15:13:47 UTC  CROP  P19 P19_c01.jpg scan_box=1369,1853,1495,1942 size=700x494
2026-12-03 15:13:47 UTC  CROP  P22 P22_c01.jpg scan_box=670,2037,798,2096 size=700x323
2026-12-03 15:13:48 UTC  CROP  P23 P23_c01.jpg scan_box=825,2024,951,2092 size=700x378
2026-12-03 15:13:48 UTC  CROP  P25 P25_c01.jpg scan_box=11,373,438,720 size=700x569 on=page.jpg
2026-12-03 15:13:48 UTC  CROP  P25 P25_c02.jpg scan_box=11,677,430,1017 size=700x568 on=page.jpg
2026-12-03 15:15:43 UTC  READINGS  places=17 letters=34 seen_sha256=b6296725f4052f97d03a0a7b4a7ed5d926ed70210386496658bee0cb212cc37c
2026-12-03 15:18:43 UTC  CROP  X01 X01_c01.jpg scan_box=702,1578,834,1669 size=700x483 on=G04
2026-12-03 15:18:43 UTC  CROP  X02 X02_c01.jpg scan_box=1454,1428,1642,1514 size=700x320 on=G03
2026-12-03 15:18:43 UTC  CROP  X03 X03_c01.jpg scan_box=670,2032,957,2107 size=700x183 on=G04
2026-12-03 15:18:43 UTC  CROP  X04 X04_c01.jpg scan_box=1049,2023,1366,2089 size=700x146 on=G05
2026-12-03 15:20:30 UTC  CROP  X05 X05_c01.jpg scan_box=410,1891,752,1976 size=700x174 on=G04
2026-12-03 15:20:30 UTC  CROP  X06 X06_c01.jpg scan_box=1360,2072,1543,2136 size=700x245 on=G05
2026-12-03 15:22:11 UTC  APPLY  places=17 changed=12 page_sha256=26ab446184e58868ab0a0f916d73bc9ead618be10ba6b3f053d04ed020be2b9c answers_sha256=8a4770ade359f90c26880e9dfacd429f0260a5a7e7fb3339096ff6754fd269a6 unknown_commands=0
2026-12-03 15:22:11 UTC  DONE  all conditions hold
2026-12-03 15:35:22 UTC  DONE  all conditions hold
```
