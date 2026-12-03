# How the run worked: Q119_05_119_269

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_05_119_269

Page: cote 119, scan 269. Written by tools/done.py from out/progress.log, 2026-12-03 08:51:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P19 (none (G09 x1.00)).

## The log

```
2026-12-03 08:20:44 UTC  PLACES  places=6 pictures=9 his=0 placed_by_map=20
2026-12-03 08:22:49 UTC  CROP  P06 P06_c01.jpg scan_box=1437,943,1570,988 size=700x237
2026-12-03 08:22:49 UTC  CROP  P12 P12_c01.jpg scan_box=968,1462,1186,1510 size=700x154
2026-12-03 08:22:49 UTC  CROP  P13 P13_c01.jpg scan_box=1284,1456,1401,1516 size=700x359
2026-12-03 08:22:50 UTC  CROP  P16 P16_c01.jpg scan_box=780,1662,866,1715 size=700x431
2026-12-03 08:22:50 UTC  CROP  P17 P17_c01.jpg scan_box=941,1659,1011,1718 size=700x590
2026-12-03 08:22:50 UTC  CROP  P18 P18_c01.jpg scan_box=288,1865,336,1910 size=700x656
2026-12-03 08:22:50 UTC  CROP  X90 X90_c01.jpg scan_box=1235,1359,1305,1421 size=700x620 on=G06
2026-12-03 08:26:32 UTC  READINGS  places=6 letters=12 seen_sha256=c070287c4399974afe8ec8ff306c94b6bb02413e78d4ad2519d0c80990fafb4b
2026-12-03 08:30:46 UTC  CROP  X91 X91_c01.jpg scan_box=838,1417,907,1465 size=700x487 on=G07
2026-12-03 08:33:02 UTC  APPLY  places=6 changed=5 page_sha256=353558be04dfbd201e89b3a838dcfe70ce8059d6ccbe7e20226e4c918b21f3a7 answers_sha256=69b7259dd4121f0c7e78a1b80263d82589596f7599f69e6865e0bba33c056cca unknown_commands=0
2026-12-03 08:33:02 UTC  DONE  all conditions hold
2026-12-03 08:51:25 UTC  DONE  all conditions hold
```
