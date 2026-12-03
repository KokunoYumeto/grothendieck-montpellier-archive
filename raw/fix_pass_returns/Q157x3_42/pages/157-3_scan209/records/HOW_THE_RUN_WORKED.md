# How the run worked: Q157x3_42_157-3_209

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_42_157-3_209

Page: cote 157-3, scan 209. Written by tools/done.py from out/progress.log, 2026-12-03 17:16:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:13:50 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=21
2026-12-03 17:14:26 UTC  CROP  P01 P01_c01.jpg scan_box=423,72,745,165 size=700x202
2026-12-03 17:14:27 UTC  CROP  P03 P03_c01.jpg scan_box=599,613,764,702 size=700x378
2026-12-03 17:14:27 UTC  CROP  P03 P03_c02.jpg scan_box=517,706,833,858 size=700x337
2026-12-03 17:14:27 UTC  CROP  P07 P07_c01.jpg scan_box=256,1252,361,1325 size=700x487
2026-12-03 17:14:27 UTC  CROP  P16 P16_c01.jpg scan_box=398,1935,647,2072 size=700x385
2026-12-03 17:14:59 UTC  READINGS  places=4 letters=4 seen_sha256=92b78ecb3c196e47389aa32ed98ef2d2b71806000db1117786d43236de371e3e
2026-12-03 17:15:29 UTC  CROP  X01 X01_c01.jpg scan_box=843,2045,978,2121 size=700x394 on=G04
2026-12-03 17:15:29 UTC  CROP  X02 X02_c01.jpg scan_box=1413,1639,1605,1747 size=700x394 on=G04
2026-12-03 17:16:10 UTC  APPLY  places=4 changed=4 page_sha256=df429bcbd35915c972921a8e128173dda71862f08e888714bdc119976073b356 answers_sha256=be14a86fe6e099c3f0a9795bd2a13a26a548c87b981fdf29d69cb5af0fd1bfba unknown_commands=0
2026-12-03 17:16:10 UTC  DONE  all conditions hold
```
