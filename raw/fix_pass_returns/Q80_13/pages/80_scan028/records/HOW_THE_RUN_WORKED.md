# How the run worked: Q80_13_80_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_13_80_028

Page: cote 80, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:18:35 UTC  PLACES  places=2 pictures=5 his=0 placed_by_map=27
2026-12-03 18:18:57 UTC  CROP  P25 P25_c01.jpg scan_box=687,1686,887,1727 size=700x144 on=G04
2026-12-03 18:18:57 UTC  CROP  P27 P27_c01.jpg scan_box=968,1868,1256,2008 size=700x340 on=page.jpg
2026-12-03 18:19:16 UTC  READINGS  places=2 letters=2 seen_sha256=2ecb52fa60c8d9be57c2436283309effd74cd58283525e72b9bf72351dcb0aa7
2026-12-03 18:19:39 UTC  CROP  X01 X01_c01.jpg scan_box=59,215,530,406 size=700x284 on=page.jpg
2026-12-03 18:19:54 UTC  APPLY  places=2 changed=1 page_sha256=0f5db18d7e18229989f2d207a32e19e5ca936b7f35cb65b1ab0192a634c141cd answers_sha256=01d30ebd2e4e9764a9d7c149e9c538bce28bccd33f8f45760581d6d7957fcac4 unknown_commands=0
2026-12-03 18:19:54 UTC  DONE  all conditions hold
2026-12-03 18:24:25 UTC  DONE  all conditions hold
```
