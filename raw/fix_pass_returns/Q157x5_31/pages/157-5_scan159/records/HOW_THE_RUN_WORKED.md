# How the run worked: Q157x5_31_157-5_159

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_31_157-5_159

Page: cote 157-5, scan 159. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 13 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:16:51 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=24
2026-12-03 20:17:00 UTC  CROP  P01 P01_c01.jpg scan_box=306,142,617,317 size=700x394
2026-12-03 20:17:00 UTC  CROP  P01 P01_c02.jpg scan_box=685,153,994,348 size=700x442
2026-12-03 20:17:00 UTC  CROP  P05 P05_c01.jpg scan_box=617,561,1084,698 size=700x205
2026-12-03 20:17:00 UTC  CROP  P06 P06_c01.jpg scan_box=1064,555,1271,660 size=700x355
2026-12-03 20:17:01 UTC  CROP  P08 P08_c01.jpg scan_box=560,724,690,845 size=700x652
2026-12-03 20:17:01 UTC  CROP  P20 P20_c01.jpg scan_box=850,1733,1033,1850 size=700x448
2026-12-03 20:17:01 UTC  CROP  P24 P24_c01.jpg scan_box=1431,2239,1623,2342 size=700x376
2026-12-03 20:17:01 UTC  CROP  P02 P02_c01.jpg scan_box=745,328,1122,492 size=700x305
2026-12-03 20:17:01 UTC  CROP  P22 P22_c01.jpg scan_box=736,1988,926,2149 size=700x593
2026-12-03 20:17:14 UTC  READINGS  places=6 letters=6 seen_sha256=9324b808738172e31e0b318245f419e70f098d58ff2240aea1e606ffc4e4e431
2026-12-03 20:17:18 UTC  CROP  P14 P14_c01.jpg scan_box=1258,1027,1443,1171 size=700x545
2026-12-03 20:17:18 UTC  CROP  P16 P16_c01.jpg scan_box=1284,1222,1467,1366 size=700x551
2026-12-03 20:17:18 UTC  CROP  P18 P18_c01.jpg scan_box=1430,1501,1663,1617 size=700x348
2026-12-03 20:17:18 UTC  CROP  P19 P19_c01.jpg scan_box=1305,1615,1461,1723 size=700x485
2026-12-03 20:17:18 UTC  CROP  P25 P25_c01.jpg scan_box=973,0,1652,339 size=700x349 on=page.jpg
2026-12-03 20:17:18 UTC  CROP  P23 P23_c01.jpg scan_box=1309,2136,1665,2234 size=700x193
2026-12-03 20:17:32 UTC  CROP  P03 P03_c01.jpg scan_box=249,506,563,624 size=700x263
2026-12-03 20:17:32 UTC  CROP  P04 P04_c01.jpg scan_box=245,628,529,740 size=700x276
2026-12-03 20:17:32 UTC  CROP  P07 P07_c01.jpg scan_box=241,722,577,850 size=700x267
2026-12-03 20:17:32 UTC  CROP  P09 P09_c01.jpg scan_box=805,673,1070,793 size=700x317
2026-12-03 20:17:32 UTC  CROP  P17 P17_c01.jpg scan_box=558,1575,803,1721 size=700x417
2026-12-03 20:17:32 UTC  CROP  P21 P21_c01.jpg scan_box=488,1855,969,1997 size=700x207
2026-12-03 20:17:32 UTC  CROP  X01 X01_c01.jpg scan_box=1441,1516,1654,1605 size=700x292 on=G04
2026-12-03 20:18:05 UTC  APPLY  places=6 changed=4 page_sha256=74ca3fa6452400c639379e64409fd8cb4cfe2827051b364a25350631f6cc75e3 answers_sha256=e9337152472e3aabe040bdb3ba10a72876124b3a7d7c216fb0b251f88137b090 unknown_commands=0
2026-12-03 20:18:05 UTC  DONE  all conditions hold
2026-12-03 20:18:30 UTC  DONE  all conditions hold
```
