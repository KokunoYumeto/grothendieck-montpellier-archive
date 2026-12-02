# How the run worked: Q14_07_14_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_07_14_081

Page: cote 14, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:40 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=19
2026-12-02 12:51:38 UTC  CROP  P01 P01_c01.jpg scan_box=369,97,455,176 size=700x643
2026-12-02 12:51:38 UTC  CROP  P02 P02_c01.jpg scan_box=374,181,832,295 size=700x174
2026-12-02 12:51:39 UTC  CROP  P02 P02_c02.jpg scan_box=839,192,1158,293 size=700x222
2026-12-02 12:51:39 UTC  CROP  P03 P03_c01.jpg scan_box=1266,304,1659,415 size=700x198
2026-12-02 12:51:39 UTC  CROP  P04 P04_c01.jpg scan_box=573,445,802,542 size=700x297
2026-12-02 12:51:40 UTC  CROP  P06 P06_c01.jpg scan_box=242,571,643,685 size=700x199
2026-12-02 12:51:40 UTC  CROP  P07 P07_c01.jpg scan_box=539,908,796,979 size=700x193
2026-12-02 12:51:40 UTC  CROP  P09 P09_c01.jpg scan_box=1120,1076,1542,1231 size=700x257
2026-12-02 12:51:40 UTC  CROP  P10 P10_c01.jpg scan_box=891,1374,991,1462 size=700x616 on=G04
2026-12-02 12:51:41 UTC  CROP  P11 P11_c01.jpg scan_box=243,1502,600,1598 size=700x188
2026-12-02 12:51:41 UTC  CROP  P12 P12_c01.jpg scan_box=1079,1465,1345,1568 size=700x271
2026-12-02 12:51:42 UTC  CROP  P15 P15_c01.jpg scan_box=1163,1784,1463,1886 size=700x238
2026-12-02 12:51:42 UTC  CROP  P18 P18_c01.jpg scan_box=777,2018,971,2092 size=700x267
2026-12-02 12:52:52 UTC  READINGS  places=12 letters=24 seen_sha256=8324b72bfa086cf4c13c63048530bce20d21b6299065f791d49e3c0714b93b4f
2026-12-02 12:55:30 UTC  APPLY  places=12 changed=9 page_sha256=869a3dbe9e16ff151943f7eca23a09cfeab943291c3a69a5a245541143ef5ad0 answers_sha256=aa1e12b44ae5c6ae7cf42b7b840b21cd702305d6744ff7ee063e738acc9c5b13 unknown_commands=0
2026-12-02 12:55:30 UTC  DONE  all conditions hold
2026-12-02 13:18:46 UTC  DONE  all conditions hold
```
