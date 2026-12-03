# How the run worked: Q156x9_23_156-9_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_23_156-9_116

Page: cote 156-9, scan 116. Written by tools/done.py from out/progress.log, 2026-12-03 14:15:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:11:53 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=30
2026-12-03 14:12:43 UTC  CROP  P01 P01_c01.jpg scan_box=1100,69,1240,172 size=700x515
2026-12-03 14:12:43 UTC  CROP  P05 P05_c01.jpg scan_box=262,578,556,708 size=700x310
2026-12-03 14:12:44 UTC  CROP  P06 P06_c01.jpg scan_box=994,680,1142,778 size=700x464
2026-12-03 14:12:44 UTC  CROP  P06 P06_c02.jpg scan_box=1147,697,1369,839 size=700x448
2026-12-03 14:12:44 UTC  CROP  P07 P07_c01.jpg scan_box=291,953,554,1040 size=700x232
2026-12-03 14:12:44 UTC  CROP  P09 P09_c01.jpg scan_box=1279,1000,1593,1112 size=700x250
2026-12-03 14:12:44 UTC  CROP  P11 P11_c01.jpg scan_box=1105,1116,1331,1207 size=700x282
2026-12-03 14:12:44 UTC  CROP  P16 P16_c01.jpg scan_box=1104,1348,1335,1414 size=700x200
2026-12-03 14:12:45 UTC  CROP  P18 P18_c01.jpg scan_box=1289,1379,1532,1454 size=700x216
2026-12-03 14:12:45 UTC  CROP  P20 P20_c01.jpg scan_box=830,1551,1029,1627 size=700x267
2026-12-03 14:12:45 UTC  CROP  P21 P21_c01.jpg scan_box=1060,1539,1269,1635 size=700x322
2026-12-03 14:12:45 UTC  CROP  P23 P23_c01.jpg scan_box=172,1875,292,1986 size=700x648
2026-12-03 14:12:45 UTC  CROP  P24 P24_c01.jpg scan_box=986,1789,1236,1917 size=700x358
2026-12-03 14:12:45 UTC  CROP  P27 P27_c01.jpg scan_box=790,2024,1175,2127 size=700x187
2026-12-03 14:12:45 UTC  CROP  P28 P28_c01.jpg scan_box=454,2181,785,2297 size=700x245
2026-12-03 14:12:46 UTC  CROP  P29 P29_c01.jpg scan_box=864,2139,955,2216 size=700x592
2026-12-03 14:12:46 UTC  CROP  P30 P30_c01.jpg scan_box=1128,2092,1571,2250 size=700x250
2026-12-03 14:13:35 UTC  CROP  P04 P04_c01.jpg scan_box=1484,302,1632,392 size=700x426
2026-12-03 14:13:35 UTC  CROP  P08 P08_c01.jpg scan_box=277,1054,758,1149 size=700x138
2026-12-03 14:13:35 UTC  CROP  P27 P27_c02.jpg scan_box=858,2059,941,2127 size=700x573
2026-12-03 14:14:00 UTC  READINGS  places=18 letters=31 seen_sha256=4fd68ad4404b4794488524269bbd4d4a08bfb4df9ee7efd3e5158311e5aa1814
2026-12-03 14:15:50 UTC  APPLY  places=18 changed=11 page_sha256=399bdaf62d547178023f2ed21ea31acb8a46f24ac818dc83cbfdbb745bcd5b0d answers_sha256=2d4653cb0c6947438764790cb3bfe9987b96bcb67b00e6140bb2f8f4eb418efb unknown_commands=0
2026-12-03 14:15:50 UTC  DONE  all conditions hold
```
