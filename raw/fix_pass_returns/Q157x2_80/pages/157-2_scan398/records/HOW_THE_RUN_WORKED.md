# How the run worked: Q157x2_80_157-2_398

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_80_157-2_398

Page: cote 157-2, scan 398. Written by tools/done.py from out/progress.log, 2026-12-03 17:01:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:56:16 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=9
2026-12-03 16:57:00 UTC  CROP  P01 P01_c01.jpg scan_box=1179,66,1350,143 size=700x315
2026-12-03 16:57:01 UTC  CROP  P02 P02_c01.jpg scan_box=450,187,890,284 size=700x154
2026-12-03 16:57:02 UTC  CROP  P04 P04_c01.jpg scan_box=710,746,844,838 size=700x481
2026-12-03 16:57:02 UTC  CROP  P05 P05_c01.jpg scan_box=1416,1117,1613,1251 size=700x476
2026-12-03 16:57:03 UTC  CROP  P06 P06_c01.jpg scan_box=488,1255,748,1370 size=700x310
2026-12-03 16:57:03 UTC  CROP  P09 P09_c01.jpg scan_box=627,2221,947,2313 size=700x201
2026-12-03 16:58:18 UTC  READINGS  places=6 letters=6 seen_sha256=51b896615e86ec18c0a773ca7417e93406b6d2c0ae18bb1b571c44eccb082cc7
2026-12-03 16:59:13 UTC  CROP  P09 P09_c02.jpg scan_box=715,2224,831,2293 size=700x416
2026-12-03 16:59:13 UTC  CROP  X01 X01_c01.jpg scan_box=993,1544,1102,1648 size=700x668 on=G03
2026-12-03 17:01:17 UTC  APPLY  places=6 changed=6 page_sha256=453582006ee445313a9f632a912b2fa8fa0a5adfdb7d24e06a9e8c3f7c2bcc7a answers_sha256=ab66f69366f9da0937bdd63525c4149da9552b3355270b1d3c3bd91210b4cdbe unknown_commands=0
2026-12-03 17:01:17 UTC  DONE  all conditions hold
```
