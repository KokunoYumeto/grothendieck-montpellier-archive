# How the run worked: Q157x3_54_157-3_270

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_54_157-3_270

Page: cote 157-3, scan 270. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:55 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=19
2026-12-03 16:10:29 UTC  CROP  P01 P01_c01.jpg scan_box=259,296,332,368 size=700x690
2026-12-03 16:10:30 UTC  CROP  P02 P02_c01.jpg scan_box=337,292,397,362 size=600x700
2026-12-03 16:10:30 UTC  CROP  P04 P04_c01.jpg scan_box=935,445,1061,532 size=700x483
2026-12-03 16:10:30 UTC  CROP  P05 P05_c01.jpg scan_box=891,610,1269,749 size=700x257
2026-12-03 16:10:30 UTC  CROP  P05 P05_c02.jpg scan_box=1247,598,1650,723 size=700x217
2026-12-03 16:10:31 UTC  CROP  P06 P06_c01.jpg scan_box=383,891,529,979 size=700x422
2026-12-03 16:10:31 UTC  CROP  P07 P07_c01.jpg scan_box=1461,769,1584,863 size=700x535
2026-12-03 16:10:31 UTC  CROP  P11 P11_c01.jpg scan_box=1406,1400,1483,1500 size=539x700
2026-12-03 16:10:31 UTC  CROP  P16 P16_c01.jpg scan_box=444,1982,787,2088 size=700x216
2026-12-03 16:10:31 UTC  CROP  P16 P16_c02.jpg scan_box=1146,1908,1354,2012 size=700x350
2026-12-03 16:12:00 UTC  READINGS  places=8 letters=8 seen_sha256=ab304a1f428a50cb4c4e188db365f275019678f85315ce00b78ef05f24ee4464
2026-12-03 16:13:26 UTC  CROP  X01 X01_c01.jpg scan_box=232,1551,317,1615 size=700x527 on=G03
2026-12-03 16:13:49 UTC  CROP  X02 X02_c01.jpg scan_box=543,1501,709,1577 size=700x320 on=G03
2026-12-03 16:14:45 UTC  APPLY  places=8 changed=8 page_sha256=f0fd0667e4cfbb2e28158b954bdd1e7f47e3012632736ac6aed54c186f45a1c5 answers_sha256=ad547897f0f8d94a1950082d12f9c36551b3938bab411be9487eed45d4ea1b10 unknown_commands=1
2026-12-03 16:14:46 UTC  DONE  all conditions hold
2026-12-03 16:15:48 UTC  APPLY  places=8 changed=8 page_sha256=7d2460c2a61dfe7e45ee3e37ce724bab9a46a3a6d745ad466f78c5fb9aa81af3 answers_sha256=77fa23db8c63122592e563aa0d43e1dfce4b23f9b47dee10fbd558e6896b00ab unknown_commands=0
2026-12-03 16:15:48 UTC  DONE  all conditions hold
2026-12-03 16:24:10 UTC  DONE  all conditions hold
```
