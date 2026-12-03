# How the run worked: Q157x3_32_157-3_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_32_157-3_158

Page: cote 157-3, scan 158. Written by tools/done.py from out/progress.log, 2026-12-03 15:36:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:54 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=27
2026-12-03 15:33:31 UTC  CROP  P01 P01_c01.jpg scan_box=196,300,280,367 size=700x558
2026-12-03 15:33:31 UTC  CROP  P03 P03_c01.jpg scan_box=781,452,885,526 size=700x498
2026-12-03 15:33:32 UTC  CROP  P05 P05_c01.jpg scan_box=1209,366,1664,488 size=700x188 on=G02
2026-12-03 15:33:33 UTC  CROP  P15 P15_c01.jpg scan_box=1197,880,1550,1001 size=700x240
2026-12-03 15:33:33 UTC  CROP  P17 P17_c01.jpg scan_box=818,1107,1620,1233 size=700x110
2026-12-03 15:33:34 UTC  CROP  P21 P21_c01.jpg scan_box=726,1692,966,1770 size=700x228
2026-12-03 15:33:34 UTC  CROP  P22 P22_c01.jpg scan_box=1338,1712,1509,1825 size=700x463
2026-12-03 15:33:35 UTC  CROP  P23 P23_c01.jpg scan_box=1110,1788,1590,1877 size=700x130
2026-12-03 15:33:36 UTC  CROP  P25 P25_c01.jpg scan_box=1462,1842,1629,1919 size=700x323
2026-12-03 15:33:36 UTC  CROP  P26 P26_c01.jpg scan_box=647,1958,830,2048 size=700x344
2026-12-03 15:34:29 UTC  READINGS  places=10 letters=10 seen_sha256=18394efe2ace556a599f7c0709f1902cbddf71ec31d858eec3d72a0842a44135
2026-12-03 15:35:29 UTC  CROP  P05 P05_c02.jpg scan_box=1500,347,1591,405 size=700x446
2026-12-03 15:35:31 UTC  CROP  X01 X01_c01.jpg scan_box=834,1642,1023,1693 size=700x189 on=G03
2026-12-03 15:36:46 UTC  APPLY  places=10 changed=6 page_sha256=22d7fbfdff3815f7c5c9a8328f26cc302a7e67680ab5d44953b7c621258ec64d answers_sha256=e2f4f2b33a98fcb6690fe783a09962ee7ce6ed0306531f09dfa73c2b425abd2c unknown_commands=0
2026-12-03 15:36:47 UTC  DONE  all conditions hold
```
