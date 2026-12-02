# How the run worked: Q89_02_89_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_02_89_009

Page: cote 89, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:56 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=10
2026-12-02 12:21:38 UTC  CROP  P01 P01_c01.jpg scan_box=1030,89,1149,170 size=700x476
2026-12-02 12:21:38 UTC  CROP  P03 P03_c01.jpg scan_box=914,295,1125,403 size=700x358
2026-12-02 12:21:38 UTC  CROP  P03 P03_c02.jpg scan_box=1161,327,1369,438 size=700x374
2026-12-02 12:21:39 UTC  CROP  P04 P04_c01.jpg scan_box=280,537,426,663 size=700x604
2026-12-02 12:21:39 UTC  CROP  P06 P06_c01.jpg scan_box=259,676,501,812 size=700x393
2026-12-02 12:21:39 UTC  CROP  P07 P07_c01.jpg scan_box=579,826,675,894 size=700x496
2026-12-02 12:21:39 UTC  CROP  P08 P08_c01.jpg scan_box=1346,936,1675,1092 size=700x332 on=page.jpg
2026-12-02 12:21:39 UTC  CROP  P10 P10_c01.jpg scan_box=247,1483,366,1536 size=700x312
2026-12-02 12:21:39 UTC  CROP  P02 P02_c01.jpg scan_box=733,205,1018,314 size=700x268
2026-12-02 12:22:15 UTC  READINGS  places=7 letters=12 seen_sha256=6ac375233781b14fca9c41425b73dc762ffda263ae36f3d3a118f15dfe03403b
2026-12-02 12:23:11 UTC  CROP  X01 X01_c01.jpg scan_box=1340,1309,1497,1391 size=700x366 on=G03
2026-12-02 12:24:01 UTC  APPLY  places=7 changed=2 page_sha256=0e74b40689ffde913b0da6d866cd7eede024f520686987021fe0d3b5cbe74d52 answers_sha256=a808b219b3a9c6b822ac2043bc208d2d997bd258433550e3eb805da95facb089 unknown_commands=0
2026-12-02 12:24:01 UTC  DONE  all conditions hold
2026-12-02 12:43:28 UTC  READINGS  places=7 letters=12 seen_sha256=8d0ca3434d1fd8ba5b45931f3c487b2e18c7a6bd85c4a9d9f7f297d758bd9de8
2026-12-02 12:43:28 UTC  APPLY  places=7 changed=2 page_sha256=0e74b40689ffde913b0da6d866cd7eede024f520686987021fe0d3b5cbe74d52 answers_sha256=a808b219b3a9c6b822ac2043bc208d2d997bd258433550e3eb805da95facb089 unknown_commands=0
2026-12-02 12:43:28 UTC  DONE  all conditions hold
2026-12-02 12:44:48 UTC  DONE  all conditions hold
```
