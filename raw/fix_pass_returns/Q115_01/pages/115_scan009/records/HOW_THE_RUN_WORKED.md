# How the run worked: Q115_01_115_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q115_01_115_009

Page: cote 115, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:29:35 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=3
2026-12-02 19:30:49 UTC  CROP  P01 P01_c01.jpg scan_box=269,124,502,246 size=700x367
2026-12-02 19:30:50 UTC  CROP  P02 P02_c01.jpg scan_box=817,260,1023,336 size=700x258
2026-12-02 19:30:50 UTC  CROP  P03 P03_c01.jpg scan_box=166,418,835,695 size=700x290
2026-12-02 19:30:51 UTC  CROP  P03 P03_c02.jpg scan_box=160,810,883,1210 size=700x387
2026-12-02 19:30:52 UTC  CROP  P03 P03_c03.jpg scan_box=871,801,1585,1196 size=700x387
2026-12-02 19:30:53 UTC  CROP  P03 P03_c04.jpg scan_box=1243,2033,1865,2450 size=700x469
2026-12-02 19:31:15 UTC  CROP  P03 P03_c05.jpg scan_box=781,1535,1364,2420 size=461x700
2026-12-02 19:32:02 UTC  READINGS  places=6 letters=9 seen_sha256=46c927433fd053f1f6531518fe4e3e88afd96b5c62c5f7ea7cbfe7c1fc5d4115
2026-12-02 19:32:14 UTC  CROP  P04 P04_c01.jpg scan_box=174,449,393,687 size=644x700 on=G02
2026-12-02 19:32:15 UTC  CROP  P05 P05_c01.jpg scan_box=353,2402,441,2504 size=604x700 on=G02
2026-12-02 19:32:15 UTC  CROP  P06 P06_c01.jpg scan_box=303,2604,561,2809 size=700x556 on=G02
2026-12-02 19:36:05 UTC  APPLY-STOPPED  rows P03 and P04 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:37:40 UTC  APPLY  places=6 changed=5 page_sha256=66e9d4f762ec0081fda8da1b7575a51edc8f0bfca4b1d3b3d0c45d9a55858c4c answers_sha256=15d5ee9cfc6ad23638384eab56e986582f9a3965e5265cb6fceca4fedb06c411 unknown_commands=0
2026-12-02 19:37:41 UTC  DONE  all conditions hold
```
