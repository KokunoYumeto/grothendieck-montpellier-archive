# How the run worked: Q134x2_22_134-2_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_22_134-2_090

Page: cote 134-2, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 13:31:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:57:24 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=7
2026-12-02 12:58:11 UTC  CROP  P01 P01_c01.jpg scan_box=199,335,319,411 size=700x443 on=page.jpg
2026-12-02 12:58:12 UTC  CROP  P02 P02_c01.jpg scan_box=595,484,631,527 size=586x700
2026-12-02 12:58:13 UTC  CROP  P03 P03_c01.jpg scan_box=420,981,479,1026 size=700x534
2026-12-02 12:58:14 UTC  CROP  P04 P04_c01.jpg scan_box=811,1313,935,1362 size=700x277
2026-12-02 12:58:15 UTC  CROP  P05 P05_c01.jpg scan_box=1596,1314,1680,1364 size=700x417
2026-12-02 12:58:16 UTC  CROP  P06 P06_c01.jpg scan_box=201,1489,270,1543 size=700x548
2026-12-02 12:58:16 UTC  CROP  P07 P07_c01.jpg scan_box=441,1879,991,1947 size=700x87
2026-12-02 12:58:17 UTC  CROP  P07 P07_c02.jpg scan_box=988,1879,1479,1948 size=700x98
2026-12-02 12:59:01 UTC  READINGS  places=7 letters=14 seen_sha256=ad543031a94c02dca7f7709188b6030deca590c1d7c9da87af4768e83730ec20
2026-12-02 13:00:37 UTC  CROP  X01 X01_c01.jpg scan_box=387,797,834,857 size=700x94 on=page.jpg
2026-12-02 13:00:38 UTC  CROP  X02 X02_c01.jpg scan_box=1316,1659,1632,1715 size=700x124 on=page.jpg
2026-12-02 13:01:32 UTC  APPLY  places=7 changed=4 page_sha256=4403c4a37c76d811dfa2a5b3b124c5ef4244abf4ab17c82a228b1d53a69ae19c answers_sha256=e31f2c1eb4fca0cbee8235382deb513c6cde353538a679c85eefa5fb2e83f957 unknown_commands=0
2026-12-02 13:01:32 UTC  DONE  all conditions hold
2026-12-02 13:31:04 UTC  DONE  all conditions hold
```
