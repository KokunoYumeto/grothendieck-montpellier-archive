# How the run worked: Q157x5_54_157-5_272

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_54_157-5_272

Page: cote 157-5, scan 272. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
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
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:15:48 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=9
2026-12-03 20:15:58 UTC  CROP  P01 P01_c01.jpg scan_box=725,42,1046,113 size=700x155
2026-12-03 20:15:59 UTC  CROP  P04 P04_c01.jpg scan_box=191,254,363,383 size=700x525
2026-12-03 20:15:59 UTC  CROP  P05 P05_c01.jpg scan_box=809,801,1079,880 size=700x205
2026-12-03 20:15:59 UTC  CROP  P07 P07_c01.jpg scan_box=985,1341,1167,1453 size=700x431
2026-12-03 20:15:59 UTC  CROP  P07 P07_c02.jpg scan_box=1020,1456,1621,1647 size=700x222
2026-12-03 20:15:59 UTC  CROP  P09 P09_c01.jpg scan_box=550,1991,1143,2165 size=700x205
2026-12-03 20:15:59 UTC  CROP  P09 P09_c02.jpg scan_box=1093,1930,1670,2123 size=700x234
2026-12-03 20:15:59 UTC  CROP  P10 P10_c01.jpg scan_box=16,152,204,880 size=181x700 on=page.jpg
2026-12-03 20:16:12 UTC  READINGS  places=5 letters=5 seen_sha256=f4845c8689cb2423cc93525c5ca787f0cacb4230ad5c0359e1927f1e8baad7d7
2026-12-03 20:16:35 UTC  APPLY  places=5 changed=3 page_sha256=91e821df050989d0e081d171aae725398f88da1472c37613ea4a4eab1e61bf82 answers_sha256=81cc5e0b6f2ffa6a52fee268f46d7427953e3ffa2799b6fdebb4c642bcac209f unknown_commands=0
2026-12-03 20:16:35 UTC  DONE  all conditions hold
2026-12-03 20:18:39 UTC  DONE  all conditions hold
```
