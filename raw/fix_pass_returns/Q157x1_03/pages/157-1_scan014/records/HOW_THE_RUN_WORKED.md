# How the run worked: Q157x1_03_157-1_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_03_157-1_014

Page: cote 157-1, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 20:12:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:58:29 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=11
2026-12-03 19:59:10 UTC  CROP  P01 P01_c01.jpg scan_box=480,148,693,235 size=700x286
2026-12-03 19:59:11 UTC  CROP  P02 P02_c01.jpg scan_box=838,639,1090,758 size=700x331
2026-12-03 19:59:11 UTC  CROP  P04 P04_c01.jpg scan_box=1086,901,1279,1090 size=700x685
2026-12-03 19:59:11 UTC  CROP  P06 P06_c01.jpg scan_box=689,1192,788,1308 size=597x700
2026-12-03 19:59:11 UTC  CROP  P07 P07_c01.jpg scan_box=996,1496,1133,1618 size=700x623
2026-12-03 19:59:11 UTC  CROP  P10 P10_c01.jpg scan_box=1535,2056,1617,2150 size=611x700
2026-12-03 19:59:50 UTC  READINGS  places=6 letters=6 seen_sha256=e5b871cb48faf417d9088f99e18da60fb29aa9f6ec94df1037259a34295fa15d
2026-12-03 20:00:27 UTC  CROP  X01 X01_c01.jpg scan_box=1297,199,1661,339 size=700x269 on=page.jpg
2026-12-03 20:00:27 UTC  CROP  P12 P12_c01.jpg scan_box=15,1205,395,1688 size=551x700 on=page.jpg
2026-12-03 20:01:09 UTC  APPLY  places=6 changed=5 page_sha256=536949a6d2f7b4bc94d61274931df1b0f8ef3a61940a884172aa054a815f6e50 answers_sha256=1f720c94b5eefebb3ca0fcaf6090f9d3da83f5e75d4a015106761ca92ebb4b63 unknown_commands=0
2026-12-03 20:01:09 UTC  DONE  all conditions hold
2026-12-03 20:12:42 UTC  DONE  all conditions hold
```
