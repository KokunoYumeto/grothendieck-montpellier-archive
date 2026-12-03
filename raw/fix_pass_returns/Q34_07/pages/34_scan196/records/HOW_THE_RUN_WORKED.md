# How the run worked: Q34_07_34_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_07_34_196

Page: cote 34, scan 196. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:11:39 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=26
2026-12-03 15:12:53 UTC  CROP  P01 P01_c01.jpg scan_box=262,45,852,134 size=700x106
2026-12-03 15:12:53 UTC  CROP  P03 P03_c01.jpg scan_box=552,212,654,288 size=700x522
2026-12-03 15:12:53 UTC  CROP  P05 P05_c01.jpg scan_box=410,309,497,396 size=700x700
2026-12-03 15:12:53 UTC  CROP  P07 P07_c01.jpg scan_box=1412,302,1636,402 size=700x312
2026-12-03 15:12:54 UTC  CROP  P09 P09_c01.jpg scan_box=808,405,1017,489 size=700x281
2026-12-03 15:12:54 UTC  CROP  P10 P10_c01.jpg scan_box=298,588,471,684 size=700x388
2026-12-03 15:12:55 UTC  CROP  P11 P11_c01.jpg scan_box=966,583,1578,689 size=700x121
2026-12-03 15:12:55 UTC  CROP  P17 P17_c01.jpg scan_box=1431,947,1620,1028 size=700x300
2026-12-03 15:12:55 UTC  CROP  P18 P18_c01.jpg scan_box=971,1151,1219,1249 size=700x277
2026-12-03 15:12:56 UTC  CROP  P19 P19_c01.jpg scan_box=1389,1244,1537,1328 size=700x397
2026-12-03 15:12:56 UTC  CROP  P21 P21_c01.jpg scan_box=926,1451,1181,1537 size=700x236
2026-12-03 15:12:56 UTC  CROP  P22 P22_c01.jpg scan_box=321,1586,593,1662 size=700x196
2026-12-03 15:12:57 UTC  CROP  P24 P24_c01.jpg scan_box=1385,1730,1593,1815 size=700x286
2026-12-03 15:12:57 UTC  CROP  P26 P26_c01.jpg scan_box=317,1910,906,2013 size=700x122
2026-12-03 15:12:57 UTC  CROP  X01 X01_c01.jpg scan_box=1416,1453,1573,1550 size=700x432 on=G04
2026-12-03 15:14:00 UTC  CROP  X02 X02_c01.jpg scan_box=961,126,1155,204 size=700x281 on=G01
2026-12-03 15:14:26 UTC  READINGS  places=14 letters=26 seen_sha256=7a30dbc05d9860e44ecc76bb42ebce51fca16a4b66dbbff830b13470c6ec382a
2026-12-03 15:17:11 UTC  CROP  X03 X03_c01.jpg scan_box=756,1742,889,1815 size=700x384 on=G05
2026-12-03 15:17:11 UTC  CROP  X04 X04_c01.jpg scan_box=1231,489,1389,575 size=700x381 on=G01
2026-12-03 15:18:42 UTC  APPLY  places=14 changed=10 page_sha256=f9ef95e571ce8decfce515e14c5b87fe9ffee69018f56927210d10d374279c5f answers_sha256=7ef5a522f7f51501e59cc2e0104d1b02d28f52c478be57f5c4187b86bac352dc unknown_commands=0
2026-12-03 15:18:42 UTC  DONE  all conditions hold
2026-12-03 15:24:19 UTC  DONE  all conditions hold
```
