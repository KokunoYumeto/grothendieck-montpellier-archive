# How the run worked: Q157x3_26_157-3_129

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_26_157-3_129

Page: cote 157-3, scan 129. Written by tools/done.py from out/progress.log, 2026-12-03 18:26:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:43 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-03 18:21:30 UTC  CROP  P01 P01_c01.jpg scan_box=784,357,868,441 size=700x700
2026-12-03 18:21:30 UTC  CROP  P01 P01_c02.jpg scan_box=673,477,784,571 size=700x593
2026-12-03 18:21:30 UTC  CROP  P06 P06_c01.jpg scan_box=1382,1348,1594,1432 size=700x277
2026-12-03 18:21:30 UTC  CROP  P08 P08_c01.jpg scan_box=348,1535,423,1625 size=583x700
2026-12-03 18:21:30 UTC  CROP  P09 P09_c01.jpg scan_box=1308,1503,1458,1588 size=700x397
2026-12-03 18:21:31 UTC  CROP  P12 P12_c01.jpg scan_box=958,1712,1292,1809 size=700x203
2026-12-03 18:21:31 UTC  CROP  P12 P12_c02.jpg scan_box=1279,1712,1659,1796 size=700x155
2026-12-03 18:21:31 UTC  CROP  P13 P13_c01.jpg scan_box=392,1908,569,2010 size=700x403 on=G04
2026-12-03 18:21:31 UTC  CROP  P14 P14_c01.jpg scan_box=1103,1856,1292,1939 size=700x307
2026-12-03 18:21:31 UTC  CROP  P15 P15_c01.jpg scan_box=978,2018,1151,2110 size=700x372
2026-12-03 18:23:38 UTC  READINGS  places=8 letters=8 seen_sha256=dae477dd9f4b8ab97af28e04ddd8acc284e41a25068f33564f8580d19495de13
2026-12-03 18:25:00 UTC  CROP  X01 X01_c01.jpg scan_box=454,79,546,175 size=671x700 on=page.jpg
2026-12-03 18:25:00 UTC  CROP  X02 X02_c01.jpg scan_box=864,63,1024,175 size=700x490 on=page.jpg
2026-12-03 18:25:00 UTC  CROP  X03 X03_c01.jpg scan_box=675,1368,810,1444 size=700x394 on=G02
2026-12-03 18:26:40 UTC  APPLY  places=8 changed=6 page_sha256=22ecd68db380e49edf393a496b69667dbc443d733234521c63ce980f1050c9e5 answers_sha256=4a9101274e773160f40a8e8ecc7e16e2029213f32e07e9fd58390f83b97106b8 unknown_commands=0
2026-12-03 18:26:40 UTC  DONE  all conditions hold
```
