# How the run worked: Q29_26_29_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_26_29_172

Page: cote 29, scan 172. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:54 UTC  PLACES  places=9 pictures=4 his=2 placed_by_map=10
2026-12-03 15:52:05 UTC  CROP  P02 P02_c01.jpg scan_box=963,289,1163,360 size=700x248
2026-12-03 15:52:05 UTC  CROP  P03 P03_c01.jpg scan_box=1041,385,1564,475 size=700x120
2026-12-03 15:52:05 UTC  CROP  P04 P04_c01.jpg scan_box=1310,471,1404,542 size=700x529
2026-12-03 15:52:05 UTC  CROP  P05 P05_c01.jpg scan_box=444,610,519,661 size=700x476
2026-12-03 15:52:06 UTC  CROP  P06 P06_c01.jpg scan_box=606,638,952,748 size=700x223
2026-12-03 15:52:06 UTC  CROP  P06 P06_c02.jpg scan_box=877,641,1045,733 size=700x383
2026-12-03 15:52:06 UTC  CROP  P07 P07_c01.jpg scan_box=489,897,562,981 size=608x700
2026-12-03 15:52:07 UTC  CROP  P08 P08_c01.jpg scan_box=632,970,1070,1055 size=700x136
2026-12-03 15:52:07 UTC  CROP  P10 P10_c01.jpg scan_box=1497,1273,1741,1358 size=700x244
2026-12-03 15:52:07 UTC  CROP  P10 P10_c02.jpg scan_box=1197,1268,1374,1441 size=700x684
2026-12-03 15:52:07 UTC  CROP  P11 P11_c01.jpg scan_box=31,2119,168,2215 size=700x491 on=page.jpg
2026-12-03 15:53:17 UTC  READINGS  places=9 letters=18 seen_sha256=80890ce5f5b2157d31cbf64094015b8e966b1e428d8d9efd42954abeffdc8af4
2026-12-03 15:54:41 UTC  APPLY  places=9 changed=3 page_sha256=35436ca344ed692dbd13836ae6688a2a41eff8f9704bc6a3aa56d8f6d5da079b answers_sha256=d4f9261844740d3ce952ef7f581b3676a5b6cfeb6d22036f230760660373981b unknown_commands=0
2026-12-03 15:54:41 UTC  DONE  all conditions hold
```
