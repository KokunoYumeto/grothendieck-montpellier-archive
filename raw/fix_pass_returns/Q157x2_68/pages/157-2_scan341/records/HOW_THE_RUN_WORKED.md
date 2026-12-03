# How the run worked: Q157x2_68_157-2_341

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_68_157-2_341

Page: cote 157-2, scan 341. Written by tools/done.py from out/progress.log, 2026-12-03 18:39:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:53 UTC  PLACES  places=2 pictures=4 his=0 placed_by_map=6
2026-12-03 18:26:43 UTC  CROP  P01 P01_c01.jpg scan_box=262,372,929,519 size=700x154
2026-12-03 18:26:43 UTC  CROP  P01 P01_c02.jpg scan_box=501,719,891,897 size=700x319
2026-12-03 18:26:43 UTC  CROP  P01 P01_c03.jpg scan_box=260,1003,649,1133 size=700x234
2026-12-03 18:26:43 UTC  CROP  P01 P01_c04.jpg scan_box=620,1088,1199,1219 size=700x158
2026-12-03 18:26:43 UTC  CROP  P03 P03_c01.jpg scan_box=771,1386,1060,1485 size=700x240
2026-12-03 18:27:23 UTC  READINGS  places=2 letters=2 seen_sha256=13d199bdbf51dfb74af6b85c3b94fdf927f23a368301f2a7e5ae4e95ae0d29b0
2026-12-03 18:29:30 UTC  APPLY  places=2 changed=2 page_sha256=cb5eed497ca91b8f086db3ebeb27d632b325a0d3691ffc1698579965b763e64e answers_sha256=ad571f66e7c2de1f285541065c0a61f9c79aa237edff1ecbcd65a9971667fe87 unknown_commands=0
2026-12-03 18:29:30 UTC  DONE  all conditions hold
2026-12-03 18:39:49 UTC  DONE  all conditions hold
```
