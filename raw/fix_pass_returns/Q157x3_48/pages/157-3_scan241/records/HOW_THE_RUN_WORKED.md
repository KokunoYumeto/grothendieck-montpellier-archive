# How the run worked: Q157x3_48_157-3_241

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_48_157-3_241

Page: cote 157-3, scan 241. Written by tools/done.py from out/progress.log, 2026-12-03 20:13:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:00 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=14
2026-12-03 20:12:11 UTC  CROP  P01 P01_c01.jpg scan_box=166,98,264,185 size=700x621
2026-12-03 20:12:11 UTC  CROP  P04 P04_c01.jpg scan_box=1133,418,1443,538 size=700x271
2026-12-03 20:12:12 UTC  CROP  P06 P06_c01.jpg scan_box=1287,724,1588,866 size=700x330
2026-12-03 20:12:12 UTC  CROP  P07 P07_c01.jpg scan_box=361,1109,785,1255 size=700x241
2026-12-03 20:12:13 UTC  CROP  P09 P09_c01.jpg scan_box=545,1604,821,1768 size=700x416
2026-12-03 20:12:13 UTC  CROP  P09 P09_c02.jpg scan_box=792,1571,1024,1746 size=700x528
2026-12-03 20:12:13 UTC  CROP  P10 P10_c01.jpg scan_box=564,1821,784,1992 size=700x544
2026-12-03 20:12:14 UTC  CROP  P10 P10_c02.jpg scan_box=806,1778,1192,1959 size=700x328
2026-12-03 20:12:14 UTC  CROP  P14 P14_c01.jpg scan_box=187,2186,383,2304 size=700x421
2026-12-03 20:12:27 UTC  READINGS  places=7 letters=7 seen_sha256=6650b4da7fd75151dc6a979057f5ad0627a507c2943f0614a7bcf532d53acdcd
2026-12-03 20:12:37 UTC  CROP  X01 X01_c01.jpg scan_box=808,1940,1181,2077 size=700x257 on=G04
2026-12-03 20:12:37 UTC  CROP  X02 X02_c01.jpg scan_box=687,866,1212,1010 size=700x192 on=G02
2026-12-03 20:12:37 UTC  CROP  X03 X03_c01.jpg scan_box=938,493,1281,614 size=700x247 on=G02
2026-12-03 20:13:12 UTC  APPLY  places=7 changed=5 page_sha256=479fdd298615f959aa1e1f07a1760f8d1c7566a6939ef1ee16bc2f740173bc13 answers_sha256=734b70eef5465f04c367987ffc8002fa34d5f0b6aa5ad1cb57f0bf514956344b unknown_commands=0
2026-12-03 20:13:12 UTC  DONE  all conditions hold
2026-12-03 20:13:36 UTC  DONE  all conditions hold
```
