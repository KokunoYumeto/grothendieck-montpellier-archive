# How the run worked: Q157x1_49_157-1_247

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_49_157-1_247

Page: cote 157-1, scan 247. Written by tools/done.py from out/progress.log, 2026-12-03 21:30:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 21:12:45 UTC  PLACES  places=1 pictures=2 his=0 placed_by_map=2
2026-12-03 21:13:01 UTC  CROP  P01 P01_c01.jpg scan_box=689,38,1024,112 size=700x155
2026-12-03 21:13:08 UTC  READINGS  places=1 letters=1 seen_sha256=f425e934c0af16ec03f2b60fa63c1a345bf26364dc2a41e9fa03b245c2972d7b
2026-12-03 21:13:38 UTC  CROP  P01 P01_c02.jpg scan_box=873,56,1025,110 size=700x249
2026-12-03 21:13:55 UTC  APPLY  places=1 changed=1 page_sha256=dc757d3c6e3408fe821ad502fd650ef09618d327bec129f48ff026dc40c9340f answers_sha256=97d93845e6b02d6541ad99082c293ee3c7b2c32540178c6bb12c74f535ea479f unknown_commands=0
2026-12-03 21:13:55 UTC  DONE  all conditions hold
2026-12-03 21:30:13 UTC  DONE  all conditions hold
```
