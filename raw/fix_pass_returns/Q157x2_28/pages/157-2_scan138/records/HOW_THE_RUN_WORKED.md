# How the run worked: Q157x2_28_157-2_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_28_157-2_138

Page: cote 157-2, scan 138. Written by tools/done.py from out/progress.log, 2026-12-03 18:15:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:24 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=17
2026-12-03 18:11:18 UTC  CROP  P01 P01_c01.jpg scan_box=220,91,347,165 size=700x408
2026-12-03 18:11:18 UTC  CROP  P02 P02_c01.jpg scan_box=428,318,526,397 size=700x564
2026-12-03 18:11:18 UTC  CROP  P03 P03_c01.jpg scan_box=1325,305,1505,381 size=700x296
2026-12-03 18:11:18 UTC  CROP  P05 P05_c01.jpg scan_box=1256,473,1364,551 size=700x506
2026-12-03 18:11:18 UTC  CROP  P08 P08_c01.jpg scan_box=380,839,494,898 size=700x362
2026-12-03 18:11:19 UTC  CROP  P09 P09_c01.jpg scan_box=1267,908,1386,970 size=700x365
2026-12-03 18:11:19 UTC  CROP  P10 P10_c01.jpg scan_box=1390,896,1628,971 size=700x221
2026-12-03 18:11:19 UTC  CROP  P11 P11_c01.jpg scan_box=1102,1003,1655,1070 size=700x85
2026-12-03 18:11:19 UTC  CROP  P12 P12_c01.jpg scan_box=239,1078,383,1183 size=700x510
2026-12-03 18:11:19 UTC  CROP  P13 P13_c01.jpg scan_box=999,1392,1157,1464 size=700x319
2026-12-03 18:11:20 UTC  CROP  P16 P16_c01.jpg scan_box=883,2037,1213,2116 size=700x168
2026-12-03 18:11:20 UTC  CROP  P17 P17_c01.jpg scan_box=745,2206,1244,2282 size=700x107
2026-12-03 18:12:02 UTC  CROP  P08 P08_c02.jpg scan_box=330,830,448,901 size=700x421
2026-12-03 18:12:31 UTC  READINGS  places=12 letters=12 seen_sha256=64cfd0b976bad21bae8c938ce2a5edb8bc78ae82ae7a03410ad586931fea71dd
2026-12-03 18:14:14 UTC  CROP  X01 X01_c01.jpg scan_box=837,965,1166,1043 size=700x166 on=G03
2026-12-03 18:14:14 UTC  CROP  X02 X02_c01.jpg scan_box=680,1246,882,1318 size=700x250 on=G04
2026-12-03 18:15:20 UTC  APPLY  places=12 changed=10 page_sha256=0fbe4c34249e6d94d0b6526efe40a8ea4e78d0381342154b77ff8971b1b458f9 answers_sha256=41bc51269647e7082f0534a99bb23eb27eddced87d7b4d9d8e46963e5e047637 unknown_commands=0
2026-12-03 18:15:20 UTC  DONE  all conditions hold
```
