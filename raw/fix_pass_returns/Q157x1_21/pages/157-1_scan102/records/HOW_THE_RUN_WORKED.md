# How the run worked: Q157x1_21_157-1_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_21_157-1_102

Page: cote 157-1, scan 102. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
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
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:39 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=13
2026-12-03 15:42:23 UTC  CROP  P05 P05_c01.jpg scan_box=433,865,760,989 size=700x265
2026-12-03 15:42:23 UTC  CROP  P06 P06_c01.jpg scan_box=649,981,723,1042 size=700x577
2026-12-03 15:42:23 UTC  CROP  P08 P08_c01.jpg scan_box=540,1344,951,1453 size=700x186
2026-12-03 15:42:23 UTC  CROP  P10 P10_c01.jpg scan_box=405,1960,698,2059 size=700x237 on=G04
2026-12-03 15:42:24 UTC  CROP  P11 P11_c01.jpg scan_box=1183,1860,1631,1956 size=700x150 on=G04
2026-12-03 15:42:24 UTC  CROP  P13 P13_c01.jpg scan_box=499,2229,771,2338 size=700x281
2026-12-03 15:42:24 UTC  CROP  P13 P13_c02.jpg scan_box=910,2193,1269,2317 size=700x242
2026-12-03 15:44:25 UTC  READINGS  places=6 letters=6 seen_sha256=0a1d97740b20c82d429c72b29a307dd50ec169017af7f1a16f9e63fda2f3f2d6
2026-12-03 15:47:07 UTC  APPLY  places=6 changed=5 page_sha256=2a6354f215f2e691f1335178da21ae13b277b44476b75260fab1e4d79f0ca4ba answers_sha256=2253ee3effb098f3ad89e84779812a511a881a4c30548e969f5af17df9839582 unknown_commands=0
2026-12-03 15:47:07 UTC  DONE  all conditions hold
```
