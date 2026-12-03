# How the run worked: Q161x6_04_161-6_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_04_161-6_023

Page: cote 161-6, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 08:48:22 UTC.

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
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:42:01 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-03 08:43:44 UTC  CROP  P01 P01_c01.jpg scan_box=61,2145,937,2387 size=700x193 on=G01
2026-12-03 08:43:44 UTC  CROP  P01 P01_c02.jpg scan_box=746,1494,1304,1729 size=700x295 on=G01
2026-12-03 08:43:44 UTC  CROP  P01 P01_c03.jpg scan_box=980,602,1482,704 size=700x142 on=G01
2026-12-03 08:43:45 UTC  CROP  P02 P02_c01.jpg scan_box=1419,2042,1721,2269 size=700x526 on=G01
2026-12-03 08:44:56 UTC  READINGS  places=2 letters=4 seen_sha256=3722791f0f5c66d8021b89176734b2147394decd58f2ec43faaae52f838aa28e
2026-12-03 08:47:34 UTC  APPLY-STOPPED  rows P01 and P02 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:48:22 UTC  APPLY  places=2 changed=1 page_sha256=a4f59ddfd3871bdf12a34a4bf81f2db160696f2a5c4389123b1c1fcec32f205e answers_sha256=27c28866f88763f9246b8f414c62578d2ad87c36ff6e179269259ffb9299dd9d unknown_commands=0
2026-12-03 08:48:22 UTC  DONE  all conditions hold
```
