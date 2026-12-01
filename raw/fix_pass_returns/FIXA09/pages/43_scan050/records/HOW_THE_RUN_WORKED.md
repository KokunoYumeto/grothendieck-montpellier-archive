# How the run worked: FIXA09_43_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA09_43_050

Page: cote 43, scan 50. Written by tools/done.py from out/progress.log, 2026-12-01 10:44:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 15 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:21:19 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=0
2026-12-01 10:21:42 UTC  CROP  P01 P01_c01.jpg scan_box=272,51,679,139 size=700x151
2026-12-01 10:21:43 UTC  CROP  P01 P01_c02.jpg scan_box=659,42,861,159 size=700x405
2026-12-01 10:21:43 UTC  CROP  P02 P02_c01.jpg scan_box=849,45,1091,179 size=700x388
2026-12-01 10:21:43 UTC  CROP  P02 P02_c02.jpg scan_box=1093,44,1374,170 size=700x314
2026-12-01 10:21:43 UTC  CROP  P03 P03_c01.jpg scan_box=1455,59,1663,193 size=700x451
2026-12-01 10:21:43 UTC  CROP  P04 P04_c01.jpg scan_box=191,188,520,290 size=700x217
2026-12-01 10:21:43 UTC  CROP  P04 P04_c02.jpg scan_box=532,195,740,288 size=700x313
2026-12-01 10:21:54 UTC  CROP  P05 P05_c01.jpg scan_box=1286,185,1511,273 size=700x274
2026-12-01 10:21:54 UTC  CROP  P06 P06_c01.jpg scan_box=216,426,410,522 size=700x346
2026-12-01 10:21:54 UTC  CROP  P07 P07_c01.jpg scan_box=502,391,790,509 size=700x287
2026-12-01 10:21:54 UTC  CROP  P07 P07_c02.jpg scan_box=794,388,1083,523 size=700x327
2026-12-01 10:21:54 UTC  CROP  P08 P08_c01.jpg scan_box=1445,393,1664,500 size=700x342
2026-12-01 10:21:54 UTC  CROP  P08 P08_c02.jpg scan_box=258,541,409,609 size=700x315 on=G02
2026-12-01 10:21:54 UTC  CROP  P09 P09_c01.jpg scan_box=271,626,571,743 size=700x273
2026-12-01 10:22:05 UTC  CROP  P10 P10_c01.jpg scan_box=847,619,1035,736 size=700x436
2026-12-01 10:22:05 UTC  CROP  P11 P11_c01.jpg scan_box=277,748,515,879 size=700x385
2026-12-01 10:22:06 UTC  CROP  P11 P11_c02.jpg scan_box=522,741,650,852 size=700x607
2026-12-01 10:22:06 UTC  CROP  P12 P12_c01.jpg scan_box=1057,703,1371,814 size=700x247
2026-12-01 10:22:06 UTC  CROP  P12 P12_c02.jpg scan_box=1369,699,1562,824 size=700x453
2026-12-01 10:22:06 UTC  CROP  P13 P13_c01.jpg scan_box=654,872,900,969 size=700x276
2026-12-01 10:22:06 UTC  CROP  P14 P14_c01.jpg scan_box=965,836,1086,970 size=632x700
2026-12-01 10:22:06 UTC  CROP  P14 P14_c02.jpg scan_box=1076,815,1213,963 size=648x700
2026-12-01 10:22:18 UTC  CROP  P15 P15_c01.jpg scan_box=109,509,282,585 size=700x308 on=G02
2026-12-01 10:22:18 UTC  CROP  P08 P08_c03.jpg scan_box=1439,419,1664,496 size=700x240 on=G02
2026-12-01 10:22:18 UTC  CROP  P11 P11_c03.jpg scan_box=291,769,406,854 size=700x517
2026-12-01 10:22:18 UTC  CROP  P11 P11_c04.jpg scan_box=397,763,496,860 size=700x686
2026-12-01 10:22:18 UTC  CROP  P13 P13_c02.jpg scan_box=397,876,604,989 size=700x382
2026-12-01 10:22:18 UTC  CROP  P01 P01_c03.jpg scan_box=256,47,481,128 size=700x252
2026-12-01 10:22:45 UTC  READINGS  places=15 letters=19 seen_sha256=e57f258f361275eaeee0f86586b44d360e5be074534560fae883bca21d97b88d
2026-12-01 10:23:23 UTC  APPLY  places=15 changed=9 page_sha256=153a262884082d65ddab3cb92bbe183563a412f7295343ca3bb2c739e969aa70 answers_sha256=f34f7a06369fad0de1eb46f49597f5b3672da92a23530e83932e515c91509c92 unknown_commands=0
2026-12-01 10:23:40 UTC  DONE  all conditions hold
2026-12-01 10:44:09 UTC  DONE  all conditions hold
```
