# How the run worked: Q9_17_9_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_17_9_023

Page: cote 9, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:54 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=14
2026-12-02 12:43:41 UTC  CROP  P01 P01_c01.jpg scan_box=982,107,1133,186 size=700x366
2026-12-02 12:43:41 UTC  CROP  P02 P02_c01.jpg scan_box=249,208,450,308 size=700x348
2026-12-02 12:43:41 UTC  CROP  P02 P02_c02.jpg scan_box=647,203,758,300 size=700x612
2026-12-02 12:43:41 UTC  CROP  P02 P02_c03.jpg scan_box=760,208,915,314 size=700x479
2026-12-02 12:43:42 UTC  CROP  P04 P04_c01.jpg scan_box=457,467,866,573 size=700x181
2026-12-02 12:43:42 UTC  CROP  P04 P04_c02.jpg scan_box=867,469,1377,586 size=700x161
2026-12-02 12:43:42 UTC  CROP  P05 P05_c01.jpg scan_box=451,791,868,890 size=700x166
2026-12-02 12:43:42 UTC  CROP  P05 P05_c02.jpg scan_box=878,789,1434,897 size=700x136
2026-12-02 12:43:42 UTC  CROP  P06 P06_c01.jpg scan_box=579,949,836,1022 size=700x199
2026-12-02 12:43:42 UTC  CROP  P08 P08_c01.jpg scan_box=415,1262,1001,1356 size=700x112
2026-12-02 12:43:43 UTC  CROP  P08 P08_c02.jpg scan_box=415,1366,1038,1463 size=700x109
2026-12-02 12:43:43 UTC  CROP  P09 P09_c01.jpg scan_box=1163,1452,1347,1559 size=700x407
2026-12-02 12:43:43 UTC  CROP  P10 P10_c01.jpg scan_box=1398,1453,1574,1562 size=700x434
2026-12-02 12:43:43 UTC  CROP  P13 P13_c01.jpg scan_box=351,1978,815,2061 size=700x125
2026-12-02 12:45:08 UTC  READINGS  places=9 letters=18 seen_sha256=2a8eb48bf7d3dc2776b1f46efd376a3d7f25040de1a03e4038e78fb2c89e270c
2026-12-02 12:46:24 UTC  APPLY  places=9 changed=5 page_sha256=4e9c821c564a46f0c4016b12791a0bf452c29f55c6386edcf31fe031211f68fb answers_sha256=5448f65cc8edd71852f79add7162f66deb7b3beb4a16a926dfba521118e80e2b unknown_commands=0
2026-12-02 12:46:24 UTC  DONE  all conditions hold
2026-12-02 13:08:34 UTC  DONE  all conditions hold
```
