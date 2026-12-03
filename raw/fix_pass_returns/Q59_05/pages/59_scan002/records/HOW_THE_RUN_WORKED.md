# How the run worked: Q59_05_59_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_05_59_002

Page: cote 59, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 15:00:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: P09 (none (G03 x1.00)).

## The log

```
2026-12-03 14:50:30 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=32
2026-12-03 14:51:55 UTC  CROP  P01 P01_c01.jpg scan_box=133,53,228,224 size=389x700 on=page.jpg
2026-12-03 14:51:55 UTC  CROP  P02 P02_c01.jpg scan_box=297,133,536,202 size=700x202
2026-12-03 14:51:55 UTC  CROP  P03 P03_c01.jpg scan_box=1144,58,1444,282 size=700x523
2026-12-03 14:51:55 UTC  CROP  P04 P04_c01.jpg scan_box=300,213,538,295 size=700x241
2026-12-03 14:51:55 UTC  CROP  P08 P08_c01.jpg scan_box=467,524,997,614 size=700x119
2026-12-03 14:51:56 UTC  CROP  P08 P08_c02.jpg scan_box=1231,511,1586,595 size=700x166
2026-12-03 14:51:56 UTC  CROP  P13 P13_c01.jpg scan_box=538,983,979,1086 size=700x163
2026-12-03 14:51:56 UTC  CROP  P15 P15_c01.jpg scan_box=846,1312,1082,1444 size=700x392
2026-12-03 14:51:56 UTC  CROP  P15 P15_c02.jpg scan_box=1174,1300,1403,1424 size=700x379
2026-12-03 14:51:56 UTC  CROP  P16 P16_c01.jpg scan_box=818,1460,1040,1523 size=700x199
2026-12-03 14:51:57 UTC  CROP  P17 P17_c01.jpg scan_box=484,1555,700,1660 size=700x340
2026-12-03 14:51:57 UTC  CROP  P18 P18_c01.jpg scan_box=442,1665,649,1737 size=700x243
2026-12-03 14:51:57 UTC  CROP  P19 P19_c01.jpg scan_box=462,1681,742,1763 size=700x205
2026-12-03 14:51:57 UTC  CROP  P20 P20_c01.jpg scan_box=766,1697,868,1772 size=700x515
2026-12-03 14:51:57 UTC  CROP  P23 P23_c01.jpg scan_box=1242,1720,1504,1788 size=700x182
2026-12-03 14:51:57 UTC  CROP  P25 P25_c01.jpg scan_box=1482,1760,1649,1820 size=700x251
2026-12-03 14:51:58 UTC  CROP  P28 P28_c01.jpg scan_box=725,1863,947,1942 size=700x249 on=G06
2026-12-03 14:51:58 UTC  CROP  P30 P30_c01.jpg scan_box=398,1925,532,2016 size=700x475
2026-12-03 14:51:58 UTC  CROP  P32 P32_c01.jpg scan_box=653,2037,729,2098 size=700x562
2026-12-03 14:51:58 UTC  CROP  P33 P33_c01.jpg scan_box=8,699,345,963 size=700x548 on=G03
2026-12-03 14:51:58 UTC  CROP  P34 P34_c01.jpg scan_box=15,1152,164,1551 size=261x700
2026-12-03 14:51:59 UTC  CROP  P34 P34_c02.jpg scan_box=15,1539,171,1916 size=290x700
2026-12-03 14:55:41 UTC  READINGS  places=21 letters=42 seen_sha256=5fb86f99cc35a20a15ad0aa2ef57a065e65149c1c26f9a8a1799f37b767faa1e
2026-12-03 14:57:29 UTC  CROP  P05 P05_c01.jpg scan_box=1364,314,1463,382 size=700x481
2026-12-03 14:57:30 UTC  CROP  P23 P23_c02.jpg scan_box=1253,1689,1640,1750 size=700x110
2026-12-03 14:57:30 UTC  CROP  P25 P25_c02.jpg scan_box=197,1772,325,1855 size=700x454 on=G05
2026-12-03 14:57:30 UTC  CROP  P34 P34_c03.jpg scan_box=96,1391,170,1624 size=222x700 on=G05
2026-12-03 15:00:28 UTC  APPLY  places=21 changed=7 page_sha256=09b2adc6b654b8e39273c620527121466ddb945535017df9f69c649e8f9663e5 answers_sha256=1ecc76cf117a1f6ae5e81fc7b31ea2d82a7e4c01ae0405e841880ae0373bb203 unknown_commands=0
2026-12-03 15:00:28 UTC  DONE  all conditions hold
```
