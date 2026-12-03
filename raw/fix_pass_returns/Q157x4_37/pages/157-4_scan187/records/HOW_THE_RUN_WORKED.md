# How the run worked: Q157x4_37_157-4_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_37_157-4_187

Page: cote 157-4, scan 187. Written by tools/done.py from out/progress.log, 2026-12-03 19:29:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:14:19 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=23
2026-12-03 19:14:55 UTC  CROP  P01 P01_c01.jpg scan_box=836,81,954,161 size=700x475
2026-12-03 19:14:55 UTC  CROP  P05 P05_c01.jpg scan_box=1202,213,1312,307 size=700x598
2026-12-03 19:14:56 UTC  CROP  P16 P16_c01.jpg scan_box=1234,1556,1412,1657 size=700x397
2026-12-03 19:14:56 UTC  CROP  P18 P18_c01.jpg scan_box=1383,1629,1653,1756 size=700x329 on=G05
2026-12-03 19:14:56 UTC  CROP  P20 P20_c01.jpg scan_box=725,2124,935,2221 size=700x323
2026-12-03 19:14:56 UTC  CROP  P22 P22_c01.jpg scan_box=1222,2195,1412,2260 size=700x239
2026-12-03 19:14:56 UTC  CROP  P23 P23_c01.jpg scan_box=917,2252,1184,2329 size=700x202
2026-12-03 19:16:03 UTC  READINGS  places=7 letters=7 seen_sha256=0abfc3b8bb8e618ba2c783f20e50e086168946c27dce98a1734e8a75a7c289e4
2026-12-03 19:17:34 UTC  CROP  X01 X01_c01.jpg scan_box=333,78,469,183 size=700x540 on=G01
2026-12-03 19:17:35 UTC  CROP  X02 X02_c01.jpg scan_box=995,1407,1384,1503 size=700x173 on=G04
2026-12-03 19:19:28 UTC  APPLY  places=7 changed=8 page_sha256=04cc0f64ab6a266f771d6d899630cc0f66ff974820a0af27a601e176cb72102e answers_sha256=ad7c2009800853ee5cb827803318149ad2d6a7bcaa628b16aad9cdfe1a371c8e unknown_commands=0
2026-12-03 19:19:28 UTC  DONE  all conditions hold
2026-12-03 19:29:01 UTC  DONE  all conditions hold
```
