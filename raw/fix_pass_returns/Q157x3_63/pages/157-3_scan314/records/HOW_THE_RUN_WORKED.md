# How the run worked: Q157x3_63_157-3_314

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_63_157-3_314

Page: cote 157-3, scan 314. Written by tools/done.py from out/progress.log, 2026-12-03 18:22:11 UTC.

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
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:51 UTC  PLACES  places=2 pictures=3 his=0 placed_by_map=8
2026-12-03 18:20:59 UTC  CROP  P03 P03_c01.jpg scan_box=1382,163,1582,234 size=700x248
2026-12-03 18:20:59 UTC  CROP  P05 P05_c01.jpg scan_box=507,473,819,674 size=700x451
2026-12-03 18:20:59 UTC  CROP  P05 P05_c02.jpg scan_box=713,636,1206,764 size=700x182
2026-12-03 18:21:00 UTC  CROP  P05 P05_c03.jpg scan_box=691,740,1102,945 size=700x349
2026-12-03 18:21:27 UTC  READINGS  places=2 letters=2 seen_sha256=84b7199a68298795df34869f3833eea55e467cc052192caa992fb9e47ae50881
2026-12-03 18:22:11 UTC  APPLY  places=2 changed=2 page_sha256=94dbff71bce8aa6ba43ebda50499c17bafffdd209ffb7baaf94821170a0721f6 answers_sha256=6e31856f9df9d3c143796d2598c835912cd558f34c6793d17a5eca3dc5051848 unknown_commands=0
2026-12-03 18:22:11 UTC  DONE  all conditions hold
```
