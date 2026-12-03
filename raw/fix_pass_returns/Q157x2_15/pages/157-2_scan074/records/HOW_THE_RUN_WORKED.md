# How the run worked: Q157x2_15_157-2_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_15_157-2_074

Page: cote 157-2, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:13 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-03 15:41:27 UTC  CROP  P01 P01_c01.jpg scan_box=517,175,933,284 size=700x183
2026-12-03 15:41:27 UTC  CROP  P03 P03_c01.jpg scan_box=720,367,1032,480 size=700x254
2026-12-03 15:41:28 UTC  CROP  P04 P04_c01.jpg scan_box=1009,472,1361,601 size=700x257
2026-12-03 15:41:28 UTC  CROP  P05 P05_c01.jpg scan_box=394,552,669,707 size=700x395
2026-12-03 15:41:28 UTC  CROP  P06 P06_c01.jpg scan_box=714,602,923,689 size=700x291
2026-12-03 15:41:29 UTC  CROP  P07 P07_c01.jpg scan_box=566,925,940,1011 size=700x161
2026-12-03 15:41:29 UTC  CROP  P08 P08_c01.jpg scan_box=1151,994,1470,1107 size=700x248
2026-12-03 15:41:29 UTC  CROP  P09 P09_c01.jpg scan_box=682,1208,882,1350 size=700x497
2026-12-03 15:41:29 UTC  CROP  P11 P11_c01.jpg scan_box=677,1474,1011,1606 size=700x277
2026-12-03 15:41:30 UTC  CROP  P14 P14_c01.jpg scan_box=540,1954,928,2050 size=700x173
2026-12-03 15:41:30 UTC  CROP  P17 P17_c01.jpg scan_box=3,391,627,1057 size=656x700 on=page.jpg
2026-12-03 15:41:30 UTC  CROP  P17 P17_c02.jpg scan_box=3,766,619,1444 size=636x700 on=page.jpg
2026-12-03 15:43:18 UTC  CROP  P09 P09_c02.jpg scan_box=888,1244,1221,1377 size=700x280
2026-12-03 15:43:19 UTC  READINGS  places=11 letters=11 seen_sha256=67542d100c011b9b084ea84efad9fe7e13a1e8972126fb09fc92ceaf7090e1d5
2026-12-03 15:45:42 UTC  APPLY  places=11 changed=7 page_sha256=48c42b806b59417ac0a94f496d0d2ac0674b4348b4ebbdd49abbbc73c1434c64 answers_sha256=51ac98d4b138e5a75a769bfbb9148bb7003e924c8681e8a8898e3dbf0d899773 unknown_commands=0
2026-12-03 15:45:42 UTC  DONE  all conditions hold
```
