# How the run worked: Q157x3_21_157-3_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_21_157-3_103

Page: cote 157-3, scan 103. Written by tools/done.py from out/progress.log, 2026-12-03 17:11:01 UTC.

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
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:01:23 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=13
2026-12-03 17:03:16 UTC  CROP  P01 P01_c01.jpg scan_box=971,55,1053,131 size=700x649
2026-12-03 17:03:17 UTC  CROP  P02 P02_c01.jpg scan_box=1261,102,1628,201 size=700x189
2026-12-03 17:03:17 UTC  CROP  P05 P05_c01.jpg scan_box=1039,375,1327,472 size=700x236
2026-12-03 17:03:17 UTC  CROP  P07 P07_c01.jpg scan_box=699,536,888,629 size=700x344
2026-12-03 17:03:18 UTC  CROP  P10 P10_c01.jpg scan_box=1056,958,1160,1054 size=700x646
2026-12-03 17:03:18 UTC  CROP  P13 P13_c01.jpg scan_box=628,1471,1257,1593 size=700x136
2026-12-03 17:03:18 UTC  CROP  P14 P14_c01.jpg scan_box=11,999,291,1553 size=354x700 on=page.jpg
2026-12-03 17:03:18 UTC  CROP  P14 P14_c02.jpg scan_box=11,489,275,1028 size=343x700 on=page.jpg
2026-12-03 17:03:19 UTC  CROP  P14 P14_c03.jpg scan_box=11,0,263,522 size=338x700 on=page.jpg
2026-12-03 17:03:19 UTC  CROP  P15 P15_c01.jpg scan_box=11,1648,203,2139 size=274x700 on=page.jpg
2026-12-03 17:05:41 UTC  READINGS  places=8 letters=8 seen_sha256=81101595656d1fc3cad736a707f0f190dce0d55d72593350d3ac140ae50aa1d2
2026-12-03 17:08:45 UTC  CROP  X01 X01_c01.jpg scan_box=1039,352,1332,484 size=700x315 on=G01
2026-12-03 17:11:01 UTC  APPLY  places=8 changed=7 page_sha256=6ef163857a574689550f110fde0453aa9a357b9a84ab18695b40e21ad29d601f answers_sha256=57a8df44ccbabf8a76f92febf060472339e1c8de5a531b6cf4e05089a160bd91 unknown_commands=0
2026-12-03 17:11:01 UTC  DONE  all conditions hold
```
