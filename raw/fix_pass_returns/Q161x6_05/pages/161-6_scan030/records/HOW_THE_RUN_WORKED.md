# How the run worked: Q161x6_05_161-6_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_05_161-6_030

Page: cote 161-6, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:31:46 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=10
2026-12-02 09:32:13 UTC  CROP  P03 P03_c01.jpg scan_box=875,505,1334,597 size=700x140
2026-12-02 09:32:13 UTC  CROP  P03 P03_c02.jpg scan_box=1364,499,1712,598 size=700x199
2026-12-02 09:32:13 UTC  CROP  P04 P04_c01.jpg scan_box=332,581,477,656 size=700x362
2026-12-02 09:32:14 UTC  CROP  P07 P07_c01.jpg scan_box=673,648,768,762 size=583x700
2026-12-02 09:32:14 UTC  CROP  P08 P08_c01.jpg scan_box=952,652,1058,717 size=700x429
2026-12-02 09:32:14 UTC  CROP  P10 P10_c01.jpg scan_box=187,718,371,784 size=700x251
2026-12-02 09:32:14 UTC  CROP  X01 X01_c01.jpg scan_box=149,149,1664,326 size=700x82 on=page.jpg
2026-12-02 09:33:05 UTC  READINGS  places=5 letters=9 seen_sha256=1908fb2033a19a959823be09850ed6014842a195617cd6717b6b83963f309292
2026-12-02 09:35:17 UTC  APPLY  places=5 changed=3 page_sha256=32ab6da9b27ae87d3b60b9a66a9266df22ac1f194f9872c0bb5eb67d5f608714 answers_sha256=79166c5600124f571f1b704cc384d19074dec6b45b1b128ac409ffc4501619f7 unknown_commands=0
2026-12-02 09:35:17 UTC  DONE  all conditions hold
2026-12-02 09:53:05 UTC  DONE  all conditions hold
```
