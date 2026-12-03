# How the run worked: Q64_27_64_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_27_64_094

Page: cote 64, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:23 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=18
2026-12-03 15:31:17 UTC  CROP  P02 P02_c01.jpg scan_box=983,276,1108,345 size=700x386
2026-12-03 15:31:17 UTC  CROP  P03 P03_c01.jpg scan_box=1489,373,1642,461 size=700x403
2026-12-03 15:31:18 UTC  CROP  P05 P05_c01.jpg scan_box=1573,549,1660,636 size=700x700
2026-12-03 15:31:18 UTC  CROP  P06 P06_c01.jpg scan_box=614,657,944,774 size=700x248
2026-12-03 15:31:18 UTC  CROP  P08 P08_c01.jpg scan_box=371,901,491,989 size=700x513
2026-12-03 15:31:18 UTC  CROP  P10 P10_c01.jpg scan_box=1373,853,1478,924 size=700x473
2026-12-03 15:31:18 UTC  CROP  P11 P11_c01.jpg scan_box=641,1009,743,1110 size=700x693
2026-12-03 15:31:19 UTC  CROP  P12 P12_c01.jpg scan_box=594,1188,880,1303 size=700x281
2026-12-03 15:31:19 UTC  CROP  P12 P12_c02.jpg scan_box=872,1171,1218,1303 size=700x267
2026-12-03 15:31:19 UTC  CROP  P13 P13_c01.jpg scan_box=805,1402,966,1498 size=700x417
2026-12-03 15:31:19 UTC  CROP  P13 P13_c02.jpg scan_box=1148,1401,1339,1537 size=700x498
2026-12-03 15:31:19 UTC  CROP  P14 P14_c01.jpg scan_box=484,1625,1011,1759 size=700x178
2026-12-03 15:31:20 UTC  CROP  P14 P14_c02.jpg scan_box=1068,1583,1542,1726 size=700x211
2026-12-03 15:31:20 UTC  CROP  P17 P17_c01.jpg scan_box=581,1946,922,2059 size=700x232
2026-12-03 15:31:20 UTC  CROP  P17 P17_c02.jpg scan_box=1432,1899,1627,2008 size=700x391
2026-12-03 15:31:20 UTC  CROP  P18 P18_c01.jpg scan_box=1539,2112,1637,2181 size=700x493
2026-12-03 15:31:21 UTC  CROP  X01 X01_c01.jpg scan_box=693,461,823,548 size=700x468 on=G01
2026-12-03 15:32:43 UTC  READINGS  places=12 letters=23 seen_sha256=d6f0a4fe13f84c93e8eccabebe7688efe45cfbd96ad62c83021a80fd552832be
2026-12-03 15:33:48 UTC  CROP  P06 P06_c02.jpg scan_box=222,696,308,769 size=700x594
2026-12-03 15:35:59 UTC  APPLY  places=12 changed=10 page_sha256=4b35a048ec0b3897a1297361f9af792cff8edea7969d13767b252283ef05fc39 answers_sha256=3ba6e63f84f61735feea7dcb474fdb33f3b4b044c3b008b9a97726432244fa1c unknown_commands=0
2026-12-03 15:35:59 UTC  DONE  all conditions hold
2026-12-03 15:45:37 UTC  APPLY  places=12 changed=10 page_sha256=4b35a048ec0b3897a1297361f9af792cff8edea7969d13767b252283ef05fc39 answers_sha256=f64d6ba16fa315116441cc629a855e768652fe27f642e32787b0bbb2dbc9335e unknown_commands=0
2026-12-03 15:45:37 UTC  DONE  all conditions hold
2026-12-03 15:56:39 UTC  DONE  all conditions hold
```
