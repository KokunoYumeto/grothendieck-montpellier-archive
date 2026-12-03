# How the run worked: Q25_24_25_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_24_25_115

Page: cote 25, scan 115. Written by tools/done.py from out/progress.log, 2026-12-03 20:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:18:05 UTC  PLACES  places=3 pictures=6 his=0 placed_by_map=22
2026-12-03 20:18:12 UTC  CROP  P10 P10_c01.jpg scan_box=195,980,404,1061 size=700x271
2026-12-03 20:18:12 UTC  CROP  P14 P14_c01.jpg scan_box=1150,1185,1330,1281 size=700x373
2026-12-03 20:18:12 UTC  CROP  P17 P17_c01.jpg scan_box=737,1262,926,1341 size=700x293
2026-12-03 20:18:12 UTC  CROP  P23 P23_c01.jpg scan_box=106,1848,252,2131 size=361x700 on=page.jpg
2026-12-03 20:18:12 UTC  CROP  P12 P12_c01.jpg scan_box=1051,1107,1209,1200 size=700x412
2026-12-03 20:18:20 UTC  READINGS  places=3 letters=3 seen_sha256=7e4e7c5d00986954149ded434e8bb97e4f68940ab604359259f93c6b08d1cd33
2026-12-03 20:18:29 UTC  CROP  X01 X01_c01.jpg scan_box=133,1856,237,2116 size=280x700 on=page.jpg
2026-12-03 20:18:29 UTC  CROP  P01 P01_c01.jpg scan_box=1227,192,1386,279 size=700x383
2026-12-03 20:18:37 UTC  CROP  X02 X02_c01.jpg scan_box=1282,196,1408,275 size=700x439 on=G01
2026-12-03 20:19:06 UTC  APPLY  places=3 changed=5 page_sha256=206d61417dcf3d093946be976ea17e2d9417e539c868baeccecf1e45ef8dfe9a answers_sha256=64fcfcda4b3eba3ac9a1e311b55d1de18e567b820e5d6a09eaa1b3fb9057f001 unknown_commands=0
2026-12-03 20:19:06 UTC  DONE  all conditions hold
2026-12-03 20:19:20 UTC  DONE  all conditions hold
```
