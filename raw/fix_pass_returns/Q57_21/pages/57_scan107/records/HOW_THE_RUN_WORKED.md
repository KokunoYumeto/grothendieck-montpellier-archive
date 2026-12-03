# How the run worked: Q57_21_57_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_21_57_107

Page: cote 57, scan 107. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:56 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=24
2026-12-03 15:15:00 UTC  CROP  P01 P01_c01.jpg scan_box=183,34,288,128 size=700x627
2026-12-03 15:15:00 UTC  CROP  P01 P01_c02.jpg scan_box=349,63,519,203 size=700x576
2026-12-03 15:15:00 UTC  CROP  P03 P03_c01.jpg scan_box=1002,58,1226,133 size=700x234
2026-12-03 15:15:01 UTC  CROP  P06 P06_c01.jpg scan_box=659,219,780,313 size=700x544
2026-12-03 15:15:01 UTC  CROP  P07 P07_c01.jpg scan_box=447,465,569,548 size=700x476
2026-12-03 15:15:01 UTC  CROP  P10 P10_c01.jpg scan_box=937,811,1114,889 size=700x308
2026-12-03 15:15:01 UTC  CROP  P11 P11_c01.jpg scan_box=397,1145,625,1240 size=700x292
2026-12-03 15:15:01 UTC  CROP  P12 P12_c01.jpg scan_box=423,1256,600,1348 size=700x364
2026-12-03 15:15:02 UTC  CROP  P13 P13_c01.jpg scan_box=638,1233,1247,1349 size=700x133
2026-12-03 15:15:02 UTC  CROP  P13 P13_c02.jpg scan_box=796,1395,1587,1569 size=700x154
2026-12-03 15:15:02 UTC  CROP  P14 P14_c01.jpg scan_box=1081,1224,1431,1326 size=700x204
2026-12-03 15:15:02 UTC  CROP  P17 P17_c01.jpg scan_box=611,1757,740,1846 size=700x483
2026-12-03 15:15:03 UTC  CROP  P18 P18_c01.jpg scan_box=1476,1744,1677,1848 size=700x362
2026-12-03 15:15:03 UTC  CROP  P18 P18_c02.jpg scan_box=483,1851,1017,1959 size=700x142
2026-12-03 15:15:03 UTC  CROP  P20 P20_c01.jpg scan_box=668,1956,1008,2040 size=700x173
2026-12-03 15:15:03 UTC  CROP  P23 P23_c01.jpg scan_box=468,2039,610,2127 size=700x434
2026-12-03 15:15:04 UTC  CROP  P27 P27_c01.jpg scan_box=83,1013,278,1192 size=700x643 on=page.jpg
2026-12-03 15:16:19 UTC  CROP  P13 P13_c03.jpg scan_box=808,1388,920,1464 size=700x475
2026-12-03 15:16:47 UTC  READINGS  places=15 letters=29 seen_sha256=a43af229f6ce3a433b132510b76fd96bbdddc91a4e708160eb064c72f35539dd
2026-12-03 15:20:24 UTC  APPLY  places=15 changed=6 page_sha256=da5a663005defb182e3ef55cad7c5df8a750ebe85270d9e0c0e9e9a0019cffcc answers_sha256=895b520471c5c1cd23ff45cea314a38d9d7b8ac162c1b864e348eb23deb0a472 unknown_commands=0
2026-12-03 15:20:24 UTC  DONE  all conditions hold
```
