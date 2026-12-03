# How the run worked: Q157x5_12_157-5_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_12_157-5_062

Page: cote 157-5, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:01 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=18
2026-12-03 15:58:50 UTC  CROP  P01 P01_c01.jpg scan_box=676,31,777,105 size=700x513
2026-12-03 15:58:50 UTC  CROP  P02 P02_c01.jpg scan_box=570,126,680,213 size=700x554
2026-12-03 15:58:50 UTC  CROP  P04 P04_c01.jpg scan_box=1025,206,1497,293 size=700x129
2026-12-03 15:58:51 UTC  CROP  P06 P06_c01.jpg scan_box=1088,303,1224,413 size=700x566
2026-12-03 15:58:51 UTC  CROP  P16 P16_c01.jpg scan_box=1395,1452,1451,1550 size=400x700
2026-12-03 15:58:51 UTC  CROP  P17 P17_c01.jpg scan_box=656,1576,834,1676 size=700x393
2026-12-03 15:58:51 UTC  CROP  P17 P17_c02.jpg scan_box=1067,1553,1421,1669 size=700x229
2026-12-03 16:00:31 UTC  READINGS  places=6 letters=6 seen_sha256=759c86de70782ac6b32f4bd3d7c028d3c8c49ed56580f30e558114d1ce6c9755
2026-12-03 16:01:48 UTC  APPLY  places=6 changed=4 page_sha256=b24808a73631a0bf9054cfb894f0f46ffc366d5543bc8e8285755766d82f8d2c answers_sha256=d1c8eb08de25b5e6b22e450e0b7edb061da9e9309cea7c115620ed51dfc18e7a unknown_commands=0
2026-12-03 16:01:48 UTC  DONE  all conditions hold
```
