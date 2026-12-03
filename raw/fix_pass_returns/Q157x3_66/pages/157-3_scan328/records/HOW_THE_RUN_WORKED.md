# How the run worked: Q157x3_66_157-3_328

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_66_157-3_328

Page: cote 157-3, scan 328. Written by tools/done.py from out/progress.log, 2026-12-03 17:17:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:00:53 UTC  PLACES  places=1 pictures=11 his=0 placed_by_map=43
2026-12-03 17:01:11 UTC  CROP  P27 P27_c01.jpg scan_box=1152,1512,1279,1553 size=700x226
2026-12-03 17:01:11 UTC  CROP  P23 P23_c01.jpg scan_box=723,1345,772,1379 size=700x486
2026-12-03 17:01:11 UTC  CROP  P30 P30_c01.jpg scan_box=990,1644,1144,1681 size=700x168
2026-12-03 17:01:26 UTC  READINGS  places=1 letters=1 seen_sha256=27d384a197971a644ff6943f8da7cb4d84179da55813424b137a39bc42368e0c
2026-12-03 17:01:55 UTC  APPLY  places=1 changed=0 page_sha256=d0f74203bd816352b1e4501a80a5285d3cb8f870161617622dd0905ea6d44c91 answers_sha256=145a64a5fcd1b071964154649784788dd5bee9a170511e8d19a165273a4540bc unknown_commands=0
2026-12-03 17:01:56 UTC  DONE  all conditions hold
2026-12-03 17:17:46 UTC  DONE  all conditions hold
```
