# How the run worked: Q34_07_34_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_07_34_210

Page: cote 34, scan 210. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:51 UTC  PLACES  places=2 pictures=5 his=0 placed_by_map=21
2026-12-03 15:19:15 UTC  CROP  P06 P06_c01.jpg scan_box=974,855,1137,911 size=700x240
2026-12-03 15:19:16 UTC  CROP  P18 P18_c01.jpg scan_box=918,1576,1009,1645 size=700x531
2026-12-03 15:19:16 UTC  CROP  P18 P18_c02.jpg scan_box=1009,1587,1117,1662 size=700x486
2026-12-03 15:19:46 UTC  READINGS  places=2 letters=2 seen_sha256=012fde8a480a881f3bcf4689a230ffb72ddd78a05480a4c06dade332298197c7
2026-12-03 15:21:09 UTC  CROP  X01 X01_c01.jpg scan_box=323,1383,809,1457 size=700x107 on=G04
2026-12-03 15:23:22 UTC  APPLY  places=2 changed=0 page_sha256=0dfdd52ba696a3a18f98ef2c06b3446bc697eea1e4e47b7d8eb00a15095eb301 answers_sha256=e38d2852c3a79fc6831427e71b34abb45e13eb522d40e6df98e98d040cddb3e3 unknown_commands=0
2026-12-03 15:23:22 UTC  DONE  all conditions hold
2026-12-03 15:24:19 UTC  DONE  all conditions hold
```
