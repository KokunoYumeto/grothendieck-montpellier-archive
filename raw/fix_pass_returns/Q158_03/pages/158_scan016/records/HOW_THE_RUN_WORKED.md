# How the run worked: Q158_03_158_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_03_158_016

Page: cote 158, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:02:43 UTC  PLACES  places=7 pictures=1 his=0 placed_by_map=8
2026-12-02 12:03:43 UTC  CROP  P02 P02_c01.jpg scan_box=414,218,792,365 size=700x272
2026-12-02 12:03:43 UTC  CROP  P04 P04_c01.jpg scan_box=982,346,1118,461 size=700x592
2026-12-02 12:03:44 UTC  CROP  P05 P05_c01.jpg scan_box=1131,326,1229,440 size=602x700
2026-12-02 12:03:44 UTC  CROP  P06 P06_c01.jpg scan_box=1325,383,1664,545 size=700x335
2026-12-02 12:03:44 UTC  CROP  P07 P07_c01.jpg scan_box=335,605,650,729 size=700x276
2026-12-02 12:03:44 UTC  CROP  P08 P08_c01.jpg scan_box=206,738,320,812 size=700x454
2026-12-02 12:05:02 UTC  READINGS  places=7 letters=14 seen_sha256=0a3134ade82f1ef145a91bdb8f2104b1773b9cc183f71784910587fb2245181e
2026-12-02 12:18:22 UTC  APPLY  places=7 changed=3 page_sha256=1156e85f39f943d412748d4f8f132ed8ff2b814a4ac5da759b19775f3afdf765 answers_sha256=3d806adc194cd1f6ac748bb7daf4bf83981b3ecade558257de94c757ea0d06e6 unknown_commands=0
2026-12-02 12:18:23 UTC  DONE  all conditions hold
2026-12-02 12:44:42 UTC  DONE  all conditions hold
```
