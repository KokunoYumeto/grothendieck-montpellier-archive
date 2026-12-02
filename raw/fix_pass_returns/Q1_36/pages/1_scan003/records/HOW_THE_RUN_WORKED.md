# How the run worked: Q1_36_1_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_36_1_003

Page: cote 1, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:44 UTC  PLACES  places=14 pictures=2 his=0 placed_by_map=15
2026-12-02 08:58:23 UTC  CROP  P04 P04_c01.jpg scan_box=610,150,1126,209 size=700x80
2026-12-02 08:58:23 UTC  CROP  P05 P05_c01.jpg scan_box=656,210,807,253 size=700x199
2026-12-02 08:58:23 UTC  CROP  P07 P07_c01.jpg scan_box=1085,207,1281,293 size=700x307
2026-12-02 08:58:23 UTC  CROP  P08 P08_c01.jpg scan_box=1526,188,1684,252 size=700x284
2026-12-02 08:58:23 UTC  CROP  P09 P09_c01.jpg scan_box=1148,287,1680,341 size=700x71
2026-12-02 08:58:23 UTC  CROP  P10 P10_c01.jpg scan_box=241,318,366,362 size=700x246
2026-12-02 08:58:24 UTC  CROP  P11 P11_c01.jpg scan_box=240,348,374,418 size=700x366
2026-12-02 08:58:24 UTC  CROP  P13 P13_c01.jpg scan_box=434,418,551,490 size=700x431
2026-12-02 08:58:24 UTC  CROP  P14 P14_c01.jpg scan_box=749,361,1347,481 size=700x140
2026-12-02 09:04:11 UTC  READINGS  places=14 letters=28 seen_sha256=6575af60af1371b8bd42f396945cc13b76a01b49e4a4a087deaf9afecb760a2d
2026-12-02 09:06:19 UTC  APPLY  places=14 changed=3 page_sha256=8a14a55aa2ed7f59929e9f4faffe2df6e3de3ea93f9dd66e236e40c78a04eed4 answers_sha256=76255d93b65e4bfeb13b3eea7a6d378b9acbe14978442fcd2d256eefe158ffd5 unknown_commands=0
2026-12-02 09:06:19 UTC  DONE  all conditions hold
2026-12-02 09:34:19 UTC  DONE  all conditions hold
```
