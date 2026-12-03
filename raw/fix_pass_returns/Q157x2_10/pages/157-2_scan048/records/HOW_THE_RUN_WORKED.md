# How the run worked: Q157x2_10_157-2_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_10_157-2_048

Page: cote 157-2, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:55:55 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=9
2026-12-03 16:56:24 UTC  CROP  P01 P01_c01.jpg scan_box=1489,105,1587,169 size=700x457
2026-12-03 16:56:24 UTC  CROP  P02 P02_c01.jpg scan_box=825,167,907,265 size=586x700
2026-12-03 16:56:25 UTC  CROP  P03 P03_c01.jpg scan_box=873,626,1024,730 size=700x482
2026-12-03 16:56:25 UTC  CROP  P04 P04_c01.jpg scan_box=467,1536,669,1629 size=700x322
2026-12-03 16:56:25 UTC  CROP  P05 P05_c01.jpg scan_box=1053,1467,1246,1574 size=700x388
2026-12-03 16:56:26 UTC  CROP  P06 P06_c01.jpg scan_box=994,1702,1119,1811 size=700x610
2026-12-03 16:56:26 UTC  CROP  P06 P06_c02.jpg scan_box=1081,1701,1257,1795 size=700x374
2026-12-03 16:56:26 UTC  CROP  P07 P07_c01.jpg scan_box=598,1850,711,1953 size=700x638
2026-12-03 16:56:57 UTC  CROP  P09 P09_c01.jpg scan_box=639,2015,1091,2147 size=700x204
2026-12-03 16:57:24 UTC  READINGS  places=7 letters=7 seen_sha256=619c07f7bff457ac0a38419e4842f47a226ba4c0fcc92e2387278ab482293efe
2026-12-03 16:58:37 UTC  CROP  X01 X01_c01.jpg scan_box=270,2061,405,2166 size=700x544 on=G04
2026-12-03 16:59:36 UTC  APPLY  places=7 changed=8 page_sha256=ac67b34bd370a62b748d7691f678a8ea176fbacf9c2bd36fe68c76bf512d990c answers_sha256=aeb95ccd8b7c4f65ce540195980b6280557ebdce57a736c32c1d4b2a9c8bfdc2 unknown_commands=0
2026-12-03 16:59:36 UTC  DONE  all conditions hold
2026-12-03 17:20:45 UTC  DONE  all conditions hold
```
