# How the run worked: R83_01_83_027

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R83_01_83_027

Page: cote 83, scan 27. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:11 UTC.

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
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:49:16 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-01 17:50:05 UTC  CROP  P01 P01_c01.jpg scan_box=764,986,1051,1084 size=700x239
2026-12-01 17:50:06 UTC  CROP  P01 P01_c02.jpg scan_box=17,1432,420,1795 size=700x631
2026-12-01 17:50:06 UTC  CROP  P02 P02_c01.jpg scan_box=6,242,447,604 size=700x575 on=G01
2026-12-01 17:50:08 UTC  CROP  P02 P02_c02.jpg scan_box=1199,17,1657,235 size=700x333 on=G01
2026-12-01 17:50:30 UTC  READINGS  places=2 letters=4 seen_sha256=23ba85fa6d790151efb8fbc7247cd1329e60a5253812b1396efa1b91e758a06b
2026-12-01 17:51:14 UTC  APPLY-STOPPED  rows P01 and P02 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 17:51:39 UTC  APPLY  places=2 changed=2 page_sha256=9d8414ea3094b2fe8bdeebe75adb7db12aa6037dfaee1ef8daf952f23e390e2c answers_sha256=6b0fff0ec6c0ef725c2e126327e395c3a9d6374907b9072dbbebf17e65322d17 unknown_commands=0
2026-12-01 17:51:39 UTC  DONE  all conditions hold
2026-12-01 18:03:01 UTC  APPLY  places=2 changed=2 page_sha256=ecf1862a36db41d9c9fb4a0794e3625ed3743a6b3b3ad311f7db0a8503c27fa3 answers_sha256=6b0fff0ec6c0ef725c2e126327e395c3a9d6374907b9072dbbebf17e65322d17 unknown_commands=0
2026-12-01 18:03:01 UTC  DONE  all conditions hold
2026-12-01 18:04:04 UTC  DONE  all conditions hold
2026-12-01 18:05:11 UTC  DONE  all conditions hold
```
