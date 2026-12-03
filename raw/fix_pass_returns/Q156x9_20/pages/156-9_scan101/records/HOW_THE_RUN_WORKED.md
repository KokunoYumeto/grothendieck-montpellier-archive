# How the run worked: Q156x9_20_156-9_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_20_156-9_101

Page: cote 156-9, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:58 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=30
2026-12-03 14:30:50 UTC  CROP  P01 P01_c01.jpg scan_box=242,140,704,234 size=700x142
2026-12-03 14:30:50 UTC  CROP  P03 P03_c01.jpg scan_box=1339,137,1663,215 size=700x169
2026-12-03 14:30:50 UTC  CROP  P04 P04_c01.jpg scan_box=605,305,883,391 size=700x217
2026-12-03 14:30:50 UTC  CROP  P05 P05_c01.jpg scan_box=244,422,605,508 size=700x167
2026-12-03 14:30:50 UTC  CROP  P07 P07_c01.jpg scan_box=1112,453,1350,554 size=700x297
2026-12-03 14:30:50 UTC  CROP  P08 P08_c01.jpg scan_box=1177,552,1548,694 size=700x268
2026-12-03 14:30:51 UTC  CROP  P10 P10_c01.jpg scan_box=431,956,924,1106 size=700x213
2026-12-03 14:30:51 UTC  CROP  P10 P10_c02.jpg scan_box=972,941,1458,1073 size=700x190
2026-12-03 14:30:51 UTC  CROP  P13 P13_c01.jpg scan_box=259,1349,595,1458 size=700x227 on=G04
2026-12-03 14:30:51 UTC  CROP  P14 P14_c01.jpg scan_box=1019,1263,1518,1368 size=700x147 on=G04
2026-12-03 14:30:51 UTC  CROP  P16 P16_c01.jpg scan_box=504,1588,656,1663 size=700x345
2026-12-03 14:30:51 UTC  CROP  P17 P17_c01.jpg scan_box=1253,1507,1369,1613 size=700x640
2026-12-03 14:30:52 UTC  CROP  P21 P21_c01.jpg scan_box=971,1640,1062,1717 size=700x592
2026-12-03 14:30:52 UTC  CROP  P22 P22_c01.jpg scan_box=262,2004,429,2089 size=700x356
2026-12-03 14:30:52 UTC  CROP  P25 P25_c01.jpg scan_box=285,2055,650,2153 size=700x188
2026-12-03 14:30:52 UTC  CROP  P25 P25_c02.jpg scan_box=1136,1897,1422,2000 size=700x252
2026-12-03 14:30:52 UTC  CROP  P26 P26_c01.jpg scan_box=1006,1992,1316,2096 size=700x235
2026-12-03 14:30:52 UTC  CROP  P27 P27_c01.jpg scan_box=639,2182,1034,2276 size=700x167
2026-12-03 14:30:53 UTC  CROP  P28 P28_c01.jpg scan_box=1102,2159,1252,2256 size=700x453
2026-12-03 14:30:53 UTC  CROP  P29 P29_c01.jpg scan_box=1265,2159,1565,2252 size=700x217
2026-12-03 14:30:53 UTC  CROP  P30 P30_c01.jpg scan_box=463,2270,774,2343 size=700x164
2026-12-03 14:32:21 UTC  READINGS  places=20 letters=38 seen_sha256=ccc2979be858f7c32db12927f7e6bfdc1ff0b31a5b9eb3161a3053e8f50e90ab
2026-12-03 14:32:54 UTC  CROP  P07 P07_c02.jpg scan_box=1366,452,1562,553 size=700x361
2026-12-03 14:32:54 UTC  CROP  P14 P14_c02.jpg scan_box=1374,1251,1496,1347 size=700x551 on=G04
2026-12-03 14:32:54 UTC  CROP  X01 X01_c01.jpg scan_box=826,1939,1098,2038 size=700x255 on=G05
2026-12-03 14:36:52 UTC  APPLY  places=20 changed=15 page_sha256=806b038fcdc4afdaef8b34afd824da2060b82e07d81a0f14c29627369793bcb4 answers_sha256=8a582adca61af2a5f804d862aca83a6576f75c5093754317b7be75e7a9497ae6 unknown_commands=0
2026-12-03 14:36:52 UTC  DONE  all conditions hold
2026-12-03 14:50:47 UTC  DONE  all conditions hold
```
