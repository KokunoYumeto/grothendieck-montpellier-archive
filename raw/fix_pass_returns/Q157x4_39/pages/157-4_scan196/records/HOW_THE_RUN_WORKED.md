# How the run worked: Q157x4_39_157-4_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_39_157-4_196

Page: cote 157-4, scan 196. Written by tools/done.py from out/progress.log, 2026-12-03 17:43:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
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
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:25:22 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=16
2026-12-03 17:26:10 UTC  CROP  P01 P01_c01.jpg scan_box=238,114,554,198 size=700x186
2026-12-03 17:26:10 UTC  CROP  P02 P02_c01.jpg scan_box=677,145,785,211 size=700x428
2026-12-03 17:26:11 UTC  CROP  P03 P03_c01.jpg scan_box=1158,209,1432,284 size=700x192
2026-12-03 17:26:11 UTC  CROP  P04 P04_c01.jpg scan_box=978,366,1335,469 size=700x202
2026-12-03 17:26:11 UTC  CROP  P06 P06_c01.jpg scan_box=773,487,859,555 size=700x553
2026-12-03 17:26:11 UTC  CROP  P07 P07_c01.jpg scan_box=967,620,1414,731 size=700x174
2026-12-03 17:26:11 UTC  CROP  P16 P16_c01.jpg scan_box=958,2190,1126,2289 size=700x413
2026-12-03 17:26:11 UTC  CROP  P16 P16_c02.jpg scan_box=1158,2029,1605,2161 size=700x207
2026-12-03 17:27:18 UTC  CROP  P05 P05_c01.jpg scan_box=1389,345,1520,428 size=700x444 on=G01
2026-12-03 17:27:18 UTC  READINGS  places=7 letters=7 seen_sha256=743e3c29ba2d0fb4c7f8859ce1fecfe770bab178d41af1e56c55741f8cc59eb5
2026-12-03 17:28:34 UTC  APPLY  places=7 changed=7 page_sha256=a6903ff948e8a8a736218ac3d0841f83139ae51fad3109e2c37fa1a6cecfe1fa answers_sha256=1e7c0c93e7919f173261659ed0f3ffc088dd8b6e6ae1c07181a2ddddd125fbe0 unknown_commands=0
2026-12-03 17:28:34 UTC  DONE  all conditions hold
2026-12-03 17:43:05 UTC  DONE  all conditions hold
```
