# How the run worked: Q157x3_23_157-3_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_23_157-3_113

Page: cote 157-3, scan 113. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:00:49 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=15
2026-12-03 17:01:32 UTC  CROP  P01 P01_c01.jpg scan_box=543,143,611,209 size=700x679
2026-12-03 17:01:33 UTC  CROP  P02 P02_c01.jpg scan_box=522,250,685,312 size=700x266
2026-12-03 17:01:33 UTC  CROP  P03 P03_c01.jpg scan_box=1008,641,1129,716 size=700x434
2026-12-03 17:01:33 UTC  CROP  P04 P04_c01.jpg scan_box=336,764,502,881 size=700x493
2026-12-03 17:01:34 UTC  CROP  P08 P08_c01.jpg scan_box=904,1850,1051,1945 size=700x452
2026-12-03 17:01:34 UTC  CROP  P09 P09_c01.jpg scan_box=495,1982,618,2070 size=700x501
2026-12-03 17:01:35 UTC  CROP  P14 P14_c01.jpg scan_box=1273,2148,1642,2290 size=700x269
2026-12-03 17:02:01 UTC  READINGS  places=7 letters=7 seen_sha256=7d2c79d274c1964468de614248aea5a6e3e8f67b5e01f9713ff6868314247d74
2026-12-03 17:03:00 UTC  CROP  X01 X01_c01.jpg scan_box=962,1950,1108,2033 size=700x398 on=G04
2026-12-03 17:03:49 UTC  APPLY  places=7 changed=5 page_sha256=add5420156ffbd2057aca34eef0ff679309aeb9b91cc98a8dfab906440562403 answers_sha256=b0232dc9035e070c2f56a4045a61e02d66358d3b5a49789b8ce8c31b277fc0ae unknown_commands=0
2026-12-03 17:03:49 UTC  DONE  all conditions hold
2026-12-03 17:18:00 UTC  DONE  all conditions hold
```
