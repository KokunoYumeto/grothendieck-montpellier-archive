# How the run worked: Q45_06_45_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_06_45_032

Page: cote 45, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:52 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-03 15:31:14 UTC  CROP  P03 P03_c01.jpg scan_box=317,336,750,459 size=700x199
2026-12-03 15:31:15 UTC  CROP  P03 P03_c02.jpg scan_box=762,334,1170,459 size=700x214
2026-12-03 15:31:15 UTC  CROP  P04 P04_c01.jpg scan_box=1463,334,1642,398 size=700x250
2026-12-03 15:31:15 UTC  CROP  P05 P05_c01.jpg scan_box=1324,262,1487,328 size=700x283
2026-12-03 15:31:15 UTC  CROP  P06 P06_c01.jpg scan_box=713,493,845,568 size=700x398
2026-12-03 15:31:16 UTC  CROP  P07 P07_c01.jpg scan_box=1193,462,1420,534 size=700x222
2026-12-03 15:31:16 UTC  CROP  P08 P08_c01.jpg scan_box=1607,508,1975,594 size=700x164
2026-12-03 15:31:16 UTC  CROP  P09 P09_c01.jpg scan_box=1735,625,2096,724 size=700x192 on=page.jpg
2026-12-03 15:31:16 UTC  CROP  P09 P09_c02.jpg scan_box=737,763,991,832 size=700x190
2026-12-03 15:31:17 UTC  CROP  P10 P10_c01.jpg scan_box=606,876,932,968 size=700x198
2026-12-03 15:31:17 UTC  CROP  P10 P10_c02.jpg scan_box=962,878,1183,969 size=700x288
2026-12-03 15:31:17 UTC  CROP  P11 P11_c01.jpg scan_box=742,1015,878,1076 size=700x314
2026-12-03 15:31:17 UTC  CROP  P11 P11_c02.jpg scan_box=940,1027,1198,1117 size=700x244
2026-12-03 15:31:18 UTC  CROP  P13 P13_c01.jpg scan_box=859,1119,1328,1207 size=700x131
2026-12-03 15:31:18 UTC  CROP  P14 P14_c01.jpg scan_box=482,1235,691,1384 size=700x499
2026-12-03 15:31:18 UTC  CROP  P15 P15_c01.jpg scan_box=1424,1213,1692,1355 size=700x371
2026-12-03 15:31:18 UTC  CROP  P16 P16_c01.jpg scan_box=499,1452,853,1529 size=700x152
2026-12-03 15:31:56 UTC  CROP  P03 P03_c03.jpg scan_box=1324,262,1487,328 size=700x283
2026-12-03 15:31:56 UTC  CROP  P05 P05_c02.jpg scan_box=1011,334,1170,445 size=700x489
2026-12-03 15:31:56 UTC  CROP  P09 P09_c03.jpg scan_box=1368,709,1718,839 size=700x260
2026-12-03 15:32:50 UTC  READINGS  places=13 letters=26 seen_sha256=89ae586d6aacf82cc5441ea15ca33a6addce25fec209fc4f1ba1000f5e3537c7
2026-12-03 15:34:55 UTC  CROP-REFUSED  P07 used=20 cap=20
2026-12-03 15:35:41 UTC  CROP  P02 P02_c01.jpg scan_box=395,171,902,262 size=700x126 on=G01
2026-12-03 15:37:19 UTC  APPLY  places=13 changed=9 page_sha256=9125cf8f8c1e4c54da27603ad09aabe565aa9550aa38ce291a488ebac7ae95e1 answers_sha256=fcb381ef4b84e38fa19eabb3e5cc5730034a73b813c60e1d958e7ba5e1f6ac15 unknown_commands=0
2026-12-03 15:37:19 UTC  DONE  all conditions hold
2026-12-03 16:07:39 UTC  APPLY  places=13 changed=9 page_sha256=9125cf8f8c1e4c54da27603ad09aabe565aa9550aa38ce291a488ebac7ae95e1 answers_sha256=fcb381ef4b84e38fa19eabb3e5cc5730034a73b813c60e1d958e7ba5e1f6ac15 unknown_commands=0
2026-12-03 16:07:40 UTC  DONE  all conditions hold
```
