# How the run worked: Q157x5a_09_157-5_571

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_09_157-5_571

Page: cote 157-5, scan 571. Written by tools/done.py from out/progress.log, 2026-12-03 18:17:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:13:30 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-03 18:14:17 UTC  CROP  P02 P02_c01.jpg scan_box=1057,170,1317,239 size=700x186
2026-12-03 18:14:18 UTC  CROP  P05 P05_c01.jpg scan_box=960,637,1063,731 size=700x639
2026-12-03 18:14:18 UTC  CROP  P07 P07_c01.jpg scan_box=787,1010,934,1086 size=700x362
2026-12-03 18:14:19 UTC  CROP  P08 P08_c01.jpg scan_box=1393,932,1501,1041 size=694x700
2026-12-03 18:14:19 UTC  CROP  P10 P10_c01.jpg scan_box=291,1502,372,1608 size=535x700
2026-12-03 18:14:20 UTC  CROP  P13 P13_c01.jpg scan_box=1418,1491,1599,1573 size=700x317
2026-12-03 18:14:20 UTC  CROP  P14 P14_c01.jpg scan_box=484,2189,927,2310 size=700x191
2026-12-03 18:14:20 UTC  CROP  P15 P15_c01.jpg scan_box=870,2276,981,2337 size=700x385
2026-12-03 18:14:21 UTC  CROP  P16 P16_c01.jpg scan_box=1145,2269,1442,2351 size=700x193
2026-12-03 18:15:30 UTC  READINGS  places=9 letters=9 seen_sha256=13a02894e6c2453fce1a21e4bc3cda25fd381f312a1e6b69c363ad29d523764e
2026-12-03 18:16:30 UTC  CROP  P14 P14_c02.jpg scan_box=772,2143,889,2257 size=700x682
2026-12-03 18:16:30 UTC  CROP  P16 P16_c02.jpg scan_box=1369,2262,1486,2306 size=700x263
2026-12-03 18:17:21 UTC  APPLY  places=9 changed=8 page_sha256=8d3bf60110924ff3506c5e183fe69b3fde52a6337108caf721c18884f00ba719 answers_sha256=e2c388ff5caceee7d5c375f39a1c1d573111787d279260291bc7bcaac7766d69 unknown_commands=0
2026-12-03 18:17:21 UTC  DONE  all conditions hold
```
