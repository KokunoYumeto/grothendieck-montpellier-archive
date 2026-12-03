# How the run worked: Q64_15_64_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_15_64_026

Page: cote 64, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:18 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=26
2026-12-03 15:24:40 UTC  CROP  P07 P07_c01.jpg scan_box=1242,526,1621,651 size=700x231
2026-12-03 15:24:40 UTC  CROP  P08 P08_c01.jpg scan_box=542,653,1146,747 size=700x109
2026-12-03 15:24:41 UTC  CROP  P08 P08_c02.jpg scan_box=609,704,855,836 size=700x376
2026-12-03 15:24:41 UTC  CROP  P11 P11_c01.jpg scan_box=873,874,1182,964 size=700x204
2026-12-03 15:24:41 UTC  CROP  P12 P12_c01.jpg scan_box=1408,870,1496,952 size=700x652
2026-12-03 15:24:41 UTC  CROP  P12 P12_c02.jpg scan_box=318,994,491,1078 size=700x340
2026-12-03 15:24:42 UTC  CROP  P17 P17_c01.jpg scan_box=484,1341,894,1486 size=700x248
2026-12-03 15:24:42 UTC  CROP  P17 P17_c02.jpg scan_box=876,1286,1321,1398 size=700x176
2026-12-03 15:24:43 UTC  CROP  P17 P17_c03.jpg scan_box=1390,1369,1644,1450 size=700x223
2026-12-03 15:24:43 UTC  CROP  P18 P18_c01.jpg scan_box=638,1479,903,1578 size=700x262
2026-12-03 15:24:43 UTC  CROP  P20 P20_c01.jpg scan_box=750,1910,1127,2017 size=700x199
2026-12-03 15:24:43 UTC  CROP  P20 P20_c02.jpg scan_box=1111,1898,1408,2018 size=700x283
2026-12-03 15:24:44 UTC  CROP  P21 P21_c01.jpg scan_box=540,2080,1043,2234 size=700x214
2026-12-03 15:24:44 UTC  CROP  P21 P21_c02.jpg scan_box=949,2060,1416,2192 size=700x198
2026-12-03 15:26:31 UTC  READINGS  places=9 letters=18 seen_sha256=8b7a7662293a4211af202315e26a2f15e9a36f7fa4acc7fb5a7fd17082e01ced
2026-12-03 15:29:00 UTC  CROP  X01 X01_c01.jpg scan_box=305,1778,383,1846 size=700x610 on=G04
2026-12-03 15:30:45 UTC  APPLY  places=9 changed=6 page_sha256=7db8d264b74e7ec12f02322234044d6669582707fcab93dda74ff310ef4bb50c answers_sha256=038dcf8c46892f816421c6e93d8b9a403668e8b70e2a1e78fdd124f04e276539 unknown_commands=0
2026-12-03 15:30:45 UTC  DONE  all conditions hold
2026-12-03 15:37:01 UTC  DONE  all conditions hold
```
