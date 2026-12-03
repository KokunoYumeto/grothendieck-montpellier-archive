# How the run worked: Q157x1_01_157-1_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_01_157-1_003

Page: cote 157-1, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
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
2026-12-03 15:45:49 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=2
2026-12-03 15:46:01 UTC  CROP  P02 P02_c01.jpg scan_box=551,46,686,101 size=700x285
2026-12-03 15:46:01 UTC  CROP  P01 P01_c01.jpg scan_box=95,14,166,114 size=497x700 on=page.jpg
2026-12-03 15:46:15 UTC  READINGS  places=1 letters=1 seen_sha256=cdd2f54560261b87a15899c792c37ff9cbddbb2aa6ae2485202440e44273cdb2
2026-12-03 15:46:34 UTC  APPLY  places=1 changed=1 page_sha256=7462a9c40da3cd8cbe20af0601fc3d1c3789a85201d561274185260e2cd3605b answers_sha256=ad26483e2b0cb0c22f933f1a62d3dacd96bd95a3ff4ffa9735d451179a34e667 unknown_commands=0
2026-12-03 15:46:34 UTC  DONE  all conditions hold
```
