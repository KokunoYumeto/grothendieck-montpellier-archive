# How the run worked: Q157x1_52_157-1_265

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_52_157-1_265

Page: cote 157-1, scan 265. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:15 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=18
2026-12-03 16:05:41 UTC  CROP  P01 P01_c01.jpg scan_box=702,75,811,133 size=700x372
2026-12-03 16:05:41 UTC  CROP  P02 P02_c01.jpg scan_box=479,250,654,328 size=700x312
2026-12-03 16:05:41 UTC  CROP  P02 P02_c02.jpg scan_box=726,216,995,319 size=700x268
2026-12-03 16:05:42 UTC  CROP  P02 P02_c03.jpg scan_box=1158,227,1424,337 size=700x289
2026-12-03 16:05:42 UTC  CROP  P06 P06_c01.jpg scan_box=248,858,405,961 size=700x459
2026-12-03 16:05:42 UTC  CROP  P08 P08_c01.jpg scan_box=1321,1236,1420,1301 size=700x460
2026-12-03 16:05:43 UTC  CROP  P09 P09_c01.jpg scan_box=829,1362,1119,1432 size=700x169
2026-12-03 16:05:43 UTC  CROP  P11 P11_c01.jpg scan_box=1433,1586,1632,1692 size=700x373
2026-12-03 16:05:43 UTC  CROP  P12 P12_c01.jpg scan_box=1124,1690,1241,1773 size=700x497
2026-12-03 16:05:43 UTC  CROP  P14 P14_c01.jpg scan_box=1043,2008,1253,2109 size=700x337
2026-12-03 16:05:43 UTC  CROP  P16 P16_c01.jpg scan_box=1240,2175,1333,2250 size=700x565
2026-12-03 16:05:44 UTC  CROP  P17 P17_c01.jpg scan_box=292,2292,481,2364 size=700x267
2026-12-03 16:07:44 UTC  READINGS  places=10 letters=10 seen_sha256=af29679dce3db2155e9f90d27d5a03bee9592ac139142914877b0345bf0300f1
2026-12-03 16:10:36 UTC  CROP  X01 X01_c01.jpg scan_box=1409,575,1587,644 size=700x271 on=G02
2026-12-03 16:12:42 UTC  CROP  P10 P10_c01.jpg scan_box=836,1635,966,1721 size=700x463 on=G04
2026-12-03 16:14:10 UTC  APPLY  places=10 changed=9 page_sha256=f092c1929a022e26c37bc9d40311b10054c60f957db28781332d643ca0862ad1 answers_sha256=789e7b4aadf1ad5ea2a84a6ee5c72d807730084b19f425bdeb5880c2a69dc662 unknown_commands=0
2026-12-03 16:14:10 UTC  DONE  all conditions hold
2026-12-03 16:14:47 UTC  DONE  all conditions hold
```
