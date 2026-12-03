# How the run worked: Q157x2_06_157-2_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_06_157-2_031

Page: cote 157-2, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 16:19:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P02 (none (G01 x0.91)).

## The log

```
2026-12-03 16:06:08 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=9
2026-12-03 16:07:16 UTC  CROP  P01 P01_c01.jpg scan_box=1035,85,1421,210 size=700x227
2026-12-03 16:07:16 UTC  CROP  P03 P03_c01.jpg scan_box=773,283,1067,387 size=700x248
2026-12-03 16:07:16 UTC  CROP  P04 P04_c01.jpg scan_box=744,392,848,467 size=700x505
2026-12-03 16:07:17 UTC  CROP  P05 P05_c01.jpg scan_box=978,472,1314,593 size=700x252
2026-12-03 16:07:17 UTC  CROP  P06 P06_c01.jpg scan_box=183,857,482,993 size=700x318 on=page.jpg
2026-12-03 16:07:17 UTC  CROP  P07 P07_c01.jpg scan_box=747,1162,916,1315 size=700x634
2026-12-03 16:07:17 UTC  CROP  P07 P07_c02.jpg scan_box=783,1313,1021,1415 size=700x300
2026-12-03 16:07:17 UTC  CROP  P07 P07_c03.jpg scan_box=687,1948,899,2059 size=700x367
2026-12-03 16:07:18 UTC  CROP  P08 P08_c01.jpg scan_box=1191,2159,1266,2241 size=640x700
2026-12-03 16:07:18 UTC  CROP  P09 P09_c01.jpg scan_box=721,2264,970,2327 size=700x177
2026-12-03 16:08:11 UTC  CROP  P05 P05_c02.jpg scan_box=567,478,845,588 size=700x277
2026-12-03 16:08:29 UTC  READINGS  places=9 letters=9 seen_sha256=7d9d172f2beef54bdc39857812eab8e41d2820f1ee5bc77f753c106a98e5d150
2026-12-03 16:14:15 UTC  APPLY  places=9 changed=8 page_sha256=564ea2788e12666ff274643e24283ca8958f3b58bda24bd40556838d0cf60903 answers_sha256=8c9839d3bfe458678399120cd6460726bde2a0b5cdfc064cfb2a6d15f903dc9d unknown_commands=0
2026-12-03 16:14:15 UTC  DONE  all conditions hold
2026-12-03 16:19:25 UTC  DONE  all conditions hold
```
