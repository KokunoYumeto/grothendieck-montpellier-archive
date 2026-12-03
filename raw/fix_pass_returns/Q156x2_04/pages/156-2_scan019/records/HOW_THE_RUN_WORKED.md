# How the run worked: Q156x2_04_156-2_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_04_156-2_019

Page: cote 156-2, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:01:26 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=5
2026-12-03 15:02:03 UTC  CROP  P01 P01_c01.jpg scan_box=1285,51,1412,175 size=700x683
2026-12-03 15:02:04 UTC  CROP  P04 P04_c01.jpg scan_box=316,468,547,534 size=700x200
2026-12-03 15:02:04 UTC  CROP  X01 X01_c01.jpg scan_box=825,439,915,548 size=578x700 on=G01
2026-12-03 15:02:04 UTC  CROP  X02 X02_c01.jpg scan_box=1405,68,1474,183 size=420x700 on=G01
2026-12-03 15:02:53 UTC  READINGS  places=2 letters=4 seen_sha256=e6fc789cb36901f035996335b2105fcc0f652acb1de8ad108198dab002d0ef84
2026-12-03 15:04:14 UTC  APPLY  places=2 changed=1 page_sha256=e0c815cde46ed5e8ab4cc43db28d76cb659faf9f6f5111c999c5426f53c72739 answers_sha256=06d24ed9aeea26b7d920d34c015fb408a94f0582715328e871a295964f1bd932 unknown_commands=0
2026-12-03 15:04:14 UTC  DONE  all conditions hold
2026-12-03 15:04:50 UTC  DONE  all conditions hold
```
