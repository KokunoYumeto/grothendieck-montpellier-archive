# How the run worked: Q25_10_25_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_10_25_041

Page: cote 25, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:05 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=22
2026-12-03 15:28:07 UTC  CROP  P01 P01_c01.jpg scan_box=863,237,1097,323 size=700x257
2026-12-03 15:28:07 UTC  CROP  P01 P01_c02.jpg scan_box=428,234,566,306 size=700x365
2026-12-03 15:28:08 UTC  CROP  P01 P01_c03.jpg scan_box=453,485,556,574 size=700x605
2026-12-03 15:28:08 UTC  CROP  P01 P01_c04.jpg scan_box=735,423,904,586 size=700x675
2026-12-03 15:28:08 UTC  CROP  P13 P13_c01.jpg scan_box=993,1345,1093,1423 size=700x546
2026-12-03 15:28:09 UTC  CROP  P14 P14_c01.jpg scan_box=1145,1514,1231,1560 size=700x374
2026-12-03 15:28:09 UTC  CROP  P15 P15_c01.jpg scan_box=392,1586,479,1634 size=700x386
2026-12-03 15:28:09 UTC  CROP  P16 P16_c01.jpg scan_box=230,1635,353,1722 size=700x495
2026-12-03 15:28:09 UTC  CROP  P19 P19_c01.jpg scan_box=632,1708,744,1795 size=700x544
2026-12-03 15:28:10 UTC  CROP  P20 P20_c01.jpg scan_box=1175,1790,1298,1860 size=700x398
2026-12-03 15:29:16 UTC  READINGS  places=7 letters=7 seen_sha256=dadd847bb38bc95a8c2b54c9f60c7f21ac7dfa48005f099dc68f0198d43685fb
2026-12-03 15:30:45 UTC  CROP  X01 X01_c01.jpg scan_box=896,867,1079,918 size=700x195 on=G02
2026-12-03 15:30:45 UTC  CROP  P01 P01_c05.jpg scan_box=448,136,523,214 size=673x700
2026-12-03 15:30:45 UTC  CROP  X02 X02_c01.jpg scan_box=1459,1784,1567,1865 size=700x525 on=G05
2026-12-03 15:32:46 UTC  APPLY  places=7 changed=9 page_sha256=8c161400f5cd04b16d95aeeeccbf4654670458899b60a5d6533d5feadb7e3ec9 answers_sha256=8067d334248e44a3f3b3a4eb3a8719bc96c16f5d58f2babeff2064088dddd698 unknown_commands=0
2026-12-03 15:32:46 UTC  DONE  all conditions hold
```
