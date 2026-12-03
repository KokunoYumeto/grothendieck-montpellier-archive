# How the run worked: Q156x1_01_156-1_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_01_156-1_003

Page: cote 156-1, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 19:30:11 UTC.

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
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:06:59 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-03 19:07:29 UTC  CROP  P01 P01_c01.jpg scan_box=730,135,810,217 size=683x700
2026-12-03 19:07:29 UTC  CROP  P01 P01_c02.jpg scan_box=743,1422,1251,1577 size=700x214
2026-12-03 19:07:29 UTC  CROP  P01 P01_c03.jpg scan_box=306,1704,449,1801 size=700x475
2026-12-03 19:07:30 UTC  CROP  P01 P01_c04.jpg scan_box=866,2187,1065,2307 size=700x422
2026-12-03 19:08:00 UTC  READINGS  places=2 letters=3 seen_sha256=f6035e38f688bcf37ec72b71b8374d407f40d43396bd7ba2703541bbfb349d99
2026-12-03 19:09:31 UTC  APPLY-STOPPED  rows P01 and P02 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:09:48 UTC  APPLY  places=2 changed=1 page_sha256=cefddd31040a4a8fb652e7c6f2be48b5ae27c131e56794aa5855099c7be71aac answers_sha256=5efc8b8282ddcf235819bcbb71ec19c5ee31bb1af0f99f84a418eb17d8cbaa66 unknown_commands=0
2026-12-03 19:09:48 UTC  DONE  all conditions hold
2026-12-03 19:26:36 UTC  APPLY  places=2 changed=1 page_sha256=c2b8a68561b2995352b1d47f2a42f6429eff9e58d44c271d280e467aafe4be15 answers_sha256=0807e25f2d9566c71e3f3a69080428d3c666cc0102f08f07cbcdc4921e837846 unknown_commands=0
2026-12-03 19:26:37 UTC  DONE  all conditions hold
2026-12-03 19:30:11 UTC  DONE  all conditions hold
```
