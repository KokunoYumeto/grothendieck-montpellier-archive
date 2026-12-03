# How the run worked: Q157x1_06_157-1_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_06_157-1_031

Page: cote 157-1, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 18:37:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:31:30 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=17
2026-12-03 18:32:32 UTC  CROP  P01 P01_c01.jpg scan_box=231,113,297,169 size=700x594
2026-12-03 18:32:33 UTC  CROP  P05 P05_c01.jpg scan_box=625,308,792,390 size=700x344
2026-12-03 18:32:33 UTC  CROP  P05 P05_c02.jpg scan_box=845,306,944,361 size=700x389
2026-12-03 18:32:34 UTC  CROP  P06 P06_c01.jpg scan_box=733,666,1094,742 size=700x147
2026-12-03 18:32:34 UTC  CROP  P07 P07_c01.jpg scan_box=1355,637,1437,705 size=700x580
2026-12-03 18:32:35 UTC  CROP  P08 P08_c01.jpg scan_box=927,1008,1217,1100 size=700x222
2026-12-03 18:32:35 UTC  CROP  P10 P10_c01.jpg scan_box=241,1308,604,1459 size=700x291
2026-12-03 18:32:35 UTC  CROP  P14 P14_c01.jpg scan_box=485,1841,579,1918 size=700x573
2026-12-03 18:32:36 UTC  CROP  P17 P17_c01.jpg scan_box=503,2208,596,2295 size=700x655
2026-12-03 18:32:36 UTC  CROP  P17 P17_c02.jpg scan_box=665,2179,1367,2279 size=700x100
2026-12-03 18:33:59 UTC  READINGS  places=8 letters=8 seen_sha256=403def9bd0c72bebc8121fa5c7d3f1465943fa26e3656ac81fb9d3fca414e205
2026-12-03 18:35:48 UTC  CROP  X01 X01_c01.jpg scan_box=932,1026,1011,1112 size=643x700 on=G03
2026-12-03 18:37:05 UTC  APPLY  places=8 changed=4 page_sha256=10fe932a7ecd9af19128ff8da3e6d46f40d277e19bc803aabdc9b0d37240e768 answers_sha256=c64150699b478c108f28f2803abbe900bd3f49eaf521021dcdd5db6aaa645f8a unknown_commands=0
2026-12-03 18:37:05 UTC  DONE  all conditions hold
2026-12-03 18:37:44 UTC  DONE  all conditions hold
```
