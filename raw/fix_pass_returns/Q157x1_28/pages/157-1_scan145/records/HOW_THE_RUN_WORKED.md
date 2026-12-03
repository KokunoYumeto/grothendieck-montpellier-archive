# How the run worked: Q157x1_28_157-1_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_28_157-1_145

Page: cote 157-1, scan 145. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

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
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:43 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-03 15:40:14 UTC  CROP  P02 P02_c01.jpg scan_box=670,141,1131,227 size=700x131
2026-12-03 15:40:14 UTC  CROP  P02 P02_c02.jpg scan_box=764,219,1168,303 size=700x146
2026-12-03 15:40:15 UTC  CROP  P04 P04_c01.jpg scan_box=1052,937,1197,1020 size=700x401
2026-12-03 15:40:15 UTC  CROP  P06 P06_c01.jpg scan_box=251,1182,657,1294 size=700x193
2026-12-03 15:40:15 UTC  CROP  P07 P07_c01.jpg scan_box=1382,1105,1672,1227 size=700x294
2026-12-03 15:40:15 UTC  CROP  P07 P07_c02.jpg scan_box=247,1285,497,1380 size=700x266
2026-12-03 15:40:16 UTC  CROP  P09 P09_c01.jpg scan_box=267,1553,1003,1706 size=700x146
2026-12-03 15:40:16 UTC  CROP  P10 P10_c01.jpg scan_box=1234,1661,1376,1738 size=700x380
2026-12-03 15:40:16 UTC  CROP  P12 P12_c01.jpg scan_box=1075,1845,1498,1947 size=700x169 on=G05
2026-12-03 15:40:16 UTC  CROP  P13 P13_c01.jpg scan_box=714,2039,883,2133 size=700x389
2026-12-03 15:40:17 UTC  CROP  P14 P14_c01.jpg scan_box=1418,2086,1574,2186 size=700x449
2026-12-03 15:40:18 UTC  CROP  P15 P15_c01.jpg scan_box=875,2205,1471,2295 size=700x106
2026-12-03 15:40:18 UTC  CROP  P16 P16_c01.jpg scan_box=641,2285,776,2357 size=700x373
2026-12-03 15:40:18 UTC  CROP  P17 P17_c01.jpg scan_box=15,1374,92,1550 size=306x700 on=page.jpg
2026-12-03 15:42:25 UTC  CROP  X01 X01_c01.jpg scan_box=1550,2280,1622,2351 size=700x690 on=G05
2026-12-03 15:43:18 UTC  READINGS  places=12 letters=12 seen_sha256=45b95a9b8fc86a33c7031602b8f5b54eb984a6c40de68a6e1a677aa3a615dd2c
2026-12-03 15:50:59 UTC  APPLY  places=12 changed=10 page_sha256=c802af861cb279d854bf89565aad767075277febf6a2e5241a6a08067d6bf874 answers_sha256=f155cc3b7ed4c447ff3499b66408ce0c75314b8dbaae7a52e3731d0767fc23c9 unknown_commands=0
2026-12-03 15:50:59 UTC  DONE  all conditions hold
2026-12-03 15:56:46 UTC  DONE  all conditions hold
```
