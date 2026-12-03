# How the run worked: Q157x5_94_157-5_470

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_94_157-5_470

Page: cote 157-5, scan 470. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:01 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=17
2026-12-03 16:07:31 UTC  CROP  P01 P01_c01.jpg scan_box=292,55,558,170 size=700x303
2026-12-03 16:07:31 UTC  CROP  P02 P02_c01.jpg scan_box=712,45,1093,124 size=700x145
2026-12-03 16:07:32 UTC  CROP  P02 P02_c02.jpg scan_box=753,107,1306,163 size=700x71
2026-12-03 16:07:32 UTC  CROP  P04 P04_c01.jpg scan_box=1275,398,1640,513 size=700x221
2026-12-03 16:07:32 UTC  CROP  P06 P06_c01.jpg scan_box=1171,480,1313,635 size=641x700
2026-12-03 16:07:32 UTC  CROP  P08 P08_c01.jpg scan_box=1020,818,1226,909 size=700x309
2026-12-03 16:07:33 UTC  CROP  P09 P09_c01.jpg scan_box=437,916,883,1035 size=700x187
2026-12-03 16:07:33 UTC  CROP  P13 P13_c01.jpg scan_box=518,1535,789,1702 size=700x431
2026-12-03 16:07:33 UTC  CROP  P13 P13_c02.jpg scan_box=1004,1518,1427,1742 size=700x371
2026-12-03 16:07:33 UTC  CROP  P17 P17_c01.jpg scan_box=252,2163,479,2252 size=700x274
2026-12-03 16:08:34 UTC  READINGS  places=8 letters=8 seen_sha256=a1e7e2811694f862890dd3f4ef810b52ff30a9c7f50a770be7eda0cd7443e187
2026-12-03 16:12:06 UTC  APPLY  places=8 changed=7 page_sha256=a10974a082dc406f3218bb3efd26f0896a0b2cc5a8c0204e9cabc50dbe347c4b answers_sha256=74adb7e8c0d0e5d7c6bc3428b692a6ca854640e02797e7aef26c09e38ecc4764 unknown_commands=0
2026-12-03 16:12:07 UTC  DONE  all conditions hold
```
