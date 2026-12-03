# How the run worked: Q157x1_19_157-1_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_19_157-1_096

Page: cote 157-1, scan 96. Written by tools/done.py from out/progress.log, 2026-12-03 18:35:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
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
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:29:56 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=11
2026-12-03 18:30:35 UTC  CROP  P04 P04_c01.jpg scan_box=933,590,1171,676 size=700x253
2026-12-03 18:30:36 UTC  CROP  P05 P05_c01.jpg scan_box=1218,566,1427,658 size=700x308
2026-12-03 18:30:36 UTC  CROP  P06 P06_c01.jpg scan_box=497,1052,627,1130 size=700x420
2026-12-03 18:30:36 UTC  CROP  P07 P07_c01.jpg scan_box=631,1034,909,1139 size=700x264
2026-12-03 18:30:36 UTC  CROP  P09 P09_c01.jpg scan_box=709,1433,845,1533 size=700x515
2026-12-03 18:30:36 UTC  CROP  P10 P10_c01.jpg scan_box=550,1582,694,1649 size=700x326
2026-12-03 18:30:36 UTC  CROP  P11 P11_c01.jpg scan_box=744,1638,1229,1918 size=700x404
2026-12-03 18:30:36 UTC  CROP  P11 P11_c02.jpg scan_box=948,1641,1067,1717 size=700x447
2026-12-03 18:30:37 UTC  CROP  P11 P11_c03.jpg scan_box=752,1826,899,1913 size=700x414
2026-12-03 18:32:19 UTC  READINGS  places=7 letters=7 seen_sha256=fe94b37ec513f0994eea6d14edb9360cd66c4dc4d7b48d3da2ae6fe4fcf7d79a
2026-12-03 18:33:52 UTC  CROP  X01 X01_c01.jpg scan_box=953,1426,1137,1519 size=700x354 on=G04
2026-12-03 18:35:04 UTC  APPLY  places=7 changed=7 page_sha256=37fed5b00f93aa83fb29183ff4adce4ee7ef4c121fb2b56d5c5ded69c9b04f4f answers_sha256=343880166b5add7f89f5db12f68ce59afa366d950f842f22e5ad2a62f06b16f9 unknown_commands=0
2026-12-03 18:35:05 UTC  DONE  all conditions hold
2026-12-03 18:35:36 UTC  DONE  all conditions hold
```
