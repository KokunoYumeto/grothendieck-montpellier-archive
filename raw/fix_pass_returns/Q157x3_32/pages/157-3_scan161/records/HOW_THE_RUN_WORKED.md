# How the run worked: Q157x3_32_157-3_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_32_157-3_161

Page: cote 157-3, scan 161. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:04 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=12
2026-12-03 15:56:14 UTC  CROP  P01 P01_c01.jpg scan_box=717,92,823,168 size=700x502
2026-12-03 15:56:15 UTC  CROP  P02 P02_c01.jpg scan_box=220,176,542,291 size=700x250
2026-12-03 15:56:15 UTC  CROP  P04 P04_c01.jpg scan_box=1497,274,1631,353 size=700x413
2026-12-03 15:56:16 UTC  CROP  P09 P09_c01.jpg scan_box=1162,1410,1332,1481 size=700x292
2026-12-03 15:56:16 UTC  CROP  P10 P10_c01.jpg scan_box=259,1581,534,1701 size=700x305
2026-12-03 15:56:17 UTC  CROP  P12 P12_c01.jpg scan_box=412,1879,665,1975 size=700x266
2026-12-03 15:56:17 UTC  CROP  X01 X01_c01.jpg scan_box=1358,175,1591,249 size=700x222 on=G01
2026-12-03 15:56:18 UTC  CROP  X02 X02_c01.jpg scan_box=619,1643,1089,1750 size=700x159 on=G03
2026-12-03 15:57:25 UTC  READINGS  places=6 letters=6 seen_sha256=60dc21ca87de876fe8770e135b49d2fa1b81be64fbaf8d4348fb8288ee888fbe
2026-12-03 15:59:18 UTC  CROP  X03 X03_c01.jpg scan_box=809,1127,1088,1223 size=700x241 on=G02
2026-12-03 15:59:19 UTC  CROP  X04 X04_c01.jpg scan_box=194,804,443,998 size=700x545 on=G02
2026-12-03 16:00:42 UTC  APPLY  places=6 changed=8 page_sha256=1f6e03ca49c01ef41b7f438cc1630085321d71f661a81ebceff623b18a86cc96 answers_sha256=65dda09e06f558cfa29cf4f1ea7303ea02a6fcf422ea3cb12f2e158e2b96b2e6 unknown_commands=0
2026-12-03 16:00:42 UTC  DONE  all conditions hold
```
