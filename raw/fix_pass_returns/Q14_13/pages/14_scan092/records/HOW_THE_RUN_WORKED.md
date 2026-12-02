# How the run worked: Q14_13_14_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_13_14_092

Page: cote 14, scan 92. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:59 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=3
2026-12-02 12:38:46 UTC  CROP  P03 P03_c01.jpg scan_box=424,635,850,1092 size=653x700
2026-12-02 12:38:47 UTC  CROP  P03 P03_c02.jpg scan_box=67,544,452,1145 size=448x700
2026-12-02 12:38:47 UTC  CROP  P03 P03_c03.jpg scan_box=930,719,1345,908 size=700x319
2026-12-02 12:38:48 UTC  CROP  P03 P03_c04.jpg scan_box=12,1296,488,1848 size=604x700
2026-12-02 12:38:49 UTC  CROP  P03 P03_c05.jpg scan_box=12,1809,687,2114 size=700x316
2026-12-02 12:38:49 UTC  CROP  P04 P04_c01.jpg scan_box=1107,1239,1662,1550 size=700x392 on=G02
2026-12-02 12:38:50 UTC  CROP  P03 P03_c06.jpg scan_box=247,1095,548,1349 size=700x591
2026-12-02 12:40:39 UTC  READINGS  places=4 letters=8 seen_sha256=a02c92d9b364073bedc940e6e6a46c82c561be1a6ab8bb8c75e5c91297d16931
2026-12-02 12:44:23 UTC  APPLY  places=4 changed=2 page_sha256=b22bee4a4151350752b73317efcee0abdc7cf32865f41b1f48bf9c6382436b72 answers_sha256=076150911b603ce4829439c873ef23e6b771bcf763786a883be7de208fd4b101 unknown_commands=3
2026-12-02 12:44:24 UTC  DONE  all conditions hold
2026-12-02 13:11:49 UTC  DONE  all conditions hold
```
