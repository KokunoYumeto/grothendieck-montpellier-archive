# How the run worked: Q64_17_64_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_17_64_036

Page: cote 64, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:47 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=9
2026-12-03 15:49:08 UTC  CROP  P01 P01_c01.jpg scan_box=479,31,824,137 size=700x215
2026-12-03 15:49:08 UTC  CROP  P01 P01_c02.jpg scan_box=1425,48,1677,164 size=700x322
2026-12-03 15:49:08 UTC  CROP  P02 P02_c01.jpg scan_box=844,977,1076,1109 size=700x398
2026-12-03 15:49:09 UTC  CROP  P03 P03_c01.jpg scan_box=603,1445,985,1649 size=700x374
2026-12-03 15:49:09 UTC  CROP  P03 P03_c02.jpg scan_box=977,1125,1382,1498 size=700x645
2026-12-03 15:49:09 UTC  CROP  P04 P04_c01.jpg scan_box=208,1685,318,1764 size=700x503
2026-12-03 15:49:09 UTC  CROP  P06 P06_c01.jpg scan_box=427,1931,917,2068 size=700x196
2026-12-03 15:49:10 UTC  CROP  P07 P07_c01.jpg scan_box=683,2005,799,2153 size=549x700
2026-12-03 15:49:10 UTC  CROP  P11 P11_c01.jpg scan_box=1239,2005,1629,2126 size=700x217 on=G04
2026-12-03 15:50:05 UTC  CROP  P01 P01_c03.jpg scan_box=560,455,975,600 size=700x245
2026-12-03 15:51:25 UTC  READINGS  places=7 letters=14 seen_sha256=151462ef74be1ed5f8e8f0ffd1bd45d7dc83b1a4d6898a145a77cd009a01dd8a
2026-12-03 15:54:15 UTC  CROP  X01 X01_c01.jpg scan_box=99,1587,325,1678 size=700x282 on=G04
2026-12-03 15:57:17 UTC  APPLY  places=7 changed=7 page_sha256=a8e0aec361feb0a319b365d8fba57ca375bbeafec1df92e0dca0652df06301f3 answers_sha256=094928dc0ccb3e7a3668741ff9b5b2142913f7bf2c8411c9ce4de541e3e62eed unknown_commands=0
2026-12-03 15:57:17 UTC  DONE  all conditions hold
2026-12-03 16:04:10 UTC  DONE  all conditions hold
```
