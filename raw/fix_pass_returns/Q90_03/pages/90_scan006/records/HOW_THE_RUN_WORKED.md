# How the run worked: Q90_03_90_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_03_90_006

Page: cote 90, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:36 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=17
2026-12-02 12:26:25 UTC  CROP  P04 P04_c01.jpg scan_box=847,358,926,428 size=700x620
2026-12-02 12:26:25 UTC  CROP  P05 P05_c01.jpg scan_box=1139,349,1349,436 size=700x290
2026-12-02 12:26:25 UTC  CROP  P07 P07_c01.jpg scan_box=1278,448,1470,526 size=700x284
2026-12-02 12:26:26 UTC  CROP  P09 P09_c01.jpg scan_box=564,574,805,652 size=700x227
2026-12-02 12:26:26 UTC  CROP  P11 P11_c01.jpg scan_box=1143,541,1458,628 size=700x193
2026-12-02 12:26:26 UTC  CROP  P12 P12_c01.jpg scan_box=417,701,529,758 size=700x356
2026-12-02 12:26:26 UTC  CROP  P14 P14_c01.jpg scan_box=289,924,355,990 size=700x700
2026-12-02 12:26:27 UTC  CROP  P15 P15_c01.jpg scan_box=799,911,910,970 size=700x372
2026-12-02 12:26:27 UTC  CROP  P16 P16_c01.jpg scan_box=301,1015,601,1070 size=700x128
2026-12-02 12:26:27 UTC  CROP  P17 P17_c01.jpg scan_box=520,1097,754,1168 size=700x212
2026-12-02 12:26:27 UTC  CROP  X01 X01_c01.jpg scan_box=637,374,790,448 size=700x339 on=G02
2026-12-02 12:27:10 UTC  READINGS  places=12 letters=24 seen_sha256=7ca11422774e61e005acc9f24a0ffe67813a542d0891af73ccc61c3a80932996
2026-12-02 12:28:12 UTC  CROP  X02 X02_c01.jpg scan_box=404,599,530,669 size=700x389 on=G02
2026-12-02 12:28:12 UTC  CROP  P07 P07_c02.jpg scan_box=1473,455,1614,526 size=700x352
2026-12-02 12:28:40 UTC  CROP  P09 P09_c02.jpg scan_box=578,573,936,651 size=700x153
2026-12-02 12:29:45 UTC  APPLY  places=12 changed=7 page_sha256=1f052e7ae84595c76dc5de8d852296b12bea99168e7bd27b365d9350afab6232 answers_sha256=737c5eedc1963d4e6898ce9bc9e3c58b4285ea2e3e5b83a29e761cb238e1e71e unknown_commands=0
2026-12-02 12:29:45 UTC  DONE  all conditions hold
2026-12-02 12:57:55 UTC  DONE  all conditions hold
```
