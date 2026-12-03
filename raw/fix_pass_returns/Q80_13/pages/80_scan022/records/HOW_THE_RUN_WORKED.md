# How the run worked: Q80_13_80_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_13_80_022

Page: cote 80, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:25 UTC.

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
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:08:23 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=9
2026-12-03 18:08:53 UTC  CROP  P01 P01_c01.jpg scan_box=165,526,525,612 size=700x167 on=G02
2026-12-03 18:08:54 UTC  CROP  P02 P02_c01.jpg scan_box=627,1120,1081,1232 size=700x173 on=G03
2026-12-03 18:08:55 UTC  CROP  P04 P04_c01.jpg scan_box=783,1526,1136,1654 size=700x254 on=page.jpg
2026-12-03 18:08:55 UTC  CROP  P06 P06_c01.jpg scan_box=1649,494,2016,593 size=700x189 on=G02
2026-12-03 18:08:55 UTC  CROP  P07 P07_c01.jpg scan_box=1313,593,1591,699 size=700x267 on=G02
2026-12-03 18:08:56 UTC  CROP  P08 P08_c01.jpg scan_box=2004,713,2276,794 size=700x208 on=G02
2026-12-03 18:10:12 UTC  READINGS  places=6 letters=6 seen_sha256=2a4a5c053938b38f0a6b6bbb22a8508569c253095b71da5bfa0f2c3bc18703e7
2026-12-03 18:11:07 UTC  CROP  P01 P01_c02.jpg scan_box=412,526,525,597 size=700x440 on=G02
2026-12-03 18:11:07 UTC  CROP  P02 P02_c02.jpg scan_box=1887,1338,2315,1454 size=700x190 on=page.jpg
2026-12-03 18:11:53 UTC  APPLY  places=6 changed=4 page_sha256=906456f63b52973f43c7cb8fec46a21efaa2d60bad7835d7083d43d3e0d57bef answers_sha256=fed75ca523fdfb0ebaccc17b5d82e5da10568f0a3d4edaa9d6f7dad5eeebadd6 unknown_commands=0
2026-12-03 18:11:53 UTC  DONE  all conditions hold
2026-12-03 18:24:25 UTC  DONE  all conditions hold
```
