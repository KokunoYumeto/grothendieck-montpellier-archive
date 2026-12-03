# How the run worked: Q57_26_57_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_26_57_139

Page: cote 57, scan 139. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:15:59 UTC  PLACES  places=6 pictures=1 his=0 placed_by_map=5
2026-12-03 15:17:02 UTC  CROP  P01 P01_c01.jpg scan_box=1197,1777,1519,2091 size=700x683 on=page.jpg
2026-12-03 15:17:02 UTC  CROP  P01 P01_c02.jpg scan_box=1352,1978,1408,2051 size=537x700
2026-12-03 15:17:02 UTC  CROP  P02 P02_c01.jpg scan_box=916,1997,1097,2054 size=700x220
2026-12-03 15:17:03 UTC  CROP  P03 P03_c01.jpg scan_box=756,1933,1077,1991 size=700x126
2026-12-03 15:17:03 UTC  CROP  P04 P04_c01.jpg scan_box=853,1846,981,1916 size=700x383
2026-12-03 15:17:03 UTC  CROP  P04 P04_c02.jpg scan_box=656,1844,855,1918 size=700x260
2026-12-03 15:17:03 UTC  CROP  P05 P05_c01.jpg scan_box=1105,1624,1530,1739 size=700x189 on=page.jpg
2026-12-03 15:17:04 UTC  CROP  P05 P05_c02.jpg scan_box=612,1636,1109,1736 size=700x141 on=page.jpg
2026-12-03 15:17:04 UTC  CROP  P06 P06_c01.jpg scan_box=3,2075,115,2156 size=700x506 on=page.jpg
2026-12-03 15:18:26 UTC  READINGS  places=6 letters=11 seen_sha256=9659982581f10bddab3334b4b68a1009b85ec700af1a5e4a5fe8a76ed48e072e
2026-12-03 15:18:59 UTC  CROP  P06 P06_c02.jpg scan_box=803,928,899,1013 size=700x620 on=page.jpg
2026-12-03 15:20:27 UTC  APPLY  places=6 changed=2 page_sha256=4b86b60cd43ee18cc6c9d754bd25a01f70cbae5bed7ef947ab03a386e17ef3db answers_sha256=3caa22661882fe49f20810747723d6dade76d1a0cc9e83a4f9d209270b6445c3 unknown_commands=0
2026-12-03 15:20:27 UTC  DONE  all conditions hold
```
