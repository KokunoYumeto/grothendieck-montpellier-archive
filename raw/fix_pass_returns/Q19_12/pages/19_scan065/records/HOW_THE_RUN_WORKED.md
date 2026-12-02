# How the run worked: Q19_12_19_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_12_19_065

Page: cote 19, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:20 UTC.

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
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:53 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=6
2026-12-02 12:43:38 UTC  CROP  P01 P01_c01.jpg scan_box=834,1,989,79 size=700x352
2026-12-02 12:43:38 UTC  CROP  P03 P03_c01.jpg scan_box=1044,191,1141,265 size=700x534
2026-12-02 12:43:38 UTC  CROP  P04 P04_c01.jpg scan_box=487,289,950,389 size=700x151
2026-12-02 12:43:38 UTC  CROP  P05 P05_c01.jpg scan_box=344,400,725,493 size=700x171
2026-12-02 12:43:39 UTC  CROP  P06 P06_c01.jpg scan_box=424,469,670,562 size=700x265
2026-12-02 12:43:39 UTC  CROP  P06 P06_c02.jpg scan_box=1144,432,1345,526 size=700x327
2026-12-02 12:43:39 UTC  CROP  P06 P06_c03.jpg scan_box=795,547,1193,721 size=700x306
2026-12-02 12:45:21 UTC  READINGS  places=5 letters=10 seen_sha256=5a5db516fed534116f54b97eb836819220253a1ea0614de4686bab4c88ac2ce2
2026-12-02 12:48:32 UTC  APPLY  places=5 changed=4 page_sha256=3f72dc83f43c2d33a143dcfdcce6a732121115ccc16dbdb54c73cede4b4450c3 answers_sha256=35601aa9397bcdc4d6034845a03f33d85c89d485f3c13b5d3f0a77099e776f5c unknown_commands=0
2026-12-02 12:48:32 UTC  DONE  all conditions hold
2026-12-02 13:27:20 UTC  DONE  all conditions hold
```
