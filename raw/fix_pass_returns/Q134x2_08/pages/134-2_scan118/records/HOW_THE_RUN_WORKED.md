# How the run worked: Q134x2_08_134-2_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_08_134-2_118

Page: cote 134-2, scan 118. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:21:40 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=10
2026-12-03 08:22:04 UTC  CROP  P02 P02_c01.jpg scan_box=424,396,937,477 size=700x111
2026-12-03 08:22:04 UTC  CROP  P04 P04_c01.jpg scan_box=829,547,1143,656 size=700x243
2026-12-03 08:22:04 UTC  CROP  P06 P06_c01.jpg scan_box=367,1064,606,1144 size=700x234
2026-12-03 08:22:31 UTC  READINGS  places=4 letters=8 seen_sha256=7f5a3ad679fab7a6f52617aa88af78e6c14612b67e214f37fbece5b7ee381697
2026-12-03 08:23:04 UTC  CROP  X01 X01_c01.jpg scan_box=759,1219,1266,1307 size=700x121 on=page.jpg
2026-12-03 08:23:04 UTC  CROP  X02 X02_c01.jpg scan_box=333,1688,997,1776 size=700x93 on=page.jpg
2026-12-03 08:23:28 UTC  CROP  X01 X01_c02.jpg scan_box=960,1231,1061,1291 size=700x416 on=page.jpg
2026-12-03 08:24:28 UTC  APPLY  places=4 changed=2 page_sha256=985c32a92ebfbab26b09b00b07698c1006b2f2898476e4449bd484c0f90ed0d1 answers_sha256=8fc7856c0127e1db21bb93bbdd792416d818274d60a4f62df12f41f55173a382 unknown_commands=0
2026-12-03 08:24:28 UTC  DONE  all conditions hold
2026-12-03 08:28:31 UTC  DONE  all conditions hold
```
