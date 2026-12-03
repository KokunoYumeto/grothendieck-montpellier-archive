# How the run worked: Q157x2_06_157-2_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_06_157-2_029

Page: cote 157-2, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:28 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=13
2026-12-03 15:53:32 UTC  CROP  P02 P02_c01.jpg scan_box=1075,608,1357,701 size=700x231
2026-12-03 15:53:32 UTC  CROP  P04 P04_c01.jpg scan_box=982,1224,1094,1335 size=700x694
2026-12-03 15:53:32 UTC  CROP  P04 P04_c02.jpg scan_box=776,1405,856,1460 size=700x481
2026-12-03 15:53:33 UTC  CROP  P05 P05_c01.jpg scan_box=271,1412,451,1497 size=700x331
2026-12-03 15:53:33 UTC  CROP  P09 P09_c01.jpg scan_box=759,1817,955,1913 size=700x343
2026-12-03 15:53:33 UTC  CROP  P10 P10_c01.jpg scan_box=615,1916,766,1995 size=700x366
2026-12-03 15:54:50 UTC  READINGS  places=5 letters=5 seen_sha256=5ed23e303061f4047bb901cc5d878b0fe5a920708ec2cf8c4eedaddc8d274101
2026-12-03 15:55:36 UTC  CROP  P04 P04_c03.jpg scan_box=1017,1333,1098,1472 size=408x700
2026-12-03 15:55:36 UTC  CROP  X01 X01_c01.jpg scan_box=1420,1567,1523,1657 size=700x612 on=G04
2026-12-03 15:58:05 UTC  CROP  X02 X02_c01.jpg scan_box=1116,428,1226,486 size=700x369 on=G02
2026-12-03 15:58:05 UTC  CROP  X03 X03_c01.jpg scan_box=1105,623,1218,698 size=700x465 on=G02
2026-12-03 16:00:07 UTC  CROP  X04 X04_c01.jpg scan_box=634,869,1050,985 size=700x195 on=page.jpg
2026-12-03 16:01:36 UTC  APPLY  places=5 changed=8 page_sha256=d87b11ea2ca4a3270a0bf2030a53f5263f47641c6fbc4d06a2eb606dda85bfbd answers_sha256=b679694d857d376bcaa66bc77851442b601862e3275cd31a253476e0f840e3ac unknown_commands=0
2026-12-03 16:01:37 UTC  DONE  all conditions hold
```
