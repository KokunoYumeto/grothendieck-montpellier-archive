# How the run worked: Q134x8_08_134-8_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x8_08_134-8_003

Page: cote 134-8, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 19:01:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 7 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:58:56 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=18
2026-12-03 18:59:24 UTC  CROP  P02 P02_c01.jpg scan_box=1347,992,1580,1043 size=700x153
2026-12-03 18:59:26 UTC  CROP  P06 P06_c01.jpg scan_box=911,1205,1051,1254 size=700x245
2026-12-03 18:59:27 UTC  CROP  P09 P09_c01.jpg scan_box=1522,1311,1608,1362 size=700x415
2026-12-03 18:59:28 UTC  CROP  P10 P10_c01.jpg scan_box=231,1370,386,1427 size=700x257
2026-12-03 18:59:29 UTC  CROP  P14 P14_c01.jpg scan_box=1541,1577,1618,1632 size=700x500
2026-12-03 18:59:30 UTC  CROP  P15 P15_c01.jpg scan_box=500,1783,813,1846 size=700x141
2026-12-03 18:59:31 UTC  CROP  P18 P18_c01.jpg scan_box=250,2157,402,2226 size=700x318
2026-12-03 19:00:00 UTC  READINGS  places=7 letters=7 seen_sha256=8ee154b2a0956008272e83393bbd2dcee86ec3a189b060809a82f7b2d595cddf
2026-12-03 19:00:32 UTC  CROP  X01 X01_c01.jpg scan_box=833,1221,1100,1321 size=700x262 on=G01
2026-12-03 19:00:33 UTC  CROP  X02 X02_c01.jpg scan_box=783,1642,900,1682 size=700x239 on=G03
2026-12-03 19:01:28 UTC  APPLY  places=7 changed=9 page_sha256=49e5b9540088082aa2e3db8134abe1e5a1b573e1bb288c359cb9206a115b1cdd answers_sha256=404db3f2752614af9dab2e60c6f73edb5d4a9055a67cb332869d2d9be05ab312 unknown_commands=0
2026-12-03 19:01:28 UTC  DONE  all conditions hold
```
