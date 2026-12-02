# How the run worked: Q14_07_14_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_07_14_085

Page: cote 14, scan 85. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:46 UTC.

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
| a letter | 2 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:55 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=9
2026-12-02 13:02:42 UTC  CROP  P02 P02_c01.jpg scan_box=415,191,762,294 size=700x208
2026-12-02 13:02:42 UTC  CROP  P02 P02_c02.jpg scan_box=764,169,1136,318 size=700x280
2026-12-02 13:02:42 UTC  CROP  P03 P03_c01.jpg scan_box=1191,191,1662,341 size=700x223
2026-12-02 13:02:43 UTC  CROP  P04 P04_c01.jpg scan_box=673,322,843,398 size=700x313
2026-12-02 13:02:43 UTC  CROP  P05 P05_c01.jpg scan_box=220,448,540,593 size=700x317
2026-12-02 13:02:43 UTC  CROP  P05 P05_c02.jpg scan_box=554,449,974,607 size=700x263
2026-12-02 13:02:43 UTC  CROP  P06 P06_c01.jpg scan_box=735,744,903,826 size=700x342
2026-12-02 13:02:44 UTC  CROP  P07 P07_c01.jpg scan_box=340,826,662,891 size=700x141
2026-12-02 13:02:44 UTC  CROP  P08 P08_c01.jpg scan_box=1214,854,1379,938 size=700x356
2026-12-02 13:02:44 UTC  CROP  P09 P09_c01.jpg scan_box=590,970,1029,1070 size=700x159
2026-12-02 13:04:00 UTC  READINGS  places=8 letters=15 seen_sha256=4c890c6931990f88fb9533364628a2fc8ed17bd4cea1c81d8ea326aa5731d860
2026-12-02 13:06:19 UTC  APPLY  places=8 changed=6 page_sha256=7085b6c2d9b7b94c86d66053642b48d3698a55c3f59ca9d6109d87693e72ba09 answers_sha256=9cec43358f7e118a6c8d5455053b11fe0a1e4c2307df7534a92a3026b5bb837e unknown_commands=0
2026-12-02 13:06:19 UTC  DONE  all conditions hold
2026-12-02 13:18:46 UTC  DONE  all conditions hold
```
