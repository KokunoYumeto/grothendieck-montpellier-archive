# How the run worked: Q130_04_130_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_04_130_032

Page: cote 130, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:06 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=7
2026-12-02 12:45:34 UTC  CROP  P02 P02_c01.jpg scan_box=726,207,835,292 size=700x546
2026-12-02 12:45:34 UTC  CROP  P03 P03_c01.jpg scan_box=891,291,1245,384 size=700x184
2026-12-02 12:45:35 UTC  CROP  P05 P05_c01.jpg scan_box=1000,600,1119,666 size=700x388
2026-12-02 12:45:35 UTC  CROP  P06 P06_c01.jpg scan_box=1179,598,1258,656 size=700x514
2026-12-02 12:45:35 UTC  CROP  P07 P07_c01.jpg scan_box=1780,528,1951,658 size=700x532 on=page.jpg
2026-12-02 12:46:02 UTC  READINGS  places=5 letters=9 seen_sha256=61add7ba53ce9faa71031d452aad28c64141edbbadd80a56ad89ce1ce187a447
2026-12-02 12:46:48 UTC  APPLY  places=5 changed=2 page_sha256=3b192468355084909f53a680e3109fea1d665ad966408edd8095843d8e9e807c answers_sha256=04680379f584191ef7310319e3449ee726c973711b498f7f0025168b8f4a9fac unknown_commands=0
2026-12-02 12:46:49 UTC  DONE  all conditions hold
2026-12-02 12:55:55 UTC  DONE  all conditions hold
```
