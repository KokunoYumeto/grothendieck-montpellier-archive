# How the run worked: Q64_29_64_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_29_64_102

Page: cote 64, scan 102. Written by tools/done.py from out/progress.log, 2026-12-03 17:44:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:40:18 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=12
2026-12-03 17:41:11 UTC  CROP  P01 P01_c01.jpg scan_box=1311,65,1562,202 size=700x382
2026-12-03 17:41:12 UTC  CROP  P03 P03_c01.jpg scan_box=558,677,741,803 size=700x482
2026-12-03 17:41:12 UTC  CROP  P04 P04_c01.jpg scan_box=845,846,1023,941 size=700x374
2026-12-03 17:41:13 UTC  CROP  P05 P05_c01.jpg scan_box=480,971,661,1057 size=700x333
2026-12-03 17:41:13 UTC  CROP  P06 P06_c01.jpg scan_box=624,1035,704,1133 size=571x700
2026-12-03 17:41:14 UTC  CROP  P06 P06_c02.jpg scan_box=731,1060,990,1187 size=700x343
2026-12-03 17:41:15 UTC  CROP  P07 P07_c01.jpg scan_box=532,1311,788,1398 size=700x238
2026-12-03 17:41:15 UTC  CROP  P08 P08_c01.jpg scan_box=679,1445,1072,1547 size=700x182
2026-12-03 17:41:15 UTC  CROP  P10 P10_c01.jpg scan_box=865,1869,1242,1993 size=700x230
2026-12-03 17:41:16 UTC  CROP  P10 P10_c02.jpg scan_box=479,1908,859,2010 size=700x188
2026-12-03 17:41:17 UTC  CROP  P11 P11_c01.jpg scan_box=649,2018,963,2182 size=700x366
2026-12-03 17:42:31 UTC  READINGS  places=9 letters=17 seen_sha256=9882a04f8793c8b454b2668cd0638b1688f82bf774e5a30a2b6c159d405095dd
2026-12-03 17:44:24 UTC  APPLY  places=9 changed=4 page_sha256=e2b41f7b0e7df86cd2a0c442e5648d282def85e5871e5dfd4f68a1b96e9e41c6 answers_sha256=f8c43cb28fdb65b79affae9fca3bc4f5a704eac7460053f160e873ab3c7c7efa unknown_commands=0
2026-12-03 17:44:25 UTC  DONE  all conditions hold
```
