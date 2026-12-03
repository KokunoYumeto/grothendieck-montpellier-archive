# How the run worked: Q157x5a_20_157-5_628

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_20_157-5_628

Page: cote 157-5, scan 628. Written by tools/done.py from out/progress.log, 2026-12-03 18:45:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:42:35 UTC  PLACES  places=2 pictures=3 his=0 placed_by_map=20
2026-12-03 18:43:28 UTC  CROP  P11 P11_c01.jpg scan_box=955,1342,1166,1460 size=700x391
2026-12-03 18:43:29 UTC  CROP  P15 P15_c01.jpg scan_box=240,1959,410,2055 size=700x395
2026-12-03 18:43:57 UTC  READINGS  places=2 letters=2 seen_sha256=ed98dc1ce9955a26a60cbf7546717fbedf74c31b37a0fef7acf92a337a65191e
2026-12-03 18:44:40 UTC  CROP  X01 X01_c01.jpg scan_box=1230,1963,1429,2079 size=700x408 on=G03
2026-12-03 18:44:40 UTC  CROP  X02 X02_c01.jpg scan_box=1048,2066,1255,2209 size=700x484 on=G03
2026-12-03 18:45:48 UTC  APPLY  places=2 changed=2 page_sha256=2c0eab60a980b2e2dcc37679b52196b985edcb83fbc385dc7e850144786581a4 answers_sha256=c22ff3b5c147e8e41376b198b9752c9b72de827ec6266758d1da35b0716c1858 unknown_commands=0
2026-12-03 18:45:48 UTC  DONE  all conditions hold
```
