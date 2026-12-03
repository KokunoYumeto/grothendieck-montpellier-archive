# How the run worked: Q157x5_40_157-5_200

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_40_157-5_200

Page: cote 157-5, scan 200. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: X01 (none (G04 x0.94)).

## The log

```
2026-12-03 15:44:38 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=30
2026-12-03 15:45:37 UTC  CROP  P01 P01_c01.jpg scan_box=195,111,320,174 size=700x353
2026-12-03 15:45:37 UTC  CROP  P02 P02_c01.jpg scan_box=522,203,749,294 size=700x281
2026-12-03 15:45:37 UTC  CROP  P04 P04_c01.jpg scan_box=554,268,943,361 size=700x167
2026-12-03 15:45:37 UTC  CROP  P06 P06_c01.jpg scan_box=390,380,628,463 size=700x244
2026-12-03 15:45:38 UTC  CROP  P10 P10_c01.jpg scan_box=908,641,1105,740 size=700x352
2026-12-03 15:45:38 UTC  CROP  P12 P12_c01.jpg scan_box=953,729,1290,824 size=700x197
2026-12-03 15:45:38 UTC  CROP  P14 P14_c01.jpg scan_box=657,972,877,1049 size=700x245
2026-12-03 15:45:38 UTC  CROP  P16 P16_c01.jpg scan_box=245,1073,519,1171 size=700x250
2026-12-03 15:45:39 UTC  CROP  P24 P24_c01.jpg scan_box=1220,1630,1417,1732 size=700x362
2026-12-03 15:45:39 UTC  CROP  P25 P25_c01.jpg scan_box=484,1880,617,1928 size=700x253
2026-12-03 15:45:39 UTC  CROP  P26 P26_c01.jpg scan_box=395,1930,576,2009 size=700x306
2026-12-03 15:45:39 UTC  CROP  P29 P29_c01.jpg scan_box=993,2283,1171,2346 size=700x248
2026-12-03 15:45:40 UTC  CROP  P31 P31_c01.jpg scan_box=2,40,602,518 size=700x558 on=G01
2026-12-03 15:45:40 UTC  CROP  P31 P31_c02.jpg scan_box=2,417,452,882 size=677x700 on=G01
2026-12-03 15:46:27 UTC  CROP  P06 P06_c02.jpg scan_box=237,355,610,472 size=700x220
2026-12-03 15:48:43 UTC  READINGS  places=13 letters=13 seen_sha256=b815ef0fdd97efcbc511dbba1b83ba9d1f81a4974cbfdd089f4d572f7bdd8961
2026-12-03 15:50:39 UTC  CROP  P29 P29_c02.jpg scan_box=1432,2244,1658,2336 size=700x285
2026-12-03 15:52:38 UTC  APPLY  places=13 changed=12 page_sha256=0cb335260186c840adb242539539df2d961eaf94d47022e5480c716cf88afa6d answers_sha256=9e521b17975090a4f5addef153324176b240ad308b069a6dba63401bdd76a89a unknown_commands=0
2026-12-03 15:52:38 UTC  DONE  all conditions hold
```
