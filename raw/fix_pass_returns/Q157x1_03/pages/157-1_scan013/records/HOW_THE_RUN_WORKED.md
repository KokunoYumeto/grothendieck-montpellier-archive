# How the run worked: Q157x1_03_157-1_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_03_157-1_013

Page: cote 157-1, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 20:12:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:54:09 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=13
2026-12-03 19:55:12 UTC  CROP  P01 P01_c01.jpg scan_box=354,42,544,110 size=700x251
2026-12-03 19:55:12 UTC  CROP  P02 P02_c01.jpg scan_box=1063,35,1256,104 size=700x250
2026-12-03 19:55:12 UTC  CROP  P03 P03_c01.jpg scan_box=1052,116,1212,197 size=700x354
2026-12-03 19:55:13 UTC  CROP  P08 P08_c01.jpg scan_box=1092,897,1304,966 size=700x228
2026-12-03 19:55:13 UTC  CROP  P10 P10_c01.jpg scan_box=551,1347,1097,1472 size=700x160
2026-12-03 19:55:13 UTC  CROP  P13 P13_c01.jpg scan_box=618,2277,852,2358 size=700x242
2026-12-03 19:56:29 UTC  READINGS  places=6 letters=6 seen_sha256=e00b0b4187cf9151d2e44207369e8a29429772f4618724cb9b68bded3ff85824
2026-12-03 19:57:35 UTC  CROP  X01 X01_c01.jpg scan_box=425,862,510,926 size=700x527 on=G03
2026-12-03 19:57:35 UTC  CROP  X02 X02_c01.jpg scan_box=950,1009,1174,1100 size=700x284 on=G03
2026-12-03 19:58:28 UTC  APPLY  places=6 changed=6 page_sha256=b457e6af7b217a5a0c8850f0c8c51fee6176f8b1b6730a93f12a434a29ce24eb answers_sha256=03523faa723c90daab2e7e3766088dea8123a78339d4c5c94494e2c15ec91990 unknown_commands=0
2026-12-03 19:58:28 UTC  DONE  all conditions hold
2026-12-03 20:12:42 UTC  DONE  all conditions hold
```
