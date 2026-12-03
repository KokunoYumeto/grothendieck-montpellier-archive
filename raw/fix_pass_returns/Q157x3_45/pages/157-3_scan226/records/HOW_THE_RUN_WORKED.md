# How the run worked: Q157x3_45_157-3_226

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_45_157-3_226

Page: cote 157-3, scan 226. Written by tools/done.py from out/progress.log, 2026-12-03 19:04:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:58:54 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=12
2026-12-03 18:59:59 UTC  CROP  P02 P02_c01.jpg scan_box=571,332,809,433 size=700x297
2026-12-03 18:59:59 UTC  CROP  P02 P02_c02.jpg scan_box=1052,320,1433,400 size=700x147
2026-12-03 18:59:59 UTC  CROP  P03 P03_c01.jpg scan_box=220,478,487,572 size=700x246
2026-12-03 18:59:59 UTC  CROP  P04 P04_c01.jpg scan_box=1081,382,1433,453 size=700x141
2026-12-03 18:59:59 UTC  CROP  P08 P08_c01.jpg scan_box=362,1661,647,1771 size=700x270
2026-12-03 19:00:00 UTC  CROP  P10 P10_c01.jpg scan_box=1136,1958,1597,2073 size=700x175
2026-12-03 19:00:00 UTC  CROP  P11 P11_c01.jpg scan_box=293,2208,663,2300 size=700x174
2026-12-03 19:00:00 UTC  CROP  P12 P12_c01.jpg scan_box=587,2254,771,2339 size=700x323
2026-12-03 19:01:19 UTC  READINGS  places=7 letters=7 seen_sha256=065beaa5c93fa05b64c5c00b65018d19b3ebcad6fbdc342adf82fcaa172b64a0
2026-12-03 19:02:51 UTC  CROP  P08 P08_c02.jpg scan_box=268,1688,453,1784 size=700x363
2026-12-03 19:02:51 UTC  CROP  X01 X01_c01.jpg scan_box=557,2193,658,2277 size=700x582 on=G03
2026-12-03 19:04:36 UTC  APPLY  places=7 changed=5 page_sha256=ea25a1644b0fac28d5fab28c72ccb5ede06c32124fd7bc2c16548205a490818b answers_sha256=f8d173a7e8eaeb413748fa7ebb6bba9715dfbce944b92fa665340bf42dc557c0 unknown_commands=0
2026-12-03 19:04:36 UTC  DONE  all conditions hold
2026-12-03 19:04:53 UTC  DONE  all conditions hold
```
