# How the run worked: Q134x2_04_134-2_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_04_134-2_058

Page: cote 134-2, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 19:55:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:48:31 UTC  PLACES  places=7 pictures=7 his=1 placed_by_map=25
2026-12-02 19:50:33 UTC  CROP  P02 P02_c01.jpg scan_box=848,492,972,549 size=700x322
2026-12-02 19:50:33 UTC  CROP  P08 P08_c01.jpg scan_box=944,1394,1000,1476 size=478x700
2026-12-02 19:50:34 UTC  CROP  P09 P09_c01.jpg scan_box=941,1396,1009,1477 size=588x700
2026-12-02 19:50:34 UTC  CROP  P21 P21_c01.jpg scan_box=1123,2100,1212,2160 size=700x472
2026-12-02 19:50:35 UTC  CROP  P27 P27_c01.jpg scan_box=72,1387,222,1529 size=700x663
2026-12-02 19:50:35 UTC  CROP  P29 P29_c01.jpg scan_box=48,173,202,315 size=700x645
2026-12-02 19:50:36 UTC  CROP  P30 P30_c01.jpg scan_box=60,1375,235,1533 size=700x632
2026-12-02 19:50:36 UTC  CROP  P19 P19_c01.jpg scan_box=682,2022,833,2094 size=700x334
2026-12-02 19:51:12 UTC  READINGS  places=7 letters=13 seen_sha256=6a033b82dfa4ab92752807e1d8bce71d0d33178c5d9c63040ff4f2962d47f9f9
2026-12-02 19:52:46 UTC  CROP  X01 X01_c01.jpg scan_box=764,129,926,235 size=700x458 on=page.jpg
2026-12-02 19:54:26 UTC  APPLY  places=7 changed=3 page_sha256=2daebff3a39b843f88d5ef0ac6474bbf02891846c577923f69ba7b4fbc44015e answers_sha256=4e531f0cfb9e2c4f1d8e8abbfed8035520a75e1248c6584e24bd2b8a63c5c97b unknown_commands=0
2026-12-02 19:54:26 UTC  DONE  all conditions hold
2026-12-02 19:55:26 UTC  DONE  all conditions hold
```
