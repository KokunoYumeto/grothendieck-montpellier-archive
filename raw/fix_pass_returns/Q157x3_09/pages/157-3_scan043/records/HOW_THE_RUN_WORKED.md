# How the run worked: Q157x3_09_157-3_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_09_157-3_043

Page: cote 157-3, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 20:13:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:09:17 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=14
2026-12-03 20:09:28 UTC  CROP  P01 P01_c01.jpg scan_box=345,96,488,185 size=700x436
2026-12-03 20:09:28 UTC  CROP  P02 P02_c01.jpg scan_box=1215,148,1373,250 size=700x452
2026-12-03 20:09:28 UTC  CROP  P04 P04_c01.jpg scan_box=572,465,970,605 size=700x246
2026-12-03 20:09:29 UTC  CROP  P04 P04_c02.jpg scan_box=956,454,1316,606 size=700x296
2026-12-03 20:09:29 UTC  CROP  P05 P05_c01.jpg scan_box=1424,565,1618,790 size=604x700
2026-12-03 20:09:29 UTC  CROP  P08 P08_c01.jpg scan_box=807,1147,987,1257 size=700x428
2026-12-03 20:09:29 UTC  CROP  P10 P10_c01.jpg scan_box=424,1702,557,1810 size=700x568
2026-12-03 20:09:29 UTC  CROP  P11 P11_c01.jpg scan_box=478,1892,726,2010 size=700x333
2026-12-03 20:09:29 UTC  CROP  P11 P11_c02.jpg scan_box=724,1859,1202,1991 size=700x193
2026-12-03 20:09:29 UTC  CROP  P09 P09_c01.jpg scan_box=529,1554,1113,1683 size=700x155
2026-12-03 20:09:29 UTC  CROP  X01 X01_c01.jpg scan_box=850,2037,1080,2139 size=700x310 on=G04
2026-12-03 20:09:44 UTC  READINGS  places=7 letters=7 seen_sha256=0159d29d1029c8eaa45ef0a95852278614e7eaec90589eb716195b0af98b104e
2026-12-03 20:10:10 UTC  APPLY  places=7 changed=7 page_sha256=600a7f1b989d012729fb95bc485dd0d33e5ca4f18dba8d2cbb481155af60b59d answers_sha256=aae1f106292c4084f3018d91611e9bb0148a1ba17f84ed79f2d0feb4e2072264 unknown_commands=0
2026-12-03 20:10:10 UTC  DONE  all conditions hold
2026-12-03 20:10:21 UTC  DONE  all conditions hold
2026-12-03 20:13:59 UTC  DONE  all conditions hold
```
