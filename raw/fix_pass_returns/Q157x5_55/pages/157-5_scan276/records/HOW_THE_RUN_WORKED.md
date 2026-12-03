# How the run worked: Q157x5_55_157-5_276

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_55_157-5_276

Page: cote 157-5, scan 276. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:54 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=6
2026-12-03 20:14:01 UTC  CROP  P02 P02_c01.jpg scan_box=794,238,1172,340 size=700x189
2026-12-03 20:14:01 UTC  CROP  P03 P03_c01.jpg scan_box=395,713,631,821 size=700x320
2026-12-03 20:14:01 UTC  CROP  P04 P04_c01.jpg scan_box=1087,1118,1429,1254 size=700x278
2026-12-03 20:14:02 UTC  CROP  P05 P05_c01.jpg scan_box=918,1429,1595,1585 size=700x161
2026-12-03 20:14:02 UTC  CROP  P02 P02_c02.jpg scan_box=896,155,1055,248 size=700x409
2026-12-03 20:14:10 UTC  CROP  P02 P02_c03.jpg scan_box=1298,15,1674,184 size=700x315 on=page.jpg
2026-12-03 20:14:10 UTC  READINGS  places=4 letters=4 seen_sha256=723231e866ea59504015f8d061066831f56306c5d62adfd1bd6a5d1f9b15617e
2026-12-03 20:14:28 UTC  APPLY  places=4 changed=4 page_sha256=97bdc75e34d469c93fd0134911b2f31c081a87501cafe75d826d063bbb8cc7a7 answers_sha256=cbe8a9b2d7c3ca6bdec1f8305418546765ed7f199e0c9bd4b8a2a3afaac482d3 unknown_commands=0
2026-12-03 20:14:28 UTC  DONE  all conditions hold
2026-12-03 20:18:49 UTC  DONE  all conditions hold
```
