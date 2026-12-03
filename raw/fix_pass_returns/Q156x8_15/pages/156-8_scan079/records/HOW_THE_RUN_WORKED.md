# How the run worked: Q156x8_15_156-8_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_15_156-8_079

Page: cote 156-8, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:17 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=16
2026-12-03 15:41:03 UTC  CROP  P01 P01_c01.jpg scan_box=1502,294,1631,376 size=700x445
2026-12-03 15:41:04 UTC  CROP  P02 P02_c01.jpg scan_box=522,368,1056,496 size=700x168
2026-12-03 15:41:04 UTC  CROP  P03 P03_c01.jpg scan_box=442,493,853,590 size=700x165
2026-12-03 15:41:05 UTC  CROP  P04 P04_c01.jpg scan_box=827,800,1088,947 size=700x394
2026-12-03 15:41:06 UTC  CROP  P06 P06_c01.jpg scan_box=896,921,1075,997 size=700x297
2026-12-03 15:41:07 UTC  CROP  P07 P07_c01.jpg scan_box=840,1033,1384,1140 size=700x138
2026-12-03 15:41:08 UTC  CROP  P08 P08_c01.jpg scan_box=520,1141,1091,1281 size=700x172
2026-12-03 15:41:09 UTC  CROP  P11 P11_c01.jpg scan_box=1341,1546,1431,1647 size=624x700
2026-12-03 15:41:09 UTC  CROP  P13 P13_c01.jpg scan_box=389,1872,816,1989 size=700x192
2026-12-03 15:41:10 UTC  CROP  P14 P14_c01.jpg scan_box=525,1991,697,2077 size=700x350
2026-12-03 15:41:11 UTC  CROP  P14 P14_c02.jpg scan_box=814,1973,1157,2110 size=700x280
2026-12-03 15:41:12 UTC  CROP  P15 P15_c01.jpg scan_box=598,2114,951,2194 size=700x159
2026-12-03 15:41:13 UTC  CROP  P16 P16_c01.jpg scan_box=519,2194,677,2286 size=700x408
2026-12-03 15:41:13 UTC  CROP  P17 P17_c01.jpg scan_box=7,700,562,1290 size=658x700 on=page.jpg
2026-12-03 15:41:14 UTC  CROP  P18 P18_c01.jpg scan_box=0,676,666,1314 size=700x671 on=page.jpg
2026-12-03 15:41:15 UTC  CROP  P18 P18_c02.jpg scan_box=26,996,255,1320 size=495x700
2026-12-03 15:43:05 UTC  READINGS  places=16 letters=27 seen_sha256=b29573673a6d96b92b53c03c6d46cd02b005877d55c0545477d911f9ba83fbf4
2026-12-03 15:44:52 UTC  CROP  X01 X01_c01.jpg scan_box=453,1364,628,1479 size=700x460 on=G03
2026-12-03 15:44:53 UTC  CROP  X02 X02_c01.jpg scan_box=261,1062,429,1141 size=700x329 on=G02
2026-12-03 15:44:53 UTC  CROP  P18 P18_c03.jpg scan_box=215,652,606,952 size=700x537 on=page.jpg
2026-12-03 15:48:04 UTC  APPLY  places=16 changed=8 page_sha256=f25d23522dace63af8b11698dd116fa8298672f949edbc10812b053f6c9c2cc6 answers_sha256=f6ed57430b13a2f0377b899a4502b3ec0ab2204c230f80ce9146baf28cb9bd65 unknown_commands=0
2026-12-03 15:48:04 UTC  DONE  all conditions hold
2026-12-03 15:49:24 UTC  DONE  all conditions hold
```
