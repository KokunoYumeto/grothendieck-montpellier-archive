# How the run worked: Q157x2_58_157-2_289

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_58_157-2_289

Page: cote 157-2, scan 289. Written by tools/done.py from out/progress.log, 2026-12-03 17:07:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:04:52 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=4
2026-12-03 17:05:20 UTC  CROP  P02 P02_c01.jpg scan_box=640,496,761,616 size=700x694
2026-12-03 17:05:20 UTC  CROP  P02 P02_c02.jpg scan_box=1113,535,1244,658 size=700x657
2026-12-03 17:05:20 UTC  CROP  P03 P03_c01.jpg scan_box=518,1860,624,1922 size=700x409
2026-12-03 17:05:21 UTC  CROP  P04 P04_c01.jpg scan_box=837,2157,1011,2229 size=700x290
2026-12-03 17:06:07 UTC  READINGS  places=3 letters=3 seen_sha256=43d77251bf7f0f43ab6bc93e2615f9b908348376cd7bf119e4fb79ab3f140cca
2026-12-03 17:07:06 UTC  CROP  X01 X01_c01.jpg scan_box=1035,2208,1261,2285 size=700x238 on=G04
2026-12-03 17:07:36 UTC  APPLY  places=3 changed=2 page_sha256=883ba057d191e808f7d57f722a2e638d8b95073c70c2e55068e2bd3da608fe9c answers_sha256=73447113ea48427dc558585de7d2cab84f0e32d898eb977ef1a5845735d5c9ba unknown_commands=0
2026-12-03 17:07:36 UTC  DONE  all conditions hold
```
