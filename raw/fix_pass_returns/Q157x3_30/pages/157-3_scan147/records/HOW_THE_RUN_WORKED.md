# How the run worked: Q157x3_30_157-3_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_30_157-3_147

Page: cote 157-3, scan 147. Written by tools/done.py from out/progress.log, 2026-12-03 15:40:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:39 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=23
2026-12-03 15:35:40 UTC  CROP  P01 P01_c01.jpg scan_box=1441,134,1640,244 size=700x387
2026-12-03 15:35:40 UTC  CROP  P04 P04_c01.jpg scan_box=994,324,1271,399 size=700x190
2026-12-03 15:35:40 UTC  CROP  P06 P06_c01.jpg scan_box=706,625,909,694 size=700x238
2026-12-03 15:35:41 UTC  CROP  P07 P07_c01.jpg scan_box=599,1107,858,1236 size=700x349
2026-12-03 15:35:41 UTC  CROP  P07 P07_c02.jpg scan_box=510,1230,769,1436 size=700x557
2026-12-03 15:35:41 UTC  CROP  P10 P10_c01.jpg scan_box=1383,1449,1513,1528 size=700x425
2026-12-03 15:35:41 UTC  CROP  P17 P17_c01.jpg scan_box=1137,1773,1370,1841 size=700x204 on=G04
2026-12-03 15:35:42 UTC  CROP  P19 P19_c01.jpg scan_box=1183,1943,1393,2031 size=700x293
2026-12-03 15:35:42 UTC  CROP  P19 P19_c02.jpg scan_box=1349,1933,1580,2020 size=700x264
2026-12-03 15:35:42 UTC  CROP  P20 P20_c01.jpg scan_box=1484,2055,1657,2132 size=700x312
2026-12-03 15:35:42 UTC  CROP  P21 P21_c01.jpg scan_box=1193,2145,1308,2233 size=700x536
2026-12-03 15:35:43 UTC  CROP  P22 P22_c01.jpg scan_box=1325,2143,1541,2233 size=700x292
2026-12-03 15:35:43 UTC  CROP  P23 P23_c01.jpg scan_box=1523,2233,1663,2302 size=700x345
2026-12-03 15:37:03 UTC  READINGS  places=11 letters=11 seen_sha256=7503fafc0bfc0f5f5d2da68f014a581f076675f6bde5e037638f081cc8032b30
2026-12-03 15:40:28 UTC  APPLY  places=11 changed=8 page_sha256=d1f20e911b07ba280d0d7b03a16341e904ec9694991722e4cf862ea13a8d5344 answers_sha256=71a69d53929409698799e1daeff24561b4815176634b58984fdd1ab569fbcb5c unknown_commands=0
2026-12-03 15:40:28 UTC  DONE  all conditions hold
```
