# How the run worked: Q25_05_25_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_05_25_020

Page: cote 25, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 18:38:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: P01 (none (G01 x1.00)), P16 (none (G05 x1.00)).

## The log

```
2026-12-03 18:31:02 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=24
2026-12-03 18:32:08 UTC  CROP  P04 P04_c01.jpg scan_box=628,659,1183,716 size=700x72
2026-12-03 18:32:08 UTC  CROP  P05 P05_c01.jpg scan_box=885,714,977,778 size=700x487
2026-12-03 18:32:08 UTC  CROP  P07 P07_c01.jpg scan_box=655,836,718,905 size=639x700
2026-12-03 18:32:08 UTC  CROP  P09 P09_c01.jpg scan_box=335,974,450,1037 size=700x383
2026-12-03 18:32:09 UTC  CROP  P11 P11_c01.jpg scan_box=824,1121,896,1176 size=700x535
2026-12-03 18:32:09 UTC  CROP  P17 P17_c01.jpg scan_box=1311,1442,1594,1538 size=700x237
2026-12-03 18:32:09 UTC  CROP  P18 P18_c01.jpg scan_box=1599,1472,1681,1530 size=700x495
2026-12-03 18:32:09 UTC  CROP  P24 P24_c01.jpg scan_box=1248,1902,1421,1978 size=700x308
2026-12-03 18:32:09 UTC  CROP  P25 P25_c01.jpg scan_box=152,167,378,397 size=688x700 on=page.jpg
2026-12-03 18:32:49 UTC  READINGS  places=10 letters=10 seen_sha256=13da97be0a4c686d9fff6a62dccfca3c620092a8b72e2cefa484c548de59638a
2026-12-03 18:34:21 UTC  CROP  P06 P06_c01.jpg scan_box=448,854,593,905 size=700x246 on=G03
2026-12-03 18:34:22 UTC  CROP  X05 X05_c01.jpg scan_box=1463,1844,1683,1908 size=700x204 on=G06
2026-12-03 18:34:22 UTC  CROP  X01 X01_c01.jpg scan_box=690,1025,831,1077 size=700x258 on=G03
2026-12-03 18:34:22 UTC  CROP  X02 X02_c01.jpg scan_box=667,1030,838,1119 size=700x364 on=G03
2026-12-03 18:34:22 UTC  CROP  X03 X03_c01.jpg scan_box=603,1289,710,1370 size=700x530 on=G04
2026-12-03 18:34:22 UTC  CROP  X04 X04_c01.jpg scan_box=903,1311,984,1376 size=700x562 on=G04
2026-12-03 18:35:27 UTC  CROP  X07 X07_c01.jpg scan_box=597,1407,721,1470 size=700x356 on=G05
2026-12-03 18:35:27 UTC  CROP  X08 X08_c01.jpg scan_box=734,526,797,572 size=700x511 on=G02
2026-12-03 18:37:51 UTC  APPLY  places=10 changed=16 page_sha256=e538745e7760f7872cd1cbe0fc55177f3333c2a3eaca154a79240ef818fe386f answers_sha256=a52dd0e2d8a418ebad504efda0c6d4500ab7f0f64941f237d623c42298476b3d unknown_commands=0
2026-12-03 18:37:51 UTC  DONE  all conditions hold
2026-12-03 18:38:13 UTC  DONE  all conditions hold
```
