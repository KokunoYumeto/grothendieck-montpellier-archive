# How the run worked: Q122_01_122_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_01_122_005

Page: cote 122, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:39:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:15 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=9
2026-12-02 13:02:29 UTC  CROP  P01 P01_c01.jpg scan_box=946,24,1307,110 size=700x167
2026-12-02 13:02:29 UTC  CROP  P02 P02_c01.jpg scan_box=411,196,552,390 size=509x700
2026-12-02 13:02:29 UTC  CROP  P02 P02_c02.jpg scan_box=857,196,1037,381 size=681x700
2026-12-02 13:02:30 UTC  CROP  P03 P03_c01.jpg scan_box=397,453,1087,516 size=700x64
2026-12-02 13:02:30 UTC  CROP  P04 P04_c01.jpg scan_box=463,535,982,638 size=700x139
2026-12-02 13:02:30 UTC  CROP  P05 P05_c01.jpg scan_box=354,683,578,789 size=700x331
2026-12-02 13:02:30 UTC  CROP  P05 P05_c02.jpg scan_box=927,650,1210,882 size=700x574
2026-12-02 13:02:31 UTC  CROP  P05 P05_c03.jpg scan_box=356,812,571,888 size=700x247
2026-12-02 13:02:31 UTC  CROP  P06 P06_c01.jpg scan_box=834,1005,1133,1079 size=700x173
2026-12-02 13:02:31 UTC  CROP  P06 P06_c02.jpg scan_box=1199,992,1418,1083 size=700x291
2026-12-02 13:02:31 UTC  CROP  P07 P07_c01.jpg scan_box=866,1126,1227,1225 size=700x192
2026-12-02 13:02:31 UTC  CROP  P07 P07_c02.jpg scan_box=1296,1129,1482,1220 size=700x342
2026-12-02 13:02:32 UTC  CROP  P08 P08_c01.jpg scan_box=489,1244,743,1311 size=700x185
2026-12-02 13:02:32 UTC  CROP  P10 P10_c01.jpg scan_box=66,408,412,702 size=700x595 on=G03
2026-12-02 13:02:32 UTC  CROP  P11 P11_c01.jpg scan_box=1250,363,1567,571 size=700x459 on=G02
2026-12-02 13:04:04 UTC  CROP  P09 P09_c01.jpg scan_box=844,1227,1276,1299 size=700x117 on=G04
2026-12-02 13:05:14 UTC  READINGS  places=10 letters=18 seen_sha256=fd7f56c95597fdcd1d735a401e50cefc68a7385cda830383bfae1ea860973995
2026-12-02 13:08:25 UTC  APPLY  places=10 changed=6 page_sha256=b0d8081c7fd1a87869dcfc63b0638296243ec3f72f0b9de1fe81d92afbc538f5 answers_sha256=81ef6b1ccf59a46d8b43b9c8e533c2a187ca77234fbe2c5fa3ace9e6df5d123d unknown_commands=0
2026-12-02 13:08:25 UTC  DONE  all conditions hold
2026-12-02 13:39:36 UTC  DONE  all conditions hold
```
