# How the run worked: Q93_35_93_230

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_35_93_230

Page: cote 93, scan 230. Written by tools/done.py from out/progress.log, 2026-12-02 19:15:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:05:03 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=6
2026-12-02 19:06:42 UTC  CROP  P03 P03_c01.jpg scan_box=559,409,947,581 size=700x310
2026-12-02 19:06:42 UTC  CROP  P04 P04_c01.jpg scan_box=1183,575,1430,723 size=700x419
2026-12-02 19:06:42 UTC  CROP  P04 P04_c02.jpg scan_box=1543,557,1681,816 size=373x700 on=page.jpg
2026-12-02 19:06:43 UTC  CROP  P05 P05_c01.jpg scan_box=256,902,435,977 size=700x293
2026-12-02 19:06:43 UTC  CROP  P06 P06_c01.jpg scan_box=809,1103,1232,1235 size=700x218
2026-12-02 19:06:43 UTC  CROP  P06 P06_c02.jpg scan_box=826,1311,1205,1539 size=700x421
2026-12-02 19:06:43 UTC  CROP  P07 P07_c01.jpg scan_box=77,1418,376,1610 size=700x449 on=G04
2026-12-02 19:07:41 UTC  CROP  P06 P06_c03.jpg scan_box=891,1657,1422,1822 size=700x218
2026-12-02 19:09:12 UTC  READINGS  places=5 letters=9 seen_sha256=dfeaae3af021914abf2cfa0eeebdd3a386dc6e7b357562381fef37692d3b9111
2026-12-02 19:14:07 UTC  APPLY  places=5 changed=4 page_sha256=cba3155b365df98cad1a389ed677bc28dd34b3c54207b17cb1bc5e2aec7240d5 answers_sha256=59da8f75f9b3480e5a3c32e07c159a83c328cb8ebb0bddb6ec0f78c431888b5a unknown_commands=0
2026-12-02 19:14:07 UTC  DONE  all conditions hold
2026-12-02 19:15:11 UTC  DONE  all conditions hold
```
