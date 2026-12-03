# How the run worked: Q157x1_24_157-1_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_24_157-1_117

Page: cote 157-1, scan 117. Written by tools/done.py from out/progress.log, 2026-12-03 20:39:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:36:27 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=8
2026-12-03 20:37:09 UTC  CROP  P01 P01_c01.jpg scan_box=756,89,834,161 size=700x646
2026-12-03 20:37:09 UTC  CROP  P02 P02_c01.jpg scan_box=242,827,712,915 size=700x131
2026-12-03 20:37:10 UTC  CROP  P03 P03_c01.jpg scan_box=1106,861,1285,942 size=700x317
2026-12-03 20:37:10 UTC  CROP  P05 P05_c01.jpg scan_box=1221,941,1430,1011 size=700x234
2026-12-03 20:37:10 UTC  CROP  P06 P06_c01.jpg scan_box=521,1791,779,1868 size=700x209
2026-12-03 20:37:10 UTC  CROP  P08 P08_c01.jpg scan_box=845,2088,961,2153 size=700x392
2026-12-03 20:38:16 UTC  READINGS  places=5 letters=5 seen_sha256=1b5919a50be7f261ce06472602356c656e125d97ceca50f3d982bb812ecec974
2026-12-03 20:39:01 UTC  CROP  X01 X01_c01.jpg scan_box=1224,938,1433,1013 size=700x251 on=G02
2026-12-03 20:39:01 UTC  CROP  X02 X02_c01.jpg scan_box=1093,2059,1262,2133 size=700x307 on=G03
2026-12-03 20:39:52 UTC  APPLY  places=5 changed=7 page_sha256=709e000af88d51ba3a41f7d1f2aaaa4d558e16aa87faf349b8dbe93ead585503 answers_sha256=1e7d5d0a9db0e9b9001dc35f16285472391e76368de3210f607dfbf8ca2430e8 unknown_commands=0
2026-12-03 20:39:52 UTC  DONE  all conditions hold
```
