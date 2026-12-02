# How the run worked: Q158_13_158_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_13_158_078

Page: cote 158, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:39:58 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=3
2026-12-02 19:41:01 UTC  CROP  P01 P01_c01.jpg scan_box=891,155,1162,238 size=700x214
2026-12-02 19:41:02 UTC  CROP  P02 P02_c01.jpg scan_box=288,357,559,528 size=700x442
2026-12-02 19:41:02 UTC  CROP  P02 P02_c02.jpg scan_box=280,817,540,924 size=700x288
2026-12-02 19:41:03 UTC  CROP  P03 P03_c01.jpg scan_box=944,1214,1083,1400 size=523x700
2026-12-02 19:41:03 UTC  CROP  P03 P03_c02.jpg scan_box=660,1105,942,1183 size=700x194
2026-12-02 19:41:04 UTC  CROP  P04 P04_c01.jpg scan_box=727,31,895,212 size=650x700
2026-12-02 19:41:51 UTC  READINGS  places=4 letters=8 seen_sha256=7fa8be146702522a6e904f70e5d25530cba7ff3d3ebd4696bce8f0c461e386f7
2026-12-02 19:42:10 UTC  CROP  P04 P04_c02.jpg scan_box=833,1469,1155,1570 size=700x220 on=G03
2026-12-02 19:43:29 UTC  APPLY  places=4 changed=1 page_sha256=e7f52bf39a3c5aced79f99b1c27d949b7ecf23b6f153ccd4452b33810791cc87 answers_sha256=b7fe65ea074fa31c7604d85251e4044211a91eb0e6bac32492555436651e3ba5 unknown_commands=0
2026-12-02 19:43:29 UTC  DONE  all conditions hold
2026-12-02 19:43:59 UTC  DONE  all conditions hold
```
