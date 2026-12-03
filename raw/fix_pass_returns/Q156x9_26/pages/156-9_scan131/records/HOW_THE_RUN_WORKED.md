# How the run worked: Q156x9_26_156-9_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_26_156-9_131

Page: cote 156-9, scan 131. Written by tools/done.py from out/progress.log, 2026-12-03 14:17:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:11:25 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-03 14:12:41 UTC  CROP  P02 P02_c01.jpg scan_box=287,271,475,368 size=700x361
2026-12-03 14:12:41 UTC  CROP  P03 P03_c01.jpg scan_box=730,240,931,338 size=700x341
2026-12-03 14:12:42 UTC  CROP  P04 P04_c01.jpg scan_box=1307,257,1602,364 size=700x254
2026-12-03 14:12:42 UTC  CROP  P05 P05_c01.jpg scan_box=481,383,580,468 size=700x601
2026-12-03 14:12:42 UTC  CROP  P07 P07_c01.jpg scan_box=1041,603,1168,684 size=700x446
2026-12-03 14:12:42 UTC  CROP  P07 P07_c02.jpg scan_box=1461,604,1576,683 size=700x481
2026-12-03 14:12:42 UTC  CROP  P08 P08_c01.jpg scan_box=424,923,519,1015 size=700x678
2026-12-03 14:12:42 UTC  CROP  P09 P09_c01.jpg scan_box=677,1054,785,1112 size=700x376
2026-12-03 14:12:43 UTC  CROP  P10 P10_c01.jpg scan_box=757,1119,934,1204 size=700x336
2026-12-03 14:12:43 UTC  CROP  P10 P10_c02.jpg scan_box=1067,1103,1245,1189 size=700x338
2026-12-03 14:12:43 UTC  CROP  P11 P11_c01.jpg scan_box=603,1416,822,1506 size=700x288
2026-12-03 14:12:43 UTC  CROP  P13 P13_c01.jpg scan_box=923,1577,1126,1662 size=700x293
2026-12-03 14:12:43 UTC  CROP  P13 P13_c02.jpg scan_box=1274,1559,1468,1650 size=700x328
2026-12-03 14:12:43 UTC  CROP  P14 P14_c01.jpg scan_box=317,1700,414,1783 size=700x599
2026-12-03 14:12:44 UTC  CROP  P15 P15_c01.jpg scan_box=723,1683,923,1763 size=700x280
2026-12-03 14:12:44 UTC  CROP  P16 P16_c01.jpg scan_box=918,1682,1193,1772 size=700x229
2026-12-03 14:12:44 UTC  CROP  P17 P17_c01.jpg scan_box=1392,1637,1542,1723 size=700x401
2026-12-03 14:12:44 UTC  CROP  P19 P19_c01.jpg scan_box=1138,1759,1307,1836 size=700x319
2026-12-03 14:12:44 UTC  CROP  P21 P21_c01.jpg scan_box=669,1853,879,1937 size=700x280
2026-12-03 14:14:26 UTC  READINGS  places=16 letters=31 seen_sha256=24acd56850b57634ffb916c30ec04f1c9da3ece0bf8c0bcbfcc7866b73c98755
2026-12-03 14:16:26 UTC  CROP  X01 X01_c01.jpg scan_box=1450,1676,1590,1737 size=700x305 on=G04
2026-12-03 14:17:36 UTC  APPLY  places=16 changed=9 page_sha256=230e2d2e74decfd129e1312c714d25b4e6fc5704bda9aaee737dd5c3f1892a61 answers_sha256=4c4d0b912b41c7302539a1a4ea048e8d0fdda3651e0298d6b35168f537271eca unknown_commands=0
2026-12-03 14:17:36 UTC  DONE  all conditions hold
```
