# How the run worked: Q157x1_26_157-1_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_26_157-1_132

Page: cote 157-1, scan 132. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:38 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=2
2026-12-03 15:14:02 UTC  CROP  P01 P01_c01.jpg scan_box=1043,24,1418,151 size=700x237
2026-12-03 15:14:03 UTC  CROP  P01 P01_c02.jpg scan_box=1270,26,1413,123 size=700x475
2026-12-03 15:14:03 UTC  CROP  X01 X01_c01.jpg scan_box=1458,44,1487,275 size=88x700 on=G01
2026-12-03 15:14:18 UTC  READINGS  places=1 letters=1 seen_sha256=53f070bcd27aee9a770af3497fed632ebcc1236db7ebe07cf93b65d897818e45
2026-12-03 15:14:30 UTC  APPLY  places=1 changed=1 page_sha256=c5a6489c88db7ace035d805971878e521a15bc0eadc39685596c95978156113c answers_sha256=1922b3c50e56b4a7cc11e2e888c051ec8557eac921b42df8d54d088286a2b0b0 unknown_commands=0
2026-12-03 15:14:30 UTC  DONE  all conditions hold
2026-12-03 15:20:46 UTC  DONE  all conditions hold
```
