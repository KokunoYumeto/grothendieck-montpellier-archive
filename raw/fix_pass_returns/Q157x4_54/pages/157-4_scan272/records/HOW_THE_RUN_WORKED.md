# How the run worked: Q157x4_54_157-4_272

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_54_157-4_272

Page: cote 157-4, scan 272. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:16 UTC  PLACES  places=3 pictures=6 his=0 placed_by_map=6
2026-12-03 15:31:42 UTC  CROP  P01 P01_c01.jpg scan_box=612,259,763,350 size=700x422
2026-12-03 15:31:42 UTC  CROP  P03 P03_c01.jpg scan_box=1061,1067,1201,1130 size=700x315
2026-12-03 15:31:42 UTC  CROP  P06 P06_c01.jpg scan_box=242,1957,611,2048 size=700x173
2026-12-03 15:32:09 UTC  CROP  P03 P03_c02.jpg scan_box=1108,1167,1372,1220 size=700x141
2026-12-03 15:32:09 UTC  CROP  P04 P04_c01.jpg scan_box=1364,1641,1598,1714 size=700x218
2026-12-03 15:32:39 UTC  READINGS  places=3 letters=3 seen_sha256=0c50bff71dd060704e7b364d64f2a5030e40628ebb3054324b017a7feffe7998
2026-12-03 15:33:06 UTC  CROP  P01 P01_c02.jpg scan_box=879,364,1042,411 size=700x202
2026-12-03 15:33:06 UTC  CROP  P06 P06_c02.jpg scan_box=656,1990,875,2042 size=700x166
2026-12-03 15:34:16 UTC  APPLY  places=3 changed=3 page_sha256=83015a9f5899172cc7c297317aa691a66a96e38c9003aee972d0704dc644b83e answers_sha256=2a246b61d150697e345eff4dbd28e6255e4800ac1fbc05c1c6359e8418208b0c unknown_commands=0
2026-12-03 15:34:16 UTC  DONE  all conditions hold
```
