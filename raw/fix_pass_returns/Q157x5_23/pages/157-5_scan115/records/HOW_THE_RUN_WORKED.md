# How the run worked: Q157x5_23_157-5_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_23_157-5_115

Page: cote 157-5, scan 115. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:38 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=9
2026-12-03 15:41:43 UTC  CROP  P02 P02_c01.jpg scan_box=1296,407,1380,483 size=700x633
2026-12-03 15:41:43 UTC  CROP  P03 P03_c01.jpg scan_box=843,509,970,603 size=700x518
2026-12-03 15:41:43 UTC  CROP  P03 P03_c02.jpg scan_box=967,504,1219,598 size=700x261
2026-12-03 15:41:44 UTC  CROP  P06 P06_c01.jpg scan_box=288,1529,441,1612 size=700x380
2026-12-03 15:41:44 UTC  CROP  P09 P09_c01.jpg scan_box=1454,2159,1667,2250 size=700x299
2026-12-03 15:41:44 UTC  CROP  X01 X01_c01.jpg scan_box=618,2034,672,2090 size=675x700 on=G04
2026-12-03 15:42:19 UTC  READINGS  places=4 letters=4 seen_sha256=32a073858346a9e357bb25c54c3dcc5eb2d687043111a878f9185b4b34758625
2026-12-03 15:47:02 UTC  APPLY  places=4 changed=2 page_sha256=4c6efb409ad60936d88a77f6f4b01a6fc0a4b0411c7c9a145d6f14a2c277ac33 answers_sha256=b9815ccc13d7d964cc3e30c5215a2f17bd5dd696a1cc5085ad98b2bce6c79843 unknown_commands=0
2026-12-03 15:47:02 UTC  DONE  all conditions hold
```
