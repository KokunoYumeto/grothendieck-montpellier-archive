# How the run worked: Q64_05_64_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_05_64_149

Page: cote 64, scan 149. Written by tools/done.py from out/progress.log, 2026-12-03 08:45:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:25:18 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=20
2026-12-03 08:26:18 UTC  CROP  P01 P01_c01.jpg scan_box=441,57,549,156 size=700x642
2026-12-03 08:26:18 UTC  CROP  P03 P03_c01.jpg scan_box=710,150,817,237 size=700x569
2026-12-03 08:26:18 UTC  CROP  P03 P03_c02.jpg scan_box=987,148,1140,244 size=700x439
2026-12-03 08:26:18 UTC  CROP  P04 P04_c01.jpg scan_box=1154,157,1272,227 size=700x415
2026-12-03 08:26:19 UTC  CROP  P06 P06_c01.jpg scan_box=510,367,732,489 size=700x385
2026-12-03 08:26:19 UTC  CROP  P06 P06_c02.jpg scan_box=973,357,1159,460 size=700x388
2026-12-03 08:26:19 UTC  CROP  P07 P07_c01.jpg scan_box=710,485,962,574 size=700x247
2026-12-03 08:26:19 UTC  CROP  P08 P08_c01.jpg scan_box=1102,471,1220,560 size=700x528
2026-12-03 08:26:19 UTC  CROP  P09 P09_c01.jpg scan_box=298,622,448,725 size=700x481
2026-12-03 08:26:19 UTC  CROP  P10 P10_c01.jpg scan_box=536,751,806,824 size=700x189
2026-12-03 08:26:19 UTC  CROP  P11 P11_c01.jpg scan_box=1336,720,1462,808 size=700x489
2026-12-03 08:26:20 UTC  CROP  P13 P13_c01.jpg scan_box=572,863,807,950 size=700x259
2026-12-03 08:26:20 UTC  CROP  P14 P14_c01.jpg scan_box=588,1164,826,1296 size=700x388
2026-12-03 08:26:20 UTC  CROP  P15 P15_c01.jpg scan_box=550,1490,873,1575 size=700x184
2026-12-03 08:26:20 UTC  CROP  P15 P15_c02.jpg scan_box=434,1372,808,1506 size=700x251
2026-12-03 08:26:20 UTC  CROP  P18 P18_c01.jpg scan_box=874,1713,1593,1850 size=700x133
2026-12-03 08:26:20 UTC  CROP  P20 P20_c01.jpg scan_box=618,1940,730,2023 size=700x519
2026-12-03 08:28:06 UTC  CROP  P15 P15_c03.jpg scan_box=627,1375,723,1470 size=700x693
2026-12-03 08:28:51 UTC  READINGS  places=14 letters=27 seen_sha256=2514dfe717f46cc358d94a144306d7d1c11f687acea287574183c53b2425fe2c
2026-12-03 08:31:12 UTC  APPLY  places=14 changed=6 page_sha256=eb46e3d9cde6206470a227121438d163815eecf0a94e2e8ebcabdd10fa86537d answers_sha256=14c1d3de952f32b9a226e5a1e65e0e381de9b73de93124eef2d84de44d1b0b0a unknown_commands=0
2026-12-03 08:31:12 UTC  DONE  all conditions hold
2026-12-03 08:45:45 UTC  DONE  all conditions hold
```
